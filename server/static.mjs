// Serves the built app (dist/app) with its security headers, and /config.json from the environment,
// so app and API share one origin: a forward-auth proxy in front covers both, and no CORS is needed.
import { readFile, stat } from 'node:fs/promises'
import path from 'node:path'

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.jpg': 'image/jpeg', '.webp': 'image/webp', '.pdf': 'application/pdf', '.ico': 'image/x-icon', '.webmanifest': 'application/manifest+json',
  '.txt': 'text/plain; charset=utf-8',
}

/** The app's runtime configuration (config.json) for an auth mode and the environment. */
export function appConfig(mode, env) {
  const config = { auth: mode || 'none', api: './api' }
  if (env.LOGOUT_URL) config.logoutUrl = env.LOGOUT_URL
  // The proxy protects /api/ alone: visitors who are not signed in see the app as guests.
  if (mode === 'header' && env.AUTH_OPTIONAL === 'true') config.optional = true
  if (mode === 'oidc') config.oidc = { authority: env.OIDC_ISSUER, clientId: env.OIDC_CLIENT_ID, redirectUri: env.PUBLIC_URL, scope: env.OIDC_SCOPE || 'openid profile' }
  return config
}

/** Content-Security-Policy: only the bundle's own inline script (hashes from the build), same-origin requests. */
export function csp(scriptHashes, mode, env) {
  const issuer = mode === 'oidc' && env.OIDC_ISSUER ? ` ${new URL(env.OIDC_ISSUER).origin}` : ''
  return [
    "default-src 'self'", `script-src ${scriptHashes.join(' ') || "'none'"}`, "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data:", "font-src 'self' data:", "media-src 'self'", 'frame-src https://www.youtube-nocookie.com', `connect-src 'self'${issuer}`,
    "object-src 'none'", "base-uri 'none'", "form-action 'self'", "frame-ancestors 'none'",
  ].join('; ')
}

export function staticApp({ dir, mode, env, log = console }) {
  const root = path.resolve(dir)
  let policy = null
  const policyNow = async () => {
    if (policy) return policy
    try { policy = csp(JSON.parse(await readFile(path.join(root, 'csp.json'), 'utf8')).script || [], mode, env) } catch (err) {
      log.error(`csp.json missing or unreadable (${err.message}); the page is served without its script hashes`)
      policy = csp([], mode, env)
    }
    return policy
  }
  const config = JSON.stringify(appConfig(mode, env))
  return async function serve(req, res) {
    if (req.method !== 'GET' && req.method !== 'HEAD') { res.writeHead(405, { Allow: 'GET, HEAD' }).end(); return }
    const headers = { 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer' }
    let name
    try { name = decodeURIComponent(new URL(req.url, 'http://x').pathname) } catch { res.writeHead(400, headers).end(); return }
    if (name === '/config.json') {
      res.writeHead(200, { ...headers, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }).end(req.method === 'HEAD' ? undefined : config)
      return
    }
    if (name === '/csp.json') { res.writeHead(404, headers).end(); return }
    let file = path.join(root, name.endsWith('/') ? `${name}index.html` : name)
    if (file !== root && !file.startsWith(root + path.sep)) { res.writeHead(403, headers).end(); return }
    try { if ((await stat(file)).isDirectory()) file = path.join(file, 'index.html') } catch { res.writeHead(404, headers).end(); return }
    let body
    try { body = await readFile(file) } catch { res.writeHead(404, headers).end(); return }
    const ext = path.extname(file)
    if (ext === '.html') Object.assign(headers, { 'Content-Security-Policy': await policyNow(), 'Cache-Control': 'no-cache' })
    else headers['Cache-Control'] = 'public, max-age=3600'
    res.writeHead(200, { ...headers, 'Content-Type': TYPES[ext] || 'application/octet-stream', 'Content-Length': body.length })
    res.end(req.method === 'HEAD' ? undefined : body)
  }
}
