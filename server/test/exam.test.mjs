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

