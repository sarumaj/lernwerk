import React, { useEffect, useMemo, useRef, useState } from 'react'
import { KURSE, K, setKurs, css, soll } from './kurs.js'
import { initAuth, login, logout } from './auth.js'
import { load, save, pull, push, empty, grade, today, streak, shuffle, INTERVALS } from './store.js'
import Mito, { say } from './Mito.jsx'
import { Lernen, Thema } from './Lernen.jsx'
import { Abruf, Blitz } from './Extra.jsx'

const BUCHSTABEN = 'ABCDE'
const fachVon = (q) => K.KAT[q.cat].fach
const mmss = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`

/** Mischt die Fächer reihum (Interleaving), statt sie blockweise abzufragen. */
function interleave(qs) {
  const groups = K.FAECHER.map((f) => qs.filter((q) => fachVon(q) === f))
  const out = []
  for (let i = 0; out.length < qs.length; i++) groups.forEach((g) => g[i] && out.push(g[i]))
  return out
}

/** Sitzung: zuerst fällige Wiederholungen, dann neue Aufgaben, zuletzt die schwächsten bekannten. */
function buildSession(state, fach, size) {
  const t = today()
  const pool = K.FRAGEN.filter((q) => !fach || fachVon(q) === fach)
  const byBox = (a, b) => state.cards[a.id].box - state.cards[b.id].box
  const due = shuffle(pool.filter((q) => state.cards[q.id] && state.cards[q.id].due <= t)).sort(byBox)
  const fresh = interleave(shuffle(pool.filter((q) => !state.cards[q.id])))
  const later = shuffle(pool.filter((q) => state.cards[q.id] && state.cards[q.id].due > t)).sort(byBox)
  return interleave([...due, ...fresh, ...later].slice(0, size))
}

/** Prüfung nach einem Format aus kurs.json, Fächer im Verhältnis des Aufgabenbestands. */
function buildExam(ex) {
  const pool = K.FRAGEN.filter((q) => ex.faecher.includes(fachVon(q)))
  const n = Math.min(ex.anzahl, pool.length)
  const picked = ex.faecher.flatMap((f) => {
    const g = shuffle(pool.filter((q) => fachVon(q) === f))
    return g.slice(0, Math.round((g.length / pool.length) * n))
  })
  const rest = shuffle(pool.filter((q) => !picked.includes(q)))
  return shuffle([...picked, ...rest].slice(0, n))
}

function stats(state) {
  const t = today()
  const per = Object.fromEntries(K.FAECHER.map((f) => [f, { total: 0, seen: 0, solid: 0 }]))
  let due = 0, sicherOk = 0, sicherAll = 0
  const fallen = []
  for (const q of K.FRAGEN) {
    const p = per[fachVon(q)], c = state.cards[q.id]
    p.total++
    if (!c) continue
    p.seen++
    if (c.box >= 3) p.solid++
    if (c.due <= t) due++
    for (const l of c.log) if (l.conf === 'sicher') { sicherAll++; if (l.ok) sicherOk++ }
    const last = c.log[c.log.length - 1]
    if (last && !last.ok && last.conf === 'sicher') fallen.push(q)
  }
  const seen = K.FAECHER.reduce((s, f) => s + per[f].seen, 0)
  const solid = K.FAECHER.reduce((s, f) => s + per[f].solid, 0)
  return { per, due, seen, solid, sicherOk, sicherAll, fallen, doneToday: state.days[t] || 0 }
}

/** Einstieg: Anmeldung klären, Kurs wählen, dann die Kursansicht öffnen. */
export default function Root() {
  const [auth, setAuth] = useState(null)
  const [kursId, setKursId] = useState(() => { try { return localStorage.getItem('lernwerk:kurs') } catch { return null } })
  useEffect(() => { initAuth().then(setAuth) }, [])
  if (!auth) return <div className="shell"><p className="muted center">Lädt …</p></div>
  const profil = auth.user ? `oidc:${auth.user.profile.sub}` : 'gast'
  const name = auth.user ? (auth.user.profile.name || auth.user.profile.preferred_username || auth.user.profile.email || 'Profil') : 'Gast'
  const kurs = KURSE.find((k) => k.id === kursId)
  const waehle = (id) => { try { id ? localStorage.setItem('lernwerk:kurs', id) : localStorage.removeItem('lernwerk:kurs') } catch { /* egal */ } setKursId(id) }
  if (!kurs) return <Kurse profil={profil} name={name} auth={auth} waehle={waehle} />
  setKurs(kurs)
  return <KursApp key={`${profil}:${kurs.id}`} profil={profil} name={name} auth={auth} zurueck={() => waehle(null)} />
}

function Profil({ name, auth }) {
  return (
    <span className="profil">
      <span className="avatar">{name.slice(0, 1).toUpperCase()}</span>
      <span className="pname">{name}</span>
      {auth.enabled && (auth.user ? <button className="mini" onClick={logout}>Abmelden</button> : <button className="mini" onClick={login}>Anmelden</button>)}
    </span>
  )
}

function Kurse({ profil, name, auth, waehle }) {
  return (
    <div className="shell">
      <header className="top"><span className="brand">Lern<span>werk</span></span><Profil name={name} auth={auth} /></header>
      <main>
        <section className="card hero-kurse">
          <h1>Hallo {name === 'Gast' ? '' : name}! Was lernst du heute?</h1>
          <p className="muted">Jeder Kurs hat eigene Lerneinheiten, Aufgaben und einen eigenen Fortschritt.{!auth.enabled && ' Du lernst gerade als Gast; der Fortschritt bleibt in diesem Browser.'}</p>
        </section>
        <div className="kursgrid">
          {KURSE.map((k) => {
            const s = load(profil, k.id), seen = k.fragen.filter((q) => s.cards[q.id]).length
            return (
              <button key={k.id} className="kurs" style={{ '--f': k.farbe }} onClick={() => waehle(k.id)}>
                <span className="kicon">{k.icon}</span>
                <strong>{k.titel}</strong>
                <span className="muted small">{k.untertitel}</span>
                <p>{k.beschreibung}</p>
                <span className="bar"><i style={{ width: `${(seen / k.fragen.length) * 100}%` }} /></span>
                <span className="muted small">{seen} von {k.fragen.length} Aufgaben bearbeitet · {Object.keys(k.katalog).length} Themen</span>
              </button>
            )
          })}
        </div>
      </main>
    </div>
  )
}

const NAV = [['start', '🏠', 'Heute'], ['lernen', '📖', 'Lernen'], ['fortschritt', '📈', 'Fortschritt'], ['quellen', '🔗', 'Quellen'], ['einstellungen', '⚙️', 'Mehr']]

function KursApp({ profil, name, auth, zurueck }) {
  const [state, setState] = useState(() => load(profil, K.kurs.id))
  const [view, setView] = useState({ name: 'start' })
  const first = useRef(true), timer = useRef(null)
  // Beim Öffnen: neueren Stand vom Sync-Server übernehmen (falls konfiguriert und angemeldet).
  useEffect(() => { pull(K.kurs.id).then((r) => r && r.updated > state.updated && setState(r)) }, [])
  useEffect(() => {
    if (first.current) { first.current = false; return }
    const s = { ...state, updated: Date.now() }
    save(profil, K.kurs.id, s)
    clearTimeout(timer.current)
    timer.current = setTimeout(() => push(K.kurs.id, s), 1500)
  }, [state])
  const go = (n, props = {}) => { setView({ name: n, ...props }); window.scrollTo(0, 0) }
  const inRun = ['session', 'exam', 'abruf', 'blitz', 'testtag'].includes(view.name)
  const tab = view.name === 'thema' ? 'lernen' : view.name
  return (
    <div className={`shell ${inRun ? 'in-run' : ''}`} style={{ '--kurs': K.kurs.farbe }}>
      <header className="top">
        <button className="brand" onClick={zurueck} title="Zur Kursübersicht">Lern<span>werk</span></button>
        <button className="kurswahl" onClick={zurueck}>{K.kurs.icon} {K.kurs.titel} <i>▾</i></button>
        <span className="spacer" />
        <Profil name={name} auth={auth} />
      </header>
      {!inRun && (
        <nav className="tabsbar">
          {NAV.map(([n, icon, label]) => <button key={n} className={tab === n ? 'on' : ''} onClick={() => go(n)}><span>{icon}</span>{label}</button>)}
        </nav>
      )}
      <main>
        {view.name === 'start' && <Start state={state} go={go} name={name} />}
        {view.name === 'lernen' && <Lernen fach={view.fach} state={state} go={go} />}
        {view.name === 'thema' && <Thema k={view.k} state={state} setState={setState} go={go} />}
        {view.name === 'session' && <Session key={view.titel} state={state} setState={setState} qs={view.qs} titel={view.titel} go={go} />}
        {view.name === 'abruf' && <Abruf qs={view.qs} setState={setState} go={go} />}
        {view.name === 'blitz' && <Blitz key={view.runde || 0} qs={view.qs} setState={setState} go={go} />}
        {view.name === 'exam' && <Exam setState={setState} qs={view.qs} ex={view.ex} go={go} />}
        {view.name === 'ergebnis' && <Ergebnis r={view.r} go={go} />}
        {view.name === 'testtag' && <Testtag setState={setState} go={go} />}
        {view.name === 'fortschritt' && <Fortschritt state={state} go={go} />}
        {view.name === 'quellen' && <Quellen />}
        {view.name === 'einstellungen' && <Einstellungen state={state} setState={setState} />}
      </main>
      <footer>{K.kurs.hinweis}</footer>
      <Mito aktiv={state.mito && view.name !== 'testtag'} />
    </div>
  )
}

function Ring({ value, max, label }) {
  const r = 34, c = 2 * Math.PI * r, p = Math.min(1, max ? value / max : 0)
  return (
    <svg className="ring" viewBox="0 0 80 80" role="img" aria-label={label}>
      <circle cx="40" cy="40" r={r} className="ring-bg" />
      {p > 0 && <circle cx="40" cy="40" r={r} className="ring-fg" strokeDasharray={`${c * p} ${c}`} transform="rotate(-90 40 40)" />}
      <text x="40" y="39" textAnchor="middle" className="ring-n">{value}</text>
      <text x="40" y="52" textAnchor="middle" className="ring-m">von {max}</text>
    </svg>
  )
}

function Start({ state, go, name }) {
  const s = useMemo(() => stats(state), [state])
  const rest = Math.max(0, state.goal - s.doneToday)
  const zielGefeiert = useRef(rest === 0)
  useEffect(() => { if (rest === 0 && !zielGefeiert.current) { zielGefeiert.current = true; say('ziel', 'party') } }, [rest])
  const start = (fach) => go('session', { qs: buildSession(state, fach, fach ? 10 : Math.max(5, rest || state.goal)), titel: fach || 'Tagessitzung' })
  const wrong = K.FRAGEN.filter((q) => state.cards[q.id]?.box === 1)
  const next = K.PFAD.find((k) => !state.read[k])
  const bekannt = K.FRAGEN.filter((q) => state.cards[q.id])
  const pool = bekannt.length >= 8 ? bekannt : K.FRAGEN
  const h = new Date().getHours(), gruss = h < 11 ? 'Guten Morgen' : h < 18 ? 'Hallo' : 'Guten Abend'
  return (
    <>
      <section className="card hero">
        <Ring value={s.doneToday} max={state.goal} label="Tagesziel" />
        <div className="hero-text">
          <p className="eyebrow">{gruss}{name !== 'Gast' ? `, ${name}` : ''} · Serie: {streak(state)} {streak(state) === 1 ? 'Tag' : 'Tage'} 🔥</p>
          <h1>{rest > 0 ? `Noch ${rest} Aufgaben bis zum Tagesziel` : 'Tagesziel erreicht 🎉'}</h1>
          <p>
            {s.due > 0 ? `${s.due} Wiederholungen sind heute fällig. ` : 'Keine Wiederholung fällig. '}
            {K.FRAGEN.length - s.seen > 0 ? `${K.FRAGEN.length - s.seen} Aufgaben sind noch neu.` : 'Alle Aufgaben wurden mindestens einmal bearbeitet.'}
          </p>
          <div className="row"><button className="primary" onClick={() => start(null)}>Tagessitzung starten</button></div>
        </div>
      </section>

      {next && (
        <section className="card weiter" style={css(K.KAT[next].fach)}>
          <div>
            <p className="eyebrow">{K.ICON[K.KAT[next].fach]} Weiterlernen · {K.KAT[next].fach}</p>
            <h2>{K.KAT[next].thema}</h2>
            <p className="muted small">{Object.keys(state.read).length} von {Object.keys(K.KAT).length} Lektionen gelesen</p>
          </div>
          <button className="primary" onClick={() => go('thema', { k: next })}>Lektion öffnen</button>
        </section>
      )}

      <section className="card">
        <h2>Übungsformen</h2>
        <div className="formen">
          <button onClick={() => start(null)}><span>🎯</span><strong>Multiple Choice</strong><small>Wie im Test, mit Lösungsweg und Erklärung zu jeder Option</small></button>
          <button onClick={() => go('abruf', { qs: interleave(shuffle(pool)).slice(0, 8) })}><span>🧠</span><strong>Freies Abrufen</strong><small>Ohne Antwortoptionen antworten, dann vergleichen</small></button>
          <button onClick={() => go('blitz', { qs: pool })}><span>⚡</span><strong>Wahr/Falsch-Blitz</strong><small>12 schnelle Entscheidungen zum Aufwärmen</small></button>
          <button disabled={!wrong.length} onClick={() => go('session', { qs: shuffle(wrong).slice(0, 15), titel: 'Fehlerstapel' })}><span>🩹</span><strong>Fehlerstapel</strong><small>{wrong.length ? `${wrong.length} Aufgaben nach einem Fehler wiederholen` : 'Gerade leer'}</small></button>
        </div>
      </section>

      <section className="card">
        <h2>Prüfungssimulation</h2>
        <p className="muted small">Mit Uhr und ohne Rückmeldung, die Auswertung kommt am Ende.{state.exams.length ? ` Zuletzt: ${state.exams.at(-1).richtig} von ${state.exams.at(-1).gesamt}.` : ''}</p>
        <div className="formen">
          {K.EXAMS.map((ex) => (
            <button key={ex.name} onClick={() => go('exam', { qs: buildExam(ex), ex })}><span>⏱️</span><strong>{ex.name}</strong><small>{ex.anzahl} Aufgaben in {ex.minuten} Minuten</small></button>
          ))}
        </div>
        {K.TESTTAG.length > 0 && (
          <div className="row"><button className="primary" onClick={() => go('testtag')}>🗓️ Ganzer Testtag unter Prüfungsbedingungen</button></div>
        )}
      </section>

      <section className="card">
        <h2>Gezielt ein Fach üben</h2>
        <div className="faecher">
          {K.FAECHER.map((f) => (
            <button key={f} className="fach" style={css(f)} onClick={() => start(f)}>
              <strong>{K.ICON[f]} {f}</strong>
              <span className="bar"><i style={{ width: `${(s.per[f].solid / s.per[f].total) * 100}%` }} /></span>
              <span className="muted small">{s.per[f].solid} von {s.per[f].total} gefestigt</span>
            </button>
          ))}
        </div>
      </section>
    </>
  )
}

function Session({ state, setState, qs, titel, go }) {
  const [queue, setQueue] = useState(qs)
  const [i, setI] = useState(0)
  const [pick, setPick] = useState(null)
  const [done, setDone] = useState(null)          // { ok, conf, sek }
  const [sek, setSek] = useState(0)
  const [log, setLog] = useState([])
  const t0 = useRef(Date.now()), late = useRef(false), fertig = useRef(false)
  const q = queue[i]

  useEffect(() => {
    if (done || !q) return
    const id = setInterval(() => {
      const s = (Date.now() - t0.current) / 1000
      if (s > soll(q) && !late.current) { late.current = true; say('langsam', 'denk') }
      setSek(s)
    }, 500)
    return () => clearInterval(id)
  }, [done, q])

  const submit = (conf) => {
    const ok = pick === q.a, used = (Date.now() - t0.current) / 1000
    setState((s) => grade(s, q.id, ok, conf, Math.round(used * 1000)))
    setDone({ ok, conf, sek: used })
    say(ok ? 'richtig' : conf === 'sicher' ? 'sicherFalsch' : 'falsch', ok ? 'froh' : 'ups')
    setLog((l) => [...l, { q, ok, conf }])
    // Falsch beantwortete Aufgaben kommen am Ende der Sitzung genau einmal wieder.
    if (!ok && queue.filter((x) => x.id === q.id).length < 2) setQueue((qq) => [...qq, q])
  }
  const next = () => { setI(i + 1); setPick(null); setDone(null); setSek(0); t0.current = Date.now(); late.current = false; window.scrollTo(0, 0) }

  useEffect(() => {
    const onKey = (e) => {
      if (!q) return
      const k = e.key.toUpperCase(), n = BUCHSTABEN.indexOf(k) >= 0 ? BUCHSTABEN.indexOf(k) : '12345'.indexOf(k)
      if (!done && n >= 0) setPick(n)
      if (done && e.key === 'Enter') next()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  })

  if (!q) {
    if (!fertig.current) { fertig.current = true; setTimeout(() => say('fertig', 'party'), 200) }
    const first = log.filter((l, n) => log.findIndex((x) => x.q.id === l.q.id) === n)
    const ok = first.filter((l) => l.ok).length
    const trap = first.filter((l) => !l.ok && l.conf === 'sicher')
    return (
      <section className="card">
        <h1>{titel} abgeschlossen</h1>
        <p className="big">{ok} von {first.length} im ersten Versuch richtig</p>
        {trap.length > 0 && (
          <div className="note warn">
            <strong>Sicher gewesen, trotzdem falsch ({trap.length}):</strong> Diese Themen zuerst nachlernen, hier täuscht das Gefühl.
            <ul>{trap.map((l) => <li key={l.q.id}>{K.KAT[l.q.cat].ober}: {K.KAT[l.q.cat].thema}</li>)}</ul>
          </div>
        )}
        <p className="muted">Falsche Antworten liegen jetzt im ersten Fach und kommen in der nächsten Sitzung zuerst.</p>
        <div className="row"><button className="primary" onClick={() => go('start')}>Zur Übersicht</button></div>
      </section>
    )
  }

  const k = K.KAT[q.cat]
  return (
    <section className="card run" style={css(k.fach)}>
      <div className="run-head">
        <span className="chip">{K.ICON[k.fach]} {k.fach}</span>
        <span className="muted small">{k.ober} · {k.thema}</span>
        <span className="spacer" />
        <span className={`clock ${!done && sek > soll(q) ? 'late' : ''}`} title="Richtwert pro Aufgabe">{mmss(done ? done.sek : sek)}</span>
        <button className="link" onClick={() => go('start')}>Beenden</button>
      </div>
      <div className="track"><i style={{ width: `${(i / queue.length) * 100}%` }} /></div>
      <p className="muted small">Aufgabe {i + 1} von {queue.length}</p>
      <h2 className="frage">{q.q}</h2>

      <div className="opts">
        {q.opts.map((o, n) => {
          const cls = done ? (n === q.a ? 'right' : n === pick ? 'wrong' : 'dim') : n === pick ? 'sel' : ''
          return (
            <button key={n} className={`opt ${cls}`} disabled={!!done} onClick={() => setPick(n)}>
              <b>{BUCHSTABEN[n]}</b><span>{o}</span>
            </button>
          )
        })}
      </div>

      {!done && (
        <div className="conf">
          <span>Wie sicher bist du?</span>
          {[['sicher', 'Sicher'], ['unsicher', 'Unsicher'], ['geraten', 'Geraten']].map(([c, label]) => (
            <button key={c} disabled={pick === null} onClick={() => submit(c)}>{label}</button>
          ))}
        </div>
      )}

      {done && (
        <div className="feedback">
          <div className={`verdict ${done.ok ? 'ok' : 'no'}`}>
            {done.ok ? 'Richtig' : `Falsch, richtig ist ${BUCHSTABEN[q.a]}`}
            {done.ok && done.conf === 'geraten' && ' (geraten: kommt morgen noch einmal)'}
            {!done.ok && done.conf === 'sicher' && ' · du warst dir sicher: genau hier lohnt das Nachlesen'}
            {done.sek > soll(q) && ` · ${Math.round(done.sek)} s, Richtwert ${Math.round(soll(q))} s`}
          </div>
          <h3>Lösungsweg</h3>
          <p>{q.sol}</p>
          <h3>Warum die anderen Antworten falsch sind</h3>
          <ul className="why">
            {q.opts.map((o, n) => n !== q.a && (
              <li key={n} className={n === pick ? 'mine' : ''}><b>{BUCHSTABEN[n]}</b> {q.why[n]}</li>
            ))}
          </ul>
          <p className="muted small">
            Nachlernen: <a href={K.NACHLERNEN.url} target="_blank" rel="noreferrer">{K.NACHLERNEN.titel}</a> · Thema „{k.thema}“
          </p>
          <div className="row"><button className="primary" onClick={next}>{i + 1 < queue.length ? 'Weiter' : 'Sitzung beenden'}</button><span className="muted small">Enter</span></div>
        </div>
      )}
    </section>
  )
}

function Exam({ setState, qs, ex, go, onFinish }) {
  const TOTAL = Math.round((ex.minuten * 60 * qs.length) / ex.anzahl)
  const [ans, setAns] = useState({})
  const [flag, setFlag] = useState({})
  const [i, setI] = useState(0)
  const [left, setLeft] = useState(TOTAL)
  const end = useRef(Date.now() + TOTAL * 1000)
  const finish = () => {
    const richtig = qs.filter((q) => ans[q.id] === q.a).length
    const per = Object.fromEntries(K.FAECHER.map((f) => {
      const g = qs.filter((q) => fachVon(q) === f)
      return [f, [g.filter((q) => ans[q.id] === q.a).length, g.length]]
    }))
    const r = { t: today(), name: ex.name, soll: Math.round((ex.minuten * 60) / ex.anzahl), richtig, gesamt: qs.length, sek: TOTAL - Math.max(0, Math.round((end.current - Date.now()) / 1000)), per }
    setState((s) => {
      let n = { ...s, exams: [...s.exams, r].slice(-20) }
      for (const q of qs) n = grade(n, q.id, ans[q.id] === q.a, ans[q.id] === q.a ? 'unsicher' : null, 0)
      return n
    })
    if (onFinish) onFinish({ ...r, qs, ans }); else go('ergebnis', { r: { ...r, qs, ans } })
  }
  useEffect(() => {
    const id = setInterval(() => {
      const l = Math.round((end.current - Date.now()) / 1000)
      setLeft(l)
      if (l <= 0) { clearInterval(id); finish() }
    }, 500)
    return () => clearInterval(id)
  })
  const q = qs[i], k = K.KAT[q.cat], offen = qs.length - Object.keys(ans).length
  return (
    <section className="card run">
      <div className="run-head">
        <span className="chip dark">{ex.name}</span>
        <span className="muted small">Aufgabe {i + 1} von {qs.length} · {offen} offen</span>
        <span className="spacer" />
        <span className={`clock ${left < 300 ? 'late' : ''}`}>{mmss(Math.max(0, left))}</span>
      </div>
      <div className="navgrid">
        {qs.map((x, n) => (
          <button key={x.id} className={`${n === i ? 'cur' : ''} ${ans[x.id] !== undefined ? 'done' : ''} ${flag[x.id] ? 'flag' : ''}`} onClick={() => setI(n)}>{n + 1}</button>
        ))}
      </div>
      <p className="muted small">{k.fach}</p>
      <h2 className="frage">{q.q}</h2>
      <div className="opts">
        {q.opts.map((o, n) => (
          <button key={n} className={`opt ${ans[q.id] === n ? 'sel' : ''}`} onClick={() => setAns({ ...ans, [q.id]: n })}><b>{BUCHSTABEN[n]}</b><span>{o}</span></button>
        ))}
      </div>
      <div className="row">
        <button disabled={i === 0} onClick={() => setI(i - 1)}>Zurück</button>
        <button onClick={() => setFlag({ ...flag, [q.id]: !flag[q.id] })}>{flag[q.id] ? 'Markierung entfernen' : 'Markieren'}</button>
        <button disabled={i === qs.length - 1} onClick={() => setI(i + 1)}>Weiter</button>
        <span className="spacer" />
        <button className="primary" onClick={() => (offen === 0 || window.confirm(`${offen} Aufgaben sind noch offen. Trotzdem abgeben?`)) && finish()}>Abgeben</button>
      </div>
    </section>
  )
}

function Ergebnis({ r, go }) {
  const [open, setOpen] = useState(null)
  return (
    <>
      <section className="card">
        <h1>Ergebnis der Simulation</h1>
        <p className="eyebrow">{r.name}</p>
        <p className="big">{r.richtig} von {r.gesamt} richtig ({Math.round((r.richtig / r.gesamt) * 100)} %)</p>
        <p className="muted">Benötigte Zeit: {mmss(r.sek)} · im Schnitt {Math.round(r.sek / r.gesamt)} s pro Aufgabe (Richtwert {r.soll} s)</p>
        <div className="faecher">
          {K.FAECHER.filter((f) => r.per[f][1] > 0).map((f) => (
            <div key={f} className="fach static" style={css(f)}>
              <strong>{f}</strong>
              <span className="bar"><i style={{ width: `${r.per[f][1] ? (r.per[f][0] / r.per[f][1]) * 100 : 0}%` }} /></span>
              <span className="muted small">{r.per[f][0]} von {r.per[f][1]}</span>
            </div>
          ))}
        </div>
        <div className="row"><button className="primary" onClick={() => go('start')}>Zur Übersicht</button></div>
      </section>
      <section className="card">
        <h2>Aufgaben im Einzelnen</h2>
        <p className="muted small">Falsche und offene Aufgaben liegen jetzt im Fehlerstapel.</p>
        <ul className="review">
          {r.qs.map((q, n) => {
            const a = r.ans[q.id], ok = a === q.a
            return (
              <li key={q.id}>
                <button className="link" onClick={() => setOpen(open === n ? null : n)}>
                  <span className={`dot ${ok ? 'ok' : a === undefined ? 'skip' : 'no'}`} />{n + 1}. {q.q}
                </button>
                {open === n && (
                  <div className="feedback">
                    <p><b>Deine Antwort:</b> {a === undefined ? 'keine' : `${BUCHSTABEN[a]} ${q.opts[a]}`}<br /><b>Richtig:</b> {BUCHSTABEN[q.a]} {q.opts[q.a]}</p>
                    <p>{q.sol}</p>
                    {a !== undefined && !ok && <p className="muted">{q.why[a]}</p>}
                  </div>
                )}
              </li>
            )
          })}
        </ul>
      </section>
    </>
  )
}

function Fortschritt({ state, go }) {
  const s = useMemo(() => stats(state), [state])
  const boxes = [0, 1, 2, 3, 4, 5].map((b) => K.FRAGEN.filter((q) => (state.cards[q.id]?.box || 0) === b).length)
  const sections = [...new Set(Object.values(K.KAT).map((k) => `${k.fach}|${k.ober}`))]
  return (
    <>
      <section className="card">
        <h1>Fortschritt</h1>
        <div className="kpis">
          <div><b>{s.seen}</b><span>von {K.FRAGEN.length} bearbeitet</span></div>
          <div><b>{s.solid}</b><span>gefestigt (ab Fach 3)</span></div>
          <div><b>{s.sicherAll ? `${Math.round((s.sicherOk / s.sicherAll) * 100)} %` : '–'}</b><span>richtig, wenn „sicher“</span></div>
          <div><b>{streak(state)}</b><span>Tage in Folge</span></div>
        </div>
        <h3>Lernkartei</h3>
        <div className="boxes">
          {boxes.map((n, b) => (
            <div key={b}><i style={{ height: `${6 + (n / K.FRAGEN.length) * 90}px` }} /><b>{n}</b><span>{b === 0 ? 'neu' : `Fach ${b}`}</span><span className="muted small">{b === 0 ? '' : INTERVALS[b - 1] === 0 ? 'sofort' : `${INTERVALS[b - 1]} T.`}</span></div>
          ))}
        </div>
        <p className="muted small">Richtige Antworten wandern ein Fach weiter und kommen in größerem Abstand wieder. Fehler fallen zurück in Fach 1.</p>
      </section>
      {s.fallen.length > 0 && (
        <section className="card">
          <h2>Sicher gewesen, aber falsch</h2>
          <p className="muted">Bei diesen Aufgaben war die letzte Antwort falsch, obwohl du „sicher“ gewählt hast.</p>
          <ul>{s.fallen.map((q) => <li key={q.id}>{K.KAT[q.cat].fach} · {K.KAT[q.cat].thema}</li>)}</ul>
          <button onClick={() => go('session', { qs: shuffle(s.fallen), titel: 'Trugschlüsse' })}>Diese Aufgaben wiederholen</button>
        </section>
      )}
      <section className="card">
        <h2>Themen nach Katalog</h2>
        {sections.map((sec) => {
          const [f, o] = sec.split('|')
          return (
            <div key={sec} className="sec">
              <h3>{f === o ? f : `${f} · ${o}`}</h3>
              {Object.entries(K.KAT).filter(([, k]) => k.fach === f && k.ober === o).map(([key, k]) => {
                const qs = K.FRAGEN.filter((q) => q.cat === key)
                const best = qs.filter((q) => (state.cards[q.id]?.box || 0) >= 3).length
                const seen = qs.filter((q) => state.cards[q.id]).length
                return (
                  <div key={key} className="topic">
                    <span>{k.thema}</span>
                    <span className={`pill ${best === qs.length ? 'ok' : seen ? 'mid' : ''}`}>{best}/{qs.length}</span>
                  </div>
                )
              })}
            </div>
          )
        })}
      </section>
    </>
  )
}

function Quellen() {
  if (!K.QUELLEN.length) return <section className="card"><h1>Quellen</h1><p className="muted">Für diesen Kurs sind keine Quellen hinterlegt.</p></section>
  const label = { frei: 'kostenlos', konto: 'kostenlos, Konto nötig', bezahlt: 'kostenpflichtig' }
  return (
    <section className="card">
      <h1>Quellen und Originalaufgaben</h1>
      <p className="muted">Die Aufgaben in diesem Trainer sind neu geschrieben. Echte Altfragen und offizielle Beispiele stehen bei den folgenden Anbietern.</p>
      <ul className="quellen">
        {K.QUELLEN.map((q) => (
          <li key={q.url}>
            <a href={q.url} target="_blank" rel="noreferrer">{q.titel}</a>
            <span className={`pill ${q.kosten === 'frei' ? 'ok' : 'mid'}`}>{label[q.kosten]}</span>
            <p>{q.text}</p>
            <p className="muted small">{q.wer} · passt zu: {q.fuer}</p>
          </li>
        ))}
      </ul>
    </section>
  )
}

function Einstellungen({ state, setState }) {
  const [msg, setMsg] = useState('')
  const file = useRef(null)
  const exportieren = () => {
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([JSON.stringify(state)], { type: 'application/json' }))
    a.download = `${K.kurs.id}-fortschritt.json`
    a.click()
    URL.revokeObjectURL(a.href)
  }
  const importieren = async (e) => {
    try {
      const s = JSON.parse(await e.target.files[0].text())
      if (s.v !== 1 || typeof s.cards !== 'object') throw new Error()
      setState({ ...empty(), ...s }); setMsg('Fortschritt wurde geladen.')
    } catch { setMsg('Die Datei ist keine gültige Sicherung.') }
    e.target.value = ''
  }
  return (
    <section className="card">
      <h1>Einstellungen</h1>
      <h3>Tagesziel</h3>
      <div className="row">
        {[10, 20, 30, 40].map((n) => <button key={n} className={state.goal === n ? 'on' : ''} onClick={() => setState({ ...state, goal: n })}>{n} Aufgaben</button>)}
      </div>
      <h3>Maskottchen</h3>
      <div className="row">
        <button className={state.mito ? 'on' : ''} onClick={() => setState({ ...state, mito: true })}>Mito zeigen</button>
        <button className={!state.mito ? 'on' : ''} onClick={() => setState({ ...state, mito: false })}>Mito ausblenden</button>
      </div>
      <h3>Fortschritt sichern</h3>
      <p className="muted">Der Fortschritt wird in diesem Browser gespeichert, getrennt nach Profil und Kurs. Mit einer Sicherungsdatei lässt er sich auf ein anderes Gerät übertragen.</p>
      <div className="row">
        <button onClick={exportieren}>Sicherung herunterladen</button>
        <button onClick={() => file.current.click()}>Sicherung laden</button>
        <input ref={file} type="file" accept="application/json" hidden onChange={importieren} />
      </div>
      {msg && <p className="note">{msg}</p>}
      <h3>Zurücksetzen</h3>
      <button className="danger" onClick={() => window.confirm('Den gesamten Fortschritt löschen? Das lässt sich nicht rückgängig machen.') && setState(empty())}>Fortschritt löschen</button>
    </section>
  )
}

/** Testtag: alle Aufgabengruppen in der Reihenfolge und mit den Zeiten des Tests, ohne Rückmeldung, Auswertung am Ende. */
function Testtag({ setState, go }) {
  const schritte = K.TESTTAG.map((s) => {
    const ex = s.gruppe && K.EXAMS.find((e) => e.name === s.gruppe)
    return ex ? { art: 'gruppe', name: ex.name, ex } : s.pause ? { art: 'pause', name: 'Pause', minuten: s.pause } : { art: 'fehlt', name: s.fehlt, anzahl: s.anzahl, minuten: s.minuten }
  })
  const [i, setI] = useState(-1)                 // -1 Vorbereitung, schritte.length = Auswertung
  const [pause, setPause] = useState('test')     // test | kurz | keine
  const [res, setRes] = useState([])
  const [rest, setRest] = useState(0)
  const ende = useRef(0)
  const aktiv = schritte.map((s) => s.art === 'gruppe' || (s.art === 'pause' && pause !== 'keine'))
  const weiter = (von) => { let n = von + 1; while (n < schritte.length && !aktiv[n]) n++; setI(n); window.scrollTo(0, 0) }
  const s = schritte[i]
  const qs = useMemo(() => (s?.art === 'gruppe' ? buildExam(s.ex) : null), [i])
  useEffect(() => {
    if (s?.art !== 'pause') return
    const sek = (pause === 'kurz' ? 10 : s.minuten) * 60
    ende.current = Date.now() + sek * 1000; setRest(sek)
    const id = setInterval(() => { const r = Math.round((ende.current - Date.now()) / 1000); setRest(r); if (r <= 0) { clearInterval(id); weiter(i) } }, 500)
    return () => clearInterval(id)
  }, [i])
  useEffect(() => {
    if (i < 0 || i >= schritte.length) return
    const warn = (e) => { e.preventDefault(); e.returnValue = '' }
    window.addEventListener('beforeunload', warn)
    return () => window.removeEventListener('beforeunload', warn)
  }, [i])
  const Ablauf = () => (
    <ol className="ablauf">
      {schritte.map((x, n) => (
        <li key={n} className={`${!aktiv[n] ? 'aus' : ''} ${n === i ? 'jetzt' : ''} ${n < i && aktiv[n] ? 'fertig' : ''}`}>
          <span>{x.art === 'pause' ? '☕' : x.art === 'fehlt' ? '🚧' : '📝'}</span>
          <span>{x.name}{x.art === 'fehlt' && ' (folgt mit einem späteren Modul)'}</span>
          <span className="spacer" />
          <span className="zeit">{x.art === 'gruppe' ? `${x.ex.anzahl} Aufgaben · ${x.ex.minuten} min` : x.art === 'pause' ? (pause === 'keine' ? 'entfällt' : `${pause === 'kurz' ? 10 : x.minuten} min`) : `${x.anzahl ? `${x.anzahl} Aufgaben · ` : ''}${x.minuten} min`}</span>
        </li>
      ))}
    </ol>
  )
  if (i < 0) {
    const gesamt = schritte.reduce((m, x, n) => m + (!aktiv[n] ? 0 : x.art === 'gruppe' ? x.ex.minuten : pause === 'kurz' ? 10 : x.minuten), 0)
    return (
      <section className="card">
        <div className="row tight"><button className="link" onClick={() => go('start')}>← Zurück</button></div>
        <h1>Testtag unter Prüfungsbedingungen</h1>
        <p className="muted">Die Aufgabengruppen laufen in der Reihenfolge und mit den Zeiten des Tests. Die Aufgaben stammen aus dem eigenen Aufgabenbestand dieses Kurses.</p>
        <ul className="punkte">
          <li>Jede Gruppe hat ihre eigene Uhr. Läuft sie ab, wird automatisch abgegeben.</li>
          <li>Innerhalb einer Gruppe kannst du springen und markieren, zu einer abgegebenen Gruppe kommst du nicht zurück.</li>
          <li>Keine Rückmeldung, keine Lösungen und kein Maskottchen bis zur Auswertung am Ende.</li>
          <li>Ohne Taschenrechner und Formelsammlung. Lege Papier und Stift bereit und schalte das Handy stumm.</li>
        </ul>
        <h3>Ablauf</h3>
        <Ablauf />
        <h3>Pause</h3>
        <div className="row">
          {[['test', 'Wie im Test (60 min)'], ['kurz', '10 Minuten'], ['keine', 'Ohne Pause']].map(([p, l]) => <button key={p} className={pause === p ? 'on' : ''} onClick={() => setPause(p)}>{l}</button>)}
        </div>
        <div className="row"><button className="primary" onClick={() => weiter(-1)}>Testtag starten ({Math.floor(gesamt / 60)} h {gesamt % 60} min)</button></div>
      </section>
    )
  }
  if (i >= schritte.length) {
    const richtig = res.reduce((m, r) => m + r.richtig, 0), gesamt = res.reduce((m, r) => m + r.gesamt, 0)
    return (
      <section className="card">
        <h1>Auswertung des Testtags</h1>
        <p className="big">{richtig} von {gesamt} richtig ({gesamt ? Math.round((richtig / gesamt) * 100) : 0} %)</p>
        <table className="tt">
          <thead><tr><th>Aufgabengruppe</th><th>Richtig</th><th>Zeit</th><th>pro Aufgabe</th></tr></thead>
          <tbody>{res.map((r) => <tr key={r.name}><td>{r.name}</td><td>{r.richtig} / {r.gesamt}</td><td>{mmss(r.sek)}</td><td>{Math.round(r.sek / r.gesamt)} s (Richtwert {r.soll} s)</td></tr>)}</tbody>
        </table>
        <p className="muted small">Für den TMSnat gibt es noch keine Normwerte; ein Testwert lässt sich aus den Rohpunkten deshalb nicht ableiten. Falsche und offene Aufgaben liegen jetzt im Fehlerstapel.</p>
        <h3>Aufgaben ansehen</h3>
        <div className="row">{res.map((r) => <button key={r.name} onClick={() => go('ergebnis', { r })}>{r.name}</button>)}</div>
        <div className="row"><button className="primary" onClick={() => go('start')}>Zur Übersicht</button></div>
      </section>
    )
  }
  if (s.art === 'pause') return (
    <section className="card">
      <h1>Pause</h1>
      <p className="muted">Steh auf, iss und trink etwas. Danach geht es mit der nächsten Aufgabengruppe weiter.</p>
      <div className="pausenuhr">{mmss(Math.max(0, rest))}</div>
      <Ablauf />
      <div className="row"><button onClick={() => weiter(i)}>Pause beenden</button></div>
    </section>
  )
  return (
    <>
      <p className="muted small">Testtag · Abschnitt {aktiv.slice(0, i + 1).filter(Boolean).length} von {aktiv.filter(Boolean).length}</p>
      <Exam key={i} setState={setState} qs={qs} ex={s.ex} go={go} onFinish={(r) => { setRes((x) => [...x, r]); weiter(i) }} />
      <div className="row"><button className="link" onClick={() => window.confirm('Testtag abbrechen? Die bisherigen Abschnitte bleiben gewertet.') && go('start')}>Testtag abbrechen</button></div>
    </>
  )
}
