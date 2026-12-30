// The progress document (app/src/progress.js, shared by app and server) and the proxy address check.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { empty, envelope, merge, migrate, normalize, peopleBackup, readPeople, same, storable, takeIn, unwrap } from '../../app/src/progress.js'
import { isTrusted, parseTrusted } from '../auth.mjs'

const card = (seen, t) => ({ box: 1, due: t, seen, right: 0, log: [{ t, ok: false, conf: 'unsure', ms: 1000 }] })

test('older versions are migrated to version 3', () => {
  const v1 = { v: 1, cards: { a: { box: 1, due: 5, seen: 1, right: 0, log: [{ t: 5, ok: false, conf: 'sicher' }] } }, exams: [{ t: 5, name: 'X', soll: 90, richtig: 3, gesamt: 4, sek: 100, per: {} }], mito: false, updated: 7 }
  const s = normalize(v1)
  assert.equal(s.v, 3); assert.equal(s.epoch, 0); assert.equal(s.mascot, false)
  assert.equal(s.cards.a.log[0].conf, 'sure'); assert.equal(s.cards.a.log[0].ms, 0)
  assert.deepEqual(s.exams[0], { t: 5, name: 'X', target: 90, correct: 3, total: 4, secs: 100, per: {} })
  assert.equal(normalize({ ...empty(), v: 2, epoch: undefined }).v, 3)
  assert.equal(migrate({ v: 9, cards: {} }), null)
})

test('normalize rejects damaged documents and drops unknown fields', () => {
  assert.equal(normalize(null), null)
  assert.equal(normalize({ v: 3, cards: null }), null)
  assert.equal(normalize({ ...empty(), cards: { a: { ...card(1, 1), box: 7 } } }), null)
  assert.equal(normalize({ ...empty(), days: { x: 1 } }), null)
  assert.equal(normalize({ ...empty(), exams: [{ t: 1 }] }), null)
  assert.equal(normalize({ ...empty(), goal: 0 }), null)
  const s = normalize({ ...empty(), extra: 'x', cards: { a: { ...card(1, 1), more: 1 } } })
  assert.equal(s.extra, undefined); assert.equal(s.cards.a.more, undefined)
  assert.equal(Object.getPrototypeOf(normalize(JSON.parse('{"v":3,"cards":{"__proto__":{"box":1}},"days":{},"goal":20,"exams":[],"read":{},"mascot":true,"updated":0}')).cards), Object.prototype)
})

test('merge keeps the progress of both devices, in any order, and a reset wins', () => {
  const a = { ...empty(), cards: { x: card(3, 10), y: card(1, 10) }, days: { 10: 4 }, read: { K1: true }, updated: 100, settingsAt: 100, goal: 30 }
  const b = { ...empty(), cards: { x: card(2, 11), z: card(1, 11) }, days: { 10: 2, 11: 5 }, read: { K2: true }, updated: 200, settingsAt: 200, goal: 10,
    exams: [{ t: 11, name: 'E', target: 90, correct: 1, total: 2, secs: 9, per: {} }] }
  const ab = merge(a, b), ba = merge(b, a)
  assert.ok(same(ab, ba))
  assert.equal(ab.cards.x.seen, 3); assert.ok(ab.cards.y && ab.cards.z)
  assert.deepEqual(ab.days, { 10: 4, 11: 5 }); assert.deepEqual(ab.read, { K1: true, K2: true })
  assert.equal(ab.goal, 10); assert.equal(ab.exams.length, 1)
  assert.ok(same(merge(ab, b), ab))                                   // idempotent
  const reset = { ...empty(), epoch: 300, updated: 300 }
  assert.equal(merge(ab, reset), reset); assert.equal(merge(reset, ab), reset)
})

test('ties fall the same way on every device; settings follow their own timestamp', () => {
  const right = { box: 2, due: 9, seen: 1, right: 1, log: [{ t: 8, ok: true, conf: 'sure', ms: 1 }] }
  const wrong = { box: 1, due: 8, seen: 1, right: 0, log: [{ t: 8, ok: false, conf: 'sure', ms: 1 }] }
  const a = { ...empty(), cards: { x: right }, goal: 30, settingsAt: 5, updated: 900 }
  const b = { ...empty(), cards: { x: wrong }, goal: 10, settingsAt: 7, updated: 100 }
  assert.ok(same(merge(a, b), merge(b, a)))
  assert.equal(merge(a, b).goal, 10)                         // b changed its settings last, though a answered later
  const c = { ...b, goal: 40, settingsAt: 5 }
  assert.ok(same(merge(a, c), merge(c, a)))
  // Two attempts with the same result on one day are both kept when they have ids.
  const x = { t: 3, name: 'E', target: 90, correct: 1, total: 2, secs: 9, per: {} }
  assert.equal(merge({ ...empty(), exams: [{ ...x, id: 'a1' }] }, { ...empty(), exams: [{ ...x, id: 'b2' }] }).exams.length, 2)
  assert.equal(merge({ ...empty(), exams: [x] }, { ...empty(), exams: [x] }).exams.length, 1)
  assert.equal(normalize({ ...empty(), epoch: 1.5 }), null)
  assert.equal(normalize({ ...empty(), exams: [{ ...x, id: 'bad id!' }] }), null)
})

