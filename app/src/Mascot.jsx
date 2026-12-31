import React, { useEffect, useRef, useState } from 'react'
import { getLang, t } from './i18n.js'
import { K } from './course.js'
import { TALK, CELEBRATE, gate, pickIndex, sideOf } from './mito.js'
import { DEFAULT_VOLUME, isSpeaking, onVoice, setVoice, silence, speak, unlock } from './mitoAudio.js'

// Mito, the mascot: a mitochondrion with a headband. Other components report events through say();
// what may be shown when is decided in mito.js.
const listeners = new Set()

// Mito's own settings on this device (not part of the synced progress): how much it talks, whether
// it speaks (off by default; stored as sound before the voice was spoken) and how loud, the corner
// it sits in, the day of the last greeting and the time of the last spontaneous line (so the rate
// limit holds across reloads and tabs).
const PREFS = 'lernwerk:mito'
const SIDES = ['left', 'right']
const readPrefs = () => {
  let p = {}
  try { p = JSON.parse(localStorage.getItem(PREFS)) || {} } catch { /* private mode or damaged */ }
  return {
    talk: TALK.includes(p.talk) ? p.talk : 'normal', voice: (p.voice ?? p.sound) === 'on' ? 'on' : 'off',
    volume: Number.isFinite(p.volume) ? Math.min(1, Math.max(0, p.volume)) : DEFAULT_VOLUME, side: SIDES.includes(p.side) ? p.side : 'right',
    seen: Number.isInteger(p.seen) ? p.seen : null, spokeAt: Number.isFinite(p.spokeAt) ? p.spokeAt : 0,
  }
}
let prefs = readPrefs()
const applyVoice = (p) => setVoice({ on: p.voice === 'on', volume: p.volume })
const prefListeners = new Set([applyVoice])
applyVoice(prefs)
export const getPrefs = () => prefs
/** Calls fn after every change of Mito's settings (also from another tab); returns the unsubscribe function. */
export const onPrefs = (fn) => { prefListeners.add(fn); return () => prefListeners.delete(fn) }
export function setPrefs(patch) {
  // Merged into what is stored now, so a tab with an older copy does not undo another tab's change.
  prefs = { ...readPrefs(), ...patch }
  try { localStorage.setItem(PREFS, JSON.stringify(prefs)) } catch { /* private mode */ }
  prefListeners.forEach((f) => f(prefs))
}
window.addEventListener('storage', (e) => { if (e.key === PREFS) { prefs = readPrefs(); prefListeners.forEach((f) => f(prefs)) } })

// Context the other views report: a question is open (no spontaneous lines then) and the subject on screen.
let busy = false, subject = null, typedAt = -Infinity
export const setBusy = (on) => { busy = on }
export const setSubject = (s) => { subject = s }

/**
 * Triggers a reaction. event: one of the mascot.* string lists (kinds in mito.js); mood: happy |
 * oops | think | party; vars fill {placeholders} in the line. Returns whether Mito said it.
 */
export const say = (event, mood = 'happy', vars = {}) => [...listeners].map((f) => f({ event, mood, vars })).some(Boolean)

const IDLE = 120_000        // asleep after two minutes without input
const TYPING = 4_000        // a key pressed in a text field counts as typing for this long
let memo = {}
const recent = {}
const still = () => window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

const MOUTH = { idle: 'M52 68 q9 6 18 0', happy: 'M50 65 q11 13 22 0', party: 'M50 64 q11 16 22 0 z', oops: 'M54 72 q8 -7 16 0', think: 'M56 69 h12', sleep: 'M58 70 q3 3 6 0' }
const CLOSED = (x) => `M${x - 8} 53 q8 6 16 0`
/** The mouth while Mito speaks, open by k (0 shut … 1 wide), following the line's loudness. */
const TALKING = (k) => `M51 67 q10 ${(2 + 12 * k).toFixed(1)} 20 0 q-10 ${(-1 - 3 * k).toFixed(1)} -20 0 z`
const STEPS = 5

