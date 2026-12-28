// Optional sync server for Lernwerk: stores the progress per profile and course as a JSON file.
// Every request needs a valid access token of the OIDC provider; the profile is the "sub" claim.
//
//   OIDC_ISSUER=https://id.example.org/application/o/lernwerk/ CORS_ORIGIN=https://lernen.example.org node sync-server.mjs
//
// Other variables: PORT (8787), DATA_DIR (./data), OIDC_AUDIENCE (optional, checks the "aud" claim).
// Access tokens in JWT format are verified locally against the provider's keys. Opaque tokens
// (the default with Authelia) are verified through the provider's UserInfo endpoint; the result is cached for 60 s.
import http from 'node:http'
import { mkdir, readFile, rename, writeFile } from 'node:fs/promises'
import path from 'node:path'
import { randomUUID } from 'node:crypto'
import { createRemoteJWKSet, jwtVerify } from 'jose'

const { OIDC_ISSUER, OIDC_AUDIENCE, CORS_ORIGIN = '*', PORT = 8787, DATA_DIR = './data' } = process.env
if (!OIDC_ISSUER) { console.error('OIDC_ISSUER is missing'); process.exit(1) }
const discovery = await (await fetch(new URL('.well-known/openid-configuration', OIDC_ISSUER.replace(/\/?$/, '/')))).json()
const jwks = createRemoteJWKSet(new URL(discovery.jwks_uri))
const safe = (s) => /^[\w.@|:-]{1,128}$/.test(s)          // blocks path tricks in sub and course id
const MAX_BYTES = 2_000_000
const userinfoCache = new Map()                            // token -> { sub, until } for UserInfo answers

/** Returns the profile (sub) for an access token, or null if the token is not valid. */
async function profileOf(token) {
  if (!token) return null
  if (token.split('.').length === 3) {
    try { return (await jwtVerify(token, jwks, { issuer: discovery.issuer, audience: OIDC_AUDIENCE || undefined })).payload.sub } catch { /* not a valid JWT: try UserInfo */ }
  }
  if (!discovery.userinfo_endpoint) return null
  const hit = userinfoCache.get(token)
  if (hit && hit.until > Date.now()) return hit.sub
  try {
    const r = await fetch(discovery.userinfo_endpoint, { headers: { Authorization: `Bearer ${token}`, Accept: 'application/json' } })
    if (!r.ok) return null
    const sub = (await r.json()).sub
    if (userinfoCache.size > 1000) userinfoCache.clear()
    userinfoCache.set(token, { sub, until: Date.now() + 60_000 })
    return sub
  } catch { return null }
}

const server = http.createServer(async (req, res) => {
  const send = (code, body) => {
    res.writeHead(code, { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': CORS_ORIGIN, 'Access-Control-Allow-Headers': 'Authorization, Content-Type', 'Access-Control-Allow-Methods': 'GET, PUT, OPTIONS' })
    res.end(body === undefined ? '' : JSON.stringify(body))
  }
  // A rejected promise in this handler would end the process (unhandled rejection): answer 500 instead.
  try { await handle(req, send) } catch (err) {
    console.error('request failed:', err)
    if (!res.headersSent) send(500, { error: 'internal error' })
  }
})

async function handle(req, send) {
  if (req.method === 'OPTIONS') return send(204)
  const m = /^\/progress\/([^/]+)$/.exec(new URL(req.url, 'http://x').pathname)
  if (!m || !safe(m[1])) return send(404, { error: 'unknown path' })
  const sub = await profileOf((req.headers.authorization || '').replace(/^Bearer /, ''))
  if (!sub) return send(401, { error: 'invalid token' })
  if (!safe(sub)) return send(403, { error: 'no usable profile' })
  const file = path.join(DATA_DIR, sub.replace(/[^\w.-]/g, '_'), `${m[1]}.json`)
  if (req.method === 'GET') {
    let stored
    try { stored = await readFile(file, 'utf8') } catch (err) {
      if (err.code === 'ENOENT') return send(404, { error: 'no progress stored' })
      throw err
    }
    // A damaged file is an error, not "nothing stored": the client would replace it with its own copy.
    return send(200, JSON.parse(stored))
  }
  if (req.method === 'PUT') {
    // Bytes are collected and decoded once: a character split across two chunks stays intact.
    const chunks = []
    let size = 0
    for await (const chunk of req) { size += chunk.length; if (size > MAX_BYTES) return send(413, { error: 'too large' }); chunks.push(chunk) }
    let data
    try { data = JSON.parse(Buffer.concat(chunks).toString('utf8')) } catch { return send(400, { error: 'not JSON' }) }
    if (![1, 2].includes(data?.v) || typeof data.cards !== 'object') return send(400, { error: 'unknown format' })
    await mkdir(path.dirname(file), { recursive: true })
    // Write beside the file and rename: a crash mid-write never leaves a truncated progress file.
    const partial = `${file}.${randomUUID()}.tmp`
    await writeFile(partial, JSON.stringify(data))
    await rename(partial, file)
    return send(200, { ok: true })
  }
  send(405, { error: 'method not allowed' })
}
server.listen(PORT, () => console.log(`Lernwerk sync on port ${PORT}, provider ${discovery.issuer}`))
