// The generated lo-fi's composition, without sound: chord progressions, voicings, drums, bass and
// a sparse melody, drawn from a seed, as a list of timed events per song. The sound is made in
// lofiEngine.js; tested in server/test/lofi.test.mjs.
//
// What it is built from (studied, not copied; chord progressions and styles are not anyone's
// work, and no melody or recording of a track is used):
// - Progressions and voicings: seventh and ninth chords, ii–V–I, Imaj7–vi7–ii7–V7, IVmaj7–iii7–vi7,
//   i7–VI–V7, spread voicings with the root in the bass, chords held a bar or longer
//   (orphiq.com/resources/lofi-chord-progressions; native-instruments.com/blogs/blog/lo-fi-chord-progressions;
//   blog.landr.com/lofi-chord-progressions: m11 and maj9 pairs, i–iv–i–V7#5, maj9 chains).
// - Groove: 70–90 BPM, sixteenth swing of about 55–60 %, notes behind the beat; boom bap with the
//   kick on 1, the "and" of 2 and 3 (steps 1, 8, 11 of 16) and the snare on 2 and 4, quieter ghost
//   notes before a main hit (audio.com/blog/how-to-make-lofi-music; audio.com/blog/drum-patterns;
//   native-instruments.com/blogs/blog/what-is-boom-bap).
// - The bass follows the chords' roots with approach notes; the melody uses the pentatonic scale
//   and lands on chord tones on strong beats (common practice in the guides above).

/** A seeded random generator (mulberry32): the same seed gives the same music. */
export function rng(seed) {
  let a = seed >>> 0
  const next = () => {
    a = (a + 0x6d2b79f5) >>> 0
    let x = a
    x = Math.imul(x ^ (x >>> 15), x | 1)
    x ^= x + Math.imul(x ^ (x >>> 7), x | 61)
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296
  }
  next.pick = (list) => list[Math.floor(next() * list.length)]
  next.range = (lo, hi) => lo + next() * (hi - lo)
  next.chance = (p) => next() < p
  return next
}

/** Chord qualities: intervals above the root, in semitones. */
export const QUALITIES = {
  maj7: [0, 4, 7, 11], maj9: [0, 4, 7, 11, 14], maj13: [0, 4, 7, 11, 14, 21], m7: [0, 3, 7, 10], m9: [0, 3, 7, 10, 14],
  m11: [0, 3, 7, 10, 14, 17], mMaj7: [0, 3, 7, 11], 7: [0, 4, 7, 10], 9: [0, 4, 7, 10, 14], '7#5': [0, 4, 8, 10], m7b5: [0, 3, 6, 10],
}
const DEGREES = { I: 0, bII: 1, II: 2, bIII: 3, III: 4, IV: 5, V: 7, bVI: 8, VI: 9, bVII: 10, VII: 11 }

/** 'ii:m9' -> { root: 2, quality: 'm9' } (the numeral's case is for reading only). */
export function parseChord(text) {
  const [numeral, quality] = text.split(':')
  const key = numeral.replace(/[ivx]+$/i, (m) => m.toUpperCase())
  if (!(key in DEGREES) || !(quality in QUALITIES)) throw new Error(`not a chord: ${text}`)
  return { root: DEGREES[key], quality }
}

/**
 * The moods: progressions (one chord a bar; dreamy holds each two), tempo, swing, the melody's
 * scale and how busy each part is.
 */
export const MOODS = {
  focus: {
    bpm: [76, 86], swing: [0.55, 0.6], scale: [0, 2, 4, 7, 9], minor: false, barsPerChord: 1, drums: 1, melody: 0.55,
    progressions: [
      ['I:maj7', 'vi:m7', 'ii:m7', 'V:7'], ['IV:maj7', 'iii:m7', 'vi:m7', 'V:7'], ['ii:m9', 'V:9', 'I:maj9', 'I:maj9'],
      ['vi:m9', 'ii:m7', 'V:9', 'I:maj7'], ['IV:maj7', 'iii:m7', 'ii:m7', 'I:maj7'], ['I:maj7', 'vi:m9', 'IV:maj7', 'V:9'],
    ],
  },
  night: {
    bpm: [70, 78], swing: [0.56, 0.62], scale: [0, 3, 5, 7, 10], minor: true, barsPerChord: 1, drums: 0.85, melody: 0.45,
    progressions: [
      ['i:m11', 'iv:m9', 'i:m11', 'V:7#5'], ['i:m7', 'bVI:maj7', 'V:7', 'V:7'], ['i:m11', 'i:m11', 'bII:m11', 'bII:m11'],
      ['iv:m9', 'bIII:maj9', 'iv:m9', 'bIII:maj9'], ['i:m9', 'bVI:maj9', 'iv:m11', 'V:7#5'], ['ii:m7b5', 'V:7#5', 'i:m9', 'i:m9'],
    ],
  },
  dreamy: {
    bpm: [64, 72], swing: [0.54, 0.58], scale: [0, 2, 4, 7, 9], minor: false, barsPerChord: 2, drums: 0.5, melody: 0.35,
    progressions: [
      ['I:maj9', 'IV:maj13'], ['I:maj7', 'bVII:7', 'IV:maj7', 'iv:m7'], ['I:maj7', 'IV:maj7'], ['I:maj9', 'IV:maj9', 'bIII:maj9', 'bVII:maj9'],
    ],
  },
}
export const MOOD_NAMES = Object.keys(MOODS)

