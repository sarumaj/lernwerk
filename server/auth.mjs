// Who is asking: the authentication modes of the API (AUTH_MODE).
//   header  the user comes from a header set by an authenticating reverse proxy (forward auth);
//           accepted only from TRUSTED_PROXY addresses and only with the shared secret the proxy
//           adds (AUTH_PROXY_SECRET), because anyone else could set it. The secret also covers a
//           second proxy in the trusted range that routes to the app without signing people in.
//   oidc    a JWT access token of the OpenID provider (Bearer); issuer, audience and signature
//           are checked. Opaque tokens are not accepted (no UserInfo fallback).
//   none    no accounts: the API answers 404 and the app runs in guest mode.
// A person is { key, id, name, admin, groups }: key is what their data is stored under, id the public
// part of it that the app uses as its profile; groups decide which protected courses they see.
import { createHash, timingSafeEqual } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { isIP } from 'node:net'
import { createRemoteJWKSet, jwtVerify } from 'jose'

export class AuthError extends Error {
  constructor(status, message) { super(message); this.status = status }
}

/** Stable storage key of a person: a hash, so no provider value ever becomes a path. */
export const personKey = (namespace, user) => createHash('sha256').update(`${namespace}\n${user}`).digest('hex')

/** Parses TRUSTED_PROXY: addresses and CIDR ranges, comma-separated (IPv4 and IPv6). */
export function parseTrusted(list) {
  return (list || '').split(',').map((s) => s.trim()).filter(Boolean).map((entry) => {
    const m = /^([^/]+)(?:\/(\d{1,3}))?$/.exec(entry)
    const family = m ? isIP(m[1]) : 0
    if (!family) throw new Error(`TRUSTED_PROXY: not an address or range: ${entry}`)
    const addr = m[1], size = family === 4 ? 32 : 128
    const prefix = m[2] === undefined ? size : Number(m[2])
    if (prefix > size) throw new Error(`TRUSTED_PROXY: bad prefix: ${entry}`)
    return { family, value: toBigInt(addr, family), prefix }
  })
}

function toBigInt(addr, family) {
  if (family === 4) return addr.split('.').reduce((n, part) => (n << 8n) + BigInt(Number(part)), 0n)
  const [head, tail = ''] = addr.split('::')
  const parse = (s) => (s ? s.split(':') : []).flatMap((p) => (p.includes('.') ? [Number(toBigInt(p, 4) >> 16n), Number(toBigInt(p, 4) & 0xffffn)].map((x) => x.toString(16)) : [p]))
  const h = parse(head), t = parse(tail)
  const groups = addr.includes('::') ? [...h, ...Array(8 - h.length - t.length).fill('0'), ...t] : h
  return groups.reduce((n, g) => (n << 16n) + BigInt(parseInt(g || '0', 16)), 0n)
}

/** True if the address (as Node reports it, IPv4-mapped IPv6 included) lies in one of the ranges. */
export function isTrusted(ranges, address) {
  if (!address) return false
  const plain = address.startsWith('::ffff:') && isIP(address.slice(7)) === 4 ? address.slice(7) : address
  const family = isIP(plain)
  if (!family) return false
  const value = toBigInt(plain, family), size = family === 4 ? 32 : 128
  return ranges.some((r) => r.family === family && (value >> BigInt(size - r.prefix)) === (r.value >> BigInt(size - r.prefix)))
}

/**
 * The client's address of a request: from a trusted proxy the last hop it names in X-Forwarded-For
 * (the address it saw), else the socket's. For rate limits only, never for access.
 */
export const clientAddress = (ranges) => (req) => {
  const socket = req.socket.remoteAddress || ''
  const forwarded = req.headers['x-forwarded-for']
  if (typeof forwarded !== 'string' || !isTrusted(ranges, socket)) return socket
  const last = forwarded.split(',').map((s) => s.trim()).filter(Boolean).at(-1)
  return last && isIP(last) ? last : socket
}

/** The group whose members are admins: ADMIN_GROUP, by default `admins`. */
const adminGroup = (env) => env.ADMIN_GROUP || 'admins'

