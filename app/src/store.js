// Fortschritt liegt ausschließlich im localStorage dieses Browsers; Export/Import dient als Sicherung.
const KEY = 'tmsnat-trainer-v1'

/** Lokaler Tageszähler (Tage seit 1970 in der Zeitzone des Geräts). */
export const today = () => {
  const d = new Date()
  return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5)
}

export const empty = () => ({ v: 1, cards: {}, days: {}, goal: 20, exams: [] })

export const load = () => {
  try {
    const s = JSON.parse(localStorage.getItem(KEY))
    if (s && s.v === 1) return { ...empty(), ...s }
  } catch { /* defekter oder gesperrter Speicher: mit leerem Stand starten */ }
  return empty()
}

export const save = (s) => {
  try { localStorage.setItem(KEY, JSON.stringify(s)) } catch { /* privater Modus: nur im Speicher */ }
}

// Leitner-System: Abstand in Tagen bis zur nächsten Wiederholung je Fach 1–5.
export const INTERVALS = [0, 1, 3, 7, 21]

/**
 * Bewertet eine Antwort und gibt den neuen Zustand zurück.
 * conf: 'sicher' | 'unsicher' | 'geraten' | null (Prüfungsmodus).
 * Falsch -> Fach 1. Richtig geraten -> Fach bleibt, morgen erneut. Richtig -> ein Fach höher
 * (beim ersten Mal und sicher: direkt Fach 3, damit Bekanntes nicht aufhält).
 */
export function grade(state, id, ok, conf, ms) {
  const t = today()
  const c = state.cards[id] || { box: 0, seen: 0, right: 0, log: [] }
  let box
  if (!ok) box = 1
  else if (conf === 'geraten') box = Math.max(1, c.box)
  else if (c.seen === 0 && conf === 'sicher') box = 3
  else box = Math.min(5, Math.max(1, c.box) + 1)
  const due = t + (ok && conf === 'geraten' ? 1 : INTERVALS[box - 1])
  const log = [...c.log, { t, ok, conf, ms }].slice(-6)
  const card = { box, due, seen: c.seen + 1, right: c.right + (ok ? 1 : 0), log }
  return { ...state, cards: { ...state.cards, [id]: card }, days: { ...state.days, [t]: (state.days[t] || 0) + 1 } }
}

export const streak = (state) => {
  let t = today(), n = 0
  if (!state.days[t]) t -= 1            // heute noch nichts: Serie von gestern zählt weiter
  while (state.days[t]) { n += 1; t -= 1 }
  return n
}

export const shuffle = (arr) => {
  const a = [...arr]
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] }
  return a
}
