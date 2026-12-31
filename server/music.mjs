// The optional background music: the tracks of content/music (tracks.json and one Opus/WebM and
// one AAC/M4A file per track), streamed to the app on request. Not part of the single-file bundle:
// the app asks for tracks.json when its music control is first shown and for a track only after
// the learner pressed play. Without the folder (or tracks.json) every path answers 404 and the
// app hides its control.
//
//   GET /music/tracks.json            the list (no-cache: a new image may bring other tracks)
//   GET /music/<id>.webm | <id>.m4a   a track listed there, with Range requests and caching
//
// Nothing else under /music/ is served: no listing, no file that tracks.json does not name.
import { createReadStream } from 'node:fs'
import { lstat, readFile } from 'node:fs/promises'
import path from 'node:path'

const TYPES = { '.webm': 'audio/webm', '.m4a': 'audio/mp4' }
const NAME = /^\/music\/([a-z0-9][a-z0-9-]{0,99})(\.webm|\.m4a)$/
// The app asks for /music/<id>.webm?v=<hash of the file> (tracks.json): such a URL never changes
// its content, so it is cached for good; without v the browser asks again (ETag).
const VERSIONED = 'public, max-age=31536000, immutable'
const UNVERSIONED = 'no-cache'

/** The ids of the tracks in a parsed tracks.json; throws if it is not a list of tracks. */
export function trackIds(list) {
  if (!Array.isArray(list?.tracks)) throw new Error('tracks.json: no list of tracks')
  return new Set(list.tracks.map((x) => {
    if (typeof x?.id !== 'string' || !/^[a-z0-9][a-z0-9-]{0,99}$/.test(x.id)) throw new Error(`tracks.json: not a track id: ${x?.id}`)
    return x.id
  }))
}

/**
 * The byte range a Range header asks for in a file of size bytes: { start, end } (inclusive), null
 * for the whole file (no header, another unit, a malformed one, or several ranges, which may be
 * answered whole), or 'unsatisfiable'.
 */
export function byteRange(header, size) {
  if (!header) return null
  const m = /^bytes=(\d*)-(\d*)$/i.exec(header.trim())
  // Not one well-formed byte range: ignored, as RFC 9110 allows, and the whole file is sent.
  if (!m || (m[1] === '' && m[2] === '')) return null
  const [, a, b] = m
  if (a === '') {                                  // the last b bytes
    const n = Number(b)
    if (n === 0 || size === 0) return 'unsatisfiable'
    return { start: Math.max(0, size - n), end: size - 1 }
  }
  const start = Number(a), end = b === '' ? size - 1 : Math.min(Number(b), size - 1)
  if (start >= size || end < start) return 'unsatisfiable'
  return { start, end }
}

/** Whether an If-None-Match header names the ETag (a list, weak validators, or *). */
export function matches(header, etag) {
  if (!header) return false
  return header.split(',').map((x) => x.trim().replace(/^W\//, '')).some((x) => x === '*' || x === etag)
}

/**
 * The request handler for /music/*; returns false for other paths. dir: the music folder. The list
 * is read once, at the first request, so a missing folder costs one failed read.
 */
export function musicFiles({ dir, log = console }) {
  const root = path.resolve(dir)
  let loaded = null
  const tracks = () => (loaded ??= readFile(path.join(root, 'tracks.json'), 'utf8').then((text) => ({ text, ids: trackIds(JSON.parse(text)) }), (err) => {
    if (err.code !== 'ENOENT') log.error(`music: ${err.message}`)
    return null
  }))
  return async function music(req, res) {
    let name, url
    try { url = new URL(req.url, 'http://x'); name = decodeURIComponent(url.pathname) } catch { return false }
    if (name !== '/music' && !name.startsWith('/music/')) return false
    const headers = { 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer' }
    if (req.method !== 'GET' && req.method !== 'HEAD') { res.writeHead(405, { ...headers, Allow: 'GET, HEAD' }).end(); return true }
    const list = await tracks()
    const notFound = () => { res.writeHead(404, { ...headers, 'Cache-Control': 'no-store' }).end(); return true }
    if (!list) return notFound()
    if (name === '/music/tracks.json') {
      const body = Buffer.from(list.text)
      res.writeHead(200, { ...headers, 'Content-Type': 'application/json', 'Cache-Control': 'no-cache', 'Content-Length': body.length })
      res.end(req.method === 'HEAD' ? undefined : body)
      return true
    }
    const m = NAME.exec(name)
    if (!m || !list.ids.has(m[1])) return notFound()
    return sendFile(req, res, path.join(root, m[1] + m[2]), { ...headers, 'Content-Type': TYPES[m[2]], 'Cache-Control': url.searchParams.has('v') ? VERSIONED : UNVERSIONED }, log)
  }
}

/**
 * Sends a media file: an ETag, 304 for a matching If-None-Match, Range requests (206, 416), HEAD.
 * headers: those of the answer (type and caching included). A symbolic link, a folder or a missing
 * file is a 404. Resolves to true once answered.
 */
export async function sendFile(req, res, file, headers, log = console) {
  let info
  // lstat: a symbolic link in the folder (to a file elsewhere) is not followed.
  try { info = await lstat(file) } catch { info = null }
  if (!info?.isFile()) { res.writeHead(404, { 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer', 'Cache-Control': 'no-store' }).end(); return true }
  const etag = `"${info.size.toString(16)}-${Math.floor(info.mtimeMs).toString(16)}"`
  headers = { ...headers, 'Accept-Ranges': 'bytes', ETag: etag, 'Last-Modified': info.mtime.toUTCString() }
  if (matches(req.headers['if-none-match'], etag)) { res.writeHead(304, headers).end(); return true }
  // Range only for GET; with If-Range naming another validator the file changed and comes whole.
  const ifRange = req.headers['if-range']
  const range = req.method !== 'GET' || (ifRange && ifRange !== etag) ? null : byteRange(req.headers.range, info.size)
  if (range === 'unsatisfiable') { res.writeHead(416, { ...headers, 'Content-Range': `bytes */${info.size}` }).end(); return true }
  const { start, end } = range || { start: 0, end: info.size - 1 }
  if (range) headers['Content-Range'] = `bytes ${start}-${end}/${info.size}`
  res.writeHead(range ? 206 : 200, { ...headers, 'Content-Length': info.size === 0 ? 0 : end - start + 1 })
  if (req.method === 'HEAD' || info.size === 0) { res.end(); return true }
  const stream = createReadStream(file, { start, end })
  stream.on('error', (err) => { log.error(`media: ${err.message}`); res.destroy() })
  res.on('close', () => stream.destroy())
  stream.pipe(res)
  return true
}
