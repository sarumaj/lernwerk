import React, { useEffect, useMemo, useRef, useState } from 'react'
import { grade, touch, shuffle } from './store.js'
import { say, setBusy, setSubject } from './Mascot.jsx'
import { answerEvent } from './mito.js'
import { K, subjectStyle } from './course.js'
import { LETTERS, Rich } from './Question.jsx'
import { t } from './i18n.js'
import { useLeaveGuard } from './navigation.js'
import { markDone } from './router.js'

/** Free recall: the question without options; answer first, then compare and rate yourself. */
export function Recall({ qs, setState, go }) {
  const { CAT, ICON } = K
  const [i, setI] = useState(0), [revealed, setRevealed] = useState(false), [text, setText] = useState(''), [tally, setTally] = useState([0, 0, 0])
  const q = qs[i]
  // Typing an answer counts as busy; the subject on screen picks Mito's tips; the end gets a line.
  useEffect(() => { setBusy(!!q && !revealed); setSubject(q ? CAT[q.cat].subject : null); if (!q) { say('roundOver', 'party'); markDone() } }, [q, revealed])
  useEffect(() => () => { setBusy(false); setSubject(null) }, [])
  useLeaveGuard(q && (i > 0 || revealed || text) ? t('run.leave') : null)
  if (!q) return (
    <section className="card"><h1>{t('recall.done')}</h1>
      <p className="big">{t('recall.score', { a: tally[0], b: tally[1], c: tally[2] })}</p>
      <p className="muted">{t('recall.note')}</p>
      <div className="row"><button className="primary" onClick={() => go('start', {}, { exit: true })}>{t('overview')}</button></div></section>
  )
  const entry = CAT[q.cat]
  // level: 0 known, 1 partly, 2 not known
  const rate = (level) => {
    setState((s) => grade(s, q.id, level < 2, level === 0 ? 'sure' : 'guess', 0))
    say(level === 2 ? 'wrong' : 'right', level === 2 ? 'oops' : 'happy')
    setTally(tally.map((x, j) => x + (j === level ? 1 : 0))); setI(i + 1); setRevealed(false); setText(''); window.scrollTo(0, 0)
  }
  return (
    <section className="card run" style={subjectStyle(entry.subject)}>
      <div className="run-head"><span className="chip">{ICON[entry.subject]} {entry.subject}</span><span className="muted small">{entry.topic}</span><span className="spacer" /><button className="link" onClick={() => go('start', {}, { exit: true })}>{t('quit')}</button></div>
      <div className="track"><i style={{ width: `${(i / qs.length) * 100}%` }} /></div>
      <p className="muted small">{t('recall.count', { i: i + 1, n: qs.length })}</p>
      <Rich as="h2" className="question" html={q.q} />
      {!revealed ? (
        <>
          <textarea rows="3" placeholder={t('recall.placeholder')} value={text} onChange={(e) => setText(e.target.value)} />
          <div className="row"><button className="primary" onClick={() => setRevealed(true)}>{t('recall.reveal')}</button></div>
        </>
      ) : (
        <div className="feedback">
          {text && <p className="muted"><b>{t('recall.yours')}</b> {text}</p>}
          <div className="verdict ok"><Rich html={q.opts[q.a]} /></div>
          <Rich as="p" html={q.sol} />
          <div className="conf"><span>{t('recall.rate')}</span>
            <button onClick={() => rate(0)}>{t('recall.known')}</button><button onClick={() => rate(1)}>{t('recall.partly')}</button><button onClick={() => rate(2)}>{t('recall.unknown')}</button>
          </div>
        </div>
      )}
    </section>
  )
}

/** True/false blitz: a question plus a single option; decide quickly whether it is the correct one. */
export function Blitz({ qs, setState, go }) {
  const { CAT } = K
  // The round's questions come drawn and in order (kept in the history entry: a reload asks them again).
  const items = useMemo(() => qs.slice(0, 12).map((q) => {
    const isTrue = Math.random() < 0.5
    const shown = isTrue ? q.a : shuffle([0, 1, 2, 3, 4].filter((x) => x !== q.a))[0]
    return { q, shown, isTrue }
  }), [qs])
  const [i, setI] = useState(0), [result, setResult] = useState(null), [correct, setCorrect] = useState(0), [run, setRun] = useState(0)
  const item = items[i], misses = useRef(0)
  useEffect(() => { setBusy(!!item && result === null); setSubject(item ? CAT[item.q.cat].subject : null); if (!item) { say('roundOver', 'party'); markDone() } }, [item, result])
  useEffect(() => () => { setBusy(false); setSubject(null) }, [])
  useLeaveGuard(item && (i > 0 || result !== null) ? t('run.leave') : null)
  if (!item) return (
    <section className="card"><h1>{t('blitz.done')}</h1><p className="big">{t('blitz.score', { c: correct, n: items.length })}</p>
      <div className="row"><button className="primary" onClick={() => go('blitz', {}, { replace: true })}>{t('blitz.again')}</button><button onClick={() => go('start', {}, { exit: true })}>{t('overview')}</button></div></section>
  )
  const entry = CAT[item.q.cat]
  const answer = (saidTrue) => {
    const ok = saidTrue === item.isTrue
    setResult(ok); setCorrect(correct + (ok ? 1 : 0)); setRun(ok ? run + 1 : 0)
    setState((s) => (ok ? touch(s) : grade(s, item.q.id, false, null, 0)))
    misses.current = ok ? 0 : misses.current + 1
    const r = answerEvent({ ok, conf: null, run: ok ? run + 1 : 0, misses: misses.current })
    say(r.event, r.mood, { n: run + 1 })
  }
  return (
    <section className="card run blitz" style={subjectStyle(entry.subject)}>
      <div className="run-head"><span className="chip">⚡ Blitz</span><span className="muted small">{t('blitz.count', { i: i + 1, n: items.length, s: run })}</span><span className="spacer" /><button className="link" onClick={() => go('start', {}, { exit: true })}>{t('quit')}</button></div>
      <div className="track"><i style={{ width: `${(i / items.length) * 100}%` }} /></div>
      <Rich as="p" className="question compact" html={item.q.q} />
      <div className="statement"><Rich html={item.q.opts[item.shown]} /></div>
      {result === null ? (
        <div className="tf"><button className="btn-true" onClick={() => answer(true)}>{t('blitz.true')}</button><button className="btn-false" onClick={() => answer(false)}>{t('blitz.false')}</button></div>
      ) : (
        <div className="feedback">
          <div className={`verdict ${result ? 'ok' : 'no'}`}>{t(result ? 'blitz.right' : 'blitz.wrong')} · {t(item.isTrue ? 'blitz.is.true' : 'blitz.is.false')}</div>
          <Rich as="p" html={item.isTrue ? item.q.sol : item.q.why[item.shown]} />
          {!item.isTrue && <p className="muted">{t('blitz.would')} {LETTERS[item.q.a]} <Rich html={item.q.opts[item.q.a]} /></p>}
          <div className="row"><button className="primary" onClick={() => { setI(i + 1); setResult(null) }}>{t('next')}</button></div>
        </div>
      )}
    </section>
  )
}
