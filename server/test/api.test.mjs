// The API end to end over HTTP: header and OIDC sign-in, revisions and conflicts, the profile check,
// limits, the admin routes. Run with `npm test` in server/ (node:test).
import { test } from 'node:test'
import assert from 'node:assert/strict'
import http from 'node:http'
import { connect } from 'node:net'
import { mkdtemp, rm, writeFile, mkdir } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { createLocalJWKSet, exportJWK, generateKeyPair, SignJWT } from 'jose'
import { builtCourses, configFromEnv, createApi } from '../server.mjs'
import { fromEnv, headerAuth as headerAuthOf, oidcAuth, personKey } from '../auth.mjs'
import { storage } from '../storage.mjs'
import { empty } from '../../app/src/progress.js'

const quiet = { error() {}, info() {} }

async function serve(t, auth, extra = {}) {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-'))
  const api = createApi({ auth, store: storage(dir), courses: ['tmsnat'], log: quiet, ...extra })
  const server = http.createServer(async (req, res) => { if (!(await api(req, res))) res.writeHead(404).end() })
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(async () => { server.close(); await rm(dir, { recursive: true, force: true }) })
  const base = `http://127.0.0.1:${server.address().port}`
  const call = async (method, p, { headers = {}, body } = {}) => {
    const r = await fetch(base + p, { method, headers: { ...headers, ...(body === undefined ? {} : { 'Content-Type': 'application/json' }) }, body: body === undefined ? undefined : typeof body === 'string' ? body : JSON.stringify(body) })
    const text = await r.text()
    return { status: r.status, body: text ? JSON.parse(text) : null }
  }
  return { call, dir, base }
}

const doc = (n) => ({ ...empty(), cards: { 'BZ1-1': { box: 2, due: 20000, seen: n, right: 1, log: [{ t: 20000, ok: true, conf: 'sure', ms: 900 }] } }, updated: n })
// The shared secret the authenticating proxy adds; every header-mode test runs with it.
const SECRET = 'proxy-secret-for-the-tests-0123456789'
const headerAuth = (env, options) => headerAuthOf({ AUTH_PROXY_SECRET: SECRET, ...env }, options)
const asUser = (user, extra = {}) => ({ 'X-Auth-Proxy-Secret': SECRET, 'Remote-User': user, 'Remote-Name': user, ...extra })

test('header mode: revisions, conflicts, the profile check and deletion', async (t) => {
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1', ADMIN_GROUP: 'admins' }))
  assert.equal((await call('GET', '/api/me')).status, 401)
  const me = (await call('GET', '/api/me', { headers: asUser('anna') })).body
  assert.equal(me.name, 'anna'); assert.equal(me.admin, false); assert.match(me.id, /^[0-9a-f]{32}$/)
  const h = asUser('anna', { 'X-Lernwerk-Profile': me.id })
  assert.equal((await call('GET', '/api/progress/tmsnat', { headers: h })).status, 404)
  assert.deepEqual((await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 0, state: doc(1) } })).body, { rev: 1 })
  // A device still based on revision 0 gets the current copy back instead of overwriting it.
  const stale = await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 0, state: doc(2) } })
  assert.equal(stale.status, 409); assert.equal(stale.body.error, 'conflict'); assert.equal(stale.body.rev, 1); assert.equal(stale.body.state.updated, 1)
  assert.deepEqual((await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 1, state: doc(2) } })).body, { rev: 2 })
  const got = await call('GET', '/api/progress/tmsnat', { headers: h })
  assert.equal(got.body.rev, 2); assert.equal(got.body.state.v, 3)
  // Another account signed in in the same browser: the old tab's copy is refused.
  assert.deepEqual((await call('PUT', '/api/progress/tmsnat', { headers: asUser('ben', { 'X-Lernwerk-Profile': me.id }), body: { rev: 2, state: doc(3) } })).body, { error: 'user changed' })
  assert.equal((await call('GET', '/api/progress/tmsnat', { headers: asUser('anna') })).status, 400)
  assert.equal((await call('GET', '/api/progress/other', { headers: h })).status, 404)
  assert.equal((await call('GET', '/api/progress/..', { headers: h })).status, 404)
  assert.equal((await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 2, state: { v: 3, cards: null } } })).status, 400)
  assert.equal((await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 2, state: { ...doc(3), cards: { x: { box: 9 } } } } })).status, 400)
  assert.equal((await call('PUT', '/api/progress/tmsnat', { headers: h, body: 'x'.repeat(1_100_000) })).status, 413)
  assert.equal((await call('DELETE', '/api/progress/tmsnat', { headers: h })).status, 200)
  assert.equal((await call('GET', '/api/progress/tmsnat', { headers: h })).body.deleted, true)
})

