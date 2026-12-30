// Share links of protected courses (shares.mjs): who may create and revoke them, the 1–90 day
// expiry enforced by the server, hash-only storage, the visitor's scope (a whole course or one
// module), expired and revoked links, and the per-address rate limit. Run with `npm test` in server/.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import http from 'node:http'
import { mkdtemp, readFile, rm } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { createApi } from '../server.mjs'
import { headerAuth } from '../auth.mjs'
import { storage } from '../storage.mjs'
import { CODE, checkRequest, creatorMayRead, endedPage, hashCode, limitKey, lookup, MAX_DAYS, scopedCourse, scopedFiles, shareCookie, shareStore } from '../shares.mjs'
import { mayRead } from '../packs.mjs'

const quiet = { error() {}, info() {} }
const SECRET = 'proxy-secret-for-the-tests-0123456789'
const DAY = 864e5

/** A protected course with two modules (subjects): Logik (L1, L2) and Mengen (M1). */
const course = {
  id: 'course-b', lang: 'de', title: 'Kurs B', visibility: { groups: ['testers'] },
  subjects: [{ name: 'Logik' }, { name: 'Mengen' }, { name: 'Leer' }],
  catalog: { L1: { subject: 'Logik', section: 'A', topic: 'Schlüsse' }, L2: { subject: 'Logik', section: 'A', topic: 'Umkehrung' }, M1: { subject: 'Mengen', section: 'B', topic: 'Teilmengen' } },
  lessons: { L1: { intro: 'logik-eins' }, L2: { intro: 'logik-zwei' }, M1: { intro: 'mengen-geheim' } },
  questions: [{ id: 'L1-1', cat: 'L1', passage: 'p1' }, { id: 'M1-1', cat: 'M1', passage: 'p2' }],
  passages: { p1: { title: 'P1' }, p2: { title: 'mengen-text' } },
  exams: [{ name: 'Logik', subjects: ['Logik'], count: 1, minutes: 1 }, { name: 'Alles', subjects: ['Logik', 'Mengen'], count: 2, minutes: 2 }],
  sheets: [{ id: 'f1', subject: 'Logik', title: 'Logik', keys: ['L1', 'L2'] }, { id: 'f2', subject: 'Mengen', title: 'Mengen', keys: ['M1'] }],
  testDay: [{ exam: 'Alles' }],
  sources: [],
}
const pdf = Buffer.from('%PDF-1.4 test').toString('base64')
const pack = { id: 'course-b', visibility: course.visibility, course, files: { 'sheets/course-b/f1.pdf': pdf, 'sheets/course-b/f2.pdf': pdf, 'sheets/course-b/L1.pdf': pdf } }

async function serve(t) {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-shares-'))
  const auth = headerAuth({ AUTH_PROXY_SECRET: SECRET, TRUSTED_PROXY: '127.0.0.1', ADMIN_GROUP: 'admins' })
  const shares = shareStore(dir)
  const api = createApi({ auth, store: storage(dir), courses: ['tmsnat'], packs: new Map([['course-b', pack]]), shares, log: quiet })
  const server = http.createServer(async (req, res) => { if (!(await api(req, res))) res.writeHead(404).end() })
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(async () => { server.close(); await rm(dir, { recursive: true, force: true }) })
  const base = `http://127.0.0.1:${server.address().port}`
  const raw = (p, { method = 'GET', headers = {}, body } = {}) => fetch(base + p, { method, redirect: 'manual', headers: { ...headers, ...(body === undefined ? {} : { 'Content-Type': 'application/json' }) }, body: body === undefined ? undefined : JSON.stringify(body) })
  const call = async (method, p, options = {}) => {
    const r = await raw(p, { method, ...options })
    const text = await r.text()
    let parsed = text
    try { parsed = text ? JSON.parse(text) : null } catch { /* an HTML page */ }
    return { status: r.status, body: parsed, headers: r.headers }
  }
  const people = {}
  /** Headers of a signed-in person (as the proxy sets them), with their profile. */
  const as = async (user, groups = '') => {
    const h = { 'X-Auth-Proxy-Secret': SECRET, 'Remote-User': user, 'Remote-Groups': groups }
    people[user] ||= (await call('GET', '/api/me', { headers: h })).body
    return { ...h, 'X-Lernwerk-Profile': people[user].id }
  }
  return { call, raw, as, dir, base }
}

/** The cookie a redemption set, as a request header. */
const cookieOf = (r) => r.headers.get('set-cookie').split(';')[0]

