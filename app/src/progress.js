// The progress document: its shape, migration from older versions, validation and the merge of two
// copies. Pure functions without browser APIs: the app and the sync server (server/) both import
// this file, so a document is checked the same way on either side.

/**
 * Current version. 1 used German field values, 2 the English ones, 3 added `epoch` (resets),
 * `settingsAt` (when goal or mascot were last changed) and an `id` per exam attempt.
 */
export const VERSION = 3
export const VERSIONS = [1, 2, 3]

/** Limits that keep one document small; far above what a course needs. */
const MAX = { cards: 20_000, log: 6, days: 5_000, exams: 20, read: 5_000, idLength: 64, nameLength: 200 }

export const empty = () => ({ v: VERSION, cards: {}, days: {}, goal: 20, exams: [], read: {}, mascot: true, updated: 0, settingsAt: 0, epoch: 0 })

const OLD_CONFIDENCE = { sicher: 'sure', unsicher: 'unsure', geraten: 'guess' }
const CONFIDENCE = ['sure', 'unsure', 'guess', null]

const isObject = (x) => x !== null && typeof x === 'object' && !Array.isArray(x)
const int = (x, min, max) => Number.isInteger(x) && x >= min && x <= max
const num = (x) => typeof x === 'number' && Number.isFinite(x)
const own = (o) => Object.entries(o).filter(([k]) => k !== '__proto__')

/** Brings a stored document of any known version to the current shape (not yet validated), or null. */
export function migrate(s) {
  if (!isObject(s) || !isObject(s.cards)) return null
  if (s.v === 3) return s
  if (s.v === 2) return { ...s, v: 3, epoch: 0, settingsAt: 0 }
  if (s.v !== 1) return null
  const cards = Object.fromEntries(own(s.cards).map(([id, c]) => [id, isObject(c) ? { ...c, log: (Array.isArray(c.log) ? c.log : []).map((l) => ({ ...l, conf: OLD_CONFIDENCE[l?.conf] || null })) } : c]))
  const exams = (Array.isArray(s.exams) ? s.exams : []).map((x) => ({ t: x?.t, name: x?.name, target: x?.soll, correct: x?.richtig, total: x?.gesamt, secs: x?.sek, per: x?.per }))
  return { ...empty(), cards, days: s.days || {}, goal: s.goal || 20, exams, read: s.read || {}, mascot: s.mito !== false, updated: s.updated || 0 }
}

function card(c) {
  if (!isObject(c) || !int(c.box, 0, 5) || !num(c.due) || !int(c.seen, 0, 1e7) || !int(c.right, 0, c.seen) || !Array.isArray(c.log)) return null
  const log = c.log.slice(-MAX.log).map((l) => (isObject(l) && num(l.t) && typeof l.ok === 'boolean' && CONFIDENCE.includes(l.conf ?? null)
    ? { t: l.t, ok: l.ok, conf: l.conf ?? null, ms: num(l.ms) ? Math.max(0, Math.round(l.ms)) : 0 } : null))
  return log.includes(null) ? null : { box: c.box, due: c.due, seen: c.seen, right: c.right, log }
}

function exam(x) {
  if (!isObject(x) || !num(x.t) || typeof x.name !== 'string' || x.name.length > MAX.nameLength) return null
  if (![x.target, x.correct, x.total, x.secs].every((n) => num(n) && n >= 0) || x.correct > x.total) return null
  const per = isObject(x.per) ? Object.fromEntries(own(x.per).filter(([k, v]) => k.length <= MAX.nameLength && Array.isArray(v) && v.length === 2 && v.every((n) => int(n, 0, 1e6)))) : {}
  if (x.id !== undefined && !(typeof x.id === 'string' && /^[\w-]{1,40}$/.test(x.id))) return null
  return { ...(x.id ? { id: x.id } : {}), t: x.t, name: x.name, target: x.target, correct: x.correct, total: x.total, secs: x.secs, per }
}

/**
 * Validates a document of any known version and returns it in the current shape with only known
 * fields, or null if it is not a progress document. Damaged parts make the whole document invalid
 * rather than being dropped silently, so a bad upload cannot erase progress.
 */
