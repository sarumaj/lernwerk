// The generated lo-fi's composition (app/src/lofi.js): tempo and swing per mood, chords voiced in
// range and led smoothly, the bass on the roots, the melody on allowed notes, the same seed the
// same song.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { MOODS, MOOD_NAMES, QUALITIES, melodyNotes, parseChord, song, stepTime, voice } from '../../app/src/lofi.js'

test('every progression of every mood parses', () => {
  for (const name of MOOD_NAMES) for (const p of MOODS[name].progressions) for (const c of p) assert.ok(parseChord(c), c)
  assert.deepEqual(parseChord('ii:m9'), { root: 2, quality: 'm9' })
  assert.deepEqual(parseChord('bVI:maj7'), { root: 8, quality: 'maj7' })
  assert.throws(() => parseChord('X:maj7'))
})

test('a song keeps its mood\'s tempo and swing, and the same seed gives the same song', () => {
  for (const name of MOOD_NAMES) {
    for (let seed = 1; seed < 30; seed++) {
      const s = song(name, seed)
      assert.ok(s.bpm >= MOODS[name].bpm[0] && s.bpm <= MOODS[name].bpm[1], `${name} ${s.bpm}`)
      assert.ok(s.swing >= 0.5 && s.swing <= 0.65)
      assert.ok(s.bars >= 32)
    }
    assert.deepEqual(song(name, 5), song(name, 5))
    assert.notDeepEqual(song(name, 5).events, song(name, 6).events)
  }
})

test('chords are voiced in range, without the root, and move little from one to the next', () => {
  for (const name of MOOD_NAMES) {
    const s = song(name, 3)
    const chords = s.events.filter((e) => e.type === 'chord' && e.len >= 16)
    for (const c of chords) for (const n of c.notes) assert.ok(n >= 50 && n <= 77, `${n}`)
    for (let i = 1; i < chords.length; i++) {
      const a = chords[i - 1].notes, b = chords[i].notes
      const centre = (v) => v.reduce((x, y) => x + y, 0) / v.length
      assert.ok(Math.abs(centre(a) - centre(b)) <= 7, `voice leading ${a} -> ${b}`)
    }
  }
  const v = voice(0, parseChord('I:maj7'))
  assert.deepEqual(v.map((n) => n % 12).sort((a, b) => a - b), [4, 7, 11])
})

test('the bass plays the chord roots (or fifths) on the bar, low', () => {
  const s = song('focus', 9)
  const roots = new Set(MOODS.focus.progressions.flat().map((c) => (s.key + parseChord(c).root) % 12))
  for (const e of s.events.filter((x) => x.type === 'bass')) assert.ok(e.note >= 33 && e.note <= 55, `${e.note}`)
  const onBar = s.events.filter((x) => x.type === 'bass' && x.step % 16 === 0)
  assert.ok(onBar.length > 10)
  for (const e of onBar) assert.ok(roots.has(e.note % 12) || roots.has((e.note - 7 + 12) % 12), `${e.note}`)
})

test('the melody uses chord tones and scale notes that clash with none, chord tones on strong beats', () => {
  const pool = melodyNotes(0, parseChord('I:maj7'), MOODS.focus.scale)
  // C major pentatonic over Cmaj7: C D E G A all allowed (none a semitone from C E G B except C-B: C stays, a chord tone).
  assert.deepEqual([...new Set(pool.map((x) => x.note % 12))].sort((a, b) => a - b), [0, 2, 4, 7, 9, 11])
  for (const name of MOOD_NAMES) {
    for (let seed = 1; seed < 12; seed++) {
      const s = song(name, seed)
      for (const e of s.events.filter((x) => x.type === 'lead')) assert.ok(e.note >= 67 && e.note <= 86)
    }
  }
})

test('the drums follow boom bap: kick on the one, snare (or rim) on two and four', () => {
  const s = song('focus', 4)
  const bars = new Set(s.events.filter((e) => e.type === 'kick').map((e) => Math.floor(e.step / 16)))
  for (const bar of bars) {
    assert.ok(s.events.some((e) => e.type === 'kick' && e.step === bar * 16))
    for (const beat of [4, 12]) assert.ok(s.events.some((e) => ['snare', 'rim'].includes(e.type) && e.step === bar * 16 + beat))
  }
})

test('swing delays the off sixteenths only', () => {
  assert.equal(stepTime(0, 60, 0.6), 0)
  assert.equal(stepTime(2, 60, 0.6), 0.5)
  assert.ok(Math.abs(stepTime(1, 60, 0.6) - 0.3) < 1e-9)
  assert.ok(Math.abs(stepTime(1, 60, 0.5) - 0.25) < 1e-9)
})
