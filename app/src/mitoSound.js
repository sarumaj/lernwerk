// Mito's voice and sounds in Web Audio: every syllable a short pitched blip (a sawtooth and a
// triangle through two formant filters, so it has a vowel), the effects (pop, giggle, whoosh,
// fanfare, yawn) made from the same blips, sines and noise. No samples, no speech. The plans come
// from mitoVoice.js; this only plays them, in any BaseAudioContext: the app's AudioContext, or an
// OfflineAudioContext to render a listening sample. Warm and quiet like the lo-fi (lofiEngine.js):
// soft saturation, the top rolled off, the lows cut.
import { noiseBuffer, saturation } from './lofiEngine.js'
import { rng } from './lofi.js'
import { VOICE } from './mitoVoice.js'

const mtof = (m) => 440 * 2 ** ((m - 69) / 12)

/** Formants (F1, F2 in Hz) of the five vowels, raised for a small creature's short vocal tract. */
const FORMANTS = { a: [980, 1500], e: [560, 2250], i: [380, 2700], o: [600, 1050], u: [420, 900] }

/**
 * Builds Mito's sound in ctx. Options: out (the node to play into; ctx.destination by default).
 * Returns { output, speak(voice, at), fx(name, at), stop() }: speak plays a babble of
 * mitoVoice.babble() and fx an effect, both from context time at, and return the time they end;
 * stop() fades out and ends whatever still sounds (a bubble closed, another one came).
 */
