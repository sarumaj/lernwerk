import React, { useEffect, useState } from 'react'
import { say } from './Mito.jsx'

import { K, css } from './kurs.js'

/** YouTube-Einbettung erst nach Klick laden; von file:// aus verweigert YouTube die Wiedergabe. */
function Video({ v, thema }) {
  const [an, setAn] = useState(false)
  const lokal = window.location.protocol === 'file:'
  const suche = `https://www.youtube.com/results?search_query=${encodeURIComponent(thema + ' einfach erklärt')}`
  if (!v) return <p className="muted small">Zu diesem Thema ist noch kein Video hinterlegt. <a href={suche} target="_blank" rel="noreferrer">Auf YouTube suchen</a></p>
  const url = `https://www.youtube.com/watch?v=${v.id}`
  return (
    <div className="video">
      {an && !lokal
        ? <iframe src={`https://www.youtube-nocookie.com/embed/${v.id}?autoplay=1&rel=0`} title={v.titel} allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowFullScreen />
        : <button className="video-play" onClick={() => { say('video'); lokal ? window.open(url, '_blank', 'noopener') : setAn(true) }}><span>▶</span>{v.titel}</button>}
      <p className="muted small">
        {lokal ? 'Lokal geöffnet: Das Video startet in einem neuen Tab. ' : 'Das Video wird erst nach dem Klick von YouTube geladen. '}
        <a href={url} target="_blank" rel="noreferrer">Auf YouTube öffnen</a> · <a href={suche} target="_blank" rel="noreferrer">Weitere Videos suchen</a>
      </p>
    </div>
  )
}

export function Thema({ k, state, setState, go }) {
  const { KAT, LERNEN, FRAGEN, ICON } = K
  const t = KAT[k], e = LERNEN[k], keys = K.PFAD, i = keys.indexOf(k)
  const qs = FRAGEN.filter((q) => q.cat === k)
  useEffect(() => { say('lernen', 'denk') }, [k])
  const gelesen = () => setState((s) => ({ ...s, read: { ...s.read, [k]: true } }))
  return (
    <section className="card lesson" style={css(t.fach)}>
      <div className="row tight">
        <button className="link" onClick={() => go('lernen', { fach: t.fach })}>← {t.fach}</button>
        <span className="spacer" />
        {state.read[k] && <span className="pill ok">gelesen</span>}
      </div>
      <p className="eyebrow">{ICON[t.fach]} {t.ober}</p>
      <h1>{t.thema}</h1>
      <h3>Das Wichtigste</h3>
      <ul className="punkte">{e.punkte.map((p, n) => <li key={n}>{p}</li>)}</ul>
      {e.beispiel && <div className="box bsp"><b>Beispiel</b>{e.beispiel}</div>}
      <div className="box merke"><b>Merke</b>{e.merke}</div>
      <div className="box falle"><b>Typische Falle</b>{e.falle}</div>
      <h3>Video dazu</h3>
      <Video v={e.video} thema={t.thema} />
      <div className="row">
        <button className="primary" onClick={() => { gelesen(); go('session', { qs, titel: `Mini-Check: ${t.thema}` }) }}>Mini-Check ({qs.length} {qs.length === 1 ? 'Aufgabe' : 'Aufgaben'})</button>
        {keys[i + 1] && <button onClick={() => { gelesen(); go('thema', { k: keys[i + 1] }) }}>Nächstes Thema →</button>}
        <button onClick={() => go('zettel', { id: (K.ZETTEL.find((z) => z.id.startsWith('s') && z.keys.includes(k)) || K.ZETTEL.find((z) => z.keys.includes(k))).id })}>📄 Lernzettel zum Abschnitt</button>
      </div>
    </section>
  )
}