test('header mode: only the trusted proxy may set the user header', async (t) => {
  assert.throws(() => headerAuthOf({ AUTH_PROXY_SECRET: SECRET }), /TRUSTED_PROXY/)
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '10.0.0.0/8, fd00::/8' }))
  assert.equal((await call('GET', '/api/me', { headers: asUser('anna') })).status, 403)
})

test('header mode: without the proxy\'s secret nobody is signed in, whatever the headers say', async (t) => {
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1', ADMIN_GROUP: 'admins' }))
  const forged = { 'Remote-User': 'owner', 'Remote-Groups': 'admins' }
  assert.deepEqual(await call('GET', '/api/me', { headers: forged }), { status: 401, body: { error: 'not signed in' } })
  assert.equal((await call('GET', '/api/admin/people', { headers: { ...forged, 'X-Lernwerk-Profile': 'x' } })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: { ...forged, 'X-Auth-Proxy-Secret': SECRET.slice(0, -1) } })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: { ...forged, 'X-Auth-Proxy-Secret': SECRET + 'x' } })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: { ...forged, 'X-Auth-Proxy-Secret': '' } })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: { ...forged, 'X-Auth-Proxy-Secret': SECRET } })).body.admin, true)
  // From outside the trusted range even the right secret does not help.
  const outside = await serve(t, headerAuth({ TRUSTED_PROXY: '10.0.0.0/8' }))
  assert.equal((await outside.call('GET', '/api/me', { headers: asUser('anna') })).status, 403)
})

test('admin group: `admins` by default, ADMIN_GROUP names another', async (t) => {
  const byDefault = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1' }))
  assert.equal((await byDefault.call('GET', '/api/me', { headers: asUser('o', { 'Remote-Groups': 'admins' }) })).body.admin, true)
  assert.equal((await byDefault.call('GET', '/api/me', { headers: asUser('o', { 'Remote-Groups': 'staff' }) })).body.admin, false)
  const other = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1', ADMIN_GROUP: 'staff' }))
  assert.equal((await other.call('GET', '/api/me', { headers: asUser('o', { 'Remote-Groups': 'admins' }) })).body.admin, false)
  assert.equal((await other.call('GET', '/api/me', { headers: asUser('o', { 'Remote-Groups': 'staff' }) })).body.admin, true)  // Whole names only: neither part of a group nor a prefix counts.
  assert.equal((await byDefault.call('GET', '/api/me', { headers: asUser('o', { 'Remote-Groups': 'project admins, admins-old' }) })).body.admin, false)
})

test('header mode: the secret is required, long, from the environment or a file, under a configurable header', async (t) => {
  const env = { TRUSTED_PROXY: '127.0.0.1' }
  assert.throws(() => headerAuthOf(env), /AUTH_PROXY_SECRET/)
  assert.throws(() => headerAuthOf({ ...env, AUTH_PROXY_SECRET: 'short' }), /at least 32/)
  assert.throws(() => headerAuthOf({ ...env, AUTH_PROXY_SECRET: SECRET, AUTH_PROXY_SECRET_FILE: '/x' }), /not both/)
  assert.throws(() => fromEnv({ AUTH_MODE: 'header', ...env }), /AUTH_PROXY_SECRET/)
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-secret-'))
  t.after(() => rm(dir, { recursive: true, force: true }))
  await writeFile(path.join(dir, 'secret'), `${SECRET}\n`)
  assert.throws(() => headerAuthOf({ ...env, AUTH_PROXY_SECRET_FILE: path.join(dir, 'missing') }), /ENOENT/)
  const { call } = await serve(t, headerAuthOf({ ...env, AUTH_PROXY_SECRET_FILE: path.join(dir, 'secret'), AUTH_PROXY_SECRET_HEADER: 'X-Gate' }))
  assert.equal((await call('GET', '/api/me', { headers: asUser('anna') })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: { 'X-Gate': SECRET, 'Remote-User': 'anna' } })).body.name, 'anna')
})

