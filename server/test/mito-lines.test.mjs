// Mito's spoken lines (app/src/mitoLines.js): the text a line is spoken as, the pronunciations,
// the file name per voice and text, the list of every line, the mouth's envelope; and the
// repository's own lines, each with its entry in content/voice/lines.json.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'
import { allLines, hash64, openness, pronounce, spokenText, voiceFile } from '../../app/src/mitoLines.js'

const FILES = { weights: { sha256: 'a' }, voice: { sha256: 'b' } }
const VOICES = { seed: 1, voices: { de: { language: 'german', files: FILES, say: { ATP: 'A-T-P' } }, en: { language: 'english', files: FILES } } }

test('sentences with a placeholder and emoji are not spoken', () => {
  assert.equal(spokenText('{n} in a row! I am running hot.'), 'I am running hot.')
  assert.equal(spokenText('Day {n} of your streak! Regular practice is turning into a habit.'), 'Regular practice is turning into a habit.')
  assert.equal(spokenText('New personal best! {n} answers today.'), 'New personal best!')
  assert.equal(spokenText('Your first question in {s}!'), '')
  assert.equal(spokenText('🧬 DNA-Basenpaare:  A–T mit zwei.'), 'DNA-Basenpaare: A–T mit zwei.')
  assert.equal(spokenText('⚗️ Ein Mol.'), 'Ein Mol.')
  assert.equal(spokenText('Tick, tock … in the test the time is up.'), 'Tick, tock … in the test the time is up.')
})

test('pronunciations replace whole words only', () => {
  const say = { ATP: 'A-T-P', '°C': 'Grad Celsius', '5′': '5-Strich' }
  assert.equal(pronounce('Meine ATP-Synthase macht ATP.', say), 'Meine A-T-P-Synthase macht A-T-P.')
  assert.equal(pronounce('ATPase und dATP', say), 'ATPase und dATP')
  assert.equal(pronounce('Bei 37 °C, von 5′ nach 3′.', say), 'Bei 37 Grad Celsius, von 5-Strich nach 3′.')
  assert.equal(pronounce('Hallo.', undefined), 'Hallo.')
  // Numeric keys come first in an object's order; the longer written form still wins.
  assert.equal(pronounce('Von 5′ nach 3′, 3 Mal, 10 %.', { 3: 'drei', 10: 'zehn', '%': 'Prozent', '3′': 'Drei-Strich' }),
    'Von 5′ nach Drei-Strich, drei Mal, zehn Prozent.')
})

test('the hash is 64-bit FNV-1a over UTF-8', () => {
  assert.equal(hash64(''), 'cbf29ce484222325')
  assert.equal(hash64('a'), 'af63dc4c8601ec8c')
  assert.equal(hash64('foobar'), '85944171f73967e8')
  assert.notEqual(hash64('ä'), hash64('a'))
})

test('a file per voice and spoken text: other model, voice, seed or pronunciation, other file', () => {
  const name = voiceFile('de', 'Mehr ATP.', VOICES)
  const de = (change) => voiceFile('de', 'Mehr ATP.', { ...VOICES, voices: { de: { ...VOICES.voices.de, ...change } } })
  assert.match(name, /^de\/[0-9a-f]{16}$/)
  assert.equal(voiceFile('de', 'Mehr ATP.', VOICES), name)
  assert.notEqual(voiceFile('de', 'Mehr ATP!', VOICES), name)
  assert.notEqual(de({ language: 'german_24l' }), name)
  assert.notEqual(de({ files: { ...FILES, weights: { sha256: 'c' } } }), name, 'other weights')
  assert.notEqual(de({ files: { ...FILES, voice: { sha256: 'c' } } }), name, 'another preset voice')
  assert.notEqual(de({ say: {} }), name, 'another pronunciation')
  assert.notEqual(voiceFile('de', 'Mehr ATP.', { ...VOICES, seed: 2 }), name)
  assert.notEqual(voiceFile('de', 'Mehr ATP.', { ...VOICES, engine: { version: '4.1' } }), name)
  assert.notEqual(voiceFile('de', 'Mehr ATP.', { ...VOICES, encoding: 'v2' }), name, 'a new encoding renames every file')
  assert.equal(voiceFile('pl', 'Cześć.', VOICES), null, 'no voice for the language')
  assert.equal(voiceFile('de', '', VOICES), null, 'nothing to say')
})

test('every line: the app\'s per interface language, the tips in the course\'s language, no repeats', () => {
  const strings = {
    en: { 'mascot.click': ['Hi!', '{n} today. Nice.'], 'mascot.label': 'not a line', 'nav.today': 'Today' },
    de: { 'mascot.click': ['Hallo!', 'Hallo!'] },
  }
  const courses = [{ id: 'c', lang: 'de', subjects: [{ name: 'Bio', tips: ['🧬 Ein Tipp.', 'Hallo!'] }, { name: 'Leer' }] }]
  const lines = allLines(strings, courses, VOICES)
  assert.deepEqual(lines.map((l) => `${l.lang} ${l.spoken}`).sort(), ['de Ein Tipp.', 'de Hallo!', 'en Hi!', 'en Nice.'])
  assert.deepEqual(lines.map((l) => l.name), [...lines.map((l) => l.name)].sort())
  assert.equal(lines.find((l) => l.spoken === 'Ein Tipp.').from, 'c: Bio')
})

test('the mouth opens with the envelope\'s digits, 25 per second', () => {
  assert.equal(openness('09', 0), 0)
  assert.equal(openness('09', 0.05), 1)
  assert.equal(openness('09', 1), 0, 'past the end: shut')
  assert.equal(openness('', 0), 0)
  assert.equal(openness(undefined, 0), 0)
})

test('the repository\'s lines each have an entry in lines.json with the text spoken', async () => {
  globalThis.document ??= { documentElement: {} }
  const { STRINGS } = await import('../../app/src/i18n.js')
  const read = (p) => JSON.parse(readFileSync(new URL(`../../${p}`, import.meta.url), 'utf8'))
  const voices = read('content/voice/voices.json')
  const index = read('content/voice/lines.json')
  const courses = readdirSync(new URL('../../content/courses/', import.meta.url)).map((id) => read(`content/courses/${id}/course.json`))
  const lines = allLines(STRINGS, courses, voices)
  assert.ok(lines.length > 100)
  for (const l of lines) assert.equal(index[l.name]?.text, l.spoken, `${l.from}: ${l.spoken}`)
  assert.equal(Object.keys(index).length, lines.length)
})
