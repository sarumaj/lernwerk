// Mito's voice in the page. Every line was spoken in advance by an open voice model
// (scripts/mito_voice.mjs; the voices in content/voice/voices.json); a line's file is fetched
// from the server only when Mito says it (server/voice.mjs), and the browser caches it. A line
// without a file (a protected course's tip, the offline file, a file that failed to load) is
// spoken by the browser's speech synthesis instead, if it has one.
//
// On only when the learner switched it on (Mito's settings, off by default), never before a
// learner's action on the page, silent while the page is hidden. One line at a time: a new one
// stops the one before. The music dips while Mito speaks. Mascot.jsx decides when a line is shown
// at all (never in timed tasks) and moves the mouth with level() (onVoice).
import { duck } from './audio.js'
import { openness, spokenText, voiceFile } from './mitoLines.js'
import { audioFormat } from './music.js'

export const DEFAULT_VOLUME = 0.8
const BCP47 = { de: 'de-DE', en: 'en-US' }

let on = false
let volume = DEFAULT_VOLUME
let player = null             // the one audio element, made in a learner's action
let line = 0                  // the latest line: events of an older one are dropped
let speaking = null           // { level } while Mito speaks
let utterance = null          // the browser's speech of the latest line, from speak() on (also before it starts)
let gestured = false          // a learner's tap, click or key happened on this page (unlock)
const failed = new Set()      // files that did not load: their lines go to the fallback
// The voices and the index of the lines (each one's loudness envelope), a chunk of their own that
// is fetched only once the voice is on: { voices, lines }, or empty ones where that fails.
let index = null
const loadIndex = () => (index ??= Promise.all([import('../../content/voice/voices.json'), import('../../content/voice/lines.json')])
  .then(([v, l]) => ({ voices: v.default, lines: l.default }), () => ({ voices: {}, lines: {} })))
const listeners = new Set()

/** Whether the page had a learner's action, which browsers need before sound; never assumed. */
const activated = () => gestured || (typeof navigator !== 'undefined' && !!navigator.userActivation?.hasBeenActive)
// The offline file has no server to fetch the lines from.
const served = () => typeof location !== 'undefined' && location.protocol !== 'file:'
const synth = () => (typeof window !== 'undefined' && window.speechSynthesis && window.SpeechSynthesisUtterance ? window.speechSynthesis : null)

/** Calls fn(state) when Mito starts or stops speaking: { level() 0..1 } or null; returns the unsubscribe function. */
export const onVoice = (fn) => { listeners.add(fn); return () => listeners.delete(fn) }
/** Whether Mito is speaking now. */
export const isSpeaking = () => !!speaking

function begin(mine, level, seconds) {
  if (mine !== line) return
  speaking = { level }
  duck(seconds)
  listeners.forEach((f) => f(speaking))
}

function end(mine) {
  if (mine !== undefined && mine !== line) return
  const was = speaking
  speaking = null
  if (was) { duck(0); listeners.forEach((f) => f(null)) }
}

/**
 * Prepares the audio element; call it in a learner's action (a tap, a click, a key, switching the
 * voice on), which some browsers need before an element may play. A no-op while the voice is off.
 */
export function unlock() {
  gestured = true
  if (on) loadIndex()
  if (!on || player || typeof Audio === 'undefined' || !served()) return
  player = new Audio()
  player.preload = 'auto'
  try { player.load() } catch { /* nothing to load yet */ }
}

/** Voice on or off and its volume (Mito's settings); off ends what Mito still says. */
export function setVoice(next) {
  on = !!next.on
  volume = Number.isFinite(next.volume) ? Math.min(1, Math.max(0, next.volume)) : DEFAULT_VOLUME
  if (player) player.volume = volume
  if (!on) silence()
}

/** The file of a line in a language, or null: '<lang>/<name>' as in content/voice/lines.json. */
export function fileOf(text, lang, { voices, lines }) {
  const name = voiceFile(lang, spokenText(text), voices)
  return name && lines[name] ? name : null
}

/**
 * Mito says a line (its text as shown, placeholders still in it: those sentences are not spoken)
 * in a language: the course's for a tip, the interface's otherwise.
 */
export function speak(text, lang) {
  if (!on || !activated() || (typeof document !== 'undefined' && document.hidden)) return
  silence()
  const mine = line
  const spoken = spokenText(text)
  if (!spoken) return
  loadIndex().then((found) => {
    if (mine !== line) return
    const name = served() && player ? fileOf(text, lang, found) : null
    if (name && !failed.has(name)) playFile(mine, name, found.lines[name].envelope, spoken, lang)
    else fallback(mine, spoken, lang)
  })
}

function playFile(mine, name, envelope, spoken, lang) {
  const a = player
  // An error event and a refused play() may both come: the fallback speaks once.
  let handled = false
  const lost = () => { if (handled || mine !== line) return; handled = true; failed.add(name); end(mine); fallback(mine, spoken, lang) }
  a.onplaying = () => begin(mine, () => openness(envelope, a.currentTime), Number.isFinite(a.duration) ? a.duration - a.currentTime + 0.2 : 4)
  a.onended = () => end(mine)
  a.onerror = lost
  a.volume = volume
  a.src = `./voice/${name}.${audioFormat((type) => a.canPlayType(type))}`
  a.play()?.catch((err) => {
    // Not allowed (no learner's action yet) or interrupted by the next line: say nothing.
    if (err?.name === 'NotAllowedError' || err?.name === 'AbortError') end(mine)
    else lost()
  })
}

/** The browser's own speech, for a line without a file; the mouth then moves in a steady beat. */
function fallback(mine, spoken, lang) {
  const s = synth()
  if (!s || mine !== line) return
  const u = new window.SpeechSynthesisUtterance(spoken)
  u.lang = BCP47[lang] || lang
  u.volume = volume
  const started = Date.now()
  u.onstart = () => begin(mine, () => 0.25 + 0.55 * Math.abs(Math.sin((Date.now() - started) / 90)), Math.max(1.5, spoken.length / 14))
  u.onend = () => end(mine)
  u.onerror = () => end(mine)
  utterance = u
  s.speak(u)
}

/** Ends whatever Mito still says (the bubble closed, Mito was hidden, the page went away). */
export function silence() {
  line++
  if (player && !player.paused) player.pause()
  // Also a line still queued: it has not started, so nothing else shows it is there.
  if (utterance || speaking || synth()?.speaking || synth()?.pending) synth()?.cancel()
  utterance = null
  end()
}

if (typeof document !== 'undefined') document.addEventListener('visibilitychange', () => { if (document.hidden) silence() })
