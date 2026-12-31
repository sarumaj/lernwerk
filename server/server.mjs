// Lernwerk's server: the built app (dist/app, with config.json from the environment and a
// Content-Security-Policy) and the API for progress per person and course, kept in step across
// devices by revisions. One process, one origin.
//
//   AUTH_MODE=header TRUSTED_PROXY=10.0.0.5 AUTH_PROXY_SECRET=… node server/server.mjs
//
// Environment: AUTH_MODE (header | oidc | none), COURSES (optional: some of the built courses' ids,
// comma-separated; default all of courses.json), PORT (8080),
// DATA_DIR (data/ next to this file), APP_DIR (dist/app of the repository); for header mode
// TRUSTED_PROXY, AUTH_PROXY_SECRET (or AUTH_PROXY_SECRET_FILE), AUTH_PROXY_SECRET_HEADER,
// AUTH_HEADER_USER, AUTH_HEADER_NAME, AUTH_HEADER_GROUPS, LOGOUT_URL, AUTH_OPTIONAL (true: the
// proxy lets everyone see the app and signs in /api/ alone, so visitors learn as guests); for OIDC
// OIDC_ISSUER, OIDC_AUDIENCE, OIDC_CLIENT_ID, PUBLIC_URL (the app's URL, the redirect URI),
// OIDC_SCOPE, OIDC_GROUPS_CLAIM; COURSE_PACKS_DIR (content/packs: the protected courses' encrypted
// packs) and COURSE_PACKS_KEY or COURSE_PACKS_KEY_FILE (the server's age identity; without one the
// public courses alone are served); ADMIN_GROUP (`admins`; members may read everyone's progress and
// delete data); CORS_ORIGIN only if the app is served from another origin (not recommended);
// MUSIC_DIR (content/music: the background music, server/music.mjs; without it the app hides its
// music control); VOICE_DIR (content/voice: Mito's spoken lines, server/voice.mjs; without it the
// app speaks them with the browser's speech).
//
//   GET    /api/me                              the signed-in person { id, name, admin }
//   GET    /api/login                           back to the app (../), once the proxy signed the person in
//   DELETE /api/me                              delete all of one's data
//   GET    /api/courses                         the protected courses the person may see (list)
//   GET    /api/courses/<id>                    one of them, built (404 for anyone else)
//   GET    /api/courses/<id>/files/<path>       its study sheets (PDF)
//   GET    /api/offline                         the offline file: the app with the person's courses
//   GET    /api/progress/<course>               { rev, state } (404: nothing stored)
//   PUT    /api/progress/<course>  { rev, state }  stores if rev is current, else 409 with the current copy
//   DELETE /api/progress/<course>
//   GET    /api/admin/people                    everyone with stored data (admin)
//   GET    /api/admin/people/<id>/progress/<course>   read only (admin)
//   PUT    /api/admin/people/<id>/progress/<course>  { mode, base, state }  restore from a backup (admin):
//          mode merge (taken into the stored copy) or replace (a new epoch: wins on every device);
//          base is the revision the admin's preview saw, else 409 "changed" (nothing newer is dropped)
//   DELETE /api/admin/people/<id>               delete a person's data (admin)
//   GET    /api/shares                          the person's share links (admin: everyone's), never their codes
//   POST   /api/shares  { course, module, days }   a share link of a protected course they may see, or of one
//          module (subject) of it, for 1 to 90 days; the answer holds the code, the only time it is given
//   DELETE /api/shares/<id>                     revoke one (its creator or an admin)
//   GET    /s/<code>, /s/course, /s/files/<path>, /s/leave   the visitor's side of a share link (shares.mjs),
//          outside /api/ and without an account
//   GET    /healthz
//   GET    /music/tracks.json, /music/<id>.webm|.m4a   the background music (music.mjs)
//   GET    /voice/<lang>/<name>.webm|.m4a             Mito's spoken lines (voice.mjs)
// Progress requests carry X-Lernwerk-Profile, the id the client loaded its copy for; a different
// signed-in person (another account in the same browser) gets 409 "user changed".
import { readFileSync } from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { AuthError, fromEnv } from './auth.mjs'
import { musicFiles } from './music.mjs'
import { voiceFiles } from './voice.mjs'
import { loadPacks, mayRead, packKey, served, summary } from './packs.mjs'
import { checkRequest, cookieCode, CODE, creatorMayRead, dropSharesOf, noteAccess, limitKey, endedPage, listed, live, lookup, MAX_ACTIVE, newShare, scopedCourse, scopedFiles, shareCookie, shareStore, validId } from './shares.mjs'
import { storage } from './storage.mjs'
import { staticApp } from './static.mjs'
import { normalize, storable, takeIn } from '../app/src/progress.js'

