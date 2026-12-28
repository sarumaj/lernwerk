import { t } from './i18n.js'

// Sign-in, configured at runtime from config.json next to index.html:
//   { "auth": "header" | "oidc" | "none", "api": "./api", "logoutUrl": "…", "oidc": { … } }
// header: an authenticating reverse proxy in front of app and API signs the person in (forward
//   auth); the browser holds no token, the API takes the user from the proxy's header.
// oidc: the app signs in itself (authorization code with PKCE, public client) and sends the access
//   token to the API. Optional; oidc-client-ts is only loaded in this mode.
// Without config.json (or with "none", or opened from file://) the app runs in guest mode.
let cfg = {}
let mgr = null
let me = null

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
    const r = await request('me')
    if (r.status === 401) return { mode, user: null, cfg }
    if (!r.ok) throw new Error(`HTTP ${r.status}`)
    me = await r.json()
    return { mode, user: me, cfg }
  } catch (e) {
    console.warn('sign-in failed:', e)
    return { mode, user: null, cfg, error: e.message }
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
  return fetch(`${base}/${path}`, { method, headers, body: body === undefined ? undefined : JSON.stringify(body), credentials: 'same-origin' })
}

/** The API client, or null in guest mode. */
export const api = () => (me ? request : null)

export const login = () => mgr ? mgr.signinRedirect().catch((e) => window.alert(t('auth.failed', { msg: e.message }))) : window.location.reload()

export function logout() {
  if (mgr) return mgr.signoutRedirect().catch(() => mgr.removeUser().then(() => window.location.reload()))
  if (cfg.logoutUrl) window.location.assign(cfg.logoutUrl)
}