export function Lernen({ fach, state, go }) {
  const { KAT, FRAGEN, FAECHER, ICON } = K
  const [f, setF] = useState(fach || FAECHER[0])
  const keys = Object.keys(KAT).filter((k) => KAT[k].fach === f)
  const sections = [...new Set(keys.map((k) => KAT[k].ober))]
  const done = keys.filter((k) => state.read[k]).length
  return (
    <>
      <section className="card" style={css(f)}>
        <h1>Lernen</h1>
        <p className="muted">Kurze Einheiten in Stichpunkten, mit Merksatz, typischer Falle und Video. Danach folgt ein Mini-Check.</p>
        <div className="tabs">
          {FAECHER.map((x) => <button key={x} style={css(x)} className={x === f ? 'on' : ''} onClick={() => setF(x)}>{ICON[x]} {x}</button>)}
        </div>
        <div className="track big"><i style={{ width: `${(done / keys.length) * 100}%` }} /></div>
        <div className="row">
          <span className="muted small">{done} von {keys.length} Einheiten gelesen</span><span className="spacer" />
          <button onClick={() => go('zettel', { id: K.ZETTEL.find((z) => z.fach === f).id })}>📄 Lernzettel {f}</button>
        </div>
      </section>
      {sections.map((sec) => (
        <section key={sec} className="card" style={css(f)}>
          <div className="row tight"><h2>{sec}</h2><span className="spacer" />
            {K.ZETTEL.find((z) => z.fach === f && z.titel === sec && z.id.startsWith('s')) && <button className="mini" onClick={() => go('zettel', { id: K.ZETTEL.find((z) => z.fach === f && z.titel === sec && z.id.startsWith('s')).id })}>📄 Lernzettel</button>}
          </div>
          <div className="themen">
            {keys.filter((k) => KAT[k].ober === sec).map((k) => {
              const qs = FRAGEN.filter((q) => q.cat === k), fest = qs.filter((q) => (state.cards[q.id]?.box || 0) >= 3).length
              return (
                <button key={k} className={`thema ${state.read[k] ? 'read' : ''}`} onClick={() => go('thema', { k })}>
                  <span className="check">{state.read[k] ? '✓' : ''}</span>
                  <span className="name">{KAT[k].thema}</span>
                  <span className="pill">{fest}/{qs.length}</span>
                </button>
              )
            })}
          </div>
        </section>
      ))}
    </>
  )
}

/** Lernzettel: alle Einheiten eines Fachs oder Abschnitts kompakt auf einer druckbaren Seite. */
export function Zettel({ id, go }) {
  const z = K.ZETTEL.find((x) => x.id === id)
  const pdf = `./lernzettel/${K.kurs.id}/${z.id}.pdf`
  return (
    <section className="card zettel" style={css(z.fach)}>
      <div className="row tight noprint">
        <button className="link" onClick={() => go('lernen', { fach: z.fach })}>← {z.fach}</button>
        <span className="spacer" />
        <a className="btn" href={pdf} download={`Lernzettel ${K.kurs.titel} ${z.titel}.pdf`}>PDF herunterladen</a>
        <button onClick={() => window.print()}>Drucken</button>
      </div>
      <p className="eyebrow">{K.ICON[z.fach]} Lernzettel · {K.kurs.titel}</p>
      <h1>{z.titel}</h1>
      <div className="zgrid">
        {z.keys.map((k) => {
          const e = K.LERNEN[k]
          return (
            <article key={k}>
              <h4>{K.KAT[k].thema}</h4>
              <ul>{e.punkte.map((p, n) => <li key={n}>{p}</li>)}</ul>
              {e.beispiel && <p className="zb"><b>Beispiel:</b> {e.beispiel}</p>}
              <p className="zm"><b>Merke:</b> {e.merke}</p>
              <p className="zf"><b>Falle:</b> {e.falle}</p>
            </article>
          )
        })}
      </div>
      <p className="muted small noprint">Die PDF-Datei liegt im Ordner „lernzettel“ neben der App. Fehlt der Ordner, hilft „Drucken“ und im Druckdialog „Als PDF speichern“.</p>
    </section>
  )
}
