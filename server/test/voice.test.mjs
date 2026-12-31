// Mito's voice files (voice.mjs): only the lines lines.json names, cached for good, Range
// requests (sendFile, shared with the music), no listing, no symbolic links, nothing without a
// voice folder.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import http from 'node:http'
import { mkdtemp, mkdir, rm, symlink, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { voiceFiles } from '../voice.mjs'

const AUDIO = Buffer.from(Array.from({ length: 300 }, (_, i) => i % 256))
const LINE = 'de/0123456789abcdef'

/** A server with voice.mjs alone in front of a 418, over a temporary folder; returns get(path, headers, method). */
async function serve(t, { files = true } = {}) {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-voice-'))
  if (files) {
    await mkdir(path.join(dir, 'files', 'de'), { recursive: true })
    await writeFile(path.join(dir, 'lines.json'), JSON.stringify({ [LINE]: { text: 'Hallo.', envelope: '09' }, 'de/fedcba9876543210': { text: 'Link.', envelope: '' }, 'en/0123456789abcdef': { text: 'Linked folder.', envelope: '' } }))
    await writeFile(path.join(dir, 'files', `${LINE}.webm`), AUDIO)
    await writeFile(path.join(dir, 'files', `${LINE}.m4a`), AUDIO.subarray(0, 10))
    await writeFile(path.join(dir, 'files', 'de', 'aaaaaaaaaaaaaaaa.webm'), AUDIO)
    await writeFile(path.join(dir, 'outside.webm'), 'secret')
    await symlink(path.join(dir, 'outside.webm'), path.join(dir, 'files', 'de', 'fedcba9876543210.webm'))
    // A language folder that is a link to a folder outside, holding a listed name.
    await mkdir(path.join(dir, 'elsewhere'))
    await writeFile(path.join(dir, 'elsewhere', '0123456789abcdef.webm'), 'secret')
    await symlink(path.join(dir, 'elsewhere'), path.join(dir, 'files', 'en'))
  }
  const voice = voiceFiles({ dir, log: { error() {} } })
  const server = http.createServer(async (req, res) => { if (!(await voice(req, res))) res.writeHead(418).end() })
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(async () => { server.close(); await rm(dir, { recursive: true, force: true }) })
  const port = server.address().port
  return (p, headers = {}, method = 'GET') => new Promise((resolve, reject) => http.request({ host: '127.0.0.1', port, path: p, headers, method }, (res) => {
    const chunks = []; res.on('data', (c) => chunks.push(c)); res.on('end', () => resolve({ status: res.statusCode, headers: res.headers, body: Buffer.concat(chunks) }))
  }).on('error', reject).end())
}

test('a listed line is served with its type, cached for good, with Range requests', async (t) => {
  const get = await serve(t)
  const r = await get(`/voice/${LINE}.webm`)
  assert.equal(r.status, 200)
  assert.equal(r.headers['content-type'], 'audio/webm')
  assert.equal(r.headers['cache-control'], 'public, max-age=31536000, immutable')
  assert.equal(r.headers['x-content-type-options'], 'nosniff')
  assert.deepEqual(r.body, AUDIO)
  assert.equal((await get(`/voice/${LINE}.m4a`)).headers['content-type'], 'audio/mp4')
  const part = await get(`/voice/${LINE}.webm`, { Range: 'bytes=0-1' })
  assert.equal(part.status, 206)
  assert.equal(part.headers['content-range'], 'bytes 0-1/300')
  assert.equal((await get(`/voice/${LINE}.webm`, { 'If-None-Match': r.headers.etag })).status, 304)
  assert.equal((await get(`/voice/${LINE}.webm`, {}, 'HEAD')).body.length, 0)
})

test('nothing else: unlisted, linked, other names, listing, lines.json, other methods', async (t) => {
  const get = await serve(t)
  for (const p of ['/voice/de/aaaaaaaaaaaaaaaa.webm', '/voice/de/fedcba9876543210.webm', '/voice/de/0123456789ABCDEF.webm', `/voice/${LINE}.wav`,
    '/voice/', '/voice', '/voice/lines.json', '/voice/de/', '/voice/en/0123456789abcdef.webm']) {
    assert.equal((await get(p)).status, 404, p)
  }
  // Dot segments leave /voice/ before it is looked at: never this handler's file.
  for (const p of [`/voice/../files/${LINE}.webm`, '/voice/%2e%2e/outside.webm']) assert.equal((await get(p)).status, 418, p)
  assert.equal((await get(`/voice/${LINE}.webm`, {}, 'POST')).status, 405)
  assert.equal((await get('/voices/x')).status, 418, 'other paths are left to the next handler')
})

test('a damaged lines.json serves nothing and keeps the server up', async (t) => {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-voice-'))
  t.after(() => rm(dir, { recursive: true, force: true }))
  await writeFile(path.join(dir, 'lines.json'), '[not json')
  const errors = []
  const voice = voiceFiles({ dir, log: { error: (m) => errors.push(m) } })
  const res = { status: 0, writeHead(s) { this.status = s; return this }, end() { return this } }
  assert.equal(await voice({ url: `/voice/${LINE}.webm`, method: 'GET', headers: {} }, res), true)
  assert.equal(res.status, 404)
  assert.equal(errors.length, 1)
})

test('without a voice folder every path is a 404', async (t) => {
  const get = await serve(t, { files: false })
  assert.equal((await get(`/voice/${LINE}.webm`)).status, 404)
})
