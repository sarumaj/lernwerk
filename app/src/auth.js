import { t } from './i18n.js'
import { RETURN } from './router.js'

// Sign-in, configured at runtime from config.json next to index.html:
//   { "auth": "header" | "oidc" | "none", "api": "./api", "logoutUrl": "…", "oidc": { … } }
// header: an authenticating reverse proxy in front of app and API signs the person in (forward
//   auth); the browser holds no token, the API takes the user from the proxy's header. With
//   "optional": true the proxy lets everyone see the app and protects only the API: visitors learn
//   as guests, and "Sign in" opens ./api/login, which the proxy signs in and which leads back here.
// oidc: the app signs in itself (authorization code with PKCE, public client) and sends the access
//   token to the API. Optional; oidc-client-ts is only loaded in this mode.
// Without config.json (or with "none", or opened from file://) the app runs in guest mode.
let cfg = {}
let mgr = null
let me = null

// Optional header sign-in: set while this browser may have a session at the proxy (after "Sign in",
// until it is refused or the person signs out). Without it /api/me is not asked at all, so a visitor
// causes no request the proxy would refuse.
const HINT = 'lernwerk:signin'
const hint = (on) => { try { on ? localStorage.setItem(HINT, '1') : localStorage.removeItem(HINT) } catch { /* private mode */ } }
// Without storage the hint cannot be kept: ask every time rather than never.
const hinted = () => { try { return localStorage.getItem(HINT) === '1' } catch { return true } }
const optional = () => cfg.auth === 'header' && cfg.optional === true

/** Whether the app offers a sign-in to a guest: OIDC, or the proxy's when it is optional. */
export const canSignIn = () => cfg.auth === 'oidc' || optional()

/** The person as the API knows them: { id, name, admin }, or null in guest mode. */
export const currentUser = () => me

/**
 * Resolves the sign-in. Returns { mode, user, cfg, error }; user is { id, name, admin } or null.
 * Never throws: whatever fails leaves the app usable in guest mode, with the error shown.
 */
export async function initAuth() {
  try {
    const r = await fetch('./config.json', { cache: 'no-store' })
    if (r.ok) cfg = await r.json()
  } catch { /* file:// or no file: guest mode */ }
  const mode = ['header', 'oidc'].includes(cfg.auth) ? cfg.auth : 'none'
  if (mode === 'none') return { mode, user: null, cfg }
  try {
    if (mode === 'oidc') {
      if (!(await initOidc())) return { mode, user: null, cfg }
    }
    if (optional() && !hinted()) return { mode, user: null, cfg }
    // A proxy without a session answers 401 (Authelia does so for requests that do not accept
    // HTML), 403 for a person without access, or redirects to its sign-in page: all of them guest.
    const r = await request('me')
    if (optional() && (r.status === 401 || r.status === 403 || r.type === 'opaqueredirect')) { hint(false); return { mode, user: null, cfg } }
    if (r.status === 401) return { mode, user: null, cfg }
    if (!r.ok) throw new Error(`HTTP ${r.status}`)
    me = await r.json()
    const courses = await protectedCourses()
    // Remembered in header mode always, so a person signed in now stays so if the proxy later
    // makes the sign-in optional.
    if (mode === 'header') hint(true)
    return { mode, user: me, cfg, courses }
  } catch (e) {
    console.warn('sign-in failed:', e)
    return { mode, user: null, cfg, error: e.message }
  }
}

/** The protected courses this person may see, built, from the API (none when it cannot say). */
async function protectedCourses() {
  try {
    const profile = me.id
    const r = await request('courses', { profile })
    if (!r.ok) return []
    const out = []
    for (const { id } of await r.json()) {
      const c = await request(`courses/${encodeURIComponent(id)}`, { profile })
      if (c.ok) out.push(await c.json())
    }
    return out
  } catch (e) {
    console.warn('protected courses not loaded:', e)
    return []
  }
}

async function initOidc() {
  const o = cfg.oidc || {}
  if (!o.authority || !o.clientId || !o.redirectUri) throw new Error('oidc: authority, clientId and redirectUri are required')
  const { UserManager, WebStorageStateStore } = await import('oidc-client-ts')
  mgr = new UserManager({
    authority: o.authority,
    client_id: o.clientId,
    redirect_uri: o.redirectUri,
    post_logout_redirect_uri: o.redirectUri,
    response_type: 'code',
    scope: o.scope || 'openid profile',
    // Tokens live for the tab only, not in localStorage.
    userStore: new WebStorageStateStore({ store: window.sessionStorage }),
    automaticSilentRenew: false,
  })
  const p = new URLSearchParams(window.location.search)
  if (p.has('error')) {
    window.history.replaceState({}, '', o.redirectUri)
    throw new Error(p.get('error_description') || p.get('error'))
  }
  if (p.has('code') && p.has('state')) {
    await mgr.signinCallback()
    window.history.replaceState({}, '', o.redirectUri)
  }
  const user = await mgr.getUser()
  return Boolean(user && !user.expired)
}

/** Calls the API (path relative to cfg.api); JSON body, the token in OIDC mode, the expected profile as a header. */
async function request(path, { method = 'GET', body, profile } = {}) {
  const headers = { Accept: 'application/json' }
  if (body !== undefined) headers['Content-Type'] = 'application/json'
  if (profile) headers['X-Lernwerk-Profile'] = profile.replace(/^u:/, '')
  if (mgr) {
    const user = await mgr.getUser()
    if (!user || user.expired) return new Response(null, { status: 401 })
    headers.Authorization = `Bearer ${user.access_token}`
  }
  const base = (cfg.api || './api').replace(/\/$/, '')
  // A public app's proxy may send a request without a session to its sign-in page: never follow.
  const redirect = optional() ? 'manual' : 'follow'
  return fetch(`${base}/${path}`, { method, headers, body: body === undefined ? undefined : JSON.stringify(body), credentials: 'same-origin', redirect })
}

/** The API client, or null in guest mode. */
export const api = () => (me ? request : null)

/** Keeps the view (the hash) for after a sign-in redirect, which comes back to the app's bare URL. */
const keepView = () => { try { if (window.location.hash) window.sessionStorage.setItem(RETURN, window.location.hash) } catch { /* private mode */ } }

export function login() {
  if (mgr || optional()) keepView()
  if (mgr) return mgr.signinRedirect().catch((e) => window.alert(t('auth.failed', { msg: e.message })))
  if (!optional()) return window.location.reload()
  hint(true)
  window.location.assign(`${(cfg.api || './api').replace(/\/$/, '')}/login`)
}

export function logout() {
  hint(false)
  if (mgr) return mgr.signoutRedirect().catch(() => mgr.removeUser().then(() => window.location.reload()))
  if (cfg.logoutUrl) window.location.assign(cfg.logoutUrl)
}
