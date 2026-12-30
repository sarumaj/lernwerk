// Mito's sounds in the page: on only when the learner switched them on (Mito's settings, off by
// default), made in the app's shared AudioContext (audio.js) once a learner's action allows
// sound, silent while the page is hidden. Each line stops the one before; the music dips while
// Mito speaks. Mascot.jsx decides when a line is shown at all (never in timed tasks, spontaneous
// lines never at the quiet talk level); what it sounds like comes from mitoVoice.js, the synthesis
// from mitoSound.js.
import { audioContext, duck, existingContext, hasAudio, hold } from './audio.js'
import { createMitoSound } from './mitoSound.js'
import { soundPlan } from './mitoVoice.js'

let on = false
let sound = null
let release = 0
let line = 0                  // the latest line: a resume that ends after a newer line or a silence is dropped
const LEAD = 0.03             // seconds from a line to its first sound

/** Whether the page has a learner's action right now, which browsers need before sound. */
const activated = () => (typeof navigator !== 'undefined' && navigator.userActivation ? navigator.userActivation.isActive : true)

/**
 * Makes the sound; call it only in a learner's action (a tap, a click, a key, switching sounds
 * on). A no-op while sounds are off, once made, or without Web Audio.
 */
export function unlock() {
  if (!on || sound || !hasAudio() || !activated()) return
  try { sound = createMitoSound(audioContext()) } catch { sound = null }
}

/** Sounds on or off (Mito's setting); off ends what still sounds. Makes nothing: see unlock(). */
export function setSoundOn(next) {
  on = next
  if (!on) silence()
}

/**
 * Mito says a line: the event's effect, then the babble of the text. Planned once the context
 * runs, so nothing waits in a suspended context to sound later.
 */
export function speak(event, text) {
  if (!on || !sound || document.hidden) return
  silence()
  clearTimeout(release)
  const mine = ++line
  const ctx = existingContext()
  const go = () => {
    if (mine !== line || !on || document.hidden || ctx.state !== 'running') { if (mine === line) letGo(0); return }
    const plan = soundPlan(event, text)
    const start = ctx.currentTime + LEAD
    let end = start
    if (plan.fx) end = sound.fx(plan.fx, start)
    if (plan.voice.notes.length) end = Math.max(end, sound.speak(plan.voice, start + plan.voiceAt))
    const seconds = end - start + 0.15
    duck(seconds)
    letGo(seconds + 0.2)
  }
  const resuming = hold('mito', true)
  if (resuming) resuming.then(go, () => { if (mine === line) letGo(0) })
  else go()
}

/** Lets the context go after that many seconds: it may be suspended once nobody holds it. */
function letGo(seconds) {
  clearTimeout(release)
  release = setTimeout(() => hold('mito', false), seconds * 1000)
}

/** Ends whatever Mito still says (the bubble closed, Mito was hidden, the page went away). */
export function silence() {
  line++
  if (!sound) return
  sound.stop()
  duck(0)
  // A moment for the fade before the context may be suspended.
  letGo(0.12)
}

if (typeof document !== 'undefined') document.addEventListener('visibilitychange', () => { if (document.hidden) silence() })