test('header mode: the secret is taken off the request before anything else sees it', async (t) => {
  // A real request (Node's IncomingMessage), looked at after the API passed on it, as the static
  // files' handler would; the secret sent twice in different case.
  const auth = headerAuth({ TRUSTED_PROXY: '127.0.0.1' })
  const api = createApi({ auth, store: storage(tmpdir()), courses: ['tmsnat'], log: quiet })
  let seen
  const server = http.createServer(async (req, res) => {
    if (!(await api(req, res))) { seen = { headers: req.headers, raw: req.rawHeaders, distinct: req.headersDistinct }; res.writeHead(204).end() }
  })
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(() => server.close())
  // Written by hand: fetch and http.request would join the two secret headers.
  const socket = connect(server.address().port, '127.0.0.1')
  socket.end(`GET /index.html HTTP/1.1\r\nHost: x\r\nX-Auth-Proxy-Secret: ${SECRET}\r\nx-auth-proxy-secret: ${SECRET}\r\nRemote-User: anna\r\nConnection: close\r\n\r\n`)
  await new Promise((resolve, reject) => socket.on('error', reject).on('close', resolve).resume())
  assert.equal(JSON.stringify(seen).includes(SECRET), false)
  assert.equal(seen.headers['remote-user'], 'anna')
  assert.equal('x-auth-proxy-secret' in seen.headers, false)
  // The secret sent twice is joined by Node and does not match.
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1' }))
  assert.equal((await call('GET', '/api/me', { headers: new Headers([['X-Auth-Proxy-Secret', SECRET], ['X-Auth-Proxy-Secret', SECRET], ['Remote-User', 'anna']]) })).status, 401)
})

test('header mode: header names must be valid and all differ', () => {
  assert.throws(() => headerAuth({ TRUSTED_PROXY: '127.0.0.1', AUTH_PROXY_SECRET_HEADER: 'Remote-User' }), /must all differ/)
  assert.throws(() => headerAuth({ TRUSTED_PROXY: '127.0.0.1', AUTH_HEADER_GROUPS: 'Remote User' }), /not a header name/)
})

test('header mode: a UTF-8 name and custom header names', async (t) => {
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.0/8', AUTH_HEADER_USER: 'X-User', AUTH_HEADER_NAME: 'X-Name' }))
  const me = await call('GET', '/api/me', { headers: { 'X-Auth-Proxy-Secret': SECRET, 'X-User': 'zoe', 'X-Name': Buffer.from('Zoë', 'utf8').toString('latin1') } })
  assert.equal(me.body.name, 'Zoë')
})

test('admin: list, read and delete; others get 403', async (t) => {
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1', ADMIN_GROUP: 'admins' }))
  const learner = (await call('GET', '/api/me', { headers: asUser('lea') })).body
  await call('PUT', '/api/progress/tmsnat', { headers: asUser('lea', { 'X-Lernwerk-Profile': learner.id }), body: { rev: 0, state: doc(4) } })
  assert.equal((await call('GET', '/api/admin/people', { headers: asUser('lea', { 'X-Lernwerk-Profile': learner.id }) })).status, 403)
  const owner = asUser('owner', { 'Remote-Groups': 'family, admins' })
  const me = (await call('GET', '/api/me', { headers: owner })).body
  assert.equal(me.admin, true)
  assert.equal((await call('GET', '/api/admin/people', { headers: owner })).status, 400)          // no profile named
  const admin = { ...owner, 'X-Lernwerk-Profile': me.id }
  const people = (await call('GET', '/api/admin/people', { headers: admin })).body
  assert.equal(people.length, 1); assert.equal(people[0].name, 'lea'); assert.equal(people[0].key, undefined)
  assert.equal(people[0].courses[0].course, 'tmsnat')
  const read = await call('GET', `/api/admin/people/${learner.id}/progress/tmsnat`, { headers: admin })
  assert.equal(read.body.state.updated, 4)
  assert.equal((await call('PUT', `/api/admin/people/${learner.id}/progress/tmsnat`, { headers: admin, body: { rev: 1, state: doc(5) } })).status, 400)
  assert.equal((await call('DELETE', `/api/admin/people/${learner.id}`, { headers: admin })).status, 200)
  assert.deepEqual((await call('GET', '/api/admin/people', { headers: admin })).body, [])
  assert.equal((await call('GET', `/api/admin/people/${learner.id}/progress/tmsnat`, { headers: admin })).status, 404)
})

