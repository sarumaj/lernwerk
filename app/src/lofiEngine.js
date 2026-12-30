// The generated lo-fi's sound: everything synthesised with Web Audio (oscillators, noise,
// filters, envelopes, a generated reverb), no samples, so it plays offline too. It plays the
// songs of lofi.js one after another, endlessly, in any BaseAudioContext: a live AudioContext in
// the app, an OfflineAudioContext to render a listening sample.
//
// The warmth comes from what lo-fi producers describe (sources in lofi.js): sounds rolled off
// above about 5 kHz (keys) and 8 kHz (drums), soft saturation, the keys ducking under the kick
// (sidechain), tape wow (below 4 Hz) and flutter (above 4 Hz) as a slowly modulated delay, and a
// quiet layer of vinyl crackle and hiss made from noise.
import { rng, song, stepTime } from './lofi.js'

const LOOKAHEAD = 1.5         // seconds scheduled ahead: hidden tabs run timers once a second
const TICK = 250              // ms between scheduling runs
const GAP = 1.2               // seconds between two songs

const mtof = (m) => 440 * 2 ** ((m - 69) / 12)

/** A buffer of white noise (seconds long, mono), from a seed. */
export function noiseBuffer(ctx, seconds, random) {
  const b = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * seconds), ctx.sampleRate)
  const d = b.getChannelData(0)
  for (let i = 0; i < d.length; i++) d[i] = random() * 2 - 1
  return b
}

/** Vinyl: a soft hiss with sparse pops and crackles of random size, in stereo, to be looped. */
function crackleBuffer(ctx, seconds, random) {
  const b = ctx.createBuffer(2, Math.ceil(ctx.sampleRate * seconds), ctx.sampleRate)
  for (let c = 0; c < 2; c++) {
    const d = b.getChannelData(c)
    let low = 0
    for (let i = 0; i < d.length; i++) { low += 0.08 * (random() * 2 - 1 - low); d[i] = low * 0.03 }
    const pops = Math.floor(seconds * 9)
    for (let p = 0; p < pops; p++) {
      const at = Math.floor(random() * (d.length - 200))
      const size = random() ** 3 * 0.6 + 0.02
      const len = 20 + Math.floor(random() * 120)
      const sign = random() < 0.5 ? -1 : 1
      for (let i = 0; i < len; i++) d[at + i] += sign * size * Math.exp(-i / (len / 5)) * (i % 2 ? -0.6 : 1)
    }
  }
  return b
}

/** A reverb's impulse response: decaying stereo noise, a little darker towards its end. */
function impulse(ctx, seconds, random) {
  const b = ctx.createBuffer(2, Math.ceil(ctx.sampleRate * seconds), ctx.sampleRate)
  for (let c = 0; c < 2; c++) {
    const d = b.getChannelData(c)
    let low = 0
    for (let i = 0; i < d.length; i++) {
      const x = i / d.length
      low += (0.6 - 0.5 * x) * (random() * 2 - 1 - low)
      d[i] = low * (1 - x) ** 2.5
    }
  }
  return b
}

/** A soft-clipping curve for a WaveShaper (tanh, normalised): more amount, more warmth. */
export function saturation(amount) {
  const n = 1024, curve = new Float32Array(n)
  for (let i = 0; i < n; i++) { const x = (i / (n - 1)) * 2 - 1; curve[i] = Math.tanh(amount * x) / Math.tanh(amount) }
  return curve
}

/**
 * Builds the player in ctx. Options: mood (focus | night | dreamy), seed, out (the node to play
 * into; ctx.destination by default). Returns { output, mood, song, setMood, skip, scheduleUntil,
 * start, hold, stop }: scheduleUntil(t) plans every note up to the context time t (an offline render
 * calls it once); start() keeps planning ahead with a timer, hold() pauses that, stop() ends
 * it and fades out;
 * setMood() and skip() fade the current song out and start the next.
 */
