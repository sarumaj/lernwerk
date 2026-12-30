// Share links of protected courses: a signed-in person who may see a protected course gives a link
// (`s/<code>`, the code a random UUIDv4) to someone without an account. The visitor learns in that
// course, or in one module (subject) of it, as a guest, until the link expires (at most 90 days)
// or is revoked. Only a SHA-256 hash of the code is stored, never the code itself.
//
// DATA_DIR/shares.json: { v: 1, shares: [share] }, a share being
//   { id, hash, course, module, creator, creatorId, creatorName, created, expires, revoked, uses, lastUse }
// (module null: the whole course; creator the person's storage key; times in ms). Writes go to a
// temporary file and are renamed. Shares that ended (expired or revoked) more than KEEP_ENDED ago
// are dropped at the next write.
//
// The visitor's side, outside /api/ (which the proxy may protect):
//   GET /s/<code>             checks the code, counts a use, sets the cookie and goes to the app
//   GET /s/course             the course of the share, cut to its scope (404 without a valid share)
//   GET /s/files/<path>       its study sheets within the scope
//   GET /s/leave              forgets the share in this browser and goes to the app
// The cookie holds the code (it is the credential either way): HttpOnly, SameSite=Lax, path /s,
// until the share's expiry. Every request checks the share again, so a revoked link ends at once.
import { createHash, randomBytes, randomUUID, timingSafeEqual } from 'node:crypto'
import { mkdir, readFile, rename, rm, writeFile } from 'node:fs/promises'
import path from 'node:path'

export const MAX_DAYS = 90
export const MAX_ACTIVE = 50
const DAY = 864e5
const KEEP_ENDED = 30 * DAY
export const COOKIE = 'lernwerk-share'
export const CODE = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/
const ID = /^[0-9a-f]{16}$/

export const hashCode = (code) => createHash('sha256').update(code).digest('hex')

/** The share file of a data folder; one process owns it, so it is kept in memory after the first read. */
export function shareStore(dir) {
  const file = path.join(dir, 'shares.json')
  let loading = null, queue = Promise.resolve()
  // One read, however many callers wait for it; a failed read is tried again next time.
  const load = () => (loading ??= (async () => {
    let doc
    try { doc = JSON.parse(await readFile(file, 'utf8')) } catch (err) {
      if (err.code !== 'ENOENT') throw err             // damaged: an error, never "no shares"
      doc = { v: 1, shares: [] }
    }
    if (doc.v !== 1 || !Array.isArray(doc.shares)) throw new Error(`${file}: not a share file`)
    return doc
  })().catch((err) => { loading = null; throw err }))
  /**
   * Runs fn on a copy of the shares and writes it, after every earlier change has finished; the
   * copy replaces the shares in memory only once it is on disk, so a failed write changes nothing.
   */
  const change = (fn) => {
    const run = queue.then(async () => {
      const d = await load()
      const shares = structuredClone(d.shares)
      const result = await fn(shares)
      const now = Date.now()
      const next = { ...d, shares: shares.filter((s) => Math.min(s.expires, s.revoked ?? Infinity) > now - KEEP_ENDED) }
      await mkdir(dir, { recursive: true })
      const partial = `${file}.${randomUUID()}.tmp`
      try {
        await writeFile(partial, JSON.stringify(next))
        await rename(partial, file)
      } catch (err) { await rm(partial, { force: true }); throw err }
      d.shares = next.shares
      return result
    })
    queue = run.catch(() => {})
    return run
  }
  return {
    all: async () => (await load()).shares,
    change,
  }
}

/** Removes every share of a person (their data is deleted: the shares name them). */
export const dropSharesOf = (store, key) => store.change((list) => { list.splice(0, list.length, ...list.filter((s) => s.creator !== key)) })

/**
 * The key a client is rate-limited by: its address, an IPv6 one by its /64 (what one connection
 * usually holds), an IPv4-mapped one as IPv4.
 */