export function normalize(input) {
  const s = migrate(input)
  if (!s) return null
  const cards = own(s.cards)
  if (cards.length > MAX.cards || !cards.every(([id]) => id.length <= MAX.idLength)) return null
  const out = { ...empty(), cards: {} }
  for (const [id, c] of cards) { const ok = card(c); if (!ok) return null; out.cards[id] = ok }
  if (!isObject(s.days) || own(s.days).length > MAX.days || !own(s.days).every(([d, n]) => /^\d{1,6}$/.test(d) && int(n, 0, 1e6))) return null
  out.days = Object.fromEntries(own(s.days))
  if (!Array.isArray(s.exams) || s.exams.length > 100) return null
  out.exams = s.exams.map(exam).slice(-MAX.exams)
  if (out.exams.includes(null)) return null
  if (!isObject(s.read) || own(s.read).length > MAX.read || !own(s.read).every(([k, v]) => k.length <= MAX.idLength && v === true)) return null
  out.read = Object.fromEntries(own(s.read))
  const epoch = s.epoch ?? 0, settingsAt = s.settingsAt ?? 0
  if (!int(s.goal, 1, 500) || typeof s.mascot !== 'boolean' || !num(s.updated) || !int(epoch, 0, Number.MAX_SAFE_INTEGER) || !int(settingsAt, 0, Number.MAX_SAFE_INTEGER)) return null
  Object.assign(out, { goal: s.goal, mascot: s.mascot, updated: s.updated, settingsAt, epoch })
  return out
}

const lastAnswer = (c) => c.log.at(-1)?.t ?? -Infinity

/** JSON with object keys sorted, so equal documents give equal text whatever order they were built in. */
const canonical = (x) => JSON.stringify(x, (_, v) => (isObject(v) ? Object.fromEntries(Object.entries(v).sort(([p], [q]) => (p < q ? -1 : p > q ? 1 : 0))) : v))

/** Which of two values a merge keeps when no rule decides: the one with the larger canonical text, the same on every device. */
const later = (x, y) => (canonical(x) >= canonical(y) ? x : y)

/** An exam attempt's identity: its id, or for attempts saved before ids its result. */
const examKey = (x) => x.id || canonical([x.t, x.name, x.correct, x.total, x.secs, x.per])

/**
 * Merges two copies of one person's progress for one course, e.g. this device's and the server's.
 * Every rule is commutative and idempotent, so devices that merge in any order agree:
 * a reset (higher `epoch`) wins outright; per question the copy with more answers wins; per day
 * the higher count (two devices on one day are not added, which undercounts rather than doubles);
 * exams and read lessons are united; settings come from the copy whose settings changed last.
 * Ties fall to a fixed order (`later`), so two devices never keep different winners.
 */
export function merge(a, b) {
  if ((a.epoch || 0) !== (b.epoch || 0)) return (a.epoch || 0) > (b.epoch || 0) ? a : b
  const settings = (s) => ({ at: s.settingsAt || 0, goal: s.goal, mascot: s.mascot })
  const sa = settings(a), sb = settings(b)
  const newer = sa.at !== sb.at ? (sa.at > sb.at ? sa : sb) : later(sa, sb)
  const cards = { ...a.cards }
  for (const [id, c] of Object.entries(b.cards)) {
    const mine = cards[id]
    if (!mine || c.seen > mine.seen) cards[id] = c
    else if (c.seen === mine.seen) cards[id] = lastAnswer(c) !== lastAnswer(mine) ? (lastAnswer(c) > lastAnswer(mine) ? c : mine) : later(c, mine)
  }
  const days = { ...a.days }
  for (const [d, n] of Object.entries(b.days)) days[d] = Math.max(days[d] || 0, n)
  const seen = new Set(), exams = []
  const all = [...a.exams, ...b.exams].sort((x, y) => x.t - y.t || (examKey(x) < examKey(y) ? -1 : examKey(x) > examKey(y) ? 1 : 0))
  for (const x of all) {
    const k = examKey(x)
    if (!seen.has(k)) { seen.add(k); exams.push(x) }
  }
  return {
    ...empty(), cards, days, exams: exams.slice(-MAX.exams), read: { ...a.read, ...b.read },
    goal: newer.goal, mascot: newer.mascot, settingsAt: newer.at, updated: Math.max(a.updated || 0, b.updated || 0), epoch: a.epoch || 0,
  }
}