test('a backup carries its course and is refused for another one', () => {
  const s = { ...empty(), cards: { x: card(1, 1) } }
  assert.ok(unwrap(envelope('tmsnat', s), 'tmsnat').state)
  assert.deepEqual(unwrap(envelope('chemie', s), 'tmsnat'), { error: 'course', course: 'chemie' })
  assert.ok(unwrap(s, 'tmsnat').state)                                 // a bare document of an older backup
  assert.deepEqual(unwrap({ app: 'lernwerk', course: 'tmsnat', state: { v: 3 } }, 'tmsnat'), { error: 'format' })
})

test('trusted proxy ranges: IPv4, IPv6 and IPv4-mapped addresses', () => {
  const r = parseTrusted('10.0.0.0/8, 192.168.1.5, fd00::/8, ::1')
  assert.ok(isTrusted(r, '10.20.30.40')); assert.ok(isTrusted(r, '::ffff:10.1.2.3')); assert.ok(isTrusted(r, '192.168.1.5'))
  assert.ok(!isTrusted(r, '192.168.1.6')); assert.ok(!isTrusted(r, '11.0.0.1'))
  assert.ok(isTrusted(r, 'fd12:3456::1')); assert.ok(isTrusted(r, '::1')); assert.ok(!isTrusted(r, 'fe80::1'))
  assert.ok(!isTrusted(r, undefined))
  assert.throws(() => parseTrusted('proxy.local'), /not an address/)
  assert.throws(() => parseTrusted('10.0.0.0/33'), /prefix/)
  assert.throws(() => parseTrusted('10.0.0.1/'), /not an address/)              // not "/0"
  assert.throws(() => parseTrusted('10.0.0.0/8/1'), /not an address/)
})

test('takeIn joins a backup at the current epoch; readPeople validates an admin backup', () => {
  const now = { ...empty(), epoch: 9, cards: { a: { box: 1, due: 1, seen: 1, right: 1, log: [] } } }
  const old = { ...empty(), epoch: 2, cards: { b: { box: 2, due: 1, seen: 2, right: 2, log: [] } } }
  assert.deepEqual(Object.keys(merge(now, old).cards), ['a'])                     // the merge alone: the reset wins
  const joined = takeIn(now, old)
  assert.deepEqual(Object.keys(joined.cards).sort(), ['a', 'b']); assert.equal(joined.epoch, 9)
  const id = 'a'.repeat(32)
  const all = readPeople(peopleBackup([{ id, name: 'Lea', courses: { tmsnat: old } }], 1234))
  assert.equal(all.created, 1234); assert.equal(all.people[0].name, 'Lea'); assert.equal(all.people[0].courses.tmsnat.cards.b.seen, 2)
  const one = readPeople(envelope('tmsnat', old, { person: { id, name: 'Lea' } }))
  assert.deepEqual(one.people.map((p) => [p.id, Object.keys(p.courses)]), [[id, ['tmsnat']]])
  assert.ok(one.created > 0)
  assert.deepEqual(readPeople(envelope('tmsnat', old)), { error: 'person' })
  assert.deepEqual(readPeople({ app: 'lernwerk', kind: 'people', people: [{ id: 'x', courses: {} }] }), { error: 'format' })
  assert.deepEqual(readPeople(peopleBackup([{ id, courses: { tmsnat: { cards: 1 } } }])), { error: 'format' })
  assert.deepEqual(readPeople(peopleBackup([{ id, courses: { '../x': old } }])), { error: 'format' })
  assert.deepEqual(readPeople([]), { error: 'format' })
  // The same person twice: which entry would count is unclear, so the file is refused.
  assert.deepEqual(readPeople(peopleBackup([{ id, courses: { tmsnat: old } }, { id, courses: { tmsnat: now } }])), { error: 'format' })
})

test('takeIn never replaces an answer given since the backup, and a merged copy must stay storable', () => {
  // After a reset, one new answer (seen 1, at 900) against the backup's four older ones (at 100).
  const current = { ...empty(), epoch: 500, cards: { q: card(1, 900) } }
  const backup = { ...empty(), cards: { q: card(4, 100), r: card(2, 50) } }
  const joined = takeIn(current, backup)
  assert.deepEqual(joined.cards.q, card(1, 900)); assert.deepEqual(joined.cards.r, card(2, 50))
  // An answer in the backup newer than the copy's is taken.
  assert.deepEqual(takeIn({ ...empty(), cards: { q: card(1, 100) } }, { ...empty(), cards: { q: card(1, 900) } }).cards.q, card(1, 900))
  assert.ok(storable(joined))
  assert.ok(!storable({ ...empty(), cards: 1 }))
  const read = {}
  for (let i = 0; i < 40_000; i++) read[`K${i}`] = true
  assert.ok(!storable({ ...empty(), read }))
})
