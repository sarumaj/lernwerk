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

/** Pfad zur PDF-Fassung (Lernzettel) einer Lektion oder eines Abschnitts. */
const pdf = (id) => `./lernzettel/${K.kurs.id}/${id}.pdf`

function Selbsttest({ test }) {
  const [offen, setOffen] = useState({})
  return (
    <ol className="selbsttest">
      {test.map(([f, a], n) => (
        <li key={n}>
          <span>{f}</span>
          {offen[n] ? <p className="antwort">{a}</p> : <button className="mini noprint" onClick={() => setOffen({ ...offen, [n]: true })}>Antwort zeigen</button>}
          <p className="antwort printonly">{a}</p>
        </li>
      ))}
    </ol>
  )
}

/** Eine Lektion: Lernziele, Einstieg, Abschnitte mit Abbildungen, Begriffe, Merksatz, Selbsttest, Video, Mini-Check. */
export function Thema({ k, state, setState, go }) {
  const { KAT, LERNEN, FRAGEN, ICON } = K
  const t = KAT[k], e = LERNEN[k], keys = K.PFAD, i = keys.indexOf(k)
  const imFach = keys.filter((x) => KAT[x].fach === t.fach)
  const qs = FRAGEN.filter((q) => q.cat === k)
  const minuten = Math.max(2, Math.round((JSON.stringify(e).replace(/<svg.*?<\/svg>/g, '').split(' ').length) / 130))
  useEffect(() => { say('lernen', 'denk') }, [k])
  const gelesen = () => setState((s) => ({ ...s, read: { ...s.read, [k]: true } }))
  return (
    <section className="card lesson" style={css(t.fach)}>
      <div className="row tight noprint">
        <button className="link" onClick={() => go('lernen', { fach: t.fach })}>← {t.fach}</button>
        <span className="spacer" />
        {state.read[k] && <span className="pill ok">gelesen</span>}
        <a className="btn" href={pdf(k)} download={`Lernzettel ${t.thema}.pdf`}>📄 Lernzettel (PDF)</a>
      </div>
      <p className="eyebrow">{ICON[t.fach]} {t.ober} · Lektion {imFach.indexOf(k) + 1} von {imFach.length} · etwa {minuten} min</p>
      <h1>{t.thema}</h1>
      {e.ziele.length > 0 && <div className="box ziele"><b>Lernziele</b><ul>{e.ziele.map((z, n) => <li key={n}>{z}</li>)}</ul></div>}
      {e.einstieg && <p className="einstieg">{e.einstieg}</p>}
      {e.abschnitte.map((a, n) => (
        <React.Fragment key={n}>
          <h2 className="abschnitt"><i>{n + 1}</i>{a.titel}</h2>
          <ul className="punkte">{a.punkte.map((p, m) => <li key={m}>{p}</li>)}</ul>
          {e.bilder.filter((b) => b.nach === n).map((b, m) => (
            <figure key={m}>
              {b.src ? <div><img src={b.src} alt={b.text} loading="lazy" /></div> : <div dangerouslySetInnerHTML={{ __html: b.svg }} />}
              <figcaption>{b.text} <span className="nachweis">Abbildung: {b.link ? <a href={b.link} target="_blank" rel="noreferrer">{b.nachweis}</a> : b.nachweis}</span></figcaption>
            </figure>
          ))}
        </React.Fragment>
      ))}
      {e.begriffe.length > 0 && (<><h3>Begriffe</h3><dl className="begriffe">{e.begriffe.map(([x, y]) => <div key={x}><dt>{x}</dt><dd>{y}</dd></div>)}</dl></>)}
      {e.beispiel && <div className="box bsp"><b>Beispiel</b>{e.beispiel}</div>}
      <div className="box merke"><b>Merke</b>{e.merke}</div>
      <div className="box falle"><b>Typische Falle</b>{e.falle}</div>
      {e.test.length > 0 && (<><h3>Selbsttest</h3><p className="muted small noprint">Erst im Kopf antworten, dann aufdecken.</p><Selbsttest test={e.test} /></>)}
      <div className="noprint">
        <h3>Video dazu</h3>
        <Video v={e.video} thema={t.thema} />
        <div className="row">
          <button className="primary" onClick={() => { gelesen(); go('session', { qs, titel: `Mini-Check: ${t.thema}` }) }}>Mini-Check ({qs.length} {qs.length === 1 ? 'Aufgabe' : 'Aufgaben'})</button>
          {keys[i + 1] && <button onClick={() => { gelesen(); go('thema', { k: keys[i + 1] }) }}>Nächste Lektion →</button>}
          <button onClick={() => window.print()}>Drucken</button>
        </div>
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
        <p className="muted">Lektionen mit Lernzielen, Abbildungen, Merksatz und Selbsttest, danach ein Mini-Check. Jede Lektion gibt es als Lernzettel zum Herunterladen.</p>
        <div className="tabs">
          {FAECHER.map((x) => <button key={x} style={css(x)} className={x === f ? 'on' : ''} onClick={() => setF(x)}>{ICON[x]} {x}</button>)}
        </div>
        <div className="track big"><i style={{ width: `${(done / keys.length) * 100}%` }} /></div>
        <div className="row">
          <span className="muted small">{done} von {keys.length} Lektionen gelesen</span><span className="spacer" />
          <a className="btn" href={pdf(K.ZETTEL.find((z) => z.fach === f).id)} download={`Lernzettel ${f}.pdf`}>📄 Alle Lernzettel {f} (PDF)</a>
        </div>
      </section>
      {sections.map((sec) => (
        <section key={sec} className="card" style={css(f)}>
          <div className="row tight"><h2>{sec}</h2><span className="spacer" />
            {K.ZETTEL.find((z) => z.fach === f && z.titel === sec && z.id.startsWith('s')) && <a className="btn mini" href={pdf(K.ZETTEL.find((z) => z.fach === f && z.titel === sec && z.id.startsWith('s')).id)} download={`Lernzettel ${sec.replace('/', '-')}.pdf`}>📄 Lernzettel (PDF)</a>}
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

