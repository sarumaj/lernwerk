// Protected courses: their packs, who may read them, the API's answers and the offline file. The
// test course (e2e/fixtures/packs) is encrypted to a key committed for the tests alone.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import http from 'node:http'
import { mkdtemp, readFile, rm, writeFile, mkdir, copyFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { createApi } from '../server.mjs'
import { empty } from '../../app/src/progress.js'
import { headerAuth } from '../auth.mjs'
import { storage } from '../storage.mjs'
import { checkPack, encrypt, keygen, loadPacks, mayRead, packKey, validVisibility } from '../packs.mjs'

const FIXTURES = fileURLToPath(new URL('../../e2e/fixtures/packs/', import.meta.url))
const ID = 'fixture-protected'
const quiet = { error() {}, info() {} }
const SECRET = 'proxy-secret-for-the-tests-0123456789'
const as = (user, groups = '') => ({ 'X-Auth-Proxy-Secret': SECRET, 'Remote-User': user, 'Remote-Name': user, 'Remote-Groups': groups })
const testKey = () => packKey({ COURSE_PACKS_KEY_FILE: path.join(FIXTURES, 'test-key.txt') })

test('visibility: who may read a course', () => {
  for (const v of ['public', 'signed-in', { groups: ['a'] }, { groups: ['a.b', 'c-d', 'e_f'] }]) assert.ok(validVisibility(v), JSON.stringify(v))
  for (const v of [undefined, null, '', 'private', [], {}, { groups: [] }, { groups: 'a' }, { groups: ['a b'] }, { groups: ['a'], x: 1 }]) assert.ok(!validVisibility(v), JSON.stringify(v))
  const anna = { admin: false, groups: ['kurs-b'] }, ben = { admin: false, groups: [] }, admin = { admin: true, groups: ['admins'] }
  assert.ok(mayRead('public', null))
  assert.ok(!mayRead('signed-in', null)); assert.ok(mayRead('signed-in', ben))
  assert.ok(!mayRead({ groups: ['kurs-b'] }, null)); assert.ok(mayRead({ groups: ['kurs-b'] }, anna))
  assert.ok(!mayRead({ groups: ['kurs-b'] }, ben)); assert.ok(mayRead({ groups: ['kurs-b'] }, admin))
})

test('the server\'s key: from the environment or a file, one of them', async () => {
  assert.equal(await packKey({}), '')
  assert.match(await testKey(), /^AGE-SECRET-KEY-1[0-9A-Z]+$/)
  assert.equal(await packKey({ COURSE_PACKS_KEY: ` ${await testKey()}\n` }), await testKey())
  await assert.rejects(packKey({ COURSE_PACKS_KEY: 'x', COURSE_PACKS_KEY_FILE: 'y' }), /not both/)
  await assert.rejects(packKey({ COURSE_PACKS_KEY: 'not a key' }), /no age identity/)
})

test('packs: decrypted with the server\'s key, refused with another, skipped without one', async (t) => {
  const packs = await loadPacks(FIXTURES, await testKey(), { log: quiet })
  assert.deepEqual([...packs.keys()], [ID])
  const pack = packs.get(ID)
  assert.deepEqual(pack.visibility, { groups: ['testers'] })
  assert.equal(pack.course.questions.length, 3)
  assert.ok(pack.files[`sheets/${ID}/f1.pdf`])
  assert.ok(pack.source['course.json'])
  const infos = []
  assert.equal((await loadPacks(FIXTURES, '', { log: { info: (m) => infos.push(m) } })).size, 0)
  assert.match(infos[0], /no COURSE_PACKS_KEY/)
  assert.equal((await loadPacks(path.join(FIXTURES, 'missing'), await testKey())).size, 0)
  const other = await keygen()
  await assert.rejects(loadPacks(FIXTURES, other.identity, { log: quiet }), /does not decrypt with the server's key/)
  // A pack whose content does not match its name, or holds a public course, stops the server.
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-packs-'))
  t.after(() => rm(dir, { recursive: true, force: true }))
  const recipient = (await readFile(path.join(FIXTURES, 'recipients.txt'), 'utf8')).split('\n').find((l) => l.startsWith('age1'))
  await writeFile(path.join(dir, 'kurs-x.age'), await encrypt(JSON.stringify(pack), [recipient]))
  await assert.rejects(loadPacks(dir, await testKey(), { log: quiet }), /not its file name/)
  assert.throws(() => checkPack({ ...pack, visibility: 'public' }, ID), /protected course/)
  assert.throws(() => checkPack({ ...pack, files: { '../x.pdf': 'AA==' } }, ID), /not a file/)
  assert.throws(() => checkPack({ ...pack, canary: 'x' }, ID), /canary/)
})

async function serve(t) {
  const dir = await mkdtemp(path.join(tmpdir(), 'lernwerk-'))
  const app = path.join(dir, 'app')
  await mkdir(app)
  // The build's single-file page, which the offline copy starts from (index.html is the loader).
  await writeFile(path.join(app, 'offline.html'), '<!doctype html>\n<html><head><meta charset="utf-8"><title>Lernwerk</title></head><body><div id="root"></div></body></html>\n')
  const packs = await loadPacks(FIXTURES, await testKey(), { log: quiet })
  const logged = []
  const api = createApi({ auth: headerAuth({ AUTH_PROXY_SECRET: SECRET, TRUSTED_PROXY: '127.0.0.1', ADMIN_GROUP: 'admins' }), store: storage(path.join(dir, 'data')), courses: ['tmsnat'], packs, appDir: app, log: { ...quiet, info: (m) => logged.push(m) } })
  const server = http.createServer(async (req, res) => { if (!(await api(req, res))) res.writeHead(404).end() })
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve))
  t.after(async () => { server.close(); await rm(dir, { recursive: true, force: true }) })
  const base = `http://127.0.0.1:${server.address().port}`
  return { get: (p, headers) => fetch(base + p, { headers }), call: (method, p, headers, body) => fetch(base + p, { method, headers: { ...headers, 'Content-Type': 'application/json' }, body: JSON.stringify(body) }), logged }
}

