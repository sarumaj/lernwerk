// Mito's spoken lines, decided without the browser: the text a line is spoken as, and the audio
// file that holds it. Every line is generated in advance with an open voice model
// (scripts/mito_voice.mjs, content/voice/); the file's name is a hash of the voice and the
// spoken text, so a changed line gets a new file and an unchanged one keeps its own. Used by
// the app (mitoAudio.js) and by the script, so both agree on every name; tested in
// server/test/mito-lines.test.mjs.

/** A placeholder in a line ({n}, {s}): filled in the bubble, never spoken (see spokenText). */
const PLACEHOLDER = /\{\w+\}/
// Emoji (the subject icons before a tip) and their joiners and variation selectors are not spoken.
const SILENT = /[\p{Extended_Pictographic}\u200d\ufe0e\ufe0f]/gu

/**
 * The text a line is spoken as: the line without its sentences that hold a placeholder (a
 * number or a subject's name changes from time to time, the audio cannot), without emoji, with
 * single spaces. The bubble still shows the whole line. '' when nothing is left to say.
 */
export function spokenText(line) {
  return line
    .split(/(?<=[.!?…])\s+/)
    .filter((sentence) => !PLACEHOLDER.test(sentence))
    .join(' ')
    .replace(SILENT, '')
    .replace(/\s+/g, ' ')
    .trim()
}

const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')

/**
 * The text as the voice model gets it: the voice's own pronunciations (say: { written: spoken },
 * such as "ATP" -> "A T P" or "37" -> "siebenunddreißig") replaced where they stand as whole
 * words, the longest written form first, so "3′" wins over "3".
 */
export function pronounce(text, say = {}) {
  let out = text
  for (const [from, to] of Object.entries(say).sort(([a], [b]) => b.length - a.length)) {
    out = out.replace(new RegExp(`(?<![\\p{L}\\p{N}])${escape(from)}(?![\\p{L}\\p{N}])`, 'gu'), to)
  }
  return out
}

/** A 64-bit FNV-1a hash of a text's UTF-8 bytes, as 16 hex digits. */
export function hash64(text) {
  let h = 0xcbf29ce484222325n
  for (const byte of new TextEncoder().encode(text)) h = BigInt.asUintN(64, (h ^ BigInt(byte)) * 0x100000001b3n)
  return h.toString(16).padStart(16, '0')
}

/**
 * The file of a spoken line in a language: '<lang>/<16 hex digits>' (without the extension), or
 * null when the language has no voice or nothing is left to say. voices: content/voice/voices.json.
 */
export function voiceFile(lang, spoken, voices) {
  const voice = voices?.voices?.[lang]
  if (!voice || !spoken) return null
  // Everything that shapes the sound is in the name (engine, model and voice files, seed, encoding):
  // a file's content never changes under its name, so it can be cached for good.
  const sums = Object.values(voice.files || {}).map((f) => f.sha256)
  const key = [voices.engine?.version || '', voice.language || '', sums.join(' '), String(voices.seed ?? ''),
    voices.encoding || '', pronounce(spoken, voice.say)].join('\n')
  return `${lang}/${hash64(key)}`
}

/**
 * Every line Mito can say that has its own audio: the app's lines (mascot.* in each interface
 * language of strings) and the tips of each course (in the course's language). Returns
 * [{ lang, spoken, name, from }] without repeats, sorted by name; from names the source.
 */
export function allLines(strings, courses, voices) {
  const out = new Map()
  const add = (lang, line, from) => {
    const spoken = spokenText(line)
    const name = voiceFile(lang, spoken, voices)
    if (name && !out.has(name)) out.set(name, { lang, spoken, name, from })
  }
  for (const [lang, table] of Object.entries(strings)) {
    for (const [key, value] of Object.entries(table)) {
      if (key.startsWith('mascot.') && Array.isArray(value)) value.forEach((line) => add(lang, line, key))
    }
  }
  for (const course of courses) {
    for (const subject of course.subjects || []) (subject.tips || []).forEach((tip) => add(course.lang, tip, `${course.id}: ${subject.name}`))
  }
  return [...out.values()].sort((a, b) => a.name.localeCompare(b.name))
}

/** The envelope's frame rate: content/voice/lines.json keeps one loudness digit (0–9) per frame. */
export const FRAMES_PER_SECOND = 25

/** How far Mito's mouth is open (0–1) at a time of a line, from its envelope ('' or missing: 0). */
export function openness(envelope, seconds) {
  if (!envelope) return 0
  const digit = envelope.charCodeAt(Math.floor(seconds * FRAMES_PER_SECOND)) - 48
  return digit >= 0 && digit <= 9 ? digit / 9 : 0
}
