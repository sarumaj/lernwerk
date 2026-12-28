import React, { useMemo, useState } from 'react'
import { grade, touch, shuffle } from './store.js'
import { say } from './Mito.jsx'
import { K, css } from './kurs.js'

const B = 'ABCDE'

/** Freies Abrufen: Frage ohne Antwortoptionen, erst antworten, dann vergleichen und selbst bewerten. */
export function Abruf({ qs, setState, go }) {
  const { KAT, ICON } = K
  const [i, setI] = useState(0), [offen, setOffen] = useState(false), [text, setText] = useState(''), [n, setN] = useState([0, 0, 0])
  const q = qs[i]
  if (!q) return (
    <section className="card"><h1>Freies Abrufen abgeschlossen</h1>
      <p className="big">{n[0]} gewusst · {n[1]} teilweise · {n[2]} nicht gewusst</p>
      <p className="muted">Ohne Antwortoptionen ist es schwerer. Genau das macht das Wissen im Test abrufbar.</p>
      <div className="row"><button className="primary" onClick={() => go('start')}>Zur Übersicht</button></div></section>
  )
  const k = KAT[q.cat]
  const werte = (stufe) => {
    setState((s) => grade(s, q.id, stufe < 2, stufe === 0 ? 'sicher' : 'geraten', 0))
    say(stufe === 2 ? 'falsch' : 'richtig', stufe === 2 ? 'ups' : 'froh')
    setN(n.map((x, j) => x + (j === stufe ? 1 : 0))); setI(i + 1); setOffen(false); setText(''); window.scrollTo(0, 0)
  }
  return (
    <section className="card run" style={css(k.fach)}>
      <div className="run-head"><span className="chip">{ICON[k.fach]} {k.fach}</span><span className="muted small">{k.thema}</span><span className="spacer" /><button className="link" onClick={() => go('start')}>Beenden</button></div>
      <div className="track"><i style={{ width: `${(i / qs.length) * 100}%` }} /></div>
      <p className="muted small">Freies Abrufen · {i + 1} von {qs.length}</p>
      <h2 className="frage">{q.q}</h2>
      {!offen ? (
        <>
          <textarea rows="3" placeholder="Antwort in Stichworten (oder laut sagen) …" value={text} onChange={(e) => setText(e.target.value)} />
          <div className="row"><button className="primary" onClick={() => setOffen(true)}>Auflösen</button></div>
        </>
      ) : (
        <div className="feedback">
          {text && <p className="muted"><b>Deine Antwort:</b> {text}</p>}
          <div className="verdict ok">{q.opts[q.a]}</div>
          <p>{q.sol}</p>
          <div className="conf"><span>Wie gut war deine Antwort?</span>
            <button onClick={() => werte(0)}>Gewusst</button><button onClick={() => werte(1)}>Teilweise</button><button onClick={() => werte(2)}>Nicht gewusst</button>
          </div>
        </div>
      )}
    </section>
  )
}

/** Wahr/Falsch-Blitz: Frage plus eine einzelne Antwort, schnell entscheiden. */
export function Blitz({ qs, setState, go }) {
  const { KAT } = K
  const items = useMemo(() => shuffle(qs).slice(0, 12).map((q) => {
    const wahr = Math.random() < 0.5
    const o = wahr ? q.a : shuffle([0, 1, 2, 3, 4].filter((x) => x !== q.a))[0]
    return { q, o, wahr }
  }), [qs])
  const [i, setI] = useState(0), [res, setRes] = useState(null), [ok, setOk] = useState(0), [serie, setSerie] = useState(0)
  const it = items[i]
  if (!it) return (
    <section className="card"><h1>Blitzrunde vorbei</h1><p className="big">{ok} von {items.length} richtig</p>
      <div className="row"><button className="primary" onClick={() => go('blitz', { qs, runde: Date.now() })}>Noch eine Runde</button><button onClick={() => go('start')}>Zur Übersicht</button></div></section>
  )
  const k = KAT[it.q.cat]
  const antwort = (a) => {
    const r = a === it.wahr
    setRes(r); setOk(ok + (r ? 1 : 0)); setSerie(r ? serie + 1 : 0)
    setState((s) => (r ? touch(s) : grade(s, it.q.id, false, null, 0)))
    if (r && (serie + 1) % 3 === 0) say('serie', 'party'); else say(r ? 'richtig' : 'falsch', r ? 'froh' : 'ups')
  }
  return (
    <section className="card run blitz" style={css(k.fach)}>
      <div className="run-head"><span className="chip">⚡ Blitz</span><span className="muted small">{i + 1} von {items.length} · Serie {serie}</span><span className="spacer" /><button className="link" onClick={() => go('start')}>Beenden</button></div>
      <div className="track"><i style={{ width: `${(i / items.length) * 100}%` }} /></div>
      <p className="frage klein">{it.q.q}</p>
      <div className="aussage">{it.q.opts[it.o]}</div>
      {res === null ? (
        <div className="wf"><button className="ja" onClick={() => antwort(true)}>Stimmt</button><button className="nein" onClick={() => antwort(false)}>Stimmt nicht</button></div>
      ) : (
        <div className="feedback">
          <div className={`verdict ${res ? 'ok' : 'no'}`}>{res ? 'Richtig' : 'Leider nicht'} · die Antwort ist {it.wahr ? 'korrekt' : 'falsch'}</div>
          <p>{it.wahr ? it.q.sol : it.q.why[it.o]}</p>
          {!it.wahr && <p className="muted">Richtig wäre: {B[it.q.a]} {it.q.opts[it.q.a]}</p>}
          <div className="row"><button className="primary" onClick={() => { setI(i + 1); setRes(null) }}>Weiter</button></div>
        </div>
      )}
    </section>
  )
}
