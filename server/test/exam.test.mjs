// Drawing an exam (app/src/exam.js): the answer-format cap of formatShare, for plain and grouped
// exams, with and without enough uncapped questions; checked over many random draws.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { drawExam } from '../../app/src/exam.js'

const shuffle = (arr) => {
  const a = [...arr]
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] }
  return a
}
const subjectOf = (q) => q.s
const items = (n, extra) => Array.from({ length: n }, (_, i) => ({ id: `${extra.format || 'x'}${extra.passage || ''}-${i}`, s: 'A', ...extra }))
const count = (qs, f) => qs.filter((q) => q.format === f).length

test('a plain exam draws at most floor(share x count) items of a capped format', () => {
  const pool = [...items(30, { format: 'i-iii' }), ...items(30, {})]
  const exam = { subjects: ['A'], count: 20, formatShare: { 'i-iii': 0.6 } }
  for (let run = 0; run < 200; run++) {
    const qs = drawExam(exam, pool, subjectOf, shuffle)
    assert.equal(qs.length, 20)
    assert.equal(new Set(qs).size, 20)
    assert.ok(count(qs, 'i-iii') <= 12)
  }
})

test('without formatShare the draw is unchanged: any mix, proportional per subject', () => {
  const pool = [...items(40, { format: 'i-iii' }), ...items(10, { s: 'B' })]
  const qs = drawExam({ subjects: ['A', 'B'], count: 10 }, pool, subjectOf, shuffle)
  assert.equal(qs.length, 10)
  assert.equal(qs.filter((q) => q.s === 'B').length, 2)
})

test('a pool without enough uncapped items still fills the exam', () => {
  const pool = [...items(18, { format: 'i-iii' }), ...items(4, {})]
  const qs = drawExam({ subjects: ['A'], count: 20, formatShare: { 'i-iii': 0.2 } }, pool, subjectOf, shuffle)
  assert.equal(qs.length, 20)
  assert.equal(count(qs, 'i-iii'), 16)
})

test('a grouped exam skips passages that would pass the cap and keeps passages whole', () => {
  const passages = ['T1', 'T2', 'T3', 'T4', 'T5'].map((p) => items(5, { passage: p }))
  const capped = ['T6', 'T7', 'T8', 'T9'].map((p) => items(5, { passage: p, format: 'i-iii' }))
  const pool = [...passages, ...capped].flat()
  const exam = { subjects: ['A'], count: 20, kind: 'grouped', formatShare: { 'i-iii': 0.3 } }
  for (let run = 0; run < 200; run++) {
    const qs = drawExam(exam, pool, subjectOf, shuffle)
    assert.equal(qs.length, 20)
    assert.ok(count(qs, 'i-iii') <= 5)
    for (let i = 0; i < 20; i += 5) assert.equal(new Set(qs.slice(i, i + 5).map((q) => q.passage)).size, 1)
  }
})

test('a grouped exam with mixed passages finds an order that keeps the cap', () => {
  const mixed = (p, k) => Array.from({ length: 5 }, (_, i) => ({ id: `${p}-${i}`, s: 'A', passage: p, ...(i < k ? { format: 'i-iii' } : {}) }))
  const pool = [...mixed('P1', 4), ...mixed('P2', 2), ...mixed('P3', 2)]
  const exam = { subjects: ['A'], count: 10, kind: 'grouped', formatShare: { 'i-iii': 0.5 } }
  for (let run = 0; run < 100; run++) assert.ok(count(drawExam(exam, pool, subjectOf, shuffle), 'i-iii') <= 5)
})


// The course's Text pool in miniature: passages of five and of six questions. A grouped draw
// never cuts a passage: it adds whole passages until it has at least count questions.
const passage = (p, size, capped) => Array.from({ length: size }, (_, i) => ({ id: `${p}-${i}`, s: 'A', passage: p, ...(i < capped ? { format: 'i-iii' } : {}) }))
const sizes = (qs) => qs.reduce((m, q) => m.set(q.passage, (m.get(q.passage) || 0) + 1), new Map())

test('a grouped exam takes whole passages only, also those of six questions', () => {
  const pool = [
    ...['T1', 'T2', 'T3', 'T4', 'T5'].flatMap((p) => passage(p, 5, 0)),
    ...['T6', 'T7', 'T8'].flatMap((p) => passage(p, 6, 5)),
    ...['T9', 'T10', 'T11'].flatMap((p) => passage(p, 5, 3)),
  ]
  const size = sizes(pool)
  const exam = { subjects: ['A'], count: 20, kind: 'grouped', formatShare: { 'i-iii': 0.8 } }
  const seen = new Set()
  for (let run = 0; run < 500; run++) {
    const qs = drawExam(exam, pool, subjectOf, shuffle)
    assert.ok(qs.length >= 20 && qs.length <= 23, `${qs.length} questions`)
    assert.equal(new Set(qs).size, qs.length)
    for (const [p, n] of sizes(qs)) { assert.equal(n, size.get(p), `${p} cut to ${n}`); seen.add(p) }
    // Each passage's questions stay together and in file order.
    const order = qs.map((q) => q.passage).filter((p, i, a) => p !== a[i - 1])
    assert.equal(order.length, new Set(order).size)
    assert.ok(count(qs, 'i-iii') <= Math.floor(0.8 * qs.length))
  }
  for (const p of ['T6', 'T7', 'T8']) assert.ok(seen.has(p), `${p} never drawn`)
})

test('a grouped exam with passages of six draws four of them: 24 questions, not 20', () => {
  const pool = ['P1', 'P2', 'P3', 'P4', 'P5'].flatMap((p) => passage(p, 6, 0))
  const qs = drawExam({ subjects: ['A'], count: 20, kind: 'grouped' }, pool, subjectOf, shuffle)
  assert.equal(qs.length, 24)
  assert.equal(sizes(qs).size, 4)
})

test('a grouped exam caps a format by the questions drawn once they pass the count', () => {
  // Four passages of 6 with 5 capped each: 20 of 24 capped is over floor(0.8 x 24) = 19, so a
  // fourth such passage is skipped for an uncapped one.
  const pool = [...['C1', 'C2', 'C3', 'C4'].flatMap((p) => passage(p, 6, 5)), ...passage('U1', 5, 0)]
  const exam = { subjects: ['A'], count: 20, kind: 'grouped', formatShare: { 'i-iii': 0.8 } }
  for (let run = 0; run < 200; run++) {
    const qs = drawExam(exam, pool, subjectOf, shuffle)
    assert.equal(qs.length, 23)
    assert.equal(count(qs, 'i-iii'), 15)
    assert.ok(sizes(qs).has('U1'))
  }
})

test('a grouped exam that random orders keep failing ends in the build check\'s order, within the cap', () => {
  // In file order X, Y, A, B, taking X first blocks the rest (cap 4 of 10); A and B together fit.
  const pool = [...passage('X', 5, 3), ...passage('Y', 5, 3), ...passage('A', 5, 2), ...passage('B', 5, 2)]
  const unshuffled = (arr) => [...arr]
  const qs = drawExam({ subjects: ['A'], count: 10, kind: 'grouped', formatShare: { 'i-iii': 0.4 } }, pool, subjectOf, unshuffled)
  assert.deepEqual([...sizes(qs).keys()], ['A', 'B'])
  assert.equal(count(qs, 'i-iii'), 4)
})