test('admin restore: merge or replace, only at the previewed revision, with an audit line', async (t) => {
  const lines = []
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1', ADMIN_GROUP: 'admins' }), { log: { error() {}, info: (m) => lines.push(m) } })
  const learner = (await call('GET', '/api/me', { headers: asUser('lea') })).body
  const lea = asUser('lea', { 'X-Lernwerk-Profile': learner.id })
  // Lea reset her progress after the backup was made (a higher epoch), then answered once more.
  await call('PUT', '/api/progress/tmsnat', { headers: lea, body: { rev: 0, state: { ...doc(4), epoch: 5000 } } })
  const owner = asUser('owner', { 'Remote-Groups': 'admins' })
  const me = (await call('GET', '/api/me', { headers: owner })).body
  const admin = { ...owner, 'X-Lernwerk-Profile': me.id }
  const url = `/api/admin/people/${learner.id}/progress/tmsnat`
  const backup = { ...doc(2), cards: { 'BZ1-2': { box: 1, due: 1, seen: 1, right: 0, log: [{ t: 10, ok: false, conf: 'guess', ms: 500 }] } } }
  // Learners cannot restore, and a request that is not a restore is refused.
  assert.equal((await call('PUT', url, { headers: lea, body: { mode: 'merge', base: 1, state: backup } })).status, 403)
  assert.equal((await call('PUT', url, { headers: admin, body: { mode: 'overwrite', base: 1, state: backup } })).status, 400)
  assert.equal((await call('PUT', url, { headers: admin, body: { mode: 'merge', base: 1, state: { cards: 1 } } })).status, 400)
  // Merge: the backup's answers join the stored copy, at its epoch (the reset does not swallow them).
  assert.deepEqual((await call('PUT', url, { headers: admin, body: { mode: 'merge', base: 1, state: backup } })).body, { rev: 2 })
  let stored = (await call('GET', url, { headers: admin })).body
  assert.deepEqual(Object.keys(stored.state.cards).sort(), ['BZ1-1', 'BZ1-2']); assert.equal(stored.state.epoch, 5000)
  // The preview's revision is stale: refused, nothing newer dropped.
  assert.deepEqual((await call('PUT', url, { headers: admin, body: { mode: 'replace', base: 1, state: backup } })).body, { error: 'changed', rev: 2 })
  // Replace: the backup alone, with a new epoch that wins on every device.
  assert.deepEqual((await call('PUT', url, { headers: admin, body: { mode: 'replace', base: 2, state: backup } })).body, { rev: 3 })
  stored = (await call('GET', url, { headers: admin })).body
  assert.deepEqual(Object.keys(stored.state.cards), ['BZ1-2']); assert.ok(stored.state.epoch > 5000)
  assert.equal(lines.length, 2)
  assert.match(lines[0], new RegExp(`^restore: admin ${me.id} merged into the progress of ${learner.id} in tmsnat \\(revision 1 -> 2\\)$`))
  assert.match(lines[1], /replaced .* \(revision 2 -> 3\)$/)
  // A device whose clock ran ahead set an epoch in the future: a replacement still beats it.
  const ahead = Date.now() + 3_600_000
  assert.equal((await call('PUT', '/api/progress/tmsnat', { headers: lea, body: { rev: 3, state: { ...doc(9), epoch: ahead } } })).status, 200)
  assert.deepEqual((await call('PUT', url, { headers: admin, body: { mode: 'replace', base: 4, state: backup } })).body, { rev: 5 })
  assert.ok((await call('GET', url, { headers: admin })).body.state.epoch > ahead)
  // A merge whose result could not be stored is refused, nothing written.
  const read = Object.fromEntries(Array.from({ length: 2900 }, (_, i) => [`A${i}`.padEnd(40, 'x'), true]))
  const more = Object.fromEntries(Array.from({ length: 2900 }, (_, i) => [`B${i}`.padEnd(40, 'x'), true]))
  assert.equal((await call('PUT', '/api/progress/tmsnat', { headers: lea, body: { rev: 5, state: { ...doc(10), read } } })).status, 200)
  const big = await call('PUT', url, { headers: admin, body: { mode: 'merge', base: 6, state: { ...backup, read: more } } })
  assert.deepEqual(big, { status: 422, body: { error: 'result too large' } })
  // A person the server does not know.
  assert.equal((await call('PUT', `/api/admin/people/${'0'.repeat(32)}/progress/tmsnat`, { headers: admin, body: { mode: 'merge', base: 0, state: backup } })).status, 404)
})

