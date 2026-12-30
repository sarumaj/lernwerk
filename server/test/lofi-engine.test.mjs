// The generated lo-fi's player (app/src/lofiEngine.js) in a stand-in for an AudioContext: it plans
// notes ahead only up to the time asked and never into the past, a skip and a new mood cut the
// song's notes at a fade and start the next song, hold() and stop() end the
// planning. The sound itself is checked by listening (rendered samples).
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { createLofi } from '../../app/src/lofiEngine.js'

/** An AudioParam: remembers its value and the automation calls made on it. */
function param() {
  const p = { value: 0, calls: [] }
  for (const name of ['setValueAtTime', 'linearRampToValueAtTime', 'exponentialRampToValueAtTime', 'setTargetAtTime', 'cancelScheduledValues']) {
    p[name] = (...args) => { p.calls.push([name, ...args]); return p }
  }
  return p
}

/**
 * A context that only records: every node answers any property with an AudioParam, start() of a
 * source is logged with its time and node, stop() calls on the node.
 */
function fakeContext() {
  const ctx = { currentTime: 0, sampleRate: 8000, starts: [] }
  const node = (kind) => {
    const own = { kind, stops: [], connect: (to) => to, disconnect() {}, stop: (at) => own.stops.push(at) }
    own.start = (at = 0) => ctx.starts.push({ kind, at, node: own })
    return new Proxy(own, { get: (o, k) => (k in o ? o[k] : typeof k === 'string' ? (o[k] = param()) : undefined), set: (o, k, v) => { o[k] = v; return true } })
  }
  for (const kind of ['Gain', 'BiquadFilter', 'BufferSource', 'Convolver', 'Delay', 'DynamicsCompressor', 'Oscillator', 'StereoPanner', 'WaveShaper']) ctx[`create${kind}`] = () => node(kind)
  ctx.createBuffer = (channels, length) => { const data = Array.from({ length: channels }, () => new Float32Array(length)); return { getChannelData: (c) => data[c] } }
  ctx.destination = node('Destination')
  return ctx
}

test('plans the notes up to the time asked, never further', () => {
  const ctx = fakeContext()
  const lofi = createLofi(ctx, { mood: 'focus', seed: 3 })
  lofi.scheduleUntil(4)
  const notes = ctx.starts.filter((s) => s.kind === 'Oscillator' && s.at > 0.05)
  assert.ok(notes.length > 0)
  assert.ok(notes.every((s) => s.at <= 4.1), 'nothing planned past the lookahead')
  assert.equal(lofi.song.mood, 'focus')
  const before = ctx.starts.length
  lofi.scheduleUntil(4)
  assert.equal(ctx.starts.length, before, 'asking again for the same time plans nothing new')
})

test('a new mood fades the song out and the next song is in that mood', () => {
  const ctx = fakeContext()
  const lofi = createLofi(ctx, { mood: 'focus', seed: 3 })
  lofi.scheduleUntil(2)
  const first = lofi.song
  ctx.currentTime = 2
  lofi.setMood('night')
  assert.equal(lofi.mood, 'night')
  assert.deepEqual(lofi.song, first, 'the song playing goes on while it fades')
  lofi.scheduleUntil(10)
  assert.equal(lofi.song.mood, 'night')
  assert.ok(lofi.song.bpm >= 70 && lofi.song.bpm <= 78)
})

test('skip starts another song after a fade that is not undone; a second skip does nothing more', () => {
  const ctx = fakeContext()
  const lofi = createLofi(ctx, { mood: 'dreamy', seed: 4 })
  lofi.scheduleUntil(6)
  const first = lofi.song
  const old = ctx.starts.filter((s) => s.at > 0.05).map((s) => s.node)
  ctx.currentTime = 2
  lofi.skip(); lofi.skip()
  // Every note of the old song stops by the fade's end (now + lookahead), none rings on.
  assert.ok(old.length > 0)
  assert.ok(old.every((n) => n.stops.at(-1) <= 2 + 1.6 + 1e-9), 'old notes cut at the fade')
  // Notes planned during the fade end with it too.
  const before = ctx.starts.length
  lofi.scheduleUntil(3.5)
  assert.ok(ctx.starts.slice(before).every((s) => s.node.stops.at(-1) <= 2 + 1.6 + 1e-9))
  lofi.scheduleUntil(10)
  assert.notDeepEqual(lofi.song, first)
  assert.equal(lofi.song.mood, 'dreamy')
})

test('a timer that ran late plans no backlog: missed notes are left out', () => {
  const ctx = fakeContext()
  const lofi = createLofi(ctx, { mood: 'focus', seed: 2 })
  lofi.scheduleUntil(2)
  ctx.currentTime = 600
  const before = ctx.starts.length
  lofi.scheduleUntil(601.5)
  const added = ctx.starts.slice(before)
  assert.ok(added.length > 0 && added.length < 300, `${added.length} sources`)
  assert.ok(added.every((s) => s.at >= 599.9), 'nothing planned in the past')
})

test('hold() pauses the planning, start() goes on', async () => {
  const ctx = fakeContext()
  const lofi = createLofi(ctx, { mood: 'night', seed: 1 })
  lofi.start()
  lofi.hold()
  const planned = ctx.starts.length
  ctx.currentTime = 20
  await new Promise((resolve) => setTimeout(resolve, 300))
  assert.equal(ctx.starts.length, planned)
  lofi.start()
  assert.ok(ctx.starts.length > planned)
  lofi.stop()
})

test('start() keeps planning with a timer, stop() ends it and fades out', async () => {
  const ctx = fakeContext()
  const lofi = createLofi(ctx, { mood: 'focus', seed: 1 })
  lofi.start()
  lofi.start()
  const planned = ctx.starts.length
  assert.ok(planned > 0)
  lofi.stop()
  assert.ok(lofi.output.gain.calls.some(([name, to]) => name === 'setTargetAtTime' && to === 0))
  ctx.currentTime = 30
  await new Promise((resolve) => setTimeout(resolve, 300))
  assert.equal(ctx.starts.length, planned, 'nothing planned after stop()')
})
