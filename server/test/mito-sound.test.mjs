// Mito's sound (app/src/mitoSound.js) in a stand-in for an AudioContext: a babble starts one blip
// per note at its time, effects play and end, stop() ends what still sounds. The sound itself is
// checked by listening (a rendered sample, see the pull request).
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { createMitoSound } from '../../app/src/mitoSound.js'
import { babble } from '../../app/src/mitoVoice.js'

function param() {
  const p = { value: 0, calls: [] }
  for (const name of ['setValueAtTime', 'linearRampToValueAtTime', 'exponentialRampToValueAtTime', 'setTargetAtTime', 'cancelScheduledValues']) {
    p[name] = (...args) => { p.calls.push([name, ...args]); return p }
  }
  return p
}

/** A context that only records the sources it starts (kind, time, node) and their stops. */
function fakeContext() {
  const ctx = { currentTime: 0, sampleRate: 8000, starts: [] }
  const node = (kind) => {
    const own = { kind, stops: [], connect: (to) => to, disconnect() {}, stop: (at) => own.stops.push(at) }
    own.start = (at = 0) => ctx.starts.push({ kind, at, node: own })
    return new Proxy(own, { get: (o, k) => (k in o ? o[k] : typeof k === 'string' ? (o[k] = param()) : undefined), set: (o, k, v) => { o[k] = v; return true } })
  }
  for (const kind of ['Gain', 'BiquadFilter', 'BufferSource', 'Oscillator', 'WaveShaper']) ctx[`create${kind}`] = () => node(kind)
  ctx.createBuffer = (channels, length) => { const data = Array.from({ length: channels }, () => new Float32Array(length)); return { getChannelData: (c) => data[c] } }
  ctx.destination = node('Destination')
  return ctx
}

test('a babble starts two oscillators per note, at the note times, and ends where the plan does', () => {
  const ctx = fakeContext()
  const sound = createMitoSound(ctx)
  const voice = babble('Hi, I am Mito!', 'click')
  const end = sound.speak(voice, 1)
  assert.equal(ctx.starts.length, voice.notes.length * 2)
  assert.deepEqual([...new Set(ctx.starts.map((s) => s.at))], voice.notes.map((n) => 1 + n.at))
  assert.equal(end, 1 + voice.duration)
  assert.ok(ctx.starts.every((s) => s.node.stops.at(-1) <= end + 0.02))
})

test('every effect plays and ends within a second; an unknown one does nothing', () => {
  for (const name of ['pop', 'giggle', 'whoosh', 'fanfare', 'yawn']) {
    const ctx = fakeContext()
    const end = createMitoSound(ctx).fx(name, 0)
    assert.ok(ctx.starts.length > 0, name)
    assert.ok(end > 0 && end <= 1, `${name}: ${end}`)
    assert.ok(ctx.starts.every((s) => s.node.stops.at(-1) <= 1.2), name)
  }
  const ctx = fakeContext()
  assert.equal(createMitoSound(ctx).fx('nope', 2), 2)
  assert.equal(ctx.starts.length, 0)
})

test('stop() ends what still sounds at once, and nothing after it', () => {
  const ctx = fakeContext()
  const sound = createMitoSound(ctx)
  sound.fx('fanfare', 0)
  sound.speak(babble('Daily goal reached! Well done today.', 'goal'), 0.5)
  ctx.currentTime = 0.6
  sound.stop()
  assert.ok(ctx.starts.every((s) => s.node.stops.at(-1) <= 0.6 + 0.08 + 1e-9))
  const before = ctx.starts.length
  sound.stop()
  assert.equal(ctx.starts.length, before)
})
