// The app's shared AudioContext (app/src/audio.js) with a stand-in context: made once, running
// while the music or Mito holds it and suspended once nobody does, a failed resume reported to
// the one who asked, and the duck passed on to the music.
import { test } from 'node:test'
import assert from 'node:assert/strict'

/** A context whose resume and suspend change its state at once, unless resume is told to fail. */
class FakeContext {
  constructor() { this.state = 'suspended'; this.listeners = []; this.fail = false; FakeContext.made++ }
  addEventListener(type, fn) { if (type === 'statechange') this.listeners.push(fn) }
  change(state) { this.state = state; this.listeners.forEach((f) => f()) }
  resume() { if (this.fail) return Promise.reject(new Error('refused')); this.change('running'); return Promise.resolve() }
  suspend() { this.change('suspended'); return Promise.resolve() }
}
FakeContext.made = 0
globalThis.window = { AudioContext: FakeContext }
const { audioContext, duck, existingContext, hasAudio, hold, holds, onDuck } = await import('../../app/src/audio.js')

test('one context, running while held, suspended once let go by all', async () => {
  assert.equal(hasAudio(), true)
  assert.equal(existingContext(), null)
  assert.equal(hold('mito', true), null, 'nothing to resume before the context is made')
  hold('mito', false)
  const ctx = audioContext()
  assert.equal(audioContext(), ctx)
  assert.equal(FakeContext.made, 1)
  await hold('music', true)
  assert.equal(ctx.state, 'running')
  assert.equal(hold('mito', true), null, 'already running')
  hold('music', false)
  assert.equal(ctx.state, 'running', 'Mito still holds it')
  assert.equal(holds('music'), false)
  hold('mito', false)
  assert.equal(ctx.state, 'suspended')
  // A failed resume rejects for the one who asked; the context stays suspended.
  ctx.fail = true
  await assert.rejects(hold('music', true))
  hold('music', false)
  ctx.fail = false
  assert.equal(ctx.state, 'suspended')
})

test('a duck reaches every registered listener until it unsubscribes', () => {
  const heard = []
  const off = onDuck((s) => heard.push(s))
  duck(1.5); duck(0)
  off()
  duck(2)
  assert.deepEqual(heard, [1.5, 0])
})
