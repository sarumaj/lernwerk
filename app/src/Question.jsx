import React, { useMemo } from 'react'
import { K } from './course.js'
import { withMath } from './math.js'
import './markup.css'

export const LETTERS = 'ABCDE'
const ROMAN = ['I', 'II', 'III']
const BLOCK = /^<(p|ul|ol|table|pre|h[1-6]|blockquote|span class="(?:katex|tex)-display")/

/** A text field of the course: HTML rendered and escaped at build time (scripts/markup/render.mjs),
 * so it is inserted as is, its formulas rendered with KaTeX (math.js). Block Markdown (paragraphs,
 * lists, tables, code) and a displayed formula get a div. */
export function Rich({ html, as: Tag = 'span', className }) {
  const Box = BLOCK.test(html) ? 'div' : Tag
  const shown = useMemo(() => withMath(html), [html])
  return <Box className={className} dangerouslySetInnerHTML={{ __html: shown }} />
}

/** Everything that belongs to a question above its options: shared passage, stimulus text, chart or table, the question itself
 * and, in the "Aussagen I–III" format, its numbered statements. */
export function QuestionBody({ q, compact }) {
  const passage = q.passage && K.PASSAGES[q.passage]
  return (
    <>
      {passage && <div className="passage"><Rich as="h3" html={passage.title} />{passage.text.map((p, n) => <Rich as="p" key={n} html={p} />)}</div>}
      {q.stem && <div className="stem">{q.stem.map((p, n) => <Rich as="p" key={n} html={p} />)}</div>}
      {q.fig && <div className="qfig" dangerouslySetInnerHTML={{ __html: q.fig }} />}
      {compact ? <Rich as="p" className="question compact" html={q.q} /> : <Rich as="h2" className="question" html={q.q} />}
      {q.claims && <ol className="claims">{q.claims.map((c, n) => <li key={n}><b>{ROMAN[n]}</b><Rich html={c} /></li>)}</ol>}
    </>
  )
}

/** True for questions that only work with their material on screen; quick formats skip them. */
export const needsMaterial = (q) => Boolean(q.passage || q.stem || q.fig || q.claims)
