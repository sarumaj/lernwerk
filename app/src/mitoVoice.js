// Mito's voice and sounds, decided without the browser: which mood a line is spoken in, which
// sound an event makes, and the babble for a line (one pitched blip per syllable, in the style of
// Animal Crossing or Undertale; no speech, no recordings). Seeded from the line itself, so the same
// line always sounds the same. The sound is made in mitoSound.js; tested in
// server/test/mito-voice.test.mjs.
import { rng } from './lofi.js'
import { CELEBRATE, KIND } from './mito.js'

/**
 * Mito's voice: its base pitch (MIDI note; a small, bright creature) and, per mood, the pitch
 * offset (semitones), the time per syllable (seconds), the spread of the pitch from syllable to
 * syllable (semitones), the drift over the line (semitones from first to last syllable) and the
 * brightness of the vowels (a factor on the formants).
 */
export const VOICE = {
  base: 71,
  moods: {
    happy: { pitch: 3, rate: 0.085, spread: 5, drift: 1, bright: 1.15 },
    neutral: { pitch: 0, rate: 0.095, spread: 3.5, drift: -1, bright: 1 },
    curious: { pitch: 1, rate: 0.1, spread: 4, drift: 3, bright: 1.05 },
    calm: { pitch: -3, rate: 0.125, spread: 2, drift: -2, bright: 0.85 },
    sleepy: { pitch: -5, rate: 0.16, spread: 1.5, drift: -3, bright: 0.7 },
  },
}

/** The mood of every event: brighter for success and milestones, lower after a mistake, sleepy at night. */
const MOOD_OF = {
  right: 'happy', fast: 'happy', streak: 'happy', streak5: 'happy', streak10: 'happy', goal: 'happy', dayStreak: 'happy',
  best: 'happy', finished: 'happy', firstSubject: 'happy', spin: 'happy', tickle: 'happy', welcome: 'happy', back: 'happy', morning: 'happy',
  wrong: 'calm', sureWrong: 'calm', comfort: 'calm', slow: 'calm',
  night: 'sleepy', wake: 'sleepy',
  tip: 'curious', read: 'curious', video: 'curious', learn: 'curious',
}
export const moodOf = (event) => MOOD_OF[event] || 'neutral'

/** The longest babble: a long line is spoken only in part, its bubble keeps the rest. */
export const MAX_SYLLABLES = 26
export const MAX_SECONDS = 2.6

/**
 * The sound of an event, or null: a pop for a tap, a giggle when tickled, a whoosh for a spin, a
 * fanfare with the confetti, a yawn on waking. voiceAt: when the babble starts after it (seconds).
 */
export function effectOf(event) {
  if (CELEBRATE.has(event)) return { fx: 'fanfare', voiceAt: 0.55 }
  if (event === 'tickle') return { fx: 'giggle', voiceAt: 0.5 }
  if (event === 'spin') return { fx: 'whoosh', voiceAt: 0.35 }
  if (event === 'wake') return { fx: 'yawn', voiceAt: 0.85 }
  if (KIND[event] === 'tap') return { fx: 'pop', voiceAt: 0.09 }
  return { fx: null, voiceAt: 0 }
}

/** A 32-bit hash of a text (FNV-1a), the seed of its babble. */
export function hash(text) {
  let h = 0x811c9dc5
  for (let i = 0; i < text.length; i++) { h ^= text.charCodeAt(i); h = Math.imul(h, 0x01000193) }
  return h >>> 0
}

const VOWELS = 'aeiouyäöüàáâéèêíìîóòôúùû'
const VOWEL_OF = { y: 'i', ä: 'e', ö: 'o', ü: 'u', à: 'a', á: 'a', â: 'a', é: 'e', è: 'e', ê: 'e', í: 'i', ì: 'i', î: 'i', ó: 'o', ò: 'o', ô: 'o', ú: 'u', ù: 'u', û: 'u' }

/**
 * The syllables of a line, as the vowel that carries each one and the pause that follows it:
 * 'word' between words, 'comma' after , ; : – and 'stop' after . ! ? (with the mark). A word
 * without vowels (a number, an abbreviation) gets one syllable per three characters; emoji and
 * other symbols are silent.
 */
export function syllables(text) {
  const out = []
  for (const token of text.split(/\s+/)) {
    const word = token.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '')
    if (word) {
      const groups = word.match(new RegExp(`[${VOWELS}]+`, 'g')) || []
      const vowels = groups.length ? groups.map((g) => VOWEL_OF[g[0]] || g[0]) : Array(Math.ceil(word.length / 3)).fill('e')
      // Long words are said shorter: at most four syllables each.
      for (const v of vowels.slice(0, 4)) out.push({ vowel: v, pause: null })
      out.at(-1).pause = 'word'
    }
    // Punctuation at the end of a token, or standing alone ("Wow !"), shapes the syllable before it.
    const end = token.match(/[.!?,;:–—]+$/)?.[0] || ''
    const last = out.at(-1)
    if (!last || !end) continue
    if (/[.!?]/.test(end)) { last.pause = 'stop'; last.mark = end.includes('?') ? '?' : end.includes('!') ? '!' : '.' }
    else if (last.pause !== 'stop') last.pause = 'comma'
  }
  return out
}

const PAUSE = { word: 0.035, comma: 0.13, stop: 0.22 }

/**
 * The babble of a line in an event's mood: { mood, notes, duration }, each note { at, len, pitch
 * (MIDI, may be fractional), vowel (a e i o u), gain (0–1), bright }. Capped at MAX_SYLLABLES
 * and MAX_SECONDS; a question rises at its end, an exclamation is louder, a statement falls.
 */
export function babble(text, event) {
  const mood = moodOf(event)
  const m = VOICE.moods[mood]
  const random = rng(hash(`${mood}:${text}`))
  const all = syllables(text)
  const notes = []
  let at = 0
  for (let i = 0; i < all.length && notes.length < MAX_SYLLABLES; i++) {
    const s = all[i]
    const len = m.rate * (0.8 + random() * 0.4)
    if (at + len > MAX_SECONDS) break
    const progress = all.length > 1 ? i / (all.length - 1) : 0
    let pitch = VOICE.base + m.pitch + m.drift * progress + (random() - 0.5) * m.spread
    let gain = 0.75 + random() * 0.2
    if (s.mark === '?') pitch += 4
    if (s.mark === '!') { pitch += 2; gain = 1 }
    if (s.mark === '.') pitch -= 1.5
    // Vowels carry a little of their own pitch, as in speech: i and e higher, o and u lower.
    pitch += { i: 0.8, e: 0.4, a: 0, o: -0.4, u: -0.8 }[s.vowel]
    notes.push({ at: round(at), len: round(len), pitch: round(pitch), vowel: s.vowel, gain: round(gain), bright: m.bright })
    at += len + (s.pause ? PAUSE[s.pause] : 0.02) * (mood === 'sleepy' ? 1.5 : 1)
  }
  const last = notes.at(-1)
  return { mood, notes, duration: last ? round(last.at + last.len) : 0 }
}

const round = (x) => Math.round(x * 1e4) / 1e4

/**
 * What Mito sounds like when a line is shown: { fx, voice, voiceAt } – the event's effect
 * (or null) and the babble of the line, which starts voiceAt seconds later.
 */
export function soundPlan(event, text) {
  const { fx, voiceAt } = effectOf(event)
  return { fx, voice: babble(text, event), voiceAt }
}
