import React, { useEffect, useRef, useState } from 'react'

// Mito, das Maskottchen: ein Mitochondrium mit Stirnband. Andere Komponenten melden Ereignisse über say().
const listeners = new Set()
const pick = (a) => a[Math.floor(Math.random() * a.length)]
const TEXTE = {
  klick: [
    'Ich bin Mito, das Kraftwerk deiner Zelle. Du lernst, ich liefere das ATP.',
    'Warum sind Mitochondrien gute Trainingspartner? Wir geben nie auf. Wir teilen uns höchstens.',
    'Wusstest du? Deine Mitochondrien hast du komplett von deiner Mutter.',
    'Tipp: Einheiten zuerst umrechnen. Das rettet mehr Punkte als jede Formel.',
    'Ausdauertraining macht mehr von mir. Lernen auch, zumindest gefühlt.',
    'Anode und Oxidation fangen beide mit Vokal an. Gern geschehen.',
    'Klemmt eine Aufgabe? Markieren, weiter, später zurück. 90 Sekunden sind schnell weg.',
    'Ich habe meine eigene DNA. Ringförmig. Ich bin quasi Untermieter mit Sonderrechten.',
    'Trink mal was. Ich stelle zwar selbst Wasser her, aber das reicht nicht für uns beide.',
  ],
  kitzel: ['Hihi, das kitzelt an der Außenmembran!', 'Noch einmal und ich entkopple!'],
  richtig: ['Sauber!', 'ATP-Schub!', 'Das saß.', 'Läuft wie ein Citratzyklus.', 'Stark. Weiter so!'],
  falsch: ['Passiert. Lies kurz die Erklärung, dann sitzt es.', 'Fehler sind Trainingsreize.', 'Die kommt gleich nochmal. Dann packst du sie.'],
  sicherFalsch: ['Sicher und daneben: genau die merkt man sich am besten.'],
  langsam: ['Tick, tack … im Test wären die 90 Sekunden jetzt um.'],
  serie: ['Drei am Stück! Ich laufe heiß.', 'Serie! Meine Atmungskette glüht.'],
  fertig: ['Geschafft! Ich drehe eine Ehrenrunde.', 'Einheit im Kasten. Regeneration nicht vergessen.'],
  ziel: ['Tagesziel erreicht! Dafür gibt es eine Extraportion ATP.'],
  lernen: ['Erst lesen, dann abfragen. Ich warte hier und mache Dehnübungen.'],
  video: ['Popcorn habe ich keins, aber Glucose tut es auch.'],
}
/** Löst eine Reaktion des Maskottchens aus. art: Schlüssel aus TEXTE; stimmung: froh | ups | denk | party. */
export const say = (art, stimmung = 'froh') => listeners.forEach((f) => f({ text: pick(TEXTE[art]), stimmung }))

export default function Mito({ aktiv }) {
  const [msg, setMsg] = useState(null)
  const [mood, setMood] = useState('ruhe')
  const [eye, setEye] = useState([0, 0])
  const ref = useRef(null), clicks = useRef([]), timer = useRef(null)

  const show = ({ text, stimmung }) => {
    setMsg(text); setMood(stimmung)
    clearTimeout(timer.current)
    timer.current = setTimeout(() => { setMsg(null); setMood('ruhe') }, 5200)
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
  if (!aktiv) return null

  const klick = () => {
    const now = Date.now()
    clicks.current = [...clicks.current.filter((t) => now - t < 1500), now]
    if (clicks.current.length >= 4) { clicks.current = []; show({ text: pick(TEXTE.kitzel), stimmung: 'party' }) }
    else show({ text: pick(TEXTE.klick), stimmung: 'froh' })
  }
  const mund = { ruhe: 'M52 68 q9 6 18 0', froh: 'M50 65 q11 13 22 0', party: 'M50 64 q11 16 22 0 z', ups: 'M54 72 q8 -7 16 0', denk: 'M56 69 h12' }[mood]
  return (
    <div className={`mito mito-${mood}`}>
      {msg && <div className="bubble" role="status">{msg}</div>}
      <button ref={ref} className="mito-btn" onClick={klick} aria-label="Mito, das Maskottchen. Antippen für einen Spruch.">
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
            <path className="m-mouth" d={mund} />
            {mood === 'ups' && <path className="m-drop" d="M96 30 q5 8 0 11 q-5 -3 0 -11z" />}
          </g>
        </svg>
      </button>
    </div>
  )
}