export function createMitoSound(ctx, { out = ctx.destination } = {}) {
  const gain = (value = 1) => { const g = ctx.createGain(); g.gain.value = value; return g }
  const filter = (type, frequency, Q = 0.7) => { const f = ctx.createBiquadFilter(); f.type = type; f.frequency.value = frequency; f.Q.value = Q; return f }
  const osc = (type, frequency) => { const o = ctx.createOscillator(); o.type = type; o.frequency.value = frequency; return o }

  // The bus: every sound -> soft saturation -> top rolled off -> lows cut -> output.
  const output = gain(0.32)
  output.connect(out)
  const shaper = ctx.createWaveShaper(); shaper.curve = saturation(1.8); shaper.oversample = '2x'
  const bus = gain(1)
  bus.connect(shaper).connect(filter('lowpass', 5200, 0.5)).connect(filter('highpass', 170)).connect(output)

  // What sounds now: each speak() or fx() gets its own gain, so stop() can fade it and end its sources.
  let live = []
  const take = () => {
    const line = gain(1)
    line.connect(bus)
    const entry = { line, sources: [], end: 0 }
    live.push(entry)
    return entry
  }
  const play = (entry, src, t, end) => { src.start(t); src.stop(end); entry.sources.push(src); entry.end = Math.max(entry.end, end) }
  /** An envelope: up to peak in attack, held, then down by end. */
  const env = (t, peak, attack, end, release = 0.03) => {
    const g = ctx.createGain()
    g.gain.setValueAtTime(0, t)
    g.gain.linearRampToValueAtTime(peak, t + attack)
    g.gain.setValueAtTime(peak, Math.max(t + attack, end - release))
    g.gain.linearRampToValueAtTime(0, end)
    return g
  }

  /**
   * One syllable: pitch (MIDI) for len seconds with a vowel. bend: semitones the pitch moves over
   * the syllable (a scoop up from a semitone below by default); to: a second vowel to glide to.
   */
  function blip(entry, t, { pitch, len, vowel = 'a', gain: g = 1, bright = 1, bend = 0, to = null }) {
    const f = mtof(pitch), end = t + len
    const saw = osc('sawtooth', f * 0.944), tri = osc('triangle', f * 0.944)
    for (const o of [saw, tri]) {
      o.frequency.setValueAtTime(f * 0.944, t)
      o.frequency.exponentialRampToValueAtTime(f, t + Math.min(0.03, len / 3))
      if (bend) o.frequency.exponentialRampToValueAtTime(f * 2 ** (bend / 12), end)
    }
    const amp = env(t, 0.5 * g, Math.min(0.012, len / 4), end, Math.min(0.04, len / 3))
    amp.connect(entry.line)
    const [f1, f2] = FORMANTS[vowel].map((x) => x * bright)
    const b1 = filter('bandpass', f1, 5), b2 = filter('bandpass', f2, 7), g2 = gain(0.55)
    if (to) {
      const [t1, t2] = FORMANTS[to].map((x) => x * bright)
      b1.frequency.setValueAtTime(f1, t); b1.frequency.linearRampToValueAtTime(t1, end)
      b2.frequency.setValueAtTime(f2, t); b2.frequency.linearRampToValueAtTime(t2, end)
    }
    saw.connect(b1).connect(amp)
    saw.connect(b2).connect(g2).connect(amp)
    tri.connect(gain(0.3)).connect(amp)
    play(entry, saw, t, end + 0.01); play(entry, tri, t, end + 0.01)
    return end
  }

  /** A bell-like note for the fanfare: a sine with a quiet octave, ringing out. */
  function bell(entry, t, midi, len, peak) {
    const f = mtof(midi), end = t + len
    const a = osc('sine', f), b = osc('triangle', f * 2)
    const amp = ctx.createGain()
    amp.gain.setValueAtTime(0, t); amp.gain.linearRampToValueAtTime(peak, t + 0.006)
    amp.gain.setTargetAtTime(0, t + 0.006, len / 3)
    amp.connect(entry.line)
    a.connect(amp); b.connect(gain(0.18)).connect(amp)
    play(entry, a, t, end + 0.1); play(entry, b, t, end + 0.1)
    return end
  }

  const EFFECTS = {
    // A tap: a quick upward sine pop with a tiny click.
    pop(entry, t) {
      const o = osc('sine', 300)
      o.frequency.setValueAtTime(300, t); o.frequency.exponentialRampToValueAtTime(1150, t + 0.05)
      const amp = ctx.createGain()
      amp.gain.setValueAtTime(0, t); amp.gain.linearRampToValueAtTime(0.55, t + 0.003); amp.gain.setTargetAtTime(0, t + 0.01, 0.025)
      o.connect(amp).connect(entry.line)
      play(entry, o, t, t + 0.14)
      return t + 0.12
    },
    // Tickled: "hihihi", quick high syllables bouncing up and down.
    giggle(entry, t) {
      let at = t
      for (const step of [9, 12, 10, 13, 11, 8]) at = blip(entry, at, { pitch: VOICE.base + step, len: 0.055, vowel: 'i', gain: 0.75, bend: -1 }) + 0.028
      return at
    },
    // A spin: noise through a band-pass that sweeps up and down again.
    whoosh(entry, t) {
      const src = ctx.createBufferSource(); src.buffer = noise
      const bp = filter('bandpass', 350, 1.3)
      bp.frequency.setValueAtTime(350, t); bp.frequency.exponentialRampToValueAtTime(2600, t + 0.3); bp.frequency.exponentialRampToValueAtTime(500, t + 0.6)
      const amp = env(t, 0.5, 0.18, t + 0.62, 0.25)
      src.connect(bp).connect(amp).connect(entry.line)
      play(entry, src, t, t + 0.65)
      return t + 0.62
    },
    // The confetti: a short rising arpeggio of bells, the last note held.
    fanfare(entry, t) {
      const notes = [0, 4, 7, 12].map((x) => VOICE.base + 1 + x)
      notes.forEach((m, i) => bell(entry, t + i * 0.085, m, i === 3 ? 0.5 : 0.12, i === 3 ? 0.34 : 0.26))
      return t + 3 * 0.085 + 0.5
    },
    // Waking up: a slow "aaoh", up a little and then sinking.
    yawn(entry, t) {
      blip(entry, t, { pitch: VOICE.base - 4, len: 0.28, vowel: 'a', gain: 0.6, bright: 0.8, bend: 3 })
      return blip(entry, t + 0.26, { pitch: VOICE.base - 1, len: 0.5, vowel: 'a', to: 'o', gain: 0.55, bright: 0.8, bend: -8 })
    },
  }
  const noise = noiseBuffer(ctx, 0.7, rng(0x317)) // one buffer for every whoosh

  const settle = () => { const now = ctx.currentTime; live = live.filter((e) => e.end > now) }

  return {
    output,
    /** Plays a babble (mitoVoice.babble) from at; returns its end. */
    speak(voice, at = ctx.currentTime) {
      settle()
      const entry = take()
      for (const n of voice.notes) blip(entry, at + n.at, n)
      return at + voice.duration
    },
    /** Plays an effect by name from at; returns its end (at for an unknown name). */
    fx(name, at = ctx.currentTime) {
      if (!EFFECTS[name]) return at
      settle()
      return EFFECTS[name](take(), at)
    },
    /** Fades out everything that still sounds, in a few milliseconds, and ends it. */
    stop() {
      const now = ctx.currentTime
      for (const e of live) {
        e.line.gain.cancelScheduledValues(now)
        e.line.gain.setTargetAtTime(0, now, 0.015)
        for (const s of e.sources) { try { s.stop(now + 0.08) } catch { /* already ended */ } }
      }
      live = []
    },
  }
}
