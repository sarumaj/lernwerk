// The mascot's decisions (app/src/mito.js): the rate limit per talk level, line picking without
// repeats, and which event an answer, a visit or a day earns.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { GAP, SETTLE, KIND, answerEvent, gate, greetingEvent, isPersonalBest, partOfDay, pickIndex, sideOf, streakEvent } from '../../app/src/mito.js'

test('taps and milestones always pass, reactions not when quiet', () => {
  for (const level of ['quiet', 'normal', 'chatty']) {
    assert.equal(gate({}, 'click', level, 0, true).ok, true)
    assert.equal(gate({}, 'goal', level, 0, true).ok, true)
    assert.equal(gate({}, 'right', level, 0, true).ok, level !== 'quiet')
  }
})

test('spontaneous lines: never when quiet or busy, at most one per gap, never over a fresh bubble', () => {
  assert.equal(gate({}, 'morning', 'quiet', 0, false).ok, false)
  assert.equal(gate({}, 'morning', 'normal', 0, true).ok, false)
  const first = gate({}, 'morning', 'normal', 1_000_000, false)
  assert.equal(first.ok, true)
  assert.equal(gate(first.memo, 'learn', 'normal', 1_000_000 + GAP.normal - 1, false).ok, false)
  assert.equal(gate(first.memo, 'learn', 'normal', 1_000_000 + GAP.normal, false).ok, true)
  assert.equal(gate(first.memo, 'learn', 'chatty', 1_000_000 + GAP.chatty, false).ok, true)
  // A reaction just now holds a spontaneous line back, even when the gap has passed.
  const reacted = gate(first.memo, 'right', 'normal', 1_000_000 + GAP.normal, false)
  assert.equal(gate(reacted.memo, 'learn', 'normal', 1_000_000 + GAP.normal + SETTLE - 1, false).ok, false)
  assert.equal(gate(reacted.memo, 'learn', 'normal', 1_000_000 + GAP.normal + SETTLE, false).ok, true)
})

test('a refused event leaves the memory alone; a reaction does not reset the spontaneous gap', () => {
  const memo = { any: 5, spontaneous: 5 }
  assert.equal(gate(memo, 'right', 'quiet', 10, false).memo, memo)
  assert.equal(gate(memo, 'right', 'normal', 10, false).memo.spontaneous, 5)
})

test('every event has a known kind', () => {
  for (const kind of Object.values(KIND)) assert.ok(['tap', 'milestone', 'reaction', 'spontaneous'].includes(kind))
})

test('pickIndex avoids the lines shown last and stays in range', () => {
  assert.equal(pickIndex(0), -1)
  assert.equal(pickIndex(1, [0, 0], () => 0.99), 0)
  assert.equal(pickIndex(2, [0], () => 0), 1)
  assert.equal(pickIndex(4, [0, 1], () => 0), 2)
  for (let i = 0; i < 200; i++) {
    const n = pickIndex(5, [3, 4], Math.random)
    assert.ok(n >= 0 && n <= 2)
  }
  assert.equal(pickIndex(3, [], () => 0.9999), 2)
})

test('answer streaks: 3, 6, 9 …, 5 and every 10', () => {
  assert.deepEqual([1, 2, 3, 4, 5, 6, 9, 10, 15, 20].map(streakEvent), [null, null, 'streak', null, 'streak5', 'streak', 'streak', 'streak10', 'streak', 'streak10'])
})

test('answerEvent: comfort after three misses, streaks, first in a subject, fast, right and wrong', () => {
  const base = { ok: true, conf: 'sure', secs: 50, target: 60, run: 1, misses: 0, firstInSubject: false }
  assert.equal(answerEvent(base).event, 'right')
  assert.equal(answerEvent({ ...base, secs: 10 }).event, 'fast')
  assert.equal(answerEvent({ ...base, secs: 10, conf: 'guess' }).event, 'right')
  assert.equal(answerEvent({ ...base, run: 3 }).event, 'streak')
  assert.equal(answerEvent({ ...base, run: 10 }).mood, 'party')
  assert.equal(answerEvent({ ...base, firstInSubject: true }).event, 'firstSubject')
  const miss = { ...base, ok: false, conf: 'unsure', run: 0, misses: 1 }
  assert.equal(answerEvent(miss).event, 'wrong')
  assert.equal(answerEvent({ ...miss, conf: 'sure', misses: 2 }).event, 'sureWrong')
  assert.equal(answerEvent({ ...miss, misses: 3 }).event, 'comfort')
  assert.equal(answerEvent({ ...miss, misses: 3, firstInSubject: true }).event, 'comfort')
})

test('greetings: once a day, by part of the day, welcome, back after three days, a night note', () => {
  const days = { 100: 4, 98: 2 }
  assert.equal(greetingEvent({ hour: 9, today: 101, seen: 101, days }), null)
  assert.equal(greetingEvent({ hour: 9, today: 101, seen: 100, days }), 'morning')
  assert.equal(greetingEvent({ hour: 14, today: 101, seen: null, days }), 'day')
  assert.equal(greetingEvent({ hour: 20, today: 101, seen: null, days }), 'evening')
  assert.equal(greetingEvent({ hour: 23, today: 101, seen: null, days }), 'night')
  assert.equal(greetingEvent({ hour: 3, today: 101, seen: null, days: {} }), 'night')
  assert.equal(greetingEvent({ hour: 9, today: 101, seen: null, days: {} }), 'welcome')
  assert.equal(greetingEvent({ hour: 9, today: 103, seen: null, days }), 'back')
  assert.equal(greetingEvent({ hour: 9, today: 102, seen: null, days }), 'morning')
  // Answers given today do not count as an earlier visit.
  assert.equal(greetingEvent({ hour: 9, today: 101, seen: null, days: { 101: 3 } }), 'welcome')
  assert.deepEqual([0, 4, 5, 10, 11, 17, 18, 22, 23].map(partOfDay), ['night', 'night', 'morning', 'morning', 'day', 'day', 'evening', 'evening', 'night'])
})

test('a personal best counts once, and only above a floor of earlier answers', () => {
  assert.equal(isPersonalBest({ 1: 12, 2: 13 }, 2), true)
  assert.equal(isPersonalBest({ 1: 12, 2: 14 }, 2), false)
  assert.equal(isPersonalBest({ 1: 12, 2: 12 }, 2), false)
  assert.equal(isPersonalBest({ 1: 5, 2: 6 }, 2), false)
  assert.equal(isPersonalBest({ 2: 30 }, 2), false)
})

test('sideOf drops Mito in the nearer half', () => {
  assert.equal(sideOf(10, 400), 'left')
  assert.equal(sideOf(390, 400), 'right')
})