// Comma-separated, each name whole: the group `project admins` is not `admins`.
const split = (v) => (typeof v === 'string' ? v : '').split(',').map((s) => s.trim()).filter(Boolean)

const TOKEN = /^[!#$%&'*+.^_`|~0-9A-Za-z-]+$/

const digest = (s) => createHash('sha256').update(s).digest()

/**
 * The proxy's shared secret: AUTH_PROXY_SECRET, or the first line of the file AUTH_PROXY_SECRET_FILE
 * (a container secret). Required, and long enough not to be guessed.
 */
export function proxySecret(env, readFile = readFileSync) {
  if (env.AUTH_PROXY_SECRET && env.AUTH_PROXY_SECRET_FILE) throw new Error('set AUTH_PROXY_SECRET or AUTH_PROXY_SECRET_FILE, not both')
  const secret = env.AUTH_PROXY_SECRET_FILE ? readFile(env.AUTH_PROXY_SECRET_FILE, 'utf8').split(/\r?\n/)[0] : env.AUTH_PROXY_SECRET || ''
  if (!secret) throw new Error('AUTH_MODE=header needs AUTH_PROXY_SECRET or AUTH_PROXY_SECRET_FILE (the secret the proxy adds to every request)')
  if (secret.length < 32) throw new Error('AUTH_PROXY_SECRET must be at least 32 characters long')
  return secret
}

/** Header mode: the proxy's headers, from a trusted address and with the proxy's secret only. */
export function headerAuth(env, { readFile } = {}) {
  const ranges = parseTrusted(env.TRUSTED_PROXY)
  if (!ranges.length) throw new Error('AUTH_MODE=header needs TRUSTED_PROXY (the addresses of the reverse proxy)')
  // Compared as digests: equal lengths for timingSafeEqual, and the secret's length does not leak.
  const expected = digest(proxySecret(env, readFile))
  const secretHeader = (env.AUTH_PROXY_SECRET_HEADER || 'X-Auth-Proxy-Secret').toLowerCase()
  const userHeader = (env.AUTH_HEADER_USER || 'Remote-User').toLowerCase()
  const nameHeader = (env.AUTH_HEADER_NAME || 'Remote-Name').toLowerCase()
  const groupsHeader = (env.AUTH_HEADER_GROUPS || 'Remote-Groups').toLowerCase()
  const names = [secretHeader, userHeader, nameHeader, groupsHeader]
  for (const h of names) if (!TOKEN.test(h)) throw new Error(`not a header name: ${h}`)
  if (new Set(names).size !== names.length) throw new Error('AUTH_PROXY_SECRET_HEADER and the AUTH_HEADER_* names must all differ')
  const admin = adminGroup(env)
  const verified = new WeakMap()
  return {
    mode: 'header',
    ready: async () => true,
    /**
     * Takes the secret off the request (headers; in rawHeaders the value is blanked in place, as
     * Node's lazy headersDistinct counts on its length), so nothing that logs or forwards the
     * request can show it, and remembers whether it matched. Call it first, for every request.
     */
    scrub(req) {
      const sent = req.headers[secretHeader]
      delete req.headers[secretHeader]
      const raw = req.rawHeaders || []
      for (let i = 0; i < raw.length - 1; i += 2) if (raw[i].toLowerCase() === secretHeader) raw[i + 1] = ''
      verified.set(req, typeof sent === 'string' && timingSafeEqual(digest(sent), expected))
    },
    address: clientAddress(ranges),
    async person(req) {
      if (!verified.has(req)) this.scrub(req)
      if (!isTrusted(ranges, req.socket.remoteAddress)) throw new AuthError(403, 'not from the trusted proxy')
      // Without the proxy's secret the request did not pass the authenticating proxy: the user
      // headers are anyone's.
      if (!verified.get(req)) throw new AuthError(401, 'not signed in')
      const user = req.headers[userHeader]
      if (typeof user !== 'string' || !user || user.length > 256) throw new AuthError(401, 'not signed in')
      const key = personKey('header', user)
      const name = typeof req.headers[nameHeader] === 'string' ? Buffer.from(req.headers[nameHeader], 'latin1').toString('utf8') : user
      const groups = split(req.headers[groupsHeader])
      return { key, id: key.slice(0, 32), name: name.slice(0, 200), admin: groups.includes(admin), groups }
    },
  }
}

/**
 * OIDC mode. Discovery is retried in the background; until it succeeds the API answers 503.
 * fetchImpl is injectable for tests.
 */
export function oidcAuth(env, { fetchImpl = fetch, log = console } = {}) {
  const issuer = env.OIDC_ISSUER, audience = env.OIDC_AUDIENCE
  if (!issuer || !audience) throw new Error('AUTH_MODE=oidc needs OIDC_ISSUER and OIDC_AUDIENCE')
  if (!/^https:\/\//.test(issuer) && env.OIDC_ALLOW_HTTP !== 'true') throw new Error('OIDC_ISSUER must use https')
  const clientId = env.OIDC_CLIENT_ID || ''
  const groupsClaim = env.OIDC_GROUPS_CLAIM || 'groups'
  const admin = adminGroup(env)
  let jwks = null, expected = null, delay = 1000
  const discover = async () => {
    try {
      const r = await fetchImpl(new URL('.well-known/openid-configuration', issuer.replace(/\/?$/, '/')))
      if (!r.ok) throw new Error(`HTTP ${r.status}`)
      const d = await r.json()
      if (d.issuer !== issuer && d.issuer !== issuer.replace(/\/$/, '')) throw new Error(`discovery names issuer ${d.issuer}, expected ${issuer}`)
      if (!/^https:\/\//.test(d.jwks_uri) && env.OIDC_ALLOW_HTTP !== 'true') throw new Error('jwks_uri must use https')
      expected = d.issuer
      jwks = createRemoteJWKSet(new URL(d.jwks_uri))
    } catch (err) {
      log.error(`OIDC discovery failed (${err.message}); retrying in ${delay / 1000} s`)
      setTimeout(discover, delay).unref()
      delay = Math.min(delay * 2, 60_000)
    }
  }
  const started = discover()
  // Optional here: the reverse proxy in front, whose X-Forwarded-For the rate limits may use.
  const ranges = parseTrusted(env.TRUSTED_PROXY)
  return {
    mode: 'oidc',
    address: clientAddress(ranges),
    ready: async () => { await started; return Boolean(jwks) },
    // For tests: use these keys instead of the provider's.
    useKeys(keys) { jwks = keys },
    async person(req) {
      if (!jwks) throw new AuthError(503, 'identity provider not reachable yet')
      const token = /^Bearer (\S+)$/.exec(req.headers.authorization || '')?.[1]
      if (!token) throw new AuthError(401, 'no token')
      let payload
      try {
        ({ payload } = await jwtVerify(token, jwks, { issuer: expected || issuer, audience, requiredClaims: ['exp', 'sub'] }))
      } catch (err) {
        if (err.code === 'ERR_JWKS_TIMEOUT' || err.code === 'ERR_JOSE_GENERIC') throw new AuthError(503, 'identity provider not reachable')
        throw new AuthError(401, 'invalid token')
      }
      // The client the token was issued to: azp, or client_id (RFC 9068). Required when OIDC_CLIENT_ID is set.
      if (clientId && (payload.azp ?? payload.client_id) !== clientId) throw new AuthError(401, 'token of another client')
      if (typeof payload.sub !== 'string' || !payload.sub) throw new AuthError(401, 'token without subject')
      const key = personKey(`oidc\n${payload.iss}`, payload.sub)
      const groups = Array.isArray(payload[groupsClaim]) ? payload[groupsClaim] : split(payload[groupsClaim])
      const name = [payload.name, payload.preferred_username].find((x) => typeof x === 'string') || payload.sub
      return { key, id: key.slice(0, 32), name: name.slice(0, 200), admin: groups.includes(admin), groups: groups.filter((g) => typeof g === 'string') }
    },
  }
}

/** The configured mode, or null for AUTH_MODE=none (the default). */
export function fromEnv(env, options) {
  const mode = env.AUTH_MODE || 'none'
  if (mode === 'header') return headerAuth(env, options)
  if (mode === 'oidc') return oidcAuth(env, options)
  if (mode === 'none') return null
  throw new Error(`AUTH_MODE must be header, oidc or none, not ${mode}`)
}
