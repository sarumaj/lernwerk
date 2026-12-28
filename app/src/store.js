import { accessToken, syncUrl } from './auth.js'

// Progress per profile and course in localStorage; optionally mirrored to a sync server (see server/).
const key = (profile, course) => `lernwerk:${profile}:${course}`

/** Local day counter (days since 1970 in the device's time zone). */
export const today = () => {
  const d = new Date()
  return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5)
}

export const empty = () => ({ v: 2, cards: {}, days: {}, goal: 20, exams: [], read: {}, mascot: true, updated: 0 })

const OLD_CONFIDENCE = { sicher: 'sure', unsicher: 'unsure', geraten: 'guess' }

/** Accepts a stored state of any known version and returns the current shape, or null. Version 1 used German field values. */
export function migrate(s) {
  if (!s || typeof s.cards !== 'object') return null
  if (s.v === 2) return { ...empty(), ...s }
  if (s.v !== 1) return null
  const cards = Object.fromEntries(Object.entries(s.cards).map(([id, c]) => [id, { ...c, log: (c.log || []).map((l) => ({ ...l, conf: OLD_CONFIDENCE[l.conf] || null })) }]))
  const exams = (s.exams || []).map((x) => ({ t: x.t, name: x.name, target: x.soll, correct: x.richtig, total: x.gesamt, secs: x.sek, per: x.per }))
  return { ...empty(), cards, days: s.days || {}, goal: s.goal || 20, exams, read: s.read || {}, mascot: s.mito !== false, updated: s.updated || 0 }
}

const read = (k) => {
  try { return migrate(JSON.parse(localStorage.getItem(k))) } catch { return null /* broken or blocked storage */ }
}

/** Loads the progress; a signed-in profile without its own progress takes over the guest progress once. */
export const load = (profile, course) =>
  read(key(profile, course)) || (profile !== 'guest' && (read(key('guest', course)) || read(key('gast', course)))) || read(key('gast', course)) || empty()

export const save = (profile, course, s) => {
  try { localStorage.setItem(key(profile, course), JSON.stringify(s)) } catch { /* private mode: memory only */ }
}

/** Fetches the progress from the sync server; null without a server, without sign-in or when unreachable. */
export async function pull(course) {
  const base = syncUrl(), token = await accessToken()
  if (!base || !token) return null
  try {
    const r = await fetch(`${base}/progress/${course}`, { headers: { Authorization: `Bearer ${token}` } })
    return r.ok ? migrate(await r.json()) : null
  } catch { return null }
}

export async function push(course, s) {
  const base = syncUrl(), token = await accessToken()
  if (!base || !token) return
  try {
    await fetch(`${base}/progress/${course}`, { method: 'PUT', headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' }, body: JSON.stringify(s) })
  } catch { /* offline: the local copy stays authoritative */ }
}

// Leitner system: days until the next repetition for boxes 1–5.
export const INTERVALS = [0, 1, 3, 7, 21]

/**
 * Grades an answer and returns the new state.
 * conf: 'sure' | 'unsure' | 'guess' | null (exam, blitz).
 * Wrong -> box 1. Correct by guessing -> box unchanged, again tomorrow. Correct -> one box up
 * (first attempt and sure: straight to box 3, so known material does not hold things up).
 */
export function grade(state, id, ok, conf, ms) {
  const t = today()
  const c = state.cards[id] || { box: 0, seen: 0, right: 0, log: [] }
  let box
  if (!ok) box = 1
  else if (conf === 'guess') box = Math.max(1, c.box)
  else if (c.seen === 0 && conf === 'sure') box = 3
  else box = Math.min(5, Math.max(1, c.box) + 1)
  const due = t + (ok && conf === 'guess' ? 1 : INTERVALS[box - 1])
  const log = [...c.log, { t, ok, conf, ms }].slice(-6)
  const card = { box, due, seen: c.seen + 1, right: c.right + (ok ? 1 : 0), log }
  return { ...state, cards: { ...state.cards, [id]: card }, days: { ...state.days, [t]: (state.days[t] || 0) + 1 } }
}

/** Counts one worked item towards the daily goal and the streak without touching the card boxes. */
export const touch = (state) => {
  const t = today()
  return { ...state, days: { ...state.days, [t]: (state.days[t] || 0) + 1 } }
}

export const streak = (state) => {
  let t = today(), n = 0
  if (!state.days[t]) t -= 1            // nothing yet today: yesterday's streak still counts
  while (state.days[t]) { n += 1; t -= 1 }
  return n
}

export const shuffle = (arr) => {
  const a = [...arr]
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] }
  return a
}
