// Hash routes and the browser history. The app is one HTML file, served at one path by the app
// server (which has no fallback for deep paths) and also opened as a file (file://), so every view
// lives in the fragment: #/ is the course list, #/search[/<words>] the search in every course the
// person sees, #/about the app's version, licence and credits, #/c/<course>[/<view>[/<param>]] a
// view of a course; a lesson may name a place in it (#/c/<course>/lesson/<key>/<place>: s1 a
// section, t1 a term, q1 a self-test card, e1 an exercise, f1 a figure, example, remember, pitfall).
//
// parse() and format() are pure (tested in server/test/router.test.mjs). The rest wraps the History
// API: each entry made here carries { lw: 1, id, idx, from, data, scroll } as its state, where idx
// counts the entries of this tab (to undo a Back the person did not confirm), from is the route the
// entry was opened from (so an exit button can go back instead of piling up entries), data what a
// view needs beyond its URL (the questions of a session, a result), and scroll the position to
// restore on Back and Forward.

/** Views without a parameter. */
const PLAIN = ['progress', 'sources', 'settings', 'music', 'recall', 'blitz', 'facts', 'testday', 'result']
/** The places in a lesson a link may point at (see the top). */
export const PLACE = /^([stqfe][1-9]\d*|example|remember|pitfall)$/
/** Session kinds: without a parameter, and with one (a subject, a lesson key). */
const KINDS = ['daily', 'errors', 'traps']
const KINDS_OF = ['subject', 'lesson']

const decode = (s) => { try { return decodeURIComponent(s) } catch { return null } }

function viewOf(parts) {
  const [name, a, b, ...more] = parts
  if (!name) return parts.length <= 1 ? { name: 'start' } : null
  if (more.length || a === null || b === null) return null
  if (PLAIN.includes(name)) return a ? null : { name }
  if (b) {
    if (name === 'session' && KINDS_OF.includes(a)) return { name, kind: a, of: b }
    if (name === 'lesson' && PLACE.test(b)) return { name, k: a, at: b }
    return null
  }
  switch (name) {
    case 'learn': return a ? { name, subject: a } : { name }
    case 'admin': return a ? { name, person: a } : { name }
    case 'lesson': return a ? { name, k: a } : null
    case 'question': return a ? { name, id: a } : null
    case 'exam': return a ? { name, exam: a } : null
    case 'session': return KINDS.includes(a) ? { name, kind: a } : null
    default: return null
  }
}

/**
 * The route of a location hash: null without one (an empty hash: the caller picks the start),
 * { course: null } for the course list, { course, view } for a view of a course. A malformed or
 * unknown path gives { course, view: start } (or the list) with bad: true, so the caller replaces it.
 */
