// Serves the built app (dist/app) with its security headers, and /config.json from the environment,
// so app and API share one origin: a forward-auth proxy in front covers both, and no CORS is needed.
import { createHash } from 'node:crypto'
import { createReadStream } from 'node:fs'
import { readFile, stat } from 'node:fs/promises'
import path from 'node:path'
import { matches } from './music.mjs'

const TYPES = {
  '.html': 'text/html; charset=utf-8', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.jpg': 'image/jpeg', '.webp': 'image/webp', '.pdf': 'application/pdf', '.ico': 'image/x-icon', '.webmanifest': 'application/manifest+json',
  '.txt': 'text/plain; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.woff2': 'font/woff2',
}

// The build's compressed copies of a file (app/vite.config.js, precompress), in the order they are
// preferred: Brotli is the smallest, then zstd, then gzip.
const ENCODINGS = [['br', '.br'], ['zstd', '.zst'], ['gzip', '.gz']]

/**
 * The content coding to send for an Accept-Encoding header, out of the codings a file has copies
 * for (names of ENCODINGS): the one the header weights highest (q, also through "*"), ENCODINGS'
 * order between equal weights, or null for the file as it is (none accepted, or "identity"
 * weighted higher).
 */
export function encodingFor(header, available) {
  if (!header || !available.length) return null
  const q = new Map()
  for (const part of header.split(',')) {
    const [name, ...params] = part.trim().toLowerCase().split(';')
    if (!name) continue
    const m = params.map((x) => /^\s*q\s*=\s*([\d.]+)\s*$/.exec(x)).find(Boolean)
    q.set(name.trim(), m ? Number(m[1]) : 1)
  }
  const weight = (name) => q.get(name) ?? q.get('*') ?? 0
  const best = ENCODINGS.map(([name]) => name).filter((name) => available.includes(name) && weight(name) > 0)
    .reduce((a, b) => (a && weight(a) >= weight(b) ? a : b), null)
  // Identity counts only where the header names it.
  return best && weight(best) >= (q.get('identity') ?? 0) ? best : null
}

// An HTTP date in its preferred form (IMF-fixdate); others are ignored, as RFC 9110 allows.
const HTTP_DATE = /^(Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d{2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4} \d{2}:\d{2}:\d{2} GMT$/
const httpDate = (value) => (value && HTTP_DATE.test(value.trim()) ? Date.parse(value) : NaN)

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

/**
 * The request handler for the built app in dir. Every file is sent with a strong ETag (the SHA-256
 * of the bytes sent, computed at their first request and kept while their size and time stay the
 * same) and Last-Modified,
 * and answered 304 when the browser's copy is current; text files in the build's compressed copies
 * (Brotli, zstd, gzip) when the browser accepts them, with Vary: Accept-Encoding.
 */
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
  // file -> { key: size and time it was hashed at, hash: Promise of the hash }
  const hashes = new Map()
  const hashOf = (file, info) => {
    const key = `${info.size}:${info.mtimeMs}`
    const known = hashes.get(file)
    if (known?.key === key) return known.hash
    const hash = new Promise((resolve, reject) => {
      const h = createHash('sha256')
      createReadStream(file).on('error', reject).on('data', (c) => h.update(c)).on('end', () => resolve(h.digest('base64url').slice(0, 32)))
    })
    hash.catch(() => { if (hashes.get(file)?.hash === hash) hashes.delete(file) })
    hashes.set(file, { key, hash })
    return hash
  }
  // The compressed copies of a file: { name, file, size } for each that is there and not older.
  const copiesOf = async (file, info) => (await Promise.all(ENCODINGS.map(async ([name, suffix]) => {
    try {
      const copy = await stat(file + suffix)
      return copy.isFile() && copy.mtimeMs >= info.mtimeMs ? { name, file: file + suffix, size: copy.size } : null
    } catch { return null }
  }))).filter(Boolean)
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
    let file = path.join(root, name.endsWith('/') ? `${name}index.html` : name)
    if (file !== root && !file.startsWith(root + path.sep)) { res.writeHead(403, headers).end(); return }
    // Build files that are no pages of this site, by the normalised path (//csp.json too): csp.json,
    // and offline.html, the single file for GET /api/offline (its CSP would not be this one).
    if (['csp.json', 'offline.html'].includes(path.relative(root, file))) { res.writeHead(404, headers).end(); return }
    let info
    try {
      info = await stat(file)
      if (info.isDirectory()) { file = path.join(file, 'index.html'); info = await stat(file) }
      if (!info.isFile()) throw new Error('not a file')
    } catch { res.writeHead(404, headers).end(); return }
    const ext = path.extname(file)
    if (ext === '.html') Object.assign(headers, { 'Content-Security-Policy': await policyNow(), 'Cache-Control': 'no-cache' })
    // version.json names the build served now: open tabs poll it for a newer one (app/src/About.jsx).
    else if (path.relative(root, file) === 'version.json') headers['Cache-Control'] = 'no-cache'
    // The build's assets/ are named by their content's hash: a changed file has a new name.
    else headers['Cache-Control'] = name.startsWith('/assets/') ? 'public, max-age=31536000, immutable' : 'public, max-age=3600'
    const copies = await copiesOf(file, info)
    const coding = encodingFor(req.headers['accept-encoding'], copies.map((c) => c.name))
    const copy = copies.find((c) => c.name === coding)
    const sent = copy ? copy.file : file
    let hash
    try { hash = await hashOf(sent, copy ? await stat(sent) : info) } catch { res.writeHead(404, headers).end(); return }
    // The hash of the bytes sent: each representation (plain, Brotli …) has an ETag of its own.
    Object.assign(headers, { ETag: `"${hash}"`, 'Last-Modified': info.mtime.toUTCString() })
    if (copies.length) headers.Vary = 'Accept-Encoding'
    // The preconditions in RFC 9110's order (13.2.2), the date ones only without their ETag ones.
    const modified = Math.floor(info.mtimeMs / 1000) * 1000
    const { 'if-match': ifMatch, 'if-none-match': ifNoneMatch } = req.headers
    if (ifMatch ? !ifMatch.split(',').some((x) => x.trim() === '*' || x.trim() === headers.ETag) : modified > httpDate(req.headers['if-unmodified-since'])) {
      res.writeHead(412, headers).end()
      return
    }
    if (ifNoneMatch ? matches(ifNoneMatch, headers.ETag) : httpDate(req.headers['if-modified-since']) >= modified) {
      res.writeHead(304, headers).end()
      return
    }
    if (copy) headers['Content-Encoding'] = copy.name
    res.writeHead(200, { ...headers, 'Content-Type': TYPES[ext] || 'application/octet-stream', 'Content-Length': copy ? copy.size : info.size })
    if (req.method === 'HEAD') { res.end(); return }
    const stream = createReadStream(sent)
    stream.on('error', (err) => { log.error(`static: ${err.message}`); res.destroy() })
    res.on('close', () => stream.destroy())
    stream.pipe(res)
  }
}
