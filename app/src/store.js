import { api } from './auth.js'
import { empty, merge, normalize, same } from './progress.js'

export { empty, merge } from './progress.js'

// Progress per profile and course in localStorage, optionally kept in step with the sync server.
// Profiles: 'guest', or 'u:<id>' with the id the server gives the signed-in person (/api/me), so two
// people on one device never share a key.
const key = (profile, course) => `lernwerk:${profile}:${course}`
const meta = (profile, course) => `lernwerk:${profile}:${course}:sync`

/** Local day counter (days since 1970 in the device's time zone). */
export const today = () => {
  const d = new Date()
  return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5)
}

const get = (k) => { try { return localStorage.getItem(k) } catch { return null } }
const set = (k, v) => { try { localStorage.setItem(k, v); return true } catch { return false } }

/** The stored document, or null. A document that does not validate is kept aside under `…:damaged`, not overwritten. */
function read(k) {
  const raw = get(k)
  if (raw === null) return null
  try { const s = normalize(JSON.parse(raw)); if (s) return s } catch { /* not JSON */ }
  set(`${k}:damaged`, raw)
  return null
}

/** Loads the progress of a profile; a new profile starts empty (taking over the guest copy is asked for in the app). */
export const load = (profile, course) => read(key(profile, course)) || (profile === 'guest' && read(key('gast', course))) || empty()

/** Guest progress on this device that a profile without own progress could take over, or null. */
export function guestCopy(profile, course) {
  if (profile === 'guest' || get(key(profile, course)) !== null) return null
  const s = read(key('guest', course)) || read(key('gast', course))
  return s && Object.keys(s.cards).length ? s : null
}

/** Saves locally; false when the browser refused (quota, private mode). */
export const save = (profile, course, s) => set(key(profile, course), JSON.stringify(s))

/** Sync bookkeeping per profile and course: the server revision the local copy is based on, and whether it has unsent changes. */
export const syncMeta = (profile, course) => { try { return { rev: 0, dirty: false, ...JSON.parse(get(meta(profile, course))) } } catch { return { rev: 0, dirty: false } } }
const setMeta = (profile, course, m) => set(meta(profile, course), JSON.stringify(m))
export const markDirty = (profile, course) => setMeta(profile, course, { ...syncMeta(profile, course), dirty: true })

/**
 * Brings the local copy and the server's in step: pull, merge, push the result based on the
 * server's revision; on 409 (someone else wrote in between) merge again and retry.
 * Returns { state, status } with status 'off' (no server), 'synced', 'offline', 'error',
 * 'user-changed' (the server now signs in someone else than the profile this page was loaded for),
 * 'expired' (the proxy's session ended: kept on this device until the person signs in again)
 * or 'deleted' (the data was deleted after this copy was last synced: drop it, do not upload it).
 */
// The proxy's answer without a session: 401, 403, or (redirects not followed) its sign-in page.
const expired = (r) => r.status === 401 || r.status === 403 || r.type === 'opaqueredirect'

export async function sync(profile, course, local) {
  const client = api()
  if (!client || profile === 'guest') return { state: local, status: 'off' }
  let state = local
  try {
    for (let attempt = 0; attempt < 3; attempt++) {
      const r = await client(`progress/${course}`, { profile })
      if (r.status === 409) return { state, status: 'user-changed' }
      if (expired(r)) return { state, status: 'expired' }
      if (!r.ok && r.status !== 404) return { state, status: 'error' }
      const remote = r.ok ? await r.json() : { rev: 0, state: null }
      // Deleted after this copy last synced (an older revision than the marker's): drop it.
      const base = syncMeta(profile, course).rev
      if (remote.deleted && base > 0 && base < remote.rev) return { state, status: 'deleted' }
      const theirs = remote.state ? normalize(remote.state) : null
      if (remote.state && !theirs) return { state, status: 'error' }      // never overwrite a copy we cannot read
      if (theirs) state = merge(state, theirs)
      if (same(state, theirs || empty())) { setMeta(profile, course, { rev: remote.rev, dirty: false }); return { state, status: 'synced' } }
      const put = await client(`progress/${course}`, { profile, method: 'PUT', body: { rev: remote.rev, state } })
      if (put.ok) { setMeta(profile, course, { rev: (await put.json()).rev, dirty: false }); return { state, status: 'synced' } }
      if (expired(put)) return { state, status: 'expired' }
      const why = (await put.json().catch(() => ({}))).error
      if (put.status !== 409) return { state, status: 'error' }
      if (why === 'user changed') return { state, status: 'user-changed' }
      // 'conflict': another device wrote in between; pull, merge and try again.
    }
    return { state, status: 'error' }
  } catch { return { state, status: 'offline' } }
}

/** Removes the local copies of a profile (one course, or all), with their sync bookkeeping. */
export function forget(profile, course = '') {
  try {
    const keys = Object.keys(localStorage).filter((k) => k.startsWith(`lernwerk:${profile}:${course}`))
    keys.forEach((k) => localStorage.removeItem(k))
  } catch { /* storage unavailable: nothing stored either */ }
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
