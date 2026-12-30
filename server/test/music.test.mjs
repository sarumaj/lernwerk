// The background music's files (music.mjs): only the tracks tracks.json names, Range requests,
// caching, no listing, and nothing at all without a music folder.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import http from 'node:http'
import { mkdtemp, mkdir, rm, symlink, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { byteRange, matches, musicFiles, trackIds } from '../music.mjs'

const AUDIO = Buffer.from(Array.from({ length: 1000 }, (_, i) => i % 256))

/** A server with music.mjs alone in front of a 404, over a temporary folder; returns get(path, headers). */
async function serve(t, { files = true } = {}) {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-music-'))
  if (files) {
    await writeFile(path.join(dir, 'tracks.json'), JSON.stringify({ tracks: [{ id: 'calm-one' }, { id: 'linked' }] }))
    await writeFile(path.join(dir, '..', 'outside.webm'), 'secret')
    await symlink(path.join(dir, '..', 'outside.webm'), path.join(dir, 'linked.webm'))
    await writeFile(path.join(dir, 'calm-one.webm'), AUDIO)
    await writeFile(path.join(dir, 'calm-one.m4a'), AUDIO.subarray(0, 10))
    await writeFile(path.join(dir, 'unlisted.webm'), AUDIO)
    await writeFile(path.join(dir, 'CREDITS.md'), '# Credits')
    await mkdir(path.join(dir, 'sub'))
  }
  const music = musicFiles({ dir, log: { error() {} } })
  const server = http.createServer(async (req, res) => { if (!(await music(req, res))) res.writeHead(418).end() })
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(async () => { server.close(); await rm(dir, { recursive: true, force: true }); await rm(path.join(dir, '..', 'outside.webm'), { force: true }) })
  const port = server.address().port
  return (p, headers = {}, method = 'GET') => new Promise((resolve, reject) => http.request({ host: '127.0.0.1', port, path: p, headers, method }, (res) => {
    const chunks = []; res.on('data', (c) => chunks.push(c)); res.on('end', () => resolve({ status: res.statusCode, headers: res.headers, body: Buffer.concat(chunks) }))
  }).on('error', reject).end())
}

test('tracks.json is served uncached; a listed track whole, with its type, ETag and a week of caching', async (t) => {
  const get = await serve(t)
  const list = await get('/music/tracks.json')
  assert.equal(list.status, 200)
  assert.equal(list.headers['cache-control'], 'no-cache')
  assert.equal(JSON.parse(list.body).tracks[0].id, 'calm-one')
  const r = await get('/music/calm-one.webm')
  assert.equal(r.status, 200)
  assert.equal(r.headers['content-type'], 'audio/webm')
  assert.equal(r.headers['accept-ranges'], 'bytes')
  assert.equal(r.headers['cache-control'], 'no-cache')
  assert.equal((await get('/music/calm-one.webm?v=0123abcd')).headers['cache-control'], 'public, max-age=31536000, immutable')
  assert.equal(r.headers['x-content-type-options'], 'nosniff')
  assert.equal(r.headers['content-length'], '1000')
  assert.deepEqual(r.body, AUDIO)
  assert.ok(r.headers.etag)
  assert.equal((await get('/music/calm-one.webm', { 'If-None-Match': r.headers.etag })).status, 304)
  assert.equal((await get('/music/calm-one.webm', { 'If-None-Match': `"x", W/${r.headers.etag}` })).status, 304)
  assert.equal((await get('/music/calm-one.webm', { 'If-None-Match': '"other"' })).status, 200)
  assert.equal((await get('/music/calm-one.m4a')).headers['content-type'], 'audio/mp4')
})

test('Range requests get 206 with the bytes asked for, 416 past the end', async (t) => {
  const get = await serve(t)
  const part = await get('/music/calm-one.webm', { Range: 'bytes=100-199' })
  assert.equal(part.status, 206)
  assert.equal(part.headers['content-range'], 'bytes 100-199/1000')
  assert.equal(part.headers['content-length'], '100')
  assert.deepEqual(part.body, AUDIO.subarray(100, 200))
  const open = await get('/music/calm-one.webm', { Range: 'bytes=990-' })
  assert.equal(open.headers['content-range'], 'bytes 990-999/1000')
  assert.deepEqual(open.body, AUDIO.subarray(990))
  const tail = await get('/music/calm-one.webm', { Range: 'bytes=-5' })
  assert.deepEqual(tail.body, AUDIO.subarray(995))
  const past = await get('/music/calm-one.webm', { Range: 'bytes=1000-' })
  assert.equal(past.status, 416)
  assert.equal(past.headers['content-range'], 'bytes */1000')
  // A changed file (another ETag in If-Range) comes whole.
  assert.equal((await get('/music/calm-one.webm', { Range: 'bytes=0-9', 'If-Range': '"other"' })).status, 200)
  assert.equal((await get('/music/calm-one.webm', { Range: 'Bytes=0-9' })).status, 206)
  // HEAD ignores Range (it is defined for GET) and tells the whole size.
  const head = await get('/music/calm-one.webm', { Range: 'bytes=0-9' }, 'HEAD')
  assert.equal(head.status, 200)
  assert.equal(head.headers['content-length'], '1000')
  assert.equal(head.body.length, 0)
})

test('unknown files, unlisted tracks, other files of the folder and listings answer 404', async (t) => {
  const get = await serve(t)
  for (const p of ['/music/', '/music', '/music/sub', '/music/sub/', '/music/unlisted.webm', '/music/CREDITS.md', '/music/calm-one.mp3',
    '/music/missing.webm', '/music/linked.webm', '/music/Calm-One.webm']) {
    assert.equal((await get(p)).status, 404, p)
  }
  assert.equal((await get('/music/calm-one.webm', {}, 'PUT')).status, 405)
  assert.equal((await get('/index.html')).status, 418, 'other paths are left to the next handler')
  assert.equal((await get('/musical')).status, 418)
})

test('without a music folder every music path answers 404', async (t) => {
  const get = await serve(t, { files: false })
  assert.equal((await get('/music/tracks.json')).status, 404)
  assert.equal((await get('/music/calm-one.webm')).status, 404)
})

test('byteRange reads one range and ignores what it cannot use', () => {
  assert.equal(byteRange(undefined, 10), null)
  assert.deepEqual(byteRange('bytes=0-0', 10), { start: 0, end: 0 })
  assert.deepEqual(byteRange('bytes=5-50', 10), { start: 5, end: 9 })
  assert.deepEqual(byteRange('bytes=-50', 10), { start: 0, end: 9 })
  assert.equal(byteRange('bytes=0-1,4-5', 10), null)
  assert.equal(byteRange('items=0-1', 10), null)
  assert.equal(byteRange('bytes=-', 10), null)
  assert.equal(byteRange('bytes=5-4', 10), 'unsatisfiable')
  assert.equal(byteRange('bytes=-0', 10), 'unsatisfiable')
})

test('If-None-Match takes lists, weak validators and *', () => {
  assert.equal(matches(undefined, '"a"'), false)
  assert.equal(matches('"a"', '"a"'), true)
  assert.equal(matches('"b", W/"a"', '"a"'), true)
  assert.equal(matches('*', '"a"'), true)
  assert.equal(matches('"b"', '"a"'), false)
})

test('trackIds refuses a list that is not one', () => {
  assert.deepEqual([...trackIds({ tracks: [{ id: 'a' }, { id: 'b-2' }] })], ['a', 'b-2'])
  assert.throws(() => trackIds({}))
  assert.throws(() => trackIds({ tracks: [{ id: '../x' }] }))
})