test('the API: a protected course only for whom may see it, to everyone else it does not exist', async (t) => {
  const { get, call, logged } = await serve(t)
  let tester = as('tess', 'testers'), outsider = as('olaf', 'others')
  const admin = as('ada', 'admins')
  assert.equal((await get('/api/courses')).status, 401)
  // Every answer is for the person the tab was loaded for, as the progress is.
  const ids = {}
  for (const [n, h] of Object.entries({ tester, outsider, admin })) ids[n] = (await (await get('/api/me', h)).json()).id
  const tester0 = tester
  tester = { ...tester0, 'X-Lernwerk-Profile': ids.tester }
  outsider = { ...outsider, 'X-Lernwerk-Profile': ids.outsider }
  for (const p of ['/api/courses', `/api/courses/${ID}`, `/api/courses/${ID}/files/sheets/${ID}/f1.pdf`, '/api/offline']) {
    assert.equal((await get(p, tester0)).status, 400, p)
    assert.equal((await get(p, { ...tester0, 'X-Lernwerk-Profile': ids.outsider })).status, 409, p)
  }
  for (const p of [`/api/courses/${ID}`, `/api/courses/${ID}/files/sheets/${ID}/f1.pdf`]) {
    assert.equal((await get(p)).status, 401, p)
    const r = await get(p, outsider)
    assert.equal(r.status, 404, p); assert.doesNotMatch(await r.text(), /Logik|Kanarienwort/)
  }
  assert.deepEqual(await (await get('/api/courses', outsider)).json(), [])
  const list = await (await get('/api/courses', tester)).json()
  assert.deepEqual(list.map((c) => c.id), [ID]); assert.equal(list[0].questions, undefined)
  assert.deepEqual((await (await get('/api/courses', { ...admin, 'X-Lernwerk-Profile': ids.admin })).json()).map((c) => c.id), [ID])
  const course = await (await get(`/api/courses/${ID}`, tester)).json()
  assert.equal(course.id, ID); assert.equal(course.questions.length, 3); assert.deepEqual(course.files, [`sheets/${ID}/f1.pdf`])
  assert.equal(course.source, undefined)
  const pdf = await get(`/api/courses/${ID}/files/sheets/${ID}/f1.pdf`, tester)
  assert.equal(pdf.status, 200); assert.equal(pdf.headers.get('content-type'), 'application/pdf'); assert.match(pdf.headers.get('cache-control'), /no-store/)
  assert.match(Buffer.from(await pdf.arrayBuffer()).toString('latin1'), /^%PDF-/)
  for (const p of ['/api/courses/tmsnat', `/api/courses/${ID}/files/sheets/${ID}/L1.pdf`, `/api/courses/${ID}/files/../../../etc/passwd`, `/api/courses/${ID}/files/__proto__`, '/api/courses/nope']) {
    assert.ok([400, 404].includes((await get(p, tester)).status), p)
  }
  // Progress: stored for whom may see the course, refused for everyone else.
  const state = empty()
  const put = async (h) => (await call('PUT', `/api/progress/${ID}`, h, { rev: 0, state })).status
  assert.equal(await put(tester), 200)
  assert.equal(await put(outsider), 404)
  // The offline file: the app with the courses this person may see, named for them and the day.
  const offline = await get('/api/offline', tester)
  assert.equal(offline.status, 200); assert.match(offline.headers.get('content-disposition'), /attachment; filename="lernwerk-offline-\d{4}-\d\d-\d\d\.html"/)
  const html = await offline.text()
  assert.match(html, /^<!doctype html>\n<html><head><meta charset="utf-8">\n<!-- Lernwerk offline copy for tess \([0-9a-f]{32}\), \d{4}-/)
  const extra = JSON.parse(html.match(/<script type="application\/json" id="lernwerk-extra">(.*?)<\/script>/s)[1])
  assert.equal(extra.exportedFor, 'tess'); assert.deepEqual(extra.courses.map((c) => [c.id, c.files]), [[ID, []]])
  assert.match(logged.join('\n'), /offline: [0-9a-f]{32} downloaded the offline file with 1 protected course/)
  const theirs = await (await get('/api/offline', outsider)).text()
  assert.doesNotMatch(theirs, /fixture-protected|Kanarienwort/)
  // A name cannot end the comment, nor the data its element.
  const oddUser = as("x--->y</script><b>$&$'", 'testers')
  const odd = await (await get('/api/offline', { ...oddUser, 'X-Lernwerk-Profile': (await (await get('/api/me', oddUser)).json()).id })).text()
  assert.doesNotMatch(odd.split('\n')[1], /-->.*-->|<b>/)
  assert.equal(odd.match(/<\/script>/g).length, 1)
  // Inserted literally: $& and $' are no replacement patterns.
  assert.equal(JSON.parse(odd.match(/id="lernwerk-extra">(.*?)<\/script>/s)[1]).exportedFor, "x--->y</script><b>$&$'")
  assert.ok(odd.indexOf('<meta charset="utf-8">') < 1024)
})