test('scope: a module keeps its lessons, questions, passages, exams and sheets, nothing of the others', () => {
  const c = scopedCourse(course, 'Logik')
  assert.deepEqual(Object.keys(c.catalog), ['L1', 'L2'])
  assert.deepEqual(Object.keys(c.lessons), ['L1', 'L2'])
  assert.deepEqual(c.questions.map((q) => q.id), ['L1-1'])
  assert.deepEqual(Object.keys(c.passages), ['p1'])
  assert.deepEqual(c.exams.map((e) => e.name), ['Logik'])
  assert.deepEqual(c.sheets.map((s) => s.id), ['f1'])
  assert.deepEqual(c.subjects, [{ name: 'Logik' }])
  assert.deepEqual(c.testDay, [])
  assert.doesNotMatch(JSON.stringify(c), /mengen/)
  assert.deepEqual(scopedFiles(pack, 'Logik').sort(), ['sheets/course-b/L1.pdf', 'sheets/course-b/f1.pdf'])
  assert.equal(scopedCourse(course, null), course)
  assert.equal(scopedFiles(pack, null).length, 3)
})

test('a request: a course the person may see, a module with lessons, 1 to 90 whole days', () => {
  const packs = new Map([['course-b', pack]])
  const tess = { groups: ['testers'] }
  assert.deepEqual(checkRequest({ course: 'course-b', days: 30 }, packs, tess, mayRead), { course: 'course-b', module: null, days: 30 })
  assert.equal(checkRequest({ course: 'course-b', module: 'Logik', days: 1 }, packs, tess, mayRead).days, 1)
  assert.equal(checkRequest({ course: 'course-b', days: MAX_DAYS }, packs, tess, mayRead).days, 90)
  for (const days of [0, -1, 91, 1.5, '30', null, undefined, 1e9]) assert.equal(checkRequest({ course: 'course-b', days }, packs, tess, mayRead).status, 400, String(days))
  assert.equal(checkRequest({ course: 'course-b', module: 'Leer', days: 7 }, packs, tess, mayRead).error, 'unknown module')
  assert.equal(checkRequest({ course: 'course-b', module: 'Mengen ', days: 7 }, packs, tess, mayRead).error, 'unknown module')
  assert.equal(checkRequest({ course: 'course-b', days: 7 }, packs, { groups: ['others'] }, mayRead).status, 404)
  assert.equal(checkRequest({ course: 'tmsnat', days: 7 }, packs, tess, mayRead).status, 404)
})

test('lookup: by the code\'s hash; malformed codes never match', () => {
  const code = crypto.randomUUID()
  const shares = [{ id: 'a', hash: hashCode(crypto.randomUUID()) }, { id: 'b', hash: hashCode(code) }]
  assert.equal(lookup(shares, code).id, 'b')
  assert.equal(lookup(shares, crypto.randomUUID()), null)
  assert.equal(lookup(shares, code.toUpperCase()), null)
  assert.equal(lookup(shares, hashCode(code)), null)
  assert.equal(lookup(shares, ''), null)
  const now = Date.now()
  assert.match(shareCookie(code, now + 90 * DAY, true, now), /Max-Age=7776000; HttpOnly; SameSite=Lax; Secure$/)
  assert.match(endedPage('de-DE,de;q=0.9'), /Dieser Link ist abgelaufen/)
  assert.match(endedPage('en'), /This link has expired/)
})