export function limitKey(address = '') {
  const v4 = /^::ffff:(\d+\.\d+\.\d+\.\d+)$/i.exec(address)
  if (v4) return v4[1]
  if (!address.includes(':')) return address
  const [head, tail = ''] = address.toLowerCase().split('::')
  const h = head ? head.split(':') : [], t = tail ? tail.split(':') : []
  const groups = address.includes('::') ? [...h, ...Array(Math.max(0, 8 - h.length - t.length)).fill('0'), ...t] : h
  return `${groups.slice(0, 4).map((g) => g.replace(/^0+(?=.)/, '')).join(':')}::/64`
}

/** What decides a person's access to a protected course (packs.mjs mayRead): their groups and admin flag. */
export const accessOf = (person) => ({ groups: [...(person.groups || [])].sort(), admin: Boolean(person.admin) })

/**
 * Keeps the creator's access of their shares current: called with every signed-in request, it
 * stores their groups when they changed (a write only then). A visitor's request checks the share
 * against the access its creator had when last seen, so a creator who lost the course takes their
 * links with them, and gets them back if the access returns before the links expire.
 */
export async function noteAccess(store, person) {
  const now = accessOf(person)
  const stale = (s) => s.creator === person.key && JSON.stringify(s.access) !== JSON.stringify(now)
  if (!(await store.all()).some(stale)) return
  await store.change((list) => { for (const s of list) if (stale(s)) s.access = now })
}

/** Whether the share's creator may (still) see its course, as far as the server last saw them. */
export const creatorMayRead = (s, pack, mayRead) => Boolean(s.access) && mayRead(pack.visibility, { groups: s.access.groups, admin: s.access.admin })

/** Whether a share is valid now: neither revoked nor expired. */
export const live = (s, now = Date.now()) => !s.revoked && s.expires > now

/**
 * The share whose hash matches the code's, valid or not; null for none. Every stored hash is
 * compared, in constant time, so the answer's timing says nothing about the stored ones.
 */
export function lookup(shares, code) {
  if (typeof code !== 'string' || !CODE.test(code)) return null
  const want = Buffer.from(hashCode(code), 'hex')
  let found = null
  for (const s of shares) {
    const have = Buffer.from(s.hash, 'hex')
    if (have.length === want.length && timingSafeEqual(have, want) && !found) found = s
  }
  return found
}

/** The modules a course can be shared by: its subjects that have lessons. */
export const modulesOf = (course) => course.subjects.map((s) => s.name).filter((name) => Object.values(course.catalog).some((e) => e.subject === name))

/**
 * A built course cut to one module (subject): its catalog keys, lessons and questions, the passages
 * those questions use, the exams and study sheets that lie wholly within it, the fact learning if it
 * is that subject's. Without a module the course is returned as it is.
 */
export function scopedCourse(course, module) {
  if (module == null) return course
  const keys = new Set(Object.keys(course.catalog).filter((k) => course.catalog[k].subject === module))
  const pick = (obj) => Object.fromEntries(Object.entries(obj || {}).filter(([k]) => keys.has(k)))
  const questions = course.questions.filter((q) => keys.has(q.cat))
  const used = new Set(questions.map((q) => q.passage).filter(Boolean))
  return {
    ...course,
    subjects: course.subjects.filter((s) => s.name === module),
    catalog: pick(course.catalog),
    lessons: pick(course.lessons),
    questions,
    passages: Object.fromEntries(Object.entries(course.passages || {}).filter(([id]) => used.has(id))),
    exams: (course.exams || []).filter((e) => e.subjects.length && e.subjects.every((s) => s === module)),
    sheets: (course.sheets || []).filter((s) => s.subject === module && (s.keys || []).every((k) => keys.has(k))),
    testDay: [],
    facts: course.facts?.subject === module ? course.facts : undefined,
  }
}

/** The files of a pack a share may serve: the study sheets of its scope (a lesson's, or a listed sheet's). */
export function scopedFiles(pack, module) {
  const names = Object.keys(pack.files || {})
  if (module == null) return names
  const c = scopedCourse(pack.course, module)
  const ids = new Set([...Object.keys(c.catalog), ...c.sheets.map((s) => s.id)])
  return names.filter((n) => ids.has(n.split('/').pop().replace(/\.pdf$/, '')))
}

