// Mito's voice, without sound (app/src/mitoVoice.js): the mood per event, the effect per event,
// the syllables of a line and its babble (seeded by the text, capped, shaped by punctuation).
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { CELEBRATE, KIND, gate } from '../../app/src/mito.js'
import { MAX_SECONDS, MAX_SYLLABLES, VOICE, babble, effectOf, hash, moodOf, soundPlan, syllables } from '../../app/src/mitoVoice.js'

test('every event has a mood with a voice: bright for success, low after a mistake, sleepy at night, curious for tips', () => {
  for (const event of Object.keys(KIND)) assert.ok(VOICE.moods[moodOf(event)], event)
  for (const e of ['right', 'streak10', 'goal', 'best']) assert.equal(moodOf(e), 'happy')
  for (const e of ['wrong', 'sureWrong', 'comfort']) assert.equal(moodOf(e), 'calm')
  assert.equal(moodOf('night'), 'sleepy'); assert.equal(moodOf('wake'), 'sleepy')
  assert.equal(moodOf('tip'), 'curious')
  assert.equal(moodOf('unknown'), 'neutral')
  assert.ok(VOICE.moods.happy.pitch > VOICE.moods.calm.pitch && VOICE.moods.calm.rate > VOICE.moods.happy.rate)
  assert.ok(VOICE.moods.sleepy.rate > VOICE.moods.calm.rate && VOICE.moods.sleepy.pitch < VOICE.moods.calm.pitch)
})

test('effects: confetti a fanfare, tickle a giggle, spin a whoosh, waking a yawn, any other tap a pop, the rest none', () => {
  for (const e of CELEBRATE) assert.equal(effectOf(e).fx, 'fanfare')
  assert.equal(effectOf('tickle').fx, 'giggle')
  assert.equal(effectOf('spin').fx, 'whoosh')
  assert.equal(effectOf('wake').fx, 'yawn')
  assert.equal(effectOf('click').fx, 'pop'); assert.equal(effectOf('tip').fx, 'pop')
  assert.equal(effectOf('right').fx, null); assert.equal(effectOf('morning').fx, null)
  // The babble waits for the effect.
  for (const e of ['goal', 'tickle', 'spin', 'wake', 'click']) assert.ok(effectOf(e).voiceAt > 0)
})

test('syllables: one per vowel group, umlauts and y as vowels, pauses after words and punctuation, symbols silent', () => {
  assert.deepEqual(syllables('Hallo Welt.').map((s) => s.vowel), ['a', 'o', 'e'])
  assert.deepEqual(syllables('Hallo Welt.').map((s) => s.pause), [null, 'word', 'stop'])
  assert.equal(syllables('Hallo Welt.').at(-1).mark, '.')
  assert.deepEqual(syllables('Grüß dich, my friend!').map((s) => s.vowel), ['u', 'i', 'i', 'i'])
  assert.equal(syllables('Grüß dich, my friend!')[1].pause, 'comma')
  assert.equal(syllables('Wow ?').at(-1).mark, '?')
  assert.deepEqual(syllables('🧬 🎉'), [])
  // Numbers and words without vowels still babble; long words at most four syllables.
  assert.equal(syllables('10').length, 1)
  assert.equal(syllables('Elektronentransportkette').length, 4)
})

test('a babble is the same for the same line and differs for another one', () => {
  const a = babble('Hi, I am Mito!', 'click'), b = babble('Hi, I am Mito!', 'click')
  assert.deepEqual(a, b)
  assert.notDeepEqual(babble('Hi, I am Mito?', 'click').notes.map((n) => n.pitch), a.notes.map((n) => n.pitch))
  assert.equal(hash('abc'), hash('abc'))
  assert.notEqual(hash('abc'), hash('abd'))
})

test('notes run forward without overlap, inside the voice range, and long lines stop at the cap', () => {
  const long = 'Mitochondrien sind die Kraftwerke der Zelle. '.repeat(10)
  for (const [text, event] of [['Hi, I am Mito!', 'click'], [long, 'right'], [long, 'night'], ['10 in a row!', 'streak10']]) {
    const { notes, duration } = babble(text, event)
    assert.ok(notes.length > 0)
    assert.ok(notes.length <= MAX_SYLLABLES)
    assert.ok(duration <= MAX_SECONDS + 1e-9, `${event}: ${duration}`)
    for (let i = 1; i < notes.length; i++) assert.ok(notes[i].at >= notes[i - 1].at + notes[i - 1].len - 1e-9)
    for (const n of notes) {
      assert.ok(n.pitch > VOICE.base - 12 && n.pitch < VOICE.base + 12, String(n.pitch))
      assert.ok(n.gain > 0 && n.gain <= 1)
      assert.ok('aeiou'.includes(n.vowel))
    }
  }
  assert.ok(babble(long, 'right').notes.length < syllables(long).length, 'the long line is cut')
  assert.deepEqual(babble('🎉', 'goal'), { mood: 'happy', notes: [], duration: 0 })
})

test('moods shape the voice: happy is higher and quicker than calm; a question rises at its end', () => {
  const line = 'Das war leider falsch, aber gleich klappt es'
  const mean = (b) => b.notes.reduce((s, n) => s + n.pitch, 0) / b.notes.length
  const happy = babble(line, 'right'), calm = babble(line, 'wrong')
  assert.ok(mean(happy) > mean(calm))
  assert.ok(happy.duration < calm.duration)
  const asked = babble('Kommst du mit?', 'click'), said = babble('Kommst du mit.', 'click')
  assert.ok(asked.notes.at(-1).pitch > said.notes.at(-1).pitch + 3)
})

test('the sound plan of a line: effect, babble and its delay', () => {
  const plan = soundPlan('goal', 'Daily goal reached!')
  assert.equal(plan.fx, 'fanfare')
  assert.equal(plan.voice.mood, 'happy')
  assert.ok(plan.voiceAt > 0 && plan.voice.notes.length > 0)
})

test('the quiet talk level stays silent for spontaneous lines: they never reach the voice', () => {
  for (const event of Object.keys(KIND).filter((e) => KIND[e] === 'spontaneous')) assert.equal(gate({}, event, 'quiet', 1e9, false).ok, false, event)
})
