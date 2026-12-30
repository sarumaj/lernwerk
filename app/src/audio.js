// The app's one AudioContext, shared by the generated lo-fi (Music.jsx) and Mito's sounds
// (mitoAudio.js). It is made at the first sound a learner asks for (in a click or a key press:
// browsers allow sound only then) and runs while any of its users holds it; with none it is
// suspended, which freezes the lo-fi's planned notes in time. Music can be lowered for a moment
// (duck) while Mito speaks.

let ctx = null
const holders = new Set()
const duckers = new Set()

const AudioCtx = () => (typeof window === 'undefined' ? null : window.AudioContext || window.webkitAudioContext || null)

/** Whether this browser has Web Audio. */
export const hasAudio = () => !!AudioCtx()

/** The context, made now if there is none yet (call it from a learner's action); throws without Web Audio. */
export function audioContext() {
  if (!ctx) {
    ctx = new (AudioCtx())()
    // A resume started here has no caller to tell: its failure is the holders' next apply.
    ctx.addEventListener('statechange', () => apply()?.catch(() => {}))
  }
  return ctx
}

/** The context if it was made, else null. */
export const existingContext = () => ctx

/**
 * One user's claim on the context: on keeps it running, off lets it go (suspended once nobody
 * holds it). Returns the resume's promise while it is starting, else null.
 */
export function hold(name, on) {
  if (on) holders.add(name); else holders.delete(name)
  return apply()
}

/** Whether a user holds the context now. */
export const holds = (name) => holders.has(name)

function apply() {
  if (!ctx) return null
  if (holders.size && ctx.state === 'suspended') return ctx.resume()
  if (!holders.size && ctx.state === 'running') ctx.suspend().catch(() => {})
  return null
}

/** Registers fn(seconds) that lowers the music for that long; returns the unsubscribe function. */
export const onDuck = (fn) => { duckers.add(fn); return () => duckers.delete(fn) }
/** Lowers the music for a while (Mito speaks over it). */
export const duck = (seconds) => duckers.forEach((f) => f(seconds))