/** What a person sees of a share in their list (never the hash). */
export const listed = (s, admin) => ({
  id: s.id, course: s.course, module: s.module, created: s.created, expires: s.expires, revoked: s.revoked || null,
  uses: s.uses, lastUse: s.lastUse || null, ...(admin ? { creatorName: s.creatorName, creatorId: s.creatorId } : {}),
})

/** Validates a request to create a share; returns { course, module, days } or { error }. */
export function checkRequest(body, packs, person, mayRead) {
  const pack = typeof body?.course === 'string' && packs.get(body.course)
  if (!pack || !mayRead(pack.visibility, person)) return { error: 'unknown course', status: 404 }
  const module = body.module ?? null
  if (module !== null && (typeof module !== 'string' || !modulesOf(pack.course).includes(module))) return { error: 'unknown module', status: 400 }
  // Days, a whole number: 1 to 90, never what the client takes for granted.
  if (!Number.isInteger(body.days) || body.days < 1 || body.days > MAX_DAYS) return { error: `days must be 1 to ${MAX_DAYS}`, status: 400 }
  return { course: pack.id, module, days: body.days }
}

/** A new share and its code (returned once, to its creator). */
export function newShare({ course, module, days }, person, now = Date.now()) {
  const code = randomUUID()
  return {
    code,
    share: {
      id: randomBytes(8).toString('hex'), hash: hashCode(code), course, module,
      creator: person.key, creatorId: person.id, creatorName: person.name, access: accessOf(person),
      created: now, expires: now + days * DAY, revoked: null, uses: 0, lastUse: null,
    },
  }
}

export const validId = (id) => typeof id === 'string' && ID.test(id)

/** The code in the request's share cookie, or ''. */
export function cookieCode(req) {
  for (const part of (req.headers.cookie || '').split(';')) {
    const [name, ...value] = part.trim().split('=')
    if (name === COOKIE) return value.join('=')
  }
  return ''
}

/** The Set-Cookie value for a share (or, without one, the one that removes it). No Path: it defaults to /s. */
export function shareCookie(code, expires, secure, now = Date.now()) {
  const flags = `HttpOnly; SameSite=Lax${secure ? '; Secure' : ''}`
  if (!code) return `${COOKIE}=; Max-Age=0; ${flags}`
  return `${COOKIE}=${code}; Max-Age=${Math.max(0, Math.floor((expires - now) / 1000))}; ${flags}`
}

const ENDED = {
  en: { lang: 'en', title: 'This link has expired', text: 'The link you opened is no longer valid: it has expired or was withdrawn. Ask the person who sent it for a new one.', back: 'Open Lernwerk' },
  de: { lang: 'de', title: 'Dieser Link ist abgelaufen', text: 'Der Link, den du geöffnet hast, gilt nicht mehr: Er ist abgelaufen oder wurde zurückgezogen. Bitte die Person, die ihn dir geschickt hat, um einen neuen.', back: 'Lernwerk öffnen' },
}

/**
 * The page for a link that is not (or no longer) valid: the same for an unknown, an expired and a
 * revoked code, so it tells nothing about which. In the browser's language (German or English).
 */
export function endedPage(acceptLanguage = '') {
  const s = /^\s*de\b/i.test(acceptLanguage) ? ENDED.de : ENDED.en
  return `<!DOCTYPE html>
<html lang="${s.lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${s.title} · Lernwerk</title>
<style>body{font-family:system-ui,sans-serif;background:#f4f0ff;color:#1c1642;display:grid;place-items:center;min-height:100vh;margin:0;padding:20px;box-sizing:border-box}
main{max-width:440px;background:#fff;border:2.5px solid #1c1642;border-radius:20px;box-shadow:5px 5px 0 #1c1642;padding:24px}
h1{margin-top:0;font-size:1.4rem}a{display:inline-block;margin-top:8px;padding:10px 16px;border:2.5px solid #1c1642;border-radius:14px;background:#ffd23f;color:#1c1642;font-weight:700;text-decoration:none}</style>
</head><body><main><h1>⏳ ${s.title}</h1><p>${s.text}</p><a href="../">${s.back}</a></main></body></html>
`
}