test('create, visit, scope, revoke: the visitor sees exactly the shared module, the file holds only a hash', async (t) => {
  const { call, raw, as, dir } = await serve(t)
  const tess = await as('tess', 'testers')
  // Guests and people outside the course cannot share it.
  assert.equal((await call('POST', '/api/shares', { body: { course: 'course-b', days: 7 } })).status, 401)
  assert.equal((await call('POST', '/api/shares', { headers: await as('olaf', 'others'), body: { course: 'course-b', days: 7 } })).status, 404)
  assert.equal((await call('POST', '/api/shares', { headers: tess, body: { course: 'tmsnat', days: 7 } })).status, 404)
  assert.equal((await call('POST', '/api/shares', { headers: tess, body: { course: 'course-b', days: 91 } })).status, 400)

  const before = Date.now()
  const made = await call('POST', '/api/shares', { headers: tess, body: { course: 'course-b', module: 'Logik', days: 90 } })
  assert.equal(made.status, 201)
  const { code, id } = made.body
  assert.match(code, CODE)
  assert.equal(made.body.link, `s/${code}`)
  assert.ok(made.body.expires >= before + 90 * DAY && made.body.expires <= Date.now() + 90 * DAY)
  // Stored: the hash, never the code.
  const file = await readFile(path.join(dir, 'shares.json'), 'utf8')
  assert.ok(!file.includes(code))
  assert.ok(file.includes(hashCode(code)))

  // The visitor, without an account.
  const open = await raw(`/s/${code}`)
  assert.equal(open.status, 303)
  assert.equal(open.headers.get('location'), '../?shared=1')
  assert.match(open.headers.get('set-cookie'), /^lernwerk-share=[0-9a-f-]{36}; Max-Age=\d+; HttpOnly; SameSite=Lax$/)
  assert.ok(Number(/Max-Age=(\d+)/.exec(open.headers.get('set-cookie'))[1]) <= 90 * 86400)
  const cookie = { Cookie: cookieOf(open) }
  const got = await call('GET', '/s/course', { headers: cookie })
  assert.equal(got.status, 200)
  assert.deepEqual(Object.keys(got.body.catalog), ['L1', 'L2'])
  assert.equal(got.body.shared.module, 'Logik')
  assert.equal(got.body.visibility, undefined)
  assert.doesNotMatch(JSON.stringify(got.body), /mengen/)
  assert.equal((await raw('/s/files/sheets/course-b/f1.pdf', { headers: cookie })).status, 200)
  // A file outside the module, or none at all.
  assert.equal((await call('GET', '/s/files/sheets/course-b/f2.pdf', { headers: cookie })).status, 404)
  assert.equal((await call('GET', '/s/files/../../shares.json', { headers: cookie })).status, 404)
  // The share gives nothing of the API: the visitor is no one there.
  assert.equal((await call('GET', '/api/courses/course-b', { headers: cookie })).status, 401)
  assert.equal((await call('GET', '/s/course')).status, 404)

  // Its creator sees the use; another person sees nothing of it and cannot revoke it.
  const mine = (await call('GET', '/api/shares', { headers: tess })).body
  assert.equal(mine.length, 1); assert.equal(mine[0].uses, 1); assert.ok(mine[0].lastUse); assert.equal(mine[0].hash, undefined); assert.equal(mine[0].code, undefined)
  const olaf = await as('olaf', 'others')
  assert.deepEqual((await call('GET', '/api/shares', { headers: olaf })).body, [])
  assert.equal((await call('DELETE', `/api/shares/${id}`, { headers: olaf })).status, 404)

  // Revoked: the cookie and the link end at once, with the page an unknown code gets.
  assert.equal((await call('DELETE', `/api/shares/${id}`, { headers: tess })).status, 200)
  const after = await call('GET', '/s/course', { headers: cookie })
  assert.equal(after.status, 404)
  assert.match(after.headers.get('set-cookie'), /Max-Age=0/)
  const revoked = await call('GET', `/s/${code}`)
  const unknown = await call('GET', `/s/${crypto.randomUUID()}`)
  assert.equal(revoked.status, 404); assert.equal(unknown.status, 404)
  assert.equal(revoked.body, unknown.body)
  assert.match(revoked.body, /This link has expired/)
  assert.ok((await call('GET', '/api/shares', { headers: tess })).body[0].revoked)
})

test('expiry: valid until the moment it was set for, then gone', async (t) => {
  const { call, raw, as } = await serve(t)
  const tess = await as('tess', 'testers')
  const { code, expires } = (await call('POST', '/api/shares', { headers: tess, body: { course: 'course-b', days: 1 } })).body
  const cookie = { Cookie: cookieOf(await raw(`/s/${code}`)) }
  const realNow = Date.now
  t.after(() => { Date.now = realNow })
  Date.now = () => expires - 1
  const whole = await call('GET', '/s/course', { headers: cookie })
  assert.equal(whole.status, 200)
  assert.deepEqual(Object.keys(whole.body.catalog), ['L1', 'L2', 'M1'])
  Date.now = () => expires
  assert.equal((await call('GET', '/s/course', { headers: cookie })).status, 404)
  assert.equal((await raw(`/s/${code}`)).status, 404)
})

test('a link works only while its creator may see the course: lost access ends it, restored access brings it back', async (t) => {
  const { call, raw } = await serve(t)
  const proxy = (groups) => ({ 'X-Auth-Proxy-Secret': SECRET, 'Remote-User': 'tess', 'Remote-Groups': groups })
  const me = (await call('GET', '/api/me', { headers: proxy('testers') })).body
  const tess = (groups) => ({ ...proxy(groups), 'X-Lernwerk-Profile': me.id })
  const { code } = (await call('POST', '/api/shares', { headers: tess('testers'), body: { course: 'course-b', days: 30 } })).body
  const open = await raw(`/s/${code}`)
  const cookie = { Cookie: cookieOf(open) }
  assert.equal((await call('GET', '/s/course', { headers: cookie })).status, 200)
  // The creator left the group: their next request tells the server, and the link is dead at once,
  // with the page any unknown link gets.
  await call('GET', '/api/me', { headers: tess('others') })
  assert.equal((await call('GET', '/s/course', { headers: cookie })).status, 404)
  const dead = await call('GET', `/s/${code}`)
  assert.equal(dead.status, 404)
  assert.equal(dead.body, (await call('GET', `/s/${crypto.randomUUID()}`)).body)
  // Back in the group before the link expires: it works again (only revoking ends it for good).
  await call('GET', '/api/me', { headers: tess('testers') })
  assert.equal((await call('GET', '/s/course', { headers: cookie })).status, 200)
  // An admin's links follow the admin flag the same way.
  const boss = { 'X-Auth-Proxy-Secret': SECRET, 'Remote-User': 'boss', 'Remote-Groups': 'admins' }
  const bossId = (await call('GET', '/api/me', { headers: boss })).body.id
  const b = (await call('POST', '/api/shares', { headers: { ...boss, 'X-Lernwerk-Profile': bossId }, body: { course: 'course-b', days: 7 } })).body
  assert.equal((await raw(`/s/${b.code}`)).status, 303)
  await call('GET', '/api/me', { headers: { ...boss, 'Remote-Groups': '' } })
  assert.equal((await raw(`/s/${b.code}`)).status, 404)
})

