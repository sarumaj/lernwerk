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
  ['tmsnat', { name: 'lesson', k: 'M1', at: 's2' }, '#/c/tmsnat/lesson/M1/s2'],
  ['tmsnat', { name: 'lesson', k: 'M1', at: 'pitfall' }, '#/c/tmsnat/lesson/M1/pitfall'],
  ['tmsnat', { name: 'question', id: 'M1-a3f9c0' }, '#/c/tmsnat/question/M1-a3f9c0'],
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

test('the search has its own route, with the words in the URL', () => {
  assert.equal(format(null, { name: 'search', q: '' }), '#/search')
  assert.equal(format(null, { name: 'search', q: 'Fakultät n!' }), '#/search/Fakult%C3%A4t%20n!')
  assert.deepEqual(parse('#/search'), { course: null, view: { name: 'search', q: '' } })
  assert.deepEqual(parse('#/search/'), { course: null, view: { name: 'search', q: '' } })
  assert.deepEqual(parse(format(null, { name: 'search', q: 'a/b #c' })), { course: null, view: { name: 'search', q: 'a/b #c' } })
  assert.deepEqual(parse('#/search/a/b'), { course: null, bad: true })
})

test('the about page has its own route outside every course', () => {
  assert.equal(format(null, { name: 'about' }), '#/about')
  assert.deepEqual(parse('#/about'), { course: null, view: { name: 'about' } })
  assert.deepEqual(parse('#/about/x'), { course: null, bad: true })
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
  assert.deepEqual(parse('#/c/tmsnat/lesson/M1/s0'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/lesson/M1/s2/x'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/question'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session/weekly'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session/subject'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/session/daily/x'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/exam'), start('tmsnat'))
  assert.deepEqual(parse('#/c/tmsnat/lesson/%E0%A4%A'), start('tmsnat'))   // a broken escape
  assert.deepEqual(parse('#/c/%E0%A4%A'), { course: null, bad: true })
})
