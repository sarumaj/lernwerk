// Serving the app: config.json from the environment, the CSP with the build's script hashes,
// no path out of the app directory, the build's compressed copies and the validators (ETag, 304).
import { test } from 'node:test'
import assert from 'node:assert/strict'
import http from 'node:http'
import { mkdir, mkdtemp, rm, utimes, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import zlib from 'node:zlib'
import { appConfig, encodingFor, staticApp } from '../static.mjs'

// A text file of the build with its compressed copies, as the build's precompress step writes them.
const PAGE = Buffer.from(`<!doctype html><script>1</script>${'<p>Lernwerk</p>'.repeat(400)}`)
const COPIES = { br: zlib.brotliCompressSync(PAGE), zstd: zlib.zstdCompressSync(PAGE), gzip: zlib.gzipSync(PAGE) }
const DECODE = { br: zlib.brotliDecompressSync, zstd: zlib.zstdDecompressSync, gzip: zlib.gunzipSync }

async function serve(t, mode, env) {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-app-'))
  dirs.set(t, dir)
  await writeFile(path.join(dir, 'index.html'), '<!doctype html><script>1</script>')
  await writeFile(path.join(dir, 'page.html'), PAGE)
  for (const [name, suffix] of [['br', '.br'], ['zstd', '.zst'], ['gzip', '.gz']]) await writeFile(path.join(dir, `page.html${suffix}`), COPIES[name])
  await writeFile(path.join(dir, 'csp.json'), JSON.stringify({ script: ["'sha256-abc='"] }))
  await writeFile(path.join(dir, 'offline.html'), '<!doctype html><p>offline</p>')
  await writeFile(path.join(dir, '..', 'secret.txt'), 'no')
  const app = staticApp({ dir, mode, env, log: { error() {} } })
  const server = http.createServer(app)
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(async () => { server.close(); await rm(dir, { recursive: true, force: true }); await rm(path.join(dir, '..', 'secret.txt'), { force: true }) })
  const port = server.address().port
  // A raw request, so the path reaches the server as written (fetch would normalise "..") and
  // nothing decodes the body.
  return (p, headers = {}, method = 'GET') => new Promise((resolve, reject) => http.request({ host: '127.0.0.1', port, path: p, headers, method }, (res) => {
    const chunks = []; res.on('data', (c) => chunks.push(c)); res.on('end', () => {
      const raw = Buffer.concat(chunks)
      resolve({ status: res.statusCode, headers: res.headers, body: raw.toString(), raw })
    })
  }).on('error', reject).end())
}
const dirs = new Map()

test('index.html carries the CSP with the script hashes; csp.json itself is not served', async (t) => {
  const get = await serve(t, 'header', {})
  const r = await get('/')
  assert.equal(r.status, 200)
  assert.match(r.headers['content-security-policy'], /script-src 'sha256-abc='/)
  assert.match(r.headers['content-security-policy'], /frame-ancestors 'none'/)
  assert.equal(r.headers['cache-control'], 'no-cache')
  assert.equal((await get('/csp.json')).status, 404)
  assert.equal((await get('/offline.html')).status, 404)
  // Also by other spellings of the path ("//csp.json" is a URL of the host csp.json: the page).
  for (const p of ['//csp.json', '/%2Fcsp.json', '/%2Foffline.html', '/x/../offline.html', '/x/%2e%2e/csp.json']) {
    const r = await get(p)
    assert.ok(!/sha256-abc|offline<\/p>/.test(r.body), p)
  }
})

test('the content-hashed assets are cached for good, the other files for an hour, version.json never unchecked', async (t) => {
  const get = await serve(t, 'none', {})
  await mkdir(path.join(dirs.get(t), 'assets'))
  await writeFile(path.join(dirs.get(t), 'assets', 'index-AbC123.js'), 'export {}')
  await writeFile(path.join(dirs.get(t), 'favicon.svg'), '<svg/>')
  await writeFile(path.join(dirs.get(t), 'version.json'), '{"version":"1.2.3","commit":"abc"}')
  const asset = await get('/assets/index-AbC123.js')
  assert.equal(asset.headers['cache-control'], 'public, max-age=31536000, immutable')
  assert.equal(asset.headers['content-type'], 'text/javascript; charset=utf-8')
  assert.equal((await get('/favicon.svg')).headers['cache-control'], 'public, max-age=3600')
  // Open tabs poll it for a newer build: every read is checked with the server.
  const version = await get('/version.json')
  assert.equal(version.headers['cache-control'], 'no-cache')
  assert.deepEqual(JSON.parse(version.body), { version: '1.2.3', commit: 'abc' })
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

test('the coding is the preferred one the browser accepts', () => {
  const all = ['br', 'zstd', 'gzip']
  assert.equal(encodingFor('gzip, deflate, br, zstd', all), 'br')
  assert.equal(encodingFor('gzip, zstd', all), 'zstd')
  assert.equal(encodingFor('gzip', all), 'gzip')
  assert.equal(encodingFor('br;q=0, gzip;q=0.5', all), 'gzip')
  assert.equal(encodingFor('BR', all), 'br')
  assert.equal(encodingFor('*', all), 'br')
  assert.equal(encodingFor('*;q=0', all), null)
  assert.equal(encodingFor('br;q=0, *', all), 'zstd')
  // The weights decide before the order.
  assert.equal(encodingFor('br;q=0.1, gzip', all), 'gzip')
  assert.equal(encodingFor('br;q=0.5, zstd;q=0.5, gzip;q=0.9', all), 'gzip')
  assert.equal(encodingFor('br;q=0.5, identity', all), null)
  assert.equal(encodingFor('identity', all), null)
  assert.equal(encodingFor('br', ['gzip']), null)
  assert.equal(encodingFor(undefined, all), null)
  assert.equal(encodingFor('br', []), null)
})

test('a text file comes in its compressed copy, with its length and Vary', async (t) => {
  const get = await serve(t, 'none', {})
  for (const [accept, coding] of [['br, gzip', 'br'], ['zstd, gzip', 'zstd'], ['gzip', 'gzip']]) {
    const r = await get('/page.html', { 'Accept-Encoding': accept })
    assert.equal(r.status, 200)
    assert.equal(r.headers['content-encoding'], coding)
    assert.equal(r.headers.vary, 'Accept-Encoding')
    assert.equal(Number(r.headers['content-length']), COPIES[coding].length)
    assert.deepEqual(DECODE[coding](r.raw), PAGE)
    // The page keeps its CSP and its caching in every coding.
    assert.match(r.headers['content-security-policy'], /script-src 'sha256-abc='/)
    assert.equal(r.headers['cache-control'], 'no-cache')
  }
  const plain = await get('/page.html')
  assert.equal(plain.headers['content-encoding'], undefined)
  assert.equal(plain.headers.vary, 'Accept-Encoding')
  assert.deepEqual(plain.raw, PAGE)
  // A HEAD gives the length of what a GET would send.
  const head = await get('/page.html', { 'Accept-Encoding': 'br' }, 'HEAD')
  assert.equal(Number(head.headers['content-length']), COPIES.br.length)
  assert.equal(head.raw.length, 0)
  // A file without copies has no Vary.
  assert.equal((await get('/', { 'Accept-Encoding': 'br' })).headers.vary, undefined)
})

test('a copy older than its file is not sent', async (t) => {
  const get = await serve(t, 'none', {})
  const old = new Date(Date.now() - 60_000)
  await utimes(path.join(dirs.get(t), 'page.html.br'), old, old)
  const r = await get('/page.html', { 'Accept-Encoding': 'br, gzip' })
  assert.equal(r.headers['content-encoding'], 'gzip')
})

test('a strong ETag per representation and Last-Modified; a current copy gets 304', async (t) => {
  const get = await serve(t, 'header', {})
  const plain = await get('/page.html')
  const br = await get('/page.html', { 'Accept-Encoding': 'br' })
  assert.match(plain.headers.etag, /^"[\w-]{32}"$/)
  assert.match(br.headers.etag, /^"[\w-]{32}"$/)
  assert.notEqual(br.headers.etag, plain.headers.etag)
  assert.ok(plain.headers['last-modified'])
  const again = await get('/page.html', { 'Accept-Encoding': 'br', 'If-None-Match': br.headers.etag })
  assert.equal(again.status, 304)
  assert.equal(again.raw.length, 0)
  assert.equal(again.headers.etag, br.headers.etag)
  assert.match(again.headers['content-security-policy'], /script-src 'sha256-abc='/)
  assert.equal(again.headers['cache-control'], 'no-cache')
  assert.equal(again.headers.vary, 'Accept-Encoding')
  // A list, a weak form, and a validator of another representation.
  assert.equal((await get('/page.html', { 'If-None-Match': `"x", W/${plain.headers.etag}` })).status, 304)
  assert.equal((await get('/page.html', { 'Accept-Encoding': 'gzip', 'If-None-Match': br.headers.etag })).status, 200)
  // If-Modified-Since only without If-None-Match.
  assert.equal((await get('/page.html', { 'If-Modified-Since': plain.headers['last-modified'] })).status, 304)
  assert.equal((await get('/page.html', { 'If-Modified-Since': new Date(0).toUTCString() })).status, 200)
  assert.equal((await get('/page.html', { 'If-None-Match': '"x"', 'If-Modified-Since': plain.headers['last-modified'] })).status, 200)
  // A date that is not an HTTP date is ignored.
  assert.equal((await get('/page.html', { 'If-Modified-Since': '2099-01-01' })).status, 200)
  // If-Match and If-Unmodified-Since come first.
  assert.equal((await get('/page.html', { 'If-Match': '"x"', 'If-None-Match': plain.headers.etag })).status, 412)
  assert.equal((await get('/page.html', { 'If-Match': plain.headers.etag })).status, 200)
  assert.equal((await get('/page.html', { 'If-Unmodified-Since': new Date(0).toUTCString() })).status, 412)
})

test('a changed file gets a new ETag', async (t) => {
  const get = await serve(t, 'none', {})
  const before = (await get('/')).headers.etag
  const later = new Date(Date.now() + 5_000)
  await writeFile(path.join(dirs.get(t), 'index.html'), '<!doctype html><script>2</script>')
  await utimes(path.join(dirs.get(t), 'index.html'), later, later)
  const after = await get('/', { 'If-None-Match': before })
  assert.equal(after.status, 200)
  assert.notEqual(after.headers.etag, before)
  assert.equal(after.body, '<!doctype html><script>2</script>')
})