export function createLofi(ctx, { mood = 'focus', seed = 1, out = ctx.destination } = {}) {
  const random = rng(seed ^ 0x5eed)
  const node = {
    gain: (value = 1) => { const g = ctx.createGain(); g.gain.value = value; return g },
    filter: (type, frequency, Q = 0.7) => { const f = ctx.createBiquadFilter(); f.type = type; f.frequency.value = frequency; f.Q.value = Q; return f },
    osc: (type, frequency) => { const o = ctx.createOscillator(); o.type = type; o.frequency.value = frequency; return o },
  }
  const chain = (...nodes) => { nodes.reduce((a, b) => (a.connect(b), b)); return nodes[0] }

  // The mix: buses -> saturation -> tone -> tape wobble -> gentle compression -> output.
  const output = node.gain(0.55)
  output.connect(out)
  const comp = ctx.createDynamicsCompressor()
  comp.threshold.value = -20; comp.ratio.value = 3; comp.attack.value = 0.01; comp.release.value = 0.25; comp.knee.value = 12
  comp.connect(output)
  const tape = ctx.createDelay(0.05)
  tape.delayTime.value = 0.012
  const wow = node.osc('sine', 0.55), wowDepth = node.gain(0.0012)
  const flutter = node.osc('sine', 7.3), flutterDepth = node.gain(0.00009)
  chain(wow, wowDepth, tape.delayTime); chain(flutter, flutterDepth, tape.delayTime)
  const shaper = ctx.createWaveShaper(); shaper.curve = saturation(1.6); shaper.oversample = '2x'
  const mix = node.gain(1)
  const songGain = node.gain(1)
  chain(songGain, mix, shaper, node.filter('lowpass', 11000), node.filter('highpass', 32), tape, comp)

  const reverb = ctx.createConvolver(); reverb.buffer = impulse(ctx, 2.4, random)
  chain(reverb, node.gain(0.35), songGain)
  const duck = node.gain(1)                         // the keys dip under each kick
  const keysTone = node.filter('lowpass', 4800, 0.5)
  const pan = ctx.createStereoPanner(), panLfo = node.osc('sine', 3.2), panDepth = node.gain(0.18)
  chain(panLfo, panDepth, pan.pan)
  // The high-pass keeps the FM piano's low sidebands (at 1:1 it makes one at 0 Hz) out of the bass's room.
  const keys = chain(node.gain(1), node.filter('highpass', 110), keysTone, duck, pan, songGain)
  const keysSend = node.gain(0.3); keysTone.connect(keysSend).connect(reverb)
  const lead = chain(node.gain(1), node.filter('lowpass', 5200, 0.5), songGain)
  const leadSend = node.gain(0.45); lead.connect(leadSend).connect(reverb)
  const bass = chain(node.gain(1), node.filter('lowpass', 520, 0.6), songGain)
  const drums = chain(node.gain(1), node.filter('lowpass', 8000, 0.5), songGain)
  const drumSend = node.gain(0.12); drums.connect(drumSend).connect(reverb)

  const noise = noiseBuffer(ctx, 1.5, random)
  const vinyl = ctx.createBufferSource(); vinyl.buffer = crackleBuffer(ctx, 9.7, random); vinyl.loop = true
  const vinylGain = node.gain(0.55)
  chain(vinyl, node.filter('highpass', 180), node.filter('lowpass', 7000), vinylGain, comp)
  for (const o of [wow, flutter, panLfo, vinyl]) o.start(ctx.currentTime)

  /** An envelope on a new gain node: attack to peak, then decays with time constant tau; released at end. */
  const env = (t, peak, attack, tau, end, release = 0.08) => {
    const g = ctx.createGain()
    g.gain.setValueAtTime(0, t)
    g.gain.linearRampToValueAtTime(peak, t + attack)
    g.gain.setTargetAtTime(0, t + attack, tau)
    g.gain.setTargetAtTime(0, end, release)
    return g
  }
  // Every source of the song playing, with its stop time: a skip cuts them short, also those
  // planned during its fade.
  let voices = []
  const play = (src, t, stop) => {
    if (pending !== null) stop = Math.min(stop, pending)
    src.start(t); src.stop(stop); voices.push([src, stop])
  }
  const detune = () => (random() - 0.5) * 8      // cents: no two notes quite in tune, like an old piano

  // An electric piano: a sine carrier frequency-modulated by a sine at the same pitch (the bark of
  // the attack fades as the index decays), with a quiet bell-like tine on top.
  function epiano(t, midi, len, vel) {
    const f = mtof(midi), end = t + len
    const car = node.osc('sine', f), mod = node.osc('sine', f), idx = ctx.createGain()
    car.detune.value = mod.detune.value = detune()
    idx.gain.setValueAtTime(f * 1.4 * vel, t); idx.gain.setTargetAtTime(f * 0.15, t, 0.25)
    chain(mod, idx, car.frequency)
    const amp = env(t, 0.11 * vel, 0.005, 1.6, end, 0.25)
    chain(car, amp, keys)
    const tine = node.osc('sine', f * 4), ta = env(t, 0.012 * vel, 0.002, 0.12, end)
    chain(tine, ta, keys)
    for (const o of [car, mod, tine]) play(o, t, end + 1.2)
  }
  // A soft pad for the dreamy mood: two detuned saws through a low-pass, slow to swell.
  function pad(t, midi, len, vel) {
    const end = t + len
    const amp = env(t, 0.03 * vel, 0.9, 8, end, 0.9)
    const lp = node.filter('lowpass', 1100, 0.4)
    chain(lp, amp, keys)
    for (const cents of [-7, 7]) { const o = node.osc('sawtooth', mtof(midi)); o.detune.value = cents + detune(); o.connect(lp); play(o, t, end + 4) }
  }
  // The melody: a mellow bell (sine with a quiet third partial), or in the night mood a breathy
  // flute-like triangle with a late vibrato.
  function leadNote(t, midi, len, vel, kind) {
    const f = mtof(midi), end = t + len
    if (kind === 'flute') {
      const o = node.osc('triangle', f), vib = node.osc('sine', 5.2), vd = ctx.createGain()
      vd.gain.setValueAtTime(0, t); vd.gain.linearRampToValueAtTime(f * 0.006, t + 0.35)
      chain(vib, vd, o.frequency)
      chain(o, env(t, 0.06 * vel, 0.06, 2.5, end, 0.15), lead)
      play(o, t, end + 0.8); play(vib, t, end + 0.8)
      return
    }
    const o = node.osc('sine', f), p3 = node.osc('sine', f * 3)
    o.detune.value = p3.detune.value = detune()
    chain(o, env(t, 0.07 * vel, 0.004, 0.7, end + 0.6, 0.3), lead)
    chain(p3, env(t, 0.01 * vel, 0.002, 0.15, end), lead)
    play(o, t, end + 2); play(p3, t, end + 1)
  }
  function bassNote(t, midi, len, vel) {
    const f = mtof(midi), end = t + len
    const amp = env(t, 0.21 * vel, 0.012, 1.2, end, 0.07)
    chain(amp, bass)
    const o = node.osc('sine', f), tri = node.osc('triangle', f), tg = node.gain(0.25)
    o.connect(amp); chain(tri, tg, amp)
    play(o, t, end + 0.5); play(tri, t, end + 0.5)
  }
  const noiseHit = (t, filter, peak, tau, dest = drums, len = 0.6) => {
    const src = ctx.createBufferSource(); src.buffer = noise
    src.playbackRate.value = 0.9 + random() * 0.2
    chain(src, filter, env(t, peak, 0.002, tau, t + len, 0.02), dest)
    play(src, t, t + len + 0.1)
  }
  function drum(type, t, vel) {
    if (type === 'kick') {
      const o = node.osc('sine', 115)
      o.frequency.setValueAtTime(115, t); o.frequency.exponentialRampToValueAtTime(42, t + 0.09)
      chain(o, env(t, 0.68 * vel, 0.002, 0.11, t + 0.5), drums)
      play(o, t, t + 0.6)
      noiseHit(t, node.filter('lowpass', 2500), 0.08 * vel, 0.004, drums, 0.02)
      duck.gain.setTargetAtTime(0.7, t, 0.005); duck.gain.setTargetAtTime(1, t + 0.04, 0.14)
    } else if (type === 'snare') {
      noiseHit(t, node.filter('bandpass', 1900, 0.7), 0.42 * vel, 0.055, drums, 0.35)
      const body = node.osc('triangle', 185)
      chain(body, env(t, 0.22 * vel, 0.002, 0.04, t + 0.2), drums)
      play(body, t, t + 0.3)
    } else if (type === 'rim') {
      noiseHit(t, node.filter('bandpass', 3200, 2), 0.2 * vel, 0.012, drums, 0.08)
      const o = node.osc('sine', 820)
      chain(o, env(t, 0.12 * vel, 0.001, 0.012, t + 0.06), drums)
      play(o, t, t + 0.1)
    } else if (type === 'hat') {
      noiseHit(t, node.filter('highpass', 7200), 0.2 * vel, 0.012, drums, 0.08)
    } else if (type === 'ohat') {
      noiseHit(t, node.filter('highpass', 6800), 0.13 * vel, 0.09, drums, 0.4)
    } else if (type === 'shaker') {
      noiseHit(t, node.filter('bandpass', 6200, 1.4), 0.12 * vel, 0.025, drums, 0.12)
    }
  }

  let moodName = mood, songSeed = seed, current = null, start = 0, index = 0, timer = null, pending = null
  const lead_kind = () => (moodName === 'night' ? 'flute' : 'bell')
  const sixteenth = () => 60 / current.bpm / 4

  function nextSong(at) {
    current = song(moodName, songSeed++)
    start = at
    index = 0
    voices = []
    // After the fade's end: canceling at its time would cancel the fade itself.
    songGain.gain.cancelScheduledValues(at + 0.001)
    songGain.gain.setValueAtTime(1, at + 0.001)
  }

  function section(name, t) {
    const bar = sixteenth() * 16, f = keysTone.frequency
    f.cancelScheduledValues(t)
    if (name === 'intro') { f.setValueAtTime(700, t); f.exponentialRampToValueAtTime(4800, t + 4 * bar) }
    else if (name === 'break') f.setTargetAtTime(1300, t, 0.6)
    else if (name === 'outro') {
      f.setTargetAtTime(800, t, bar)
      songGain.gain.setValueAtTime(1, t + 2 * bar); songGain.gain.linearRampToValueAtTime(0.0001, t + 4 * bar)
    } else f.setTargetAtTime(name === 'b' ? 5400 : 4800, t, 0.4)
  }

  function scheduleUntil(until) {
    if (!current) nextSong(Math.max(ctx.currentTime, 0) + 0.1)
    // Notes whose time has passed (the timer ran late, as in a throttled tab) are left out, and
    // a song that ended meanwhile is followed by the next one from now: no backlog all at once.
    const late = ctx.currentTime - 0.1
    for (;;) {
      if (index >= current.events.length) {
        const songEnd = start + stepTime(current.bars * 16, current.bpm, current.swing)
        if (songEnd + GAP > until) return
        nextSong(Math.max(songEnd + GAP, ctx.currentTime + 0.1))
        continue
      }
      const e = current.events[index]
      let t = start + stepTime(e.step, current.bpm, current.swing)
      if (t > until) return
      index++
      if (t < late && e.type !== 'section') continue
      // Played a little loose: drums a few milliseconds around the grid, the snare behind it.
      if (['kick', 'hat', 'ohat', 'shaker', 'rim'].includes(e.type)) t += (random() - 0.5) * 0.012
      if (e.type === 'snare') t += 0.012 + random() * 0.008
      const len = (e.len || 1) * sixteenth()
      if (e.type === 'section') section(e.name, t)
      else if (e.type === 'chord') {
        // A slow upward roll of the chord, as a player's hand spreads it.
        const roll = current.mood === 'dreamy' ? 0.035 : 0.014
        e.notes.forEach((n, i) => {
          const at = t + i * roll + random() * 0.006
          if (current.mood === 'dreamy' && e.len >= 16) pad(at, n, len, e.vel)
          epiano(at, n, len, e.vel * (current.mood === 'dreamy' ? 0.7 : 1))
        })
      } else if (e.type === 'bass') bassNote(t, e.note, len, e.vel)
      else if (e.type === 'lead') leadNote(t + random() * 0.01, e.note, len, e.vel, lead_kind())
      else drum(e.type, t, e.vel)
    }
  }

  /** The next song: the current one fades out (already planned notes fade with it). */
  function skip() {
    if (!current || pending !== null) return
    const now = ctx.currentTime, at = Math.max(now, start) + LOOKAHEAD + 0.1
    songGain.gain.cancelScheduledValues(now)
    songGain.gain.setValueAtTime(songGain.gain.value, now)
    songGain.gain.linearRampToValueAtTime(0.0001, at)
    // The song's notes end with the fade (also those planned past it): none rings into the next.
    for (const [src, stop] of voices) if (stop > at) src.stop(at)
    pending = at
  }

  /** A new mood: the current song fades out, and the next one starts in the new mood. */
  function setMood(next) {
    if (next === moodName) return
    moodName = next
    skip()
  }

  return {
    output,
    get mood() { return moodName },
    /** The song playing: { mood, bpm, key } (key 0 = C), or null before the first. */
    get song() { return current && { mood: current.mood, bpm: current.bpm, key: current.key } },
    setMood,
    skip,
    scheduleUntil(until) {
      if (pending !== null && until >= pending) { const at = pending; pending = null; nextSong(at) }
      scheduleUntil(pending !== null ? Math.min(until, pending) : until)
    },
    /** Stops planning ahead (the context is suspended meanwhile); start() goes on. */
    hold() { clearInterval(timer); timer = null },
    start() {
      if (timer) return
      const run = () => this.scheduleUntil(ctx.currentTime + LOOKAHEAD)
      run()
      timer = setInterval(run, TICK)
    },
    stop() {
      clearInterval(timer); timer = null
      const now = ctx.currentTime
      output.gain.cancelScheduledValues(now); output.gain.setTargetAtTime(0, now, 0.08)
    },
  }
}