const MAX_BYTES = 1_000_000
const COURSE = /^[a-z0-9][a-z0-9-]{0,39}$/

/** Requests per minute and key (person, or address before authentication). */
function limiter(perMinute) {
  let window = 0, counts = new Map()
  return (key) => {
    const now = Math.floor(Date.now() / 60_000)
    if (now !== window) { window = now; counts = new Map() }
    const n = (counts.get(key) || 0) + 1
    counts.set(key, n)
    return n <= perMinute
  }
}

/** Builds the request handler for /api/* and /healthz; returns false for other paths (served elsewhere). */
export function createApi({ auth, store, courses, packs = new Map(), shares = null, appDir = '', corsOrigin = '', log = console }) {
  const perPerson = limiter(600), perAddress = limiter(120)
  const visitor = shareLinks({ auth, packs, shares, log })
  return async function api(req, res) {
    auth?.scrub?.(req)
    const url = new URL(req.url, 'http://x')
    if (url.pathname.startsWith('/s/')) return visitor(req, res, url)
    const cors = corsOrigin ? { 'Access-Control-Allow-Origin': corsOrigin, 'Access-Control-Allow-Headers': 'Authorization, Content-Type, X-Lernwerk-Profile', 'Access-Control-Allow-Methods': 'GET, PUT, DELETE', Vary: 'Origin' } : {}
    const send = (code, body) => {
      const headers = { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', ...cors }
      res.writeHead(code, headers)
      res.end(body === undefined ? '' : JSON.stringify(body))
      return true
    }
    if (url.pathname === '/healthz') return send(200, { ok: true, auth: auth ? auth.mode : 'none', ready: auth ? await auth.ready() : true })
    if (!url.pathname.startsWith('/api/')) return false
    try {
      if (req.method === 'OPTIONS' && corsOrigin) return send(204)
      if (!auth) return send(404, { error: 'no accounts configured' })
      let person
      try { person = await auth.person(req) } catch (err) {
        if (!(err instanceof AuthError)) throw err
        if (!perAddress(req.socket.remoteAddress)) return send(429, { error: 'too many requests' })
        return send(err.status, { error: err.message })
      }
      if (!perPerson(person.key)) return send(429, { error: 'too many requests' })
      if (shares) await noteAccess(shares, person)
      const parts = url.pathname.split('/').slice(2)      // after /api/
      const at = (method, ...pattern) => req.method === method && parts.length === pattern.length && pattern.every((p, i) => p === '*' || p === parts[i])
      // A course progress may be stored for: a public one of the build, or a protected one the
      // person may see (admins: every one).
      const courseOk = (c) => COURSE.test(c) && (courses.includes(c) || (packs.has(c) && mayRead(packs.get(c).visibility, person)))
      const visible = [...packs.values()].filter((p) => mayRead(p.visibility, person))

      if (at('GET', 'me')) return send(200, { id: person.id, name: person.name, admin: person.admin })
      // The app's sign-in link: the proxy signs the person in on the way here (an API path, which it
      // always protects), then they go back to the app, which now finds them at /api/me.
      if (at('GET', 'login')) { res.writeHead(302, { Location: '../', 'Cache-Control': 'no-store' }).end(); return true }
      // Everything else acts for the person the page was loaded for; a tab left open while the
      // proxy's session changed to someone else must not read, write or delete their data.
      const claimed = req.headers['x-lernwerk-profile']
      if (!claimed) return send(400, { error: 'X-Lernwerk-Profile missing' })
      if (claimed !== person.id) return send(409, { error: 'user changed' })
      // A protected course is answered only to whom may see it; to everyone else it does not exist.
      if (parts[0] === 'courses' && req.method === 'GET') {
        const pack = parts[1] && packs.get(parts[1])
        if (parts.length === 1) return send(200, visible.map(summary))
        if (!pack || !mayRead(pack.visibility, person)) return send(404, { error: 'unknown course' })
        if (parts.length === 2) return send(200, served(pack))
        const name = parts.slice(3).join('/')
        if (parts[2] === 'files' && Object.hasOwn(pack.files, name)) {
          const body = Buffer.from(pack.files[name], 'base64')
          res.writeHead(200, { 'Content-Type': 'application/pdf', 'Content-Length': body.length, 'Cache-Control': 'private, no-store', 'X-Content-Type-Options': 'nosniff', ...cors })
          res.end(body)
          return true
        }
        return send(404, { error: 'unknown file' })
      }
      if (at('GET', 'offline')) return offline(res, appDir, person, visible, log, cors)
      if (at('DELETE', 'me')) {
        await store.removePerson(person.key)
        // Their shares go too: they name the person, and nobody is left to revoke them.
        if (shares) await dropSharesOf(shares, person.key)
        return send(200, { ok: true })
      }

      if (parts[0] === 'shares') {
        if (!shares) return send(404, { error: 'unknown path' })
        const all = await shares.all()
        // A person sees their own shares; an admin everyone's.
        const theirs = (s) => person.admin || s.creator === person.key
        if (at('GET', 'shares')) return send(200, all.filter(theirs).sort((a, b) => b.created - a.created).map((s) => ({ ...listed(s, person.admin), mine: s.creator === person.key })))
        if (at('POST', 'shares')) {
          const body = await readBody(req)
          if (body === 'too large') return send(413, { error: 'too large' })
          const ask = checkRequest(body, packs, person, mayRead)
          if (ask.error) return send(ask.status, { error: ask.error })
          const { code, share } = newShare(ask, person)
          const made = await shares.change((list) => {
            if (list.filter((s) => s.creator === person.key && live(s)).length >= MAX_ACTIVE) return false
            list.push(share)
            return true
          })
          if (!made) return send(429, { error: `at most ${MAX_ACTIVE} active shares` })
          log.info(`share: ${person.id} created share ${share.id} of ${share.course}${share.module ? ` (module ${share.module})` : ''}, until ${new Date(share.expires).toISOString()}`)
          return send(201, { ...listed(share, false), mine: true, code, link: `s/${code}` })
        }
        if (at('DELETE', 'shares', '*')) {
          const id = parts[1]
          const done = validId(id) && await shares.change((list) => {
            const s = list.find((x) => x.id === id && theirs(x))
            if (!s) return false
            s.revoked ||= Date.now()
            return true
          })
          if (!done) return send(404, { error: 'unknown share' })
          log.info(`share: ${person.id} revoked share ${id}`)
          return send(200, { ok: true })
        }
        return send(405, { error: 'method not allowed' })
      }

      if (parts[0] === 'progress' && parts.length === 2) {
        if (!courseOk(parts[1])) return send(404, { error: 'unknown course' })
        if (req.method === 'GET') {
          const doc = await store.get(person.key, parts[1])
          if (doc && doc.state === null) return send(200, { rev: doc.rev, state: null, deleted: true })
          return doc ? send(200, { rev: doc.rev, state: doc.state }) : send(404, { error: 'no progress stored' })
        }
        if (req.method === 'PUT') {
          const body = await readBody(req)
          if (body === 'too large') return send(413, { error: 'too large' })
          const state = normalize(body?.state)
          if (!Number.isInteger(body?.rev) || !state) return send(400, { error: 'not a progress document' })
          // A reset marker from the future would beat every later reset; allow a day of clock skew.
          if (state.epoch > Date.now() + 864e5) return send(400, { error: 'epoch in the future' })
          const result = await store.put(person.key, parts[1], body.rev, state, person)
          if (result.conflict) return send(409, { error: 'conflict', rev: result.conflict.rev, state: result.conflict.state })
          return send(200, { rev: result.rev })
        }
        if (req.method === 'DELETE') { await store.remove(person.key, parts[1]); return send(200, { ok: true }) }
        return send(405, { error: 'method not allowed' })
      }

      if (parts[0] === 'admin') {
        if (!person.admin) return send(403, { error: 'admins only' })
        const people = await store.people()
        if (at('GET', 'admin', 'people')) return send(200, people.map(({ key, ...p }) => p))
        const who = people.find((p) => p.id === parts[2])
        if (!who) return send(404, { error: 'unknown person' })
        if (at('DELETE', 'admin', 'people', '*')) {
          await store.removePerson(who.key)
          if (shares) await dropSharesOf(shares, who.key)
          return send(200, { ok: true })
        }
        if (at('GET', 'admin', 'people', '*', 'progress', '*')) {
          if (!courseOk(parts[4])) return send(404, { error: 'unknown course' })
          const doc = await store.get(who.key, parts[4])
          return doc?.state ? send(200, { rev: doc.rev, state: doc.state }) : send(404, { error: 'no progress stored', rev: doc?.rev || 0 })
        }
        if (at('PUT', 'admin', 'people', '*', 'progress', '*')) {
          const course = parts[4]
          if (!courseOk(course)) return send(404, { error: 'unknown course' })
          const body = await readBody(req)
          if (body === 'too large') return send(413, { error: 'too large' })
          const state = normalize(body?.state)
          if (!['merge', 'replace'].includes(body?.mode) || !Number.isInteger(body?.base) || !state) return send(400, { error: 'not a restore' })
          const doc = await store.get(who.key, course)
          const rev = doc?.rev || 0
          // Written since the admin's preview: refused, so nothing newer is dropped unseen.
          if (body.base !== rev) return send(409, { error: 'changed', rev })
          const now = Date.now()
          // A replacement's epoch beats the stored one's, even one a device set ahead of the clock,
          // so no device brings the old copy back.
          const next = body.mode === 'replace' ? { ...state, epoch: Math.max(now, (doc?.state?.epoch || 0) + 1), updated: now }
            : doc?.state ? { ...takeIn(doc.state, state), updated: now } : state
          // The merge of two valid copies can exceed what a document may hold.
          if (!storable(next)) return send(422, { error: 'result too large' })
          const result = await store.put(who.key, course, rev, next)
          if (result.conflict) return send(409, { error: 'changed', rev: result.conflict.rev })
          log.info(`restore: admin ${person.id} ${body.mode === 'replace' ? 'replaced' : 'merged into'} the progress of ${who.id} in ${course} (revision ${rev} -> ${result.rev})`)
          return send(200, { rev: result.rev })
        }
      }
      return send(404, { error: 'unknown path' })
    } catch (err) {
      log.error('request failed:', err)
      return res.headersSent ? true : send(500, { error: 'internal error' })
    }
  }
}

/**
 * The visitor's side of the share links (shares.mjs): no account, no /api/. Code lookups are
 * limited per address; an unknown, expired or revoked code gets the same answer.
 */
function shareLinks({ auth, packs, shares, log }) {
  const perAddress = limiter(30), overall = limiter(600)
  const address = (req) => auth?.address?.(req) || req.socket.remoteAddress || ''
  return async function visitor(req, res, url) {
    const secure = Boolean(req.socket.encrypted) || req.headers['x-forwarded-proto'] === 'https'
    const base = { 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer' }
    const json = (code, body, extra = {}) => { res.writeHead(code, { ...base, 'Content-Type': 'application/json', ...extra }).end(JSON.stringify(body)); return true }
    const ended = (status = 404) => {
      res.writeHead(status, { ...base, 'Content-Type': 'text/html; charset=utf-8', 'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'", 'Set-Cookie': shareCookie('', 0, secure) })
      res.end(req.method === 'HEAD' ? undefined : endedPage(req.headers['accept-language']))
      return true
    }
    if (req.method !== 'GET' && req.method !== 'HEAD') return json(405, { error: 'method not allowed' })
    const name = url.pathname.slice(3)
    // Every request per client; code lookups also overall, so many addresses cannot guess faster.
    if (!perAddress(limitKey(address(req))) || (CODE.test(name.toLowerCase()) && !overall('lookups'))) return json(429, { error: 'too many requests' })
    // The share of this browser's cookie, its pack, whether its creator may still see the course
    // and whether the scope still exists in it.
    const current = async (code) => {
      const s = shares && lookup(await shares.all(), code)
      const pack = s && live(s) && packs.get(s.course)
      if (!pack || !creatorMayRead(s, pack, mayRead)) return null
      if (s.module && !pack.course.subjects.some((x) => x.name === s.module)) return null
      return { share: s, pack }
    }
    try {
      if (name === 'leave') {
        res.writeHead(303, { ...base, Location: '../', 'Set-Cookie': shareCookie('', 0, secure) }).end()
        return true
      }
      if (CODE.test(name.toLowerCase())) {
        const code = name.toLowerCase()
        const found = await current(code)
        if (!found) return ended()
        const { share } = found
        if (req.method === 'GET') {
          await shares.change((list) => { const s = list.find((x) => x.id === share.id); if (s) { s.uses += 1; s.lastUse = Date.now() } })
          log.info(`share: share ${share.id} opened (use ${share.uses})`)
        }
        res.writeHead(303, { ...base, Location: '../?shared=1', 'Set-Cookie': shareCookie(code, share.expires, secure) }).end()
        return true
      }
      const found = await current(cookieCode(req))
      const gone = () => json(404, { error: 'no valid share' }, { 'Set-Cookie': shareCookie('', 0, secure) })
      if (name === 'course') {
        if (!found) return gone()
        const { share, pack } = found
        // Without what only the server needs: who may see the course, the leak check's token.
        const { visibility, canary, ...course } = scopedCourse(pack.course, share.module)
        return json(200, { ...course, files: scopedFiles(pack, share.module), shared: { module: share.module, expires: share.expires } })
      }
      if (name.startsWith('files/')) {
        if (!found) return gone()
        const file = name.slice(6)
        if (!scopedFiles(found.pack, found.share.module).includes(file)) return json(404, { error: 'unknown file' })
        const body = Buffer.from(found.pack.files[file], 'base64')
        res.writeHead(200, { ...base, 'Content-Type': 'application/pdf', 'Content-Length': body.length, 'Cache-Control': 'private, no-store' })
        res.end(req.method === 'HEAD' ? undefined : body)
        return true
      }
      return ended()
    } catch (err) {
      log.error('share request failed:', err)
      return res.headersSent ? true : json(500, { error: 'internal error' })
    }
  }
}

/**
 * The offline file of one person: the app's single-file page (public courses only) with the protected courses
 * they may see added as data, which the app reads at start (course.js), and a line naming them and
 * the date, in the file and shown in the app. Nothing in it they could not open in the app anyway.
 */
async function offline(res, appDir, person, visible, log, cors) {
  let html
  // The build's single-file page (app/vite.config.js, offlineCopy); index.html is the loader.
  try { html = readFileSync(path.join(appDir, 'offline.html'), 'utf8') } catch { res.writeHead(404).end(); return true }
  const at = new Date().toISOString()
  // Without the study sheets: they stay behind the API.
  const extra = { exportedFor: person.name, exportedAt: at, courses: visible.map((p) => ({ ...served(p), files: [] })) }
  // As data, never as script: "<" cannot end the element, and the CSP does not apply to it.
  const data = JSON.stringify(extra).replace(/</g, '\\u003c')
  // Letters, digits and a few signs; no "--", so the name cannot end the comment.
  const who = person.name.replace(/[^\p{L}\p{N} ._@'-]+/gu, ' ').replace(/-{2,}/g, '-').trim()
  const mark = `<!-- Lernwerk offline copy for ${who} (${person.id}), ${at} -->\n`
  // Right after the charset (which must stay in the first 1024 bytes of a file opened locally),
  // before the inlined bundle; a function, so the text goes in literally ($ in it is no pattern).
  const at1 = /<meta charset="utf-8">\n?/i.test(html) ? /<meta charset="utf-8">\n?/i : /<head>\n?/i
  const body = Buffer.from(html.replace(at1, (m) => `${m.trimEnd()}\n${mark}<script type="application/json" id="lernwerk-extra">${data}</script>\n`))
  log.info(`offline: ${person.id} downloaded the offline file with ${visible.length} protected course(s)`)
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Content-Length': body.length, 'Cache-Control': 'private, no-store', 'X-Content-Type-Options': 'nosniff', ...cors,
    'Content-Disposition': `attachment; filename="lernwerk-offline-${at.slice(0, 10)}.html"` })
  res.end(body)
  return true
}

/** The JSON body (bytes collected and decoded once), 'too large', or null if it is not JSON. */
async function readBody(req) {
  const chunks = []
  let size = 0
  for await (const chunk of req) {
    size += chunk.length
    // Past the limit the rest is read and dropped, so the client gets the 413 instead of a reset;
    // a body that keeps coming is cut off.
    if (size > 8 * MAX_BYTES) { req.destroy(); break }
    if (size <= MAX_BYTES) chunks.push(chunk)
  }
  if (size > MAX_BYTES) return 'too large'
  try { return JSON.parse(Buffer.concat(chunks).toString('utf8')) } catch { return null }
}

/** The ids of the courses the app was built with (courses.json of the build), or null without one. */
export function builtCourses(appDir, readFile = readFileSync) {
  let text
  try { text = readFile(path.join(appDir, 'courses.json'), 'utf8') } catch (err) { if (err.code === 'ENOENT') return null; throw err }
  const { courses } = JSON.parse(text)
  if (!Array.isArray(courses) || !courses.length || !courses.every((c) => typeof c === 'string' && COURSE.test(c))) throw new Error('courses.json: not a list of course ids')
  return courses
}

/**
 * Settings from the environment; throws on a configuration that cannot work. Progress may be stored
 * for the courses of the build; COURSES (optional) narrows them down to some of them.
 */
export function configFromEnv(env, { readFile } = {}) {
  const auth = fromEnv(env)
  const here = path.dirname(fileURLToPath(import.meta.url))
  const appDir = env.APP_DIR || path.join(here, '../dist/app')
  const listed = (env.COURSES || '').split(',').map((s) => s.trim()).filter(Boolean)
  if (env.COURSES && !listed.length) throw new Error('COURSES names no course')
  const built = auth ? builtCourses(appDir, readFile) : null
  if (auth && !built && !listed.length) throw new Error(`no courses.json in ${appDir} (build the app) and no COURSES`)
  for (const c of listed) {
    if (!COURSE.test(c)) throw new Error(`COURSES: not a course id: ${c}`)
    if (built && !built.includes(c)) throw new Error(`COURSES: not a course of this build: ${c} (built: ${built.join(', ')})`)
  }
  const courses = listed.length ? listed : built || []
  if (!['true', 'false', undefined, ''].includes(env.AUTH_OPTIONAL)) throw new Error('AUTH_OPTIONAL must be true or false')
  if (env.AUTH_OPTIONAL === 'true' && auth?.mode !== 'header') throw new Error('AUTH_OPTIONAL=true needs AUTH_MODE=header')
  if (auth?.mode === 'oidc' && (!env.OIDC_CLIENT_ID || !env.PUBLIC_URL)) throw new Error('AUTH_MODE=oidc needs OIDC_CLIENT_ID and PUBLIC_URL for the app')
  return { auth, courses, dataDir: env.DATA_DIR || path.join(here, 'data'), appDir,
    packsDir: env.COURSE_PACKS_DIR || path.join(here, '../content/packs'),
    musicDir: env.MUSIC_DIR || path.join(here, '../content/music'),
    voiceDir: env.VOICE_DIR || path.join(here, '../content/voice'),
    port: Number(env.PORT || 8080), corsOrigin: env.CORS_ORIGIN || '' }
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const cfg = configFromEnv(process.env)
  const packs = cfg.auth ? await loadPacks(cfg.packsDir, await packKey(process.env)) : new Map()
  for (const id of packs.keys()) if (cfg.courses.includes(id)) throw new Error(`pack ${id}: a public course of the build has the same id`)
  const shares = cfg.auth ? shareStore(cfg.dataDir) : null
  if (shares) await shares.all()        // a damaged share file stops the server at start, not at the first visitor
  const api = createApi({ auth: cfg.auth, store: storage(cfg.dataDir), courses: cfg.courses, packs, shares, appDir: cfg.appDir, corsOrigin: cfg.corsOrigin })
  const app = staticApp({ dir: cfg.appDir, mode: cfg.auth?.mode, env: process.env })
  const music = musicFiles({ dir: cfg.musicDir })
  const voice = voiceFiles({ dir: cfg.voiceDir })
  http.createServer(async (req, res) => { if (!(await api(req, res)) && !(await music(req, res)) && !(await voice(req, res))) await app(req, res) })
    .listen(cfg.port, () => console.log(`Lernwerk API on port ${cfg.port}, auth ${cfg.auth ? cfg.auth.mode : 'none'}, courses ${cfg.courses.join(', ') || '-'}, protected ${packs.size}`))
}
