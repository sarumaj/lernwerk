import React from 'react'
import { K } from './course.js'

export const LETTERS = 'ABCDE'
const ROMAN = ['I', 'II', 'III']

/** Everything that belongs to a question above its options: shared passage, stimulus text, chart or table, the question itself
 * and, in the "Aussagen I–III" format, its numbered statements. */
export function QuestionBody({ q, compact }) {
  const passage = q.passage && K.PASSAGES[q.passage]
  return (
    <>
      {passage && <div className="passage"><h3>{passage.title}</h3>{passage.text.map((p, n) => <p key={n}>{p}</p>)}</div>}
      {q.stem && <div className="stem">{q.stem.map((p, n) => <p key={n}>{p}</p>)}</div>}
      {q.fig && <div className="qfig" dangerouslySetInnerHTML={{ __html: q.fig }} />}
      {compact ? <p className="question compact">{q.q}</p> : <h2 className="question">{q.q}</h2>}
      {q.claims && <ol className="claims">{q.claims.map((c, n) => <li key={n}><b>{ROMAN[n]}</b><span>{c}</span></li>)}</ol>}
    </>
  )
}

/** True for questions that only work with their material on screen; quick formats skip them. */
export const needsMaterial = (q) => Boolean(q.passage || q.stem || q.fig || q.claims)
