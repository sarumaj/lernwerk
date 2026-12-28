import { UserManager, WebStorageStateStore } from 'oidc-client-ts'

// Anmeldung über OpenID Connect (Authorization Code mit PKCE, öffentlicher Client).
// Konfiguration zur Laufzeit aus config.json neben der index.html; ohne Datei läuft die App im Gastmodus.
let mgr = null
let cfg = {}

export async function initAuth() {
  try {
    const r = await fetch('./config.json', { cache: 'no-store' })
    if (r.ok) cfg = await r.json()
  } catch { /* file:// oder keine Datei: Gastmodus */ }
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
    console.warn('OIDC-Anmeldung fehlgeschlagen:', e)
    window.history.replaceState({}, '', here)
  }
  return { enabled: true, user, cfg }
}

export const login = () => mgr.signinRedirect().catch((e) => window.alert(`Anmeldung nicht möglich: ${e.message}`))
export const logout = () => mgr.signoutRedirect().catch(() => mgr.removeUser().then(() => window.location.reload()))
export const accessToken = async () => (await mgr?.getUser())?.access_token
export const syncUrl = () => (cfg.syncUrl || '').replace(/\/$/, '')
