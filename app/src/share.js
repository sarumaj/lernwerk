import { api, currentUser } from './auth.js'
import { OFFLINE } from './course.js'

// Share links of protected courses (server/shares.mjs). A signed-in person who may see a protected
// course creates a link for the whole course or one module (subject) of it; whoever opens it
// learns in that scope as a guest until it expires. The link (s/<code>) sets an HttpOnly cookie
// and leads here with ?shared=1; the app then loads the shared course from ./s/course. While
// lernwerk:share is set (a share was loaded in this browser) it asks again at every start, until
// the server says the share has ended.

const HINT = 'lernwerk:share'
const hint = (on) => { try { on ? localStorage.setItem(HINT, '1') : localStorage.removeItem(HINT) } catch { /* private mode */ } }
const hinted = () => { try { return localStorage.getItem(HINT) === '1' } catch { return false } }

export const MAX_DAYS = 90
export const PRESETS = [7, 30, 90]
const DAY = 864e5

/**
 * The shared course of this browser: { course, arrived } (arrived: the link was just opened),
 * { ended: true } when a share loaded before has ended, or null. Never throws.
 */
export async function loadShared() {
  const params = new URLSearchParams(window.location.search)
  const arrived = params.has('shared')
  if (arrived) {
    params.delete('shared')
    const query = params.toString()
    window.history.replaceState(window.history.state, '', `${window.location.pathname}${query ? `?${query}` : ''}${window.location.hash}`)
  }
  if (window.location.protocol === 'file:' || (!arrived && !hinted())) return null
  try {
    const r = await fetch('./s/course', { cache: 'no-store', credentials: 'same-origin', headers: { Accept: 'application/json' } })
    if (r.ok) {
      const course = await r.json()
      hint(true)
      return { course, arrived }
    }
    if (r.status !== 404) return null
  } catch { return null }
  hint(false)
  return { ended: true }
}

/** Forgets the share in this browser (the server drops its cookie). */
export function leaveShared() {
  hint(false)
  try { localStorage.removeItem('lernwerk:course') } catch { /* private mode */ }
  window.location.assign('./s/leave')
}

/** Whether the signed-in person can share this course: a protected one from the API, not a shared or offline copy. */
export const canShare = (course) => Boolean(currentUser() && api()) && !OFFLINE && !course.shared && Boolean(course.visibility) && course.visibility !== 'public'

const call = (path, options = {}) => api()(path, { profile: currentUser().id, ...options })

/** Creates a share; returns it with its full link, or throws with the server's message. */
export async function createShare({ course, module, days }) {
  const r = await call('shares', { method: 'POST', body: { course, module: module || null, days } })
  const body = await r.json().catch(() => ({}))
  if (!r.ok) throw new Error(body.error || `HTTP ${r.status}`)
  return { ...body, url: new URL(body.link, document.baseURI).href }
}

/** The person's shares (an admin's: everyone's). */
export async function listShares() {
  const r = await call('shares')
  if (!r.ok) throw new Error(`HTTP ${r.status}`)
  return r.json()
}

export async function revokeShare(id) {
  const r = await call(`shares/${encodeURIComponent(id)}`, { method: 'DELETE' })
  if (!r.ok) throw new Error(`HTTP ${r.status}`)
}

/** The local date (YYYY-MM-DD) a number of days from now. */
export const dateIn = (days, now = new Date()) => {
  const d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + days)
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
}

/** Days from today to a local date (YYYY-MM-DD), clamped to 1–90; NaN for no date. */
export function daysUntil(date, now = new Date()) {
  const [y, m, d] = String(date).split('-').map(Number)
  if (!y || !m || !d) return NaN
  const days = Math.round((new Date(y, m - 1, d) - new Date(now.getFullYear(), now.getMonth(), now.getDate())) / DAY)
  return Math.min(MAX_DAYS, Math.max(1, days))
}

/** Whether a share is valid now. */
export const active = (s, now = Date.now()) => !s.revoked && s.expires > now
