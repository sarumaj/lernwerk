// The hash routes of the app (app/src/router.js): every view has a URL, parse() reads back what
// format() writes, and a malformed or unknown path is marked bad instead of throwing.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { format, parse } from '../../app/src/router.js'

const ROUTES = [
  [null, undefined, '#/'],
  ['tmsnat', { name: 'start' }, '#/c/tmsnat'],
  ['tmsnat', { name: 'learn' }, '#/c/tmsnat/learn'],
  ['tmsnat', { name: 'learn', subject: 'Mathematik' }, '#/c/tmsnat/learn/Mathematik'],
  ['tmsnat', { name: 'lesson', k: 'M1' }, '#/c/tmsnat/lesson/M1'],
  ['tmsnat', { name: 'session', kind: 'daily' }, '#/c/tmsnat/session/daily'],
  ['tmsnat', { name: 'session', kind: 'errors' }, '#/c/tmsnat/session/errors'],
  ['tmsnat', { name: 'session', kind: 'traps' }, '#/c/tmsnat/session/traps'],
  ['tmsnat', { name: 'session', kind: 'subject', of: 'Biologie' }, '#/c/tmsnat/session/subject/Biologie'],
  ['tmsnat', { name: 'session', kind: 'lesson', of: 'C3' }, '#/c/tmsnat/session/lesson/C3'],
  ['tmsnat', { name: 'recall' }, '#/c/tmsnat/recall'],
  ['tmsnat', { name: 'blitz' }, '#/c/tmsnat/blitz'],
  ['tmsnat', { name: 'exam', exam: 'Naturwissenschaften' }, '#/c/tmsnat/exam/Naturwissenschaften'],
  ['tmsnat', { name: 'facts' }, '#/c/tmsnat/facts'],
  ['tmsnat', { name: 'testday' }, '#/c/tmsnat/testday'],
  ['tmsnat', { name: 'result' }, '#/c/tmsnat/result'],
  ['tmsnat', { name: 'progress' }, '#/c/tmsnat/progress'],
  ['tmsnat', { name: 'sources' }, '#/c/tmsnat/sources'],
  ['tmsnat', { name: 'settings' }, '#/c/tmsnat/settings'],
  ['tmsnat', { name: 'music' }, '#/c/tmsnat/music'],
  ['tmsnat', { name: 'admin' }, '#/c/tmsnat/admin'],
  ['tmsnat', { name: 'admin', person: 'a1b2' }, '#/c/tmsnat/admin/a1b2'],
]

test('every view has a URL, and parse reads back what format writes', () => {
  for (const [course, view, hash] of ROUTES) {
    assert.equal(format(course, view), hash)
    assert.deepEqual(parse(hash), course ? { course, view } : { course: null })
  }
})

test('names with spaces, umlauts, slashes and other signs survive the round trip', () => {
  for (const name of ['Medizinisch-naturwissenschaftliches Grundverständnis', 'Quantitative / formale Probleme', 'Text & Diagramme?', '50 % #1']) {
    const hash = format('tmsnat', { name: 'exam', exam: name })
    assert.ok(!hash.slice(1).includes('#') && hash.split('/').length === 5, hash)
    assert.deepEqual(parse(hash), { course: 'tmsnat', view: { name: 'exam', exam: name } })
  }
  assert.deepEqual(parse(format('kurs/2', { name: 'learn', subject: 'Biologie' })), { course: 'kurs/2', view: { name: 'learn', subject: 'Biologie' } })
})

test('no hash is no route; the list and a course start also parse without the leading # or with a trailing slash', () => {
  assert.equal(parse(''), null)
  assert.equal(parse('#'), null)
  assert.equal(parse(undefined), null)
  assert.deepEqual(parse('/'), { course: null })
  assert.deepEqual(parse('#/c/tmsnat/'), { course: 'tmsnat', view: { name: 'start' } })
  assert.deepEqual(parse('#/c/tmsnat/learn/'), { course: 'tmsnat', view: { name: 'learn' } })
})

test('malformed and unknown paths are marked bad, keeping the course where there is one', () => {
  const start = (course) => ({ course, view: { name: 'start' }, bad: true })
  assert.deepEqual(parse('#top'), { course: null, bad: true })
  assert.deepEqual(parse('#/x/tmsnat'), { course: null, bad: true })
  assert.deepEqual(parse('#/c/'), { course: null, bad: true })
  assert.deepEqual(parse('#/c/tmsnat/nothing'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/progress/extra'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/lesson'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/lesson/M1/more'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session/weekly'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session/subject'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session/daily/x'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/exam'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/lesson/%E0%A4%A'), start('tmsnat'))   // a broken escape
  assert.deepEqual(parse('#/c/%E0%A4%A'), { course: null, bad: true })
})
