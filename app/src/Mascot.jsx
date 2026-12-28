import React, { useEffect, useRef, useState } from 'react'
import { t } from './i18n.js'

// Mito, the mascot: a mitochondrion with a headband. Other components report events through say().
const listeners = new Set()
const pick = (a) => a[Math.floor(Math.random() * a.length)]

/** Triggers a reaction. event: one of the mascot.* string lists; mood: happy | oops | think | party. */
export const say = (event, mood = 'happy') => listeners.forEach((f) => f({ text: pick(t(`mascot.${event}`)), mood }))

const MOUTH = { idle: 'M52 68 q9 6 18 0', happy: 'M50 65 q11 13 22 0', party: 'M50 64 q11 16 22 0 z', oops: 'M54 72 q8 -7 16 0', think: 'M56 69 h12' }

export default function Mascot({ active }) {
  const [msg, setMsg] = useState(null)
  const [mood, setMood] = useState('idle')
  const [eye, setEye] = useState([0, 0])
  const ref = useRef(null), clicks = useRef([]), timer = useRef(null)

  const show = ({ text, mood: next }) => {
    setMsg(text); setMood(next)
    clearTimeout(timer.current)
    timer.current = setTimeout(() => { setMsg(null); setMood('idle') }, 5200)
  }
  useEffect(() => { listeners.add(show); return () => listeners.delete(show) }, [])
  useEffect(() => {
    const move = (e) => {
      const r = ref.current?.getBoundingClientRect(); if (!r) return
      const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2), d = Math.hypot(dx, dy) || 1
      setEye([(dx / d) * 3.2, (dy / d) * 3.2])
    }
    window.addEventListener('pointermove', move)
    return () => window.removeEventListener('pointermove', move)
  }, [])
  if (!active) return null

  // Four quick taps within 1.5 s count as tickling.
  const onClick = () => {
    const now = Date.now()
    clicks.current = [...clicks.current.filter((x) => now - x < 1500), now]
    if (clicks.current.length >= 4) { clicks.current = []; show({ text: pick(t('mascot.tickle')), mood: 'party' }) }
    else show({ text: pick(t('mascot.click')), mood: 'happy' })
  }
  return (
    <div className={`mascot mascot-${mood}`}>
      {msg && <div className="bubble" role="status">{msg}</div>}
      <button ref={ref} className="mascot-btn" onClick={onClick} aria-label={t('mascot.label')}>
        <svg viewBox="0 0 122 112" aria-hidden="true">
          <ellipse cx="61" cy="104" rx="30" ry="5" className="m-shadow" />
          <g className="m-all">
            <path className="m-limb" d="M22 62 q-12 4 -14 -8 M100 62 q12 4 14 -8 M46 90 v10 M76 90 v10" />
            <path className="m-body" d="M20 56 C20 26 46 12 71 16 C99 20 107 46 101 67 C95 89 67 97 45 91 C28 86 20 73 20 56Z" />
            <path className="m-crista" d="M36 80 q6 -11 12 0 t12 0 t12 0 t12 0" />
            <path className="m-band" d="M25 40 C44 27 79 25 99 40" />
            <path className="m-knot" d="M99 40 l11 -5 M99 40 l10 5" />
            <g className="m-eyes">
              <circle cx="50" cy="52" r="9.5" /><circle cx="76" cy="52" r="9.5" />
              <circle className="m-pupil" cx={50 + eye[0]} cy={52 + eye[1]} r="4.2" /><circle className="m-pupil" cx={76 + eye[0]} cy={52 + eye[1]} r="4.2" />
            </g>
            <path className="m-mouth" d={MOUTH[mood]} />
            {mood === 'oops' && <path className="m-drop" d="M96 30 q5 8 0 11 q-5 -3 0 -11z" />}
          </g>
        </svg>
      </button>
    </div>
  )
}