const KEYS = [0, 2, 3, 5, 7, 8, 10]           // C D Eb F G Ab Bb: warm, middling keys
const KEYS_LO = 50, KEYS_HI = 77              // the chords' range (MIDI)

/**
 * A spread voicing of the chord's upper notes (without the root, which the bass plays) between
 * KEYS_LO and KEYS_HI, as close as possible to the previous voicing (voice leading).
 */
export function voice(key, chord, previous) {
  const pcs = QUALITIES[chord.quality].slice(1).map((i) => (key + chord.root + i) % 12)
  const candidates = []
  for (let rot = 0; rot < pcs.length; rot++) {
    const order = [...pcs.slice(rot), ...pcs.slice(0, rot)]
    for (let base = KEYS_LO; base < KEYS_LO + 12; base++) {
      if (base % 12 !== order[0]) continue
      const notes = [base]
      for (const pc of order.slice(1)) {
        let n = notes.at(-1) + 1
        while (n % 12 !== pc) n++
        // Spread: a gap of a third or more between the two lowest notes keeps the low end clear.
        if (notes.length === 1 && n - notes[0] < 3) n += 12
        notes.push(n)
      }
      if (notes.at(-1) <= KEYS_HI) candidates.push(notes)
    }
  }
  if (!previous) return candidates.sort((a, b) => Math.abs(a[0] - 57) - Math.abs(b[0] - 57))[0]
  const center = (v) => v.reduce((s, n) => s + n, 0) / v.length
  const cost = (v) => Math.abs(center(v) - center(previous)) * 2 + v.reduce((s, n) => s + Math.min(...previous.map((p) => Math.abs(p - n))), 0)
  return candidates.sort((a, b) => cost(a) - cost(b))[0]
}

/** Notes the melody may use over a chord: its chord tones, and scale notes a semitone from none. */
export function melodyNotes(key, chord, scale, lo = 67, hi = 86) {
  const tones = new Set(QUALITIES[chord.quality].map((i) => (key + chord.root + i) % 12))
  const ok = new Set(tones)
  for (const s of scale) {
    const pc = (key + s) % 12
    if (![...tones].some((t) => (pc - t + 12) % 12 === 1 || (t - pc + 12) % 12 === 1)) ok.add(pc)
  }
  const out = []
  for (let n = lo; n <= hi; n++) if (ok.has(n % 12)) out.push({ note: n, tone: tones.has(n % 12) })
  return out
}

// Boom bap kicks, one bar of sixteenths (0-based steps: 0 = beat 1, 7 = the "e" before beat 3,
// 10 = the "and" of 3); a few variants so bars differ.
const KICKS = [[0, 7, 10], [0, 10], [0, 3, 10], [0, 7, 10, 14], [0, 6, 10]]
const SECTION_PLAN = [
  ['intro', 4], ['a', 8], ['b', 8], ['a', 8], ['break', 4], ['b', 8], ['outro', 4],
]

/**
 * One song of a mood: { bpm, swing, key, bars, events }. Events are { step, type, ... } with step in
 * sixteenths from the song's start; types chord (notes, len), bass (note, len), lead (note, len),
 * kick, snare, hat, ohat, rim, shaker (vel), and section (name) at each section's start.
 */
