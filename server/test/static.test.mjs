// Serving the app: config.json from the environment, the CSP with the build's script hashes,
// no path out of the app directory.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import http from 'node:http'
import { mkdtemp, rm, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { appConfig, staticApp } from '../static.mjs'

async function serve(t, mode, env) {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-app-'))
  await writeFile(path.join(dir, 'index.html'), '<!doctype html><script>1</script>')
  await writeFile(path.join(dir, 'csp.json'), JSON.stringify({ script: ["'sha256-abc='"] }))
  await writeFile(path.join(dir, '..', 'secret.txt'), 'no')
  const app = staticApp({ dir, mode, env, log: { error() {} } })
  const server = http.createServer(app)
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(async () => { server.close(); await rm(dir, { recursive: true, force: true }); await rm(path.join(dir, '..', 'secret.txt'), { force: true }) })
  const port = server.address().port
  // A raw request, so the path reaches the server as written (fetch would normalise "..").
  return (p) => new Promise((resolve, reject) => http.get({ host: '127.0.0.1', port, path: p }, (res) => {
    let body = ''; res.on('data', (c) => { body += c }); res.on('end', () => resolve({ status: res.statusCode, headers: res.headers, body }))
  }).on('error', reject))
}

test('index.html carries the CSP with the script hashes; csp.json itself is not served', async (t) => {
  const get = await serve(t, 'header', {})
  const r = await get('/')
  assert.equal(r.status, 200)
  assert.match(r.headers['content-security-policy'], /script-src 'sha256-abc='/)
  assert.match(r.headers['content-security-policy'], /frame-ancestors 'none'/)
  assert.equal(r.headers['cache-control'], 'no-cache')
  assert.equal((await get('/csp.json')).status, 404)
})

test('config.json comes from the environment', async (t) => {
  const get = await serve(t, 'header', { LOGOUT_URL: 'https://auth.example.org/logout' })
  assert.deepEqual(JSON.parse((await get('/config.json')).body), { auth: 'header', api: './api', logoutUrl: 'https://auth.example.org/logout' })
  assert.deepEqual(appConfig('oidc', { OIDC_ISSUER: 'https://id.example.org', OIDC_CLIENT_ID: 'lw', PUBLIC_URL: 'https://app.example.org/' }).oidc,
    { authority: 'https://id.example.org', clientId: 'lw', redirectUri: 'https://app.example.org/', scope: 'openid profile' })
  assert.deepEqual(appConfig(undefined, {}), { auth: 'none', api: './api' })
  // An optional sign-in: the proxy protects the API alone.
  assert.equal(appConfig('header', { AUTH_OPTIONAL: 'true' }).optional, true)
  assert.equal(appConfig('header', { AUTH_OPTIONAL: 'false' }).optional, undefined)
})

test('no path leads out of the app directory', async (t) => {
  const get = await serve(t, 'none', {})
  assert.notEqual((await get('/../secret.txt')).body, 'no')
  assert.notEqual((await get('/%2e%2e/secret.txt')).body, 'no')
  assert.equal((await get('/%ZZ')).status, 400)
  assert.equal((await get('/missing.png')).status, 404)
})