test('deleting leaves a marker, so a device that synced before does not upload its copy again', async (t) => {
  const { call } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1' }))
  const me = (await call('GET', '/api/me', { headers: asUser('anna') })).body
  const h = asUser('anna', { 'X-Lernwerk-Profile': me.id })
  await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 0, state: doc(1) } })
  // A tab still open for another person must not delete anything.
  assert.deepEqual((await call('DELETE', '/api/me', { headers: asUser('ben', { 'X-Lernwerk-Profile': me.id }) })).body, { error: 'user changed' })
  assert.equal((await call('DELETE', '/api/me', { headers: h })).status, 200)
  assert.deepEqual((await call('GET', '/api/progress/tmsnat', { headers: h })).body, { rev: 2, state: null, deleted: true })
  // A device that last synced revision 1 is refused (409), a new copy on the marker's revision is fine.
  assert.equal((await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 1, state: doc(2) } })).status, 409)
  assert.deepEqual((await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 2, state: doc(3) } })).body, { rev: 3 })
  // A reset marker far in the future is refused.
  assert.equal((await call('PUT', '/api/progress/tmsnat', { headers: h, body: { rev: 3, state: { ...doc(4), epoch: Date.now() + 1e10 } } })).status, 400)
})

test('a damaged progress file is an error, not "nothing stored"', async (t) => {
  const { call, dir } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1' }))
  const me = (await call('GET', '/api/me', { headers: asUser('anna') })).body
  await mkdir(path.join(dir, personKey('header', 'anna')), { recursive: true })
  await writeFile(path.join(dir, personKey('header', 'anna'), 'tmsnat.json'), '{broken')
  assert.equal((await call('GET', '/api/progress/tmsnat', { headers: asUser('anna', { 'X-Lernwerk-Profile': me.id }) })).status, 500)
})

test('no accounts configured: the API answers 404, /healthz still works', async (t) => {
  const { call } = await serve(t, null)
  assert.equal((await call('GET', '/api/me')).status, 404)
  assert.deepEqual((await call('GET', '/healthz')).body, { ok: true, auth: 'none', ready: true })
})

test('oidc mode: issuer, audience, client and signature are checked; no opaque tokens', async (t) => {
  const issuer = 'https://id.example.org'
  const { publicKey, privateKey } = await generateKeyPair('RS256')
  const jwk = { ...(await exportJWK(publicKey)), kid: 'k1', alg: 'RS256' }
  const discovery = async () => new Response(JSON.stringify({ issuer, jwks_uri: `${issuer}/jwks` }))
  assert.throws(() => oidcAuth({ OIDC_ISSUER: issuer }), /OIDC_AUDIENCE/)
  assert.throws(() => oidcAuth({ OIDC_ISSUER: 'http://id.example.org', OIDC_AUDIENCE: 'x' }), /https/)
  const auth = oidcAuth({ OIDC_ISSUER: issuer, OIDC_AUDIENCE: 'lernwerk', OIDC_CLIENT_ID: 'lernwerk', ADMIN_GROUP: 'admins' }, { fetchImpl: discovery, log: quiet })
  assert.equal(await auth.ready(), true)
  auth.useKeys(createLocalJWKSet({ keys: [jwk] }))
  const { call } = await serve(t, auth)
  const token = (claims, opts = {}) => new SignJWT(JSON.parse(JSON.stringify({ sub: 'u1', name: 'Anna', azp: 'lernwerk', ...claims }))).setProtectedHeader({ alg: 'RS256', kid: 'k1' })
    .setIssuer(opts.iss || issuer).setAudience(opts.aud || 'lernwerk').setExpirationTime(opts.exp || '5m').sign(opts.key || privateKey)
  const bearer = async (claims, opts) => ({ Authorization: `Bearer ${await token(claims, opts)}` })
  const ok = await call('GET', '/api/me', { headers: await bearer({ groups: ['admins'] }) })
  assert.equal(ok.status, 200); assert.equal(ok.body.name, 'Anna'); assert.equal(ok.body.admin, true)
  assert.equal((await call('GET', '/api/me', { headers: await bearer({}, { aud: 'other-app' }) })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: await bearer({}, { iss: 'https://evil.example.org' }) })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: await bearer({ azp: 'other-client' }) })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: await bearer({ azp: undefined, client_id: 'lernwerk' }) })).status, 200)
  assert.equal((await call('GET', '/api/me', { headers: await bearer({ azp: undefined }) })).status, 401)   // no client named
  assert.equal((await call('GET', '/api/me', { headers: await bearer({}, { exp: '-1m' }) })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: await bearer({}, { key: (await generateKeyPair('RS256')).privateKey }) })).status, 401)
  assert.equal((await call('GET', '/api/me', { headers: { Authorization: 'Bearer opaque-token' } })).status, 401)
})