export function parse(hash) {
  const path = String(hash || '').replace(/^#/, '')
  if (!path) return null
  if (!path.startsWith('/')) return { course: null, bad: true }
  const parts = path.slice(1).split('/').map(decode)
  if (parts.length === 1 && parts[0] === '') return { course: null }
  if (parts[0] === 'search' && parts.length <= 2 && parts[1] !== null) return { course: null, view: { name: 'search', q: parts[1] || '' } }
  if (parts[0] === 'about' && parts.length === 1) return { course: null, view: { name: 'about' } }
  if (parts[0] !== 'c' || !parts[1]) return { course: null, bad: true }
  const view = viewOf(parts.slice(2))
  return view ? { course: parts[1], view } : { course: parts[1], view: { name: 'start' }, bad: true }
}

/**
 * The hash of a route: format(null) is the course list, format(null, { name: 'search', q }) the
 * search, format(null, { name: 'about' }) the about page, format(course, view) a view of a course.
 */
export function format(course, view = { name: 'start' }) {
  const e = encodeURIComponent
  if (!course) return view.name === 'search' ? (view.q ? `#/search/${e(view.q)}` : '#/search') : view.name === 'about' ? '#/about' : '#/'
  const base = `#/c/${e(course)}`
  switch (view.name) {
    case 'start': return base
    case 'learn': return view.subject ? `${base}/learn/${e(view.subject)}` : `${base}/learn`
    case 'admin': return view.person ? `${base}/admin/${e(view.person)}` : `${base}/admin`
    case 'lesson': return view.at ? `${base}/lesson/${e(view.k)}/${view.at}` : `${base}/lesson/${e(view.k)}`
    case 'question': return `${base}/question/${e(view.id)}`
    case 'exam': return `${base}/exam/${e(view.exam)}`
    case 'session': return KINDS_OF.includes(view.kind) ? `${base}/session/${view.kind}/${e(view.of)}` : `${base}/session/${view.kind}`
    default: return `${base}/${view.name}`
  }
}

// ---- The browser history (not used by the tests: they import parse and format only). ----

let idx = 0                     // the idx of the entry on screen
let undo = null                 // { idx, queued }: a traversal made here to undo a Back that was not confirmed
let bypass = false              // the next popstate needs no confirmation (an exit button went back)
const guards = []               // { message }: the views that ask before they are left
const listeners = new Set()

// Not from Math.random, which tests pin: the time of this page plus a counter.
let made = 0
const newId = () => `${Date.now().toString(36)}.${++made}`
const entry = () => (window.history.state?.lw ? window.history.state : null)

/** The route on screen: { route, data, id, how } (how: load, push, replace, quiet, pop, typed). */
let now = null
const snapshot = (how) => {
  const s = entry()
  now = { route: parse(window.location.hash), data: s?.data ?? null, id: s?.id || 'load', how }
  return now
}
const notify = (how) => { snapshot(how); for (const fn of listeners) fn(now) }

/** Writes an entry; false when the browser refuses (then nothing changed, and the caller keeps its count). */
function write(method, state, hash) {
  try { window.history[method](state, '', hash); return true } catch (e) {
    console.warn('history:', e)
    return false
  }
}

/** Keeps the scroll position on the entry on screen, so Back and Forward can restore it. */
function saveScroll() {
  const s = entry()
  if (s && s.scroll !== window.scrollY) write('replaceState', { ...s, scroll: window.scrollY })
}

/**
 * Starts the history: marks the first entry, takes the hash a sign-in redirect lost back from the
 * session (see auth.js), and starts from `fallback` when the URL names no route. Call once, after
 * the sign-in has finished rewriting the URL.
 */
export function startHistory(fallback) {
  try { window.history.scrollRestoration = 'manual' } catch { /* old browser */ }
  let back = null
  try { back = window.sessionStorage.getItem(RETURN); window.sessionStorage.removeItem(RETURN) } catch { /* private mode */ }
  const hash = parse(window.location.hash) ? window.location.hash : back && parse(back) ? back : fallback
  const s = entry()
  idx = s ? s.idx : 0
  write('replaceState', s && hash === window.location.hash ? s : { lw: 1, id: newId(), idx, from: null, data: null, scroll: 0 }, hash)
  window.addEventListener('popstate', onPop)
  let timer = 0
  window.addEventListener('scroll', () => { clearTimeout(timer); timer = setTimeout(saveScroll, 200) }, { passive: true })
  return snapshot('load')
}

/** The key under which login() keeps the hash for after the sign-in redirect. */
export const RETURN = 'lernwerk:return'

function onPop(e) {
  const s = e.state?.lw ? e.state : null
  if (undo) {
    const done = undo
    undo = null
    if (s?.idx === done.idx) {
      // Back on the entry on screen: what was asked for meanwhile (a run that timed out) runs now.
      if (done.queued) done.queued()
      return
    }
  }
  const guard = guards.at(-1)
  if (guard && !bypass && !window.confirm(guard.message)) {
    // Undo the traversal: the view never changed, so the entry on screen is the same again.
    const u = undo = { idx, queued: null }
    window.history.go(s ? idx - s.idx : -1)
    // Should the browser not report the return, nothing waits for it for long.
    setTimeout(() => { if (undo === u) { undo = null; u.queued?.() } }, 1000)
    return
  }
  bypass = false
  if (s) { idx = s.idx; notify('pop'); return }
  // A hash typed in (or a plain link followed): a new entry, opened like a link (its place in a
  // lesson, the top otherwise), but no simulation starts by itself.
  write('replaceState', { lw: 1, id: newId(), idx: ++idx, from: null, data: null, scroll: 0 })
  notify('typed')
}

/** Subscribes to route changes; returns the unsubscribe function. */
export function onRoute(fn) { listeners.add(fn); return () => listeners.delete(fn) }

/** The route on screen. */
export const current = () => now

/**
 * Opens a route: a new entry, or with replace the entry on screen (a new view there, which starts
 * again); quiet replaces only the URL (a tab within a view, which keeps its state and scroll).
 */
export function navigate(hash, { data = null, replace = false, quiet = false } = {}) {
  // While an unconfirmed Back is being undone, the browser is on another entry: wait for the return.
  if (undo) { undo.queued = () => navigate(hash, { data, replace, quiet }); return }
  saveScroll()
  const s = entry()
  if (replace || quiet) {
    const keep = quiet && s ? s : { id: newId(), from: s?.from ?? null, scroll: 0 }
    if (write('replaceState', { lw: 1, idx, ...keep, data: quiet ? s?.data ?? data : data }, hash)) notify(quiet ? 'quiet' : 'replace')
    return
  }
  if (!write('pushState', { lw: 1, id: newId(), idx: idx + 1, from: window.location.hash, data, scroll: 0 }, hash)) return
  idx += 1
  notify('push')
}

/**
 * Leaves a view for `hash` by an explicit button (quit, back to the overview): back in the history
 * when the view was opened from there, so the entries do not pile up, otherwise in its place.
 * Asks nothing: the button is the decision (the view asks itself where it must).
 */
export function exit(hash) {
  const s = entry()
  if (s?.from === hash && s.idx > 0 && !undo) { bypass = true; window.history.back(); return }
  navigate(hash, { replace: true })
}

/** Stores what the view on screen needs beyond its URL, without a new entry. */
export function keepData(data) {
  const s = entry()
  if (s) write('replaceState', { ...s, data })
  if (now) now = { ...now, data }
}

/** Marks the run on screen as finished: its entry no longer starts it again (a reload, Back to it). */
export const markDone = () => keepData({ ...entry()?.data, done: true })

/**
 * Makes leaving the view ask first (Back, Forward, a hash typed in, the header's course list):
 * returns the function that takes the question back. The latest guard speaks.
 */
export function guard(message) {
  const g = { message }
  guards.push(g)
  return () => { const n = guards.indexOf(g); if (n >= 0) guards.splice(n, 1) }
}

/** Whether a link inside the app may leave the view on screen: asks when a view guards itself. */
export const mayLeave = () => !guards.length || window.confirm(guards.at(-1).message)
