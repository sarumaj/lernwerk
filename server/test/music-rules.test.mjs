// The background music's rules (app/src/music.js): where it plays, the shuffle without repeats,
// the file format and the stored settings.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { DEFAULT_VOLUME, MOODS, audioFormat, musicMode, musicSource, nextTrack, readMusicPrefs, readTracks } from '../../app/src/music.js'
import { MOOD_NAMES } from '../../app/src/lofi.js'

test('music plays in lessons and free practice, is muted in timed views and off elsewhere', () => {
  for (const view of ['learn', 'lesson', 'session', 'recall', 'blitz']) assert.equal(musicMode(view), 'play', view)
  for (const view of ['exam', 'testday', 'facts']) assert.equal(musicMode(view), 'muted', view)
  for (const view of ['start', 'progress', 'sources', 'settings', 'music', 'result', 'admin', undefined]) assert.equal(musicMode(view), 'off', String(view))
})

/** A seeded generator, so the shuffles are repeatable. */
function seeded(seed) {
  let x = seed
  return () => { x = (x * 1103515245 + 12345) % 2 ** 31; return x / 2 ** 31 }
}

test('the shuffle plays every track once before any repeats, and a new round does not start with the last one', () => {
  const ids = Array.from({ length: 12 }, (_, i) => `t${i}`)
  for (let seed = 1; seed < 40; seed++) {
    const random = seeded(seed)
    let played = [], heard = []
    for (let i = 0; i < ids.length * 3; i++) {
      const next = nextTrack(ids, played, random)
      if (i % ids.length === 0 && heard.length) assert.notEqual(next.id, heard.at(-1), 'no repeat across rounds')
      heard.push(next.id)
      played = next.played
    }
    for (let round = 0; round < 3; round++) {
      assert.deepEqual([...heard.slice(round * ids.length, (round + 1) * ids.length)].sort(), [...ids].sort(), `round ${round} of seed ${seed}`)
    }
  }
})

test('the shuffle forgets tracks that are no longer listed and copes with one or none', () => {
  assert.equal(nextTrack([], ['a']), null)
  assert.deepEqual(nextTrack(['a'], ['a']), { id: 'a', played: ['a'] })
  const next = nextTrack(['a', 'b'], ['gone', 'a'], () => 0)
  assert.deepEqual(next, { id: 'b', played: ['a', 'b'] })
  assert.equal(nextTrack(['a', 'b', 'c'], [], () => 0.9999999).id, 'c')
})

test('Opus in WebM where the browser plays it, else AAC', () => {
  assert.equal(audioFormat((type) => (type.includes('opus') ? 'probably' : '')), 'webm')
  assert.equal(audioFormat(() => ''), 'm4a')
})

test('stored settings are cleaned', () => {
  const none = { volume: DEFAULT_VOLUME, played: [], source: null, mood: 'focus' }
  assert.deepEqual(readMusicPrefs(null), none)
  assert.deepEqual(readMusicPrefs('not json'), none)
  assert.deepEqual(readMusicPrefs(JSON.stringify({ volume: 3, played: ['a', 4, 'b'] })), { ...none, volume: 1, played: ['a', 'b'] })
  assert.equal(readMusicPrefs(JSON.stringify({ volume: -1 })).volume, 0)
  assert.deepEqual(readMusicPrefs(JSON.stringify({ source: 'generated', mood: 'night' })), { ...none, source: 'generated', mood: 'night' })
  assert.deepEqual(readMusicPrefs(JSON.stringify({ source: 'radio', mood: 'loud' })), none)
})

test('the generator\'s moods are the ones the settings know', () => {
  assert.deepEqual(MOODS, MOOD_NAMES)
})

test('musicSource keeps the chosen source if it is here, else falls back', () => {
  const both = { tracks: true, generator: true }
  assert.equal(musicSource(null, both), 'tracks')
  assert.equal(musicSource('generated', both), 'generated')
  assert.equal(musicSource('tracks', both), 'tracks')
  // The offline file and a server without music: the generator.
  assert.equal(musicSource('tracks', { tracks: false, generator: true }), 'generated')
  assert.equal(musicSource(null, { tracks: false, generator: true }), 'generated')
  // No Web Audio: the tracks, whatever was chosen.
  assert.equal(musicSource('generated', { tracks: true, generator: false }), 'tracks')
  assert.equal(musicSource('generated', { tracks: false, generator: false }), null)
})

test('readTracks keeps the usable tracks of a list', () => {
  assert.equal(readTracks(null), null)
  assert.equal(readTracks({ tracks: [] }), null)
  assert.deepEqual(readTracks({ tracks: [{ id: 'a', title: 'A', artist: 'X' }, { id: '../b', title: 'B', artist: 'Y' }, { id: 'c' }] }), [{ id: 'a', title: 'A', artist: 'X' }])
})