export function song(moodName, seed) {
  const mood = MOODS[moodName] || MOODS.focus
  const r = rng(seed)
  const key = r.pick(KEYS)
  const bpm = Math.round(r.range(...mood.bpm))
  const swing = r.range(...mood.swing)
  const prog = r.pick(mood.progressions).map(parseChord)
  const events = []
  const add = (e) => events.push(e)
  let bar = 0, voicing = null
  // A motif (rhythm on the eighth grid, contour) per song, varied per phrase: the melody repeats
  // its own idea, so it sounds composed rather than random.
  const motif = Array.from({ length: 8 }, (_, i) => (i === 0 ? r.chance(0.5) : r.chance(mood.melody * 0.6)))
  const contour = Array.from({ length: 8 }, () => r.pick([-2, -1, -1, 0, 1, 1, 2]))
  let leadAt = null, repeats = 0
  for (const [name, length] of SECTION_PLAN) {
    add({ step: bar * 16, type: 'section', name })
    const drums = !['intro', 'break', 'outro'].includes(name) && r.chance(0.92) && mood.drums > 0
    const bass = name !== 'intro' && name !== 'outro'
    const lead = name === 'b' || (name === 'a' && bar > 20 && r.chance(0.5))
    for (let b = 0; b < length; b++, bar++) {
      const at = bar * 16
      const chord = prog[Math.floor(bar / mood.barsPerChord) % prog.length]
      const chordStart = bar % mood.barsPerChord === 0
      const nextChord = prog[Math.floor((bar + 1) / mood.barsPerChord) % prog.length]
      if (chordStart) {
        voicing = voice(key, chord, voicing)
        add({ step: at, type: 'chord', notes: voicing, len: 16 * mood.barsPerChord, vel: r.range(0.55, 0.7) })
      } else if (r.chance(0.4)) {
        add({ step: at + r.pick([6, 10]), type: 'chord', notes: voicing.slice(1), len: 6, vel: r.range(0.3, 0.42) })
      }
      // A soft re-strike before the next chord now and then, ahead of the beat as players do.
      if (mood.barsPerChord === 1 && r.chance(0.3)) add({ step: at + 14, type: 'chord', notes: voicing.slice(-3), len: 2, vel: r.range(0.25, 0.35) })
      if (bass) {
        const root = 36 + ((key + chord.root) % 12)
        add({ step: at, type: 'bass', note: chordStart || r.chance(0.5) ? root : root + 7, len: r.pick([6, 8, 10]), vel: 0.8 })
        if (r.chance(0.6)) add({ step: at + 10, type: 'bass', note: r.chance(0.6) ? root : root + 7 - (root + 7 > 50 ? 12 : 0), len: 4, vel: 0.6 })
        if (nextChord !== chord && r.chance(0.5)) {
          const target = 36 + ((key + nextChord.root) % 12)
          add({ step: at + 14, type: 'bass', note: target + r.pick([-1, 1, -2]), len: 2, vel: 0.5 })
        }
      }
      if (drums) {
        const soft = mood.drums < 0.7
        for (const s of r.pick(KICKS)) add({ step: at + s, type: 'kick', vel: (s === 0 ? 0.95 : 0.75) * (soft ? 0.7 : 1) })
        if (r.chance(0.3)) add({ step: at + 15, type: 'kick', vel: 0.35 })              // a ghost kick before the one
        for (const s of [4, 12]) add({ step: at + s, type: soft ? 'rim' : 'snare', vel: r.range(0.8, 0.95) })
        if (!soft && r.chance(0.35)) add({ step: at + r.pick([7, 9, 15]), type: 'snare', vel: 0.22 })    // ghost
        for (let s = 0; s < 16; s += 2) add({ step: at + s, type: soft ? 'shaker' : 'hat', vel: s % 4 === 0 ? 0.55 : 0.4 })
        for (let s = 1; s < 16; s += 2) if (r.chance(0.18)) add({ step: at + s, type: 'hat', vel: 0.22 })
        if (!soft && r.chance(0.25)) add({ step: at + 14, type: 'ohat', vel: 0.35 })
      } else if (name === 'break' && b === length - 1) {
        add({ step: at + 12, type: 'snare', vel: 0.5 })                                   // the fill back in
      }
      if (lead && b % 2 === 0) {
        const phrase = Math.floor(b / 2)
        const pool = melodyNotes(key, chord, mood.scale)
        leadAt ??= pool[Math.floor(pool.length / 2)].note
        for (let i = 0; i < 8; i++) {
          // The last phrase of four rests at its end, like a breath; others follow the motif.
          if (!motif[i] || (phrase % 4 === 3 && i > 4) || r.chance(0.15)) continue
          const step = at + i * 4 + (r.chance(0.25) ? 2 : 0)
          const here = melodyNotes(key, prog[Math.floor((bar + (i >= 4 ? 1 : 0)) / mood.barsPerChord) % prog.length], mood.scale)
          const strong = i % 2 === 0
          // Steps along the allowed notes (not semitones), drawn back towards the middle of the range.
          let move = contour[(i + phrase) % 8]
          if (move === 0 && repeats > 0) move = r.pick([-1, 1])
          if (leadAt > 81) move = -Math.abs(move || 1)
          if (leadAt < 70) move = Math.abs(move || 1)
          const near = here.reduce((best, x, k) => (Math.abs(x.note - leadAt) < Math.abs(here[best].note - leadAt) ? k : best), 0)
          let next = here[Math.max(0, Math.min(here.length - 1, near + move))]
          if (strong && !next.tone) {
            const tones = here.filter((x) => x.tone)
            next = tones.reduce((best, x) => (Math.abs(x.note - next.note) < Math.abs(best.note - next.note) ? x : best), tones[0])
          }
          repeats = next.note === leadAt ? repeats + 1 : 0
          leadAt = next.note
          add({ step, type: 'lead', note: next.note, len: r.pick([2, 3, 4, 6]), vel: r.range(0.45, 0.6) })
        }
      }
    }
  }
  return { mood: moodName, bpm, swing, key, bars: bar, events: events.sort((a, b) => a.step - b.step) }
}

/** The time of a step in seconds from the song's start, with swing on the off sixteenths. */
export function stepTime(step, bpm, swing) {
  const sixteenth = 60 / bpm / 4
  const pair = Math.floor(step / 2), odd = step - pair * 2
  return pair * 2 * sixteenth + odd * 2 * swing * sixteenth
}