test('oidc mode: discovery naming another issuer is refused, and the API answers 503 until ready', async (t) => {
  const errors = []
  const auth = oidcAuth({ OIDC_ISSUER: 'https://id.example.org', OIDC_AUDIENCE: 'x' }, { fetchImpl: async () => new Response(JSON.stringify({ issuer: 'https://other.example.org', jwks_uri: 'https://other.example.org/jwks' })), log: { error: (m) => errors.push(m) } })
  assert.equal(await auth.ready(), false)
  assert.match(errors[0], /issuer/)
  const { call } = await serve(t, auth)
  assert.equal((await call('GET', '/api/me', { headers: { Authorization: 'Bearer x.y.z' } })).status, 503)
})

test('header mode: /api/login leads a signed-in person back to the app', async (t) => {
  const { base } = await serve(t, headerAuth({ TRUSTED_PROXY: '127.0.0.1' }))
  const login = (headers) => fetch(`${base}/api/login`, { headers, redirect: 'manual' })
  const r = await login(asUser('anna'))
  assert.equal(r.status, 302); assert.equal(r.headers.get('location'), '../'); assert.equal(r.headers.get('cache-control'), 'no-store')
  // Without the proxy's sign-in (or its secret) it leads nowhere.
  assert.equal((await login({})).status, 401)
  assert.equal((await login({ 'Remote-User': 'anna' })).status, 401)
})

test('AUTH_OPTIONAL: true or false, and with header mode only', () => {
  const env = { AUTH_MODE: 'header', TRUSTED_PROXY: '127.0.0.1', AUTH_PROXY_SECRET: SECRET, COURSES: 'tmsnat' }
  assert.equal(configFromEnv({ ...env, AUTH_OPTIONAL: 'true' }).auth.mode, 'header')
  assert.equal(configFromEnv({ ...env, AUTH_OPTIONAL: 'false' }).auth.mode, 'header')
  assert.throws(() => configFromEnv({ ...env, AUTH_OPTIONAL: 'yes' }), /true or false/)
  assert.throws(() => configFromEnv({ AUTH_OPTIONAL: 'true' }), /needs AUTH_MODE=header/)
})

test('courses: those of the build by default, COURSES narrows them down', async (t) => {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-app-'))
  t.after(() => rm(dir, { recursive: true, force: true }))
  const env = { AUTH_MODE: 'header', TRUSTED_PROXY: '127.0.0.1', AUTH_PROXY_SECRET: SECRET, APP_DIR: dir }
  assert.throws(() => configFromEnv(env), /no courses\.json/)
  assert.deepEqual(configFromEnv({ ...env, COURSES: 'tmsnat' }).courses, ['tmsnat'])   // a build without courses.json
  await writeFile(path.join(dir, 'courses.json'), JSON.stringify({ courses: ['tmsnat', 'chemie'] }))
  assert.deepEqual(builtCourses(dir), ['tmsnat', 'chemie'])
  assert.deepEqual(configFromEnv(env).courses, ['tmsnat', 'chemie'])
  assert.deepEqual(configFromEnv({ ...env, COURSES: ' chemie ' }).courses, ['chemie'])
  assert.throws(() => configFromEnv({ ...env, COURSES: 'tmsnat,other' }), /not a course of this build: other/)
  assert.throws(() => configFromEnv({ ...env, COURSES: '../x' }), /not a course id/)
  assert.throws(() => configFromEnv({ ...env, COURSES: ' , ' }), /names no course/)
  assert.deepEqual(configFromEnv({ APP_DIR: dir }).courses, [])                          // guest mode needs none
  await writeFile(path.join(dir, 'courses.json'), JSON.stringify({ courses: ['../x'] }))
  assert.throws(() => configFromEnv(env), /not a list of course ids/)
  await writeFile(path.join(dir, 'courses.json'), JSON.stringify({ courses: [] }))
  assert.throws(() => configFromEnv(env), /not a list of course ids/)
})
