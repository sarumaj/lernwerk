import { t } from './i18n.js'
import { UserManager, WebStorageStateStore } from 'oidc-client-ts'

// Sign-in via OpenID Connect (authorization code with PKCE, public client).
// Configured at runtime from config.json next to index.html; without that file the app runs in guest mode.
let mgr = null
let cfg = {}

export async function initAuth() {
  try {
    const r = await fetch('./config.json', { cache: 'no-store' })
    if (r.ok) cfg = await r.json()
  } catch { /* file:// or no file: guest mode */ }
  if (!cfg.oidc?.authority || !cfg.oidc?.clientId) return { enabled: false, user: null, cfg }
  const here = window.location.origin + window.location.pathname
  mgr = new UserManager({
    authority: cfg.oidc.authority,
    client_id: cfg.oidc.clientId,
    redirect_uri: here,
    post_logout_redirect_uri: here,
    response_type: 'code',
    scope: cfg.oidc.scope || 'openid profile email',
    userStore: new WebStorageStateStore({ store: window.localStorage }),
    automaticSilentRenew: true,
  })
  let user = null
  const p = new URLSearchParams(window.location.search)
  try {
    if (p.has('code') && p.has('state')) {
      user = await mgr.signinRedirectCallback()
      window.history.replaceState({}, '', here)
    } else {
      user = await mgr.getUser()
      if (user?.expired) user = await mgr.signinSilent().catch(() => null)
    }
  } catch (e) {
    console.warn('OIDC sign-in failed:', e)
    window.history.replaceState({}, '', here)
  }
  return { enabled: true, user, cfg }
}

export const login = () => mgr.signinRedirect().catch((e) => window.alert(t('auth.failed', { msg: e.message })))
export const logout = () => mgr.signoutRedirect().catch(() => mgr.removeUser().then(() => window.location.reload()))
export const accessToken = async () => (await mgr?.getUser())?.access_token
export const syncUrl = () => (cfg.syncUrl || '').replace(/\/$/, '')