/** True when two documents hold the same progress (ignoring `updated`). */
export const same = (a, b) => canonical({ ...a, updated: 0 }) === canonical({ ...b, updated: 0 })

/**
 * A backup file: the document with the course it belongs to, so it cannot land in another course,
 * and when it was made; an admin's backup of one person also names them (person: { id, name }).
 */
export const envelope = (course, state, extra = {}) => ({ app: 'lernwerk', course, v: VERSION, created: Date.now(), ...extra, state })

/**
 * Takes a backup's answers into the current copy with the merge: at the current copy's epoch, so
 * they join it instead of losing to a reset made since, and a reset in the backup wipes nothing.
 * A question answered in both keeps the copy answered last, not the one with more answers: an
 * old backup never replaces an answer given since (after a reset the current copy has fewer).
 */
export function takeIn(current, backup) {
  const merged = merge(current, { ...backup, epoch: current.epoch || 0 })
  for (const [id, c] of Object.entries(current.cards)) {
    const b = backup.cards[id]
    if (b && lastAnswer(c) >= lastAnswer(b)) merged.cards[id] = c
  }
  return merged
}

/** Whether a document may be stored: valid, and within the size the server accepts (1 MB). */
export const storable = (doc) => Boolean(normalize(doc)) && JSON.stringify({ rev: 0, state: doc }).length < 1_000_000

/** An admin's backup of everyone: [{ id, name, courses: { <course>: document } }]. */
export const peopleBackup = (people, created = Date.now()) => ({ app: 'lernwerk', kind: 'people', v: VERSION, created, people })

const PERSON_ID = /^[0-9a-f]{32}$/
const COURSE_ID = /^[a-z0-9][a-z0-9-]{0,39}$/

/**
 * Reads an admin's backup: one of everyone (peopleBackup) or of one person (an envelope naming
 * them). Returns { created, people: [{ id, name, courses: { <course>: document } }] }, every
 * document validated, or { error: 'format' } (not such a file, or a document that does not
 * validate: nothing of a damaged file is used) or { error: 'person' } (a learner's own backup,
 * which names nobody).
 */
export function readPeople(data) {
  if (!isObject(data) || data.app !== 'lernwerk') return { error: 'format' }
  const created = num(data.created) ? data.created : 0
  let list
  if (data.kind === 'people') list = data.people
  else if (typeof data.course === 'string') {
    if (!isObject(data.person)) return { error: 'person' }
    list = [{ ...data.person, courses: { [data.course]: data.state } }]
  } else return { error: 'format' }
  if (!Array.isArray(list) || list.length > 10_000) return { error: 'format' }
  const people = [], ids = new Set()
  for (const p of list) {
    if (!isObject(p) || typeof p.id !== 'string' || !PERSON_ID.test(p.id) || !isObject(p.courses) || ids.has(p.id)) return { error: 'format' }
    ids.add(p.id)
    const name = typeof p.name === 'string' ? p.name.slice(0, MAX.nameLength) : ''
    const courses = {}
    for (const [course, doc] of own(p.courses)) {
      const state = COURSE_ID.test(course) ? normalize(doc) : null
      if (!state) return { error: 'format' }
      courses[course] = state
    }
    people.push({ id: p.id, name, courses })
  }
  return { created, people }
}

/** Reads a backup file: { state } or { error: 'format' | 'course' }. Older bare documents are accepted for any course. */
export function unwrap(data, course) {
  if (isObject(data) && data.app === 'lernwerk' && data.kind === 'people') return { error: 'format' }
  if (isObject(data) && data.app === 'lernwerk') {
    if (data.course !== course) return { error: 'course', course: data.course }
    const state = normalize(data.state)
    return state ? { state } : { error: 'format' }
  }
  const state = normalize(data)
  return state ? { state } : { error: 'format' }
}