test('a share without a recorded access (an older file) does not open', () => {
  assert.equal(creatorMayRead({}, pack, mayRead), false)
  assert.equal(creatorMayRead({ access: { groups: ['testers'], admin: false } }, pack, mayRead), true)
  assert.equal(creatorMayRead({ access: { groups: [], admin: true } }, pack, mayRead), true)
})

test('admins see and revoke every share; deleting one\'s data removes one\'s shares', async (t) => {
  const { call, as } = await serve(t)
  const tess = await as('tess', 'testers'), boss = await as('boss', 'admins')
  const a = (await call('POST', '/api/shares', { headers: tess, body: { course: 'course-b', days: 7 } })).body
  await call('POST', '/api/shares', { headers: boss, body: { course: 'course-b', module: 'Mengen', days: 30 } })
  const all = (await call('GET', '/api/shares', { headers: boss })).body
  assert.equal(all.length, 2)
  assert.equal(all.find((s) => s.id === a.id).creatorName, 'tess')
  assert.equal(all.find((s) => s.id === a.id).mine, false)
  assert.equal((await call('GET', '/api/shares', { headers: tess })).body[0].creatorName, undefined)
  assert.equal((await call('DELETE', `/api/shares/${a.id}`, { headers: boss })).status, 200)
  assert.equal((await call('DELETE', '/api/shares/not-an-id', { headers: boss })).status, 404)
  await call('POST', '/api/shares', { headers: tess, body: { course: 'course-b', days: 7 } })
  assert.equal((await call('DELETE', '/api/me', { headers: tess })).status, 200)
  assert.deepEqual((await call('GET', '/api/shares', { headers: boss })).body.map((s) => s.creatorName), ['boss'])
  // An admin deleting a person's data deletes their shares too.
  const ute = await as('ute', 'testers')
  await call('POST', '/api/shares', { headers: ute, body: { course: 'course-b', days: 7 } })
  // Progress makes ute a person the admin's list knows.
  await call('PUT', '/api/progress/course-b', { headers: ute, body: { rev: 0, state: (await import('../../app/src/progress.js')).empty() } })
  assert.equal((await call('DELETE', `/api/admin/people/${ute['X-Lernwerk-Profile']}`, { headers: boss })).status, 200)
  assert.deepEqual((await call('GET', '/api/shares', { headers: boss })).body.map((s) => s.creatorName), ['boss'])
})

test('code lookups are rate-limited per address; behind the proxy by the address it names', async (t) => {
  const { raw } = await serve(t)
  const from = (ip) => ({ headers: { 'X-Forwarded-For': ip } })
  for (let i = 0; i < 30; i++) assert.equal((await raw(`/s/${crypto.randomUUID()}`, from('203.0.113.7'))).status, 404)
  assert.equal((await raw(`/s/${crypto.randomUUID()}`, from('203.0.113.7'))).status, 429)
  // Another visitor behind the same proxy is not affected.
  assert.equal((await raw(`/s/${crypto.randomUUID()}`, from('203.0.113.8'))).status, 404)
})

test('rate-limit keys: IPv6 by its /64, IPv4-mapped as IPv4', () => {
  assert.equal(limitKey('2001:db8:0:1::5'), limitKey('2001:db8:0:1:ffff:1:2:3'))
  assert.notEqual(limitKey('2001:db8:0:1::5'), limitKey('2001:db8:0:2::5'))
  assert.equal(limitKey('::ffff:192.0.2.1'), '192.0.2.1')
  assert.equal(limitKey('192.0.2.1'), '192.0.2.1')
})

test('a damaged share file is an error, not "no shares"', async (t) => {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-shares-'))
  t.after(() => rm(dir, { recursive: true, force: true }))
  const { writeFile } = await import('node:fs/promises')
  await writeFile(path.join(dir, 'shares.json'), '{"v":1,"shares":')
  await assert.rejects(shareStore(dir).all())
})