export default function Mascot({ active }) {
  const [msg, setMsg] = useState(null)
  const [mood, setMood] = useState('idle')
  const [eye, setEye] = useState([0, 0])
  const [side, setSide] = useState(prefs.side)
  const [wink, setWink] = useState(false)
  const [spin, setSpin] = useState(false)
  const [sleeping, setSleeping] = useState(false)
  const [waking, setWaking] = useState(false)
  const [party, setParty] = useState(0)
  const [drag, setDrag] = useState(null)
  const [open, setOpen] = useState(null)       // the mouth while Mito speaks (0..STEPS), null when silent
  const ref = useRef(null), clicks = useRef([]), timers = useRef({}), activeRef = useRef(active)
  const asleep = useRef(false), activeAt = useRef(Date.now()), press = useRef(null), dragged = useRef(false)
  activeRef.current = active

  const later = (name, ms, fn) => { clearTimeout(timers.current[name]); timers.current[name] = setTimeout(fn, ms) }
  const wake = () => {
    if (!asleep.current) return
    asleep.current = false; setSleeping(false); setWaking(true)
    later('waking', 1000, () => setWaking(false))
  }
  const show = ({ event, mood: next, vars = {}, lines, lang }) => {
    if (!activeRef.current) return false
    const now = Date.now()
    const g = gate({ ...memo, spontaneous: Math.max(memo.spontaneous ?? 0, prefs.spokeAt) || undefined }, event, prefs.talk, now, busy || now - typedAt < TYPING)
    if (!g.ok) return false
    const list = lines || t(`mascot.${event}`)
    if (!Array.isArray(list) || !list.length) return false
    if (g.memo.spontaneous === now) setPrefs({ spokeAt: now })
    memo = g.memo
    const i = pickIndex(list.length, recent[event])
    recent[event] = [...(recent[event] || []), i].slice(-8)
    const text = list[i].replace(/\{(\w+)\}/g, (_, name) => vars[name] ?? '')
    wake()
    setMsg(text); setMood(next)
    // The line is spoken as written, its placeholders still in it: those sentences stay unspoken.
    speak(list[i], lang || getLang())
    if (CELEBRATE.has(event)) { setParty(now); later('party', 1800, () => setParty(0)) }
    // The bubble stays while Mito still speaks.
    const close = () => { if (isSpeaking()) later('msg', 400, close); else { setMsg(null); setMood('idle') } }
    later('msg', Math.min(9000, Math.max(4200, text.length * 70)), close)
    return true
  }
  const hush = () => { clearTimeout(timers.current.msg); setMsg(null); setMood('idle'); silence() }
  // Hidden (exam, test day, switched off): nothing of the last bubble survives until it shows again.
  useEffect(() => { if (!active) { hush(); setParty(0); setSpin(false) } }, [active])
  useEffect(() => { listeners.add(show); return () => listeners.delete(show) }, [])
  useEffect(() => {
    return onPrefs((next) => setSide(next.side))
  }, [])
  // The mouth follows the line's loudness while Mito speaks; with reduced motion it stays half open.
  useEffect(() => {
    let frame = 0
    const off = onVoice((state) => {
      cancelAnimationFrame(frame)
      if (!state) { setOpen(null); return }
      if (still()) { setOpen(Math.round(STEPS / 2)); return }
      const step = () => { setOpen(Math.round(state.level() * STEPS)); frame = requestAnimationFrame(step) }
      step()
    })
    return () => { off(); cancelAnimationFrame(frame) }
  }, [])
  useEffect(() => {
    const move = (e) => {
      activity()
      const r = ref.current?.getBoundingClientRect(); if (!r || still()) return
      const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2), d = Math.hypot(dx, dy) || 1
      setEye([(dx / d) * 3.2, (dy / d) * 3.2])
    }
    const activity = () => {
      activeAt.current = Date.now()
      if (asleep.current) { wake(); say('wake', 'happy') }
    }
    const key = (e) => {
      if (e.target.closest?.('input, textarea, [contenteditable="true"]')) typedAt = Date.now()
      if (e.key === 'Escape') hush()
      activity()
    }
    const tick = setInterval(() => {
      if (!asleep.current && Date.now() - activeAt.current >= IDLE) { asleep.current = true; setSleeping(true); setMsg(null); setMood('idle') }
    }, 5000)
    window.addEventListener('pointermove', move)
    window.addEventListener('pointerdown', activity)
    window.addEventListener('keydown', key)
    // Sound needs a learner's action first: the first tap, click or key with the voice on prepares it
    // (a touch counts only once lifted, hence the click as well).
    for (const type of ['pointerdown', 'click', 'keydown']) window.addEventListener(type, unlock, true)
    window.addEventListener('scroll', activity, { passive: true })
    return () => {
      clearInterval(tick)
      window.removeEventListener('pointermove', move); window.removeEventListener('pointerdown', activity)
      window.removeEventListener('keydown', key); window.removeEventListener('scroll', activity)
      for (const type of ['pointerdown', 'click', 'keydown']) window.removeEventListener(type, unlock, true)
      Object.values(timers.current).forEach(clearTimeout)
    }
  }, [])
  if (!active) return null

  // Two quick taps spin Mito, four within 1.5 s tickle it; a tap in a subject may bring a tip for it.
  const onClick = () => {
    if (dragged.current) { dragged.current = false; return }
    const now = Date.now()
    clicks.current = [...clicks.current.filter((x) => now - x < 1500), now]
    const n = clicks.current.length
    if (n >= 4) { clicks.current = []; show({ event: 'tickle', mood: 'party' }); return }
    if (n >= 2 && now - clicks.current[n - 2] < 400) {
      setSpin(true); later('spin', 800, () => setSpin(false))
      show({ event: 'spin', mood: 'party' }); return
    }
    const tips = K.course?.subjects?.find((s) => s.name === subject)?.tips || []
    if (tips.length && Math.random() < 0.5) show({ event: 'tip', mood: 'think', lang: K.course?.lang, lines: tips.map((tip) => `${K.ICON[subject] || ''} ${tip}`.trim()) })
    else show({ event: 'click', mood: 'happy' })
  }
  // Dragging Mito past a few pixels moves it; it lands in the bottom corner of the nearer half.
  // The gesture lives in a ref, so a quick drag is not mistaken for a tap before React re-renders.
  const onPointerDown = (e) => {
    dragged.current = false
    press.current = { id: e.pointerId, x: e.clientX, y: e.clientY, moved: false }
    e.currentTarget.setPointerCapture?.(e.pointerId)
  }
  const onPointerMove = (e) => {
    const p = press.current
    if (!p || p.id !== e.pointerId) return
    const dx = e.clientX - p.x, dy = e.clientY - p.y
    if (p.moved || Math.hypot(dx, dy) > 12) { p.moved = true; setDrag([dx, dy]) }
  }
  const onPointerUp = (e) => {
    const p = press.current
    if (p?.moved && p.id === e.pointerId) { dragged.current = true; setPrefs({ side: sideOf(e.clientX, window.innerWidth) }) }
    press.current = null; setDrag(null)
  }
  const onPointerEnter = (e) => { if (e.pointerType === 'mouse' && !sleeping && !still()) { setWink(true); later('wink', 700, () => setWink(false)) } }

  const face = sleeping ? 'sleep' : mood
  const classes = ['mascot', `mascot-${face}`, `mascot-${side}`, spin && 'mascot-spin', waking && 'mascot-waking', drag && 'mascot-drag'].filter(Boolean).join(' ')
  return (
    <div className={classes} style={drag ? { transform: `translate(${drag[0]}px, ${drag[1]}px)` } : undefined}>
      {/* The live region stays mounted so screen readers announce each new line; Escape or a tap on the bubble hides it. */}
      <div className="bubble-live" role="status">{msg && <div className="bubble" onClick={hush}>{msg}</div>}</div>
      {party > 0 && <span key={party} className="confetti" aria-hidden="true">{Array.from({ length: 14 }, (_, n) => <i key={n} style={{ '--i': n }} />)}</span>}
      <button ref={ref} className="mascot-btn" onClick={onClick} onPointerDown={onPointerDown} onPointerMove={onPointerMove} onPointerUp={onPointerUp}
        onPointerCancel={() => { press.current = null; setDrag(null) }} onPointerEnter={onPointerEnter} aria-label={t('mascot.label')}>
        <svg viewBox="0 0 122 112" aria-hidden="true">
          <ellipse cx="61" cy="104" rx="30" ry="5" className="m-shadow" />
          <g className="m-all">
            <path className="m-limb" d="M22 62 q-12 4 -14 -8 M100 62 q12 4 14 -8 M46 90 v10 M76 90 v10" />
            <path className="m-body" d="M20 56 C20 26 46 12 71 16 C99 20 107 46 101 67 C95 89 67 97 45 91 C28 86 20 73 20 56Z" />
            <path className="m-crista" d="M36 80 q6 -11 12 0 t12 0 t12 0 t12 0" />
            <path className="m-band" d="M25 40 C44 27 79 25 99 40" />
            <path className="m-knot" d="M99 40 l11 -5 M99 40 l10 5" />
            {sleeping
              ? <path className="m-lid" d={`${CLOSED(50)} ${CLOSED(76)}`} />
              : (
                <g className="m-eyes">
                  <circle cx="50" cy="52" r="9.5" /><circle className="m-pupil" cx={50 + eye[0]} cy={52 + eye[1]} r="4.2" />
                  {wink
                    ? <path className="m-lid" d={CLOSED(76)} />
                    : <><circle cx="76" cy="52" r="9.5" /><circle className="m-pupil" cx={76 + eye[0]} cy={52 + eye[1]} r="4.2" /></>}
                </g>
              )}
            <path className={open === null ? 'm-mouth' : 'm-mouth m-talk'} d={open === null || sleeping ? MOUTH[face] : TALKING(open / STEPS)} />
            {face === 'oops' && <path className="m-drop" d="M96 30 q5 8 0 11 q-5 -3 0 -11z" />}
          </g>
          {sleeping && <g className="m-z"><text x="98" y="22">z</text><text x="108" y="12">z</text></g>}
        </svg>
      </button>
    </div>
  )
}
