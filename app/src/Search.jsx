import React, { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { t } from './i18n.js'
import { useViewChange } from './navigation.js'
import { format, navigate } from './router.js'
import { buildIndex, KINDS, search, snippet } from './search.js'

// The index of the courses on screen, built on the first search (or when the field takes the
// focus) and kept while they stay the same: the courses' texts are in the bundle already.
let cache = { key: '', index: null }
function indexOf(courses) {
  const key = courses.map((c) => c.id).join('\n')
  if (cache.key !== key) cache = { key, index: buildIndex(courses) }
  return cache.index
}

/** Groups shown at first per kind; the rest behind "show all". */
const SHOWN = 8
const FIELD = 'lw-search'

/**
 * The search field of the header. Typing opens the search (#/search/<words>): the first letter
 * as a new history entry, each further one in its place, so Back leaves the search in one step.
 * "/" anywhere outside a text field puts the focus here.
 */
export function SearchField({ q = '', courses, onKeyDown, active, here = false }) {
  const input = useRef(null)
  useEffect(() => {
    const slash = (e) => {
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input, textarea, select, [contenteditable]')) return
      e.preventDefault()
      input.current?.focus()
    }
    window.addEventListener('keydown', slash)
    return () => window.removeEventListener('keydown', slash)
  }, [])
  // On the search page the field has the focus (typing in the header's field brought the person here).
  // Before the next key arrives: the letters typed on go into this field.
  useLayoutEffect(() => {
    const el = input.current
    if (here && el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length) }
  }, [])
  const type = (value) => navigate(format(null, { name: 'search', q: value }), here ? { quiet: true } : {})
  return (
    <span className="search" role="search">
      <label htmlFor={FIELD} className="sr-only">{t('search.label')}</label>
      <input id={FIELD} ref={input} type="search" value={q} placeholder={t('search.placeholder')} autoComplete="off" spellCheck="false"
        role="combobox" aria-expanded={here && Boolean(q)} aria-controls="search-results" aria-autocomplete="list"
        aria-activedescendant={here && active ? active : undefined} aria-keyshortcuts="/"
        onFocus={() => setTimeout(() => indexOf(courses), 0)} onChange={(e) => type(e.target.value)} onKeyDown={onKeyDown} />
    </span>
  )
}

/** One part of a snippet: the hits marked. */
const Snip = ({ parts }) => parts.map((p, n) => (p.hit ? <mark key={n}>{p.text}</mark> : <React.Fragment key={n}>{p.text}</React.Fragment>))

/** The route a result opens. */
const open = (doc) => navigate(format(doc.course, doc.ref))

const LABEL = { example: 'lesson.example', remember: 'lesson.remember', pitfall: 'lesson.pitfall' }

/**
 * The search page: results of every course the person sees, grouped by kind, each with the place
 * it was found and a snippet with the hits marked. The field is a combobox over the results
 * (arrows move, Enter opens, Escape empties it); a live region says how many were found.
 */
export function SearchPage({ now, q, courses, header }) {
  const [active, setActive] = useState(-1)
  const [all, setAll] = useState({})                 // kind -> true: the whole group shown
  const results = useMemo(() => (q.trim() ? search(indexOf(courses), q) : []), [q, courses])
  useEffect(() => { setActive(-1); setAll({}) }, [q])
  const groups = KINDS.map((kind) => ({ kind, hits: results.filter((r) => r.doc.kind === kind) })).filter((g) => g.hits.length)
  const shown = groups.flatMap((g) => (all[g.kind] ? g.hits : g.hits.slice(0, SHOWN)))
  const id = (n) => `search-hit-${n}`
  const several = courses.length > 1
  const title = (c) => courses.find((x) => x.id === c)?.title || c
  useEffect(() => { if (active >= 0) document.getElementById(id(active))?.scrollIntoView({ block: 'nearest' }) }, [active])
  useViewChange(now, `${q.trim() ? `${q.trim()} · ` : ''}${t('search.title')} · Lernwerk`, { focus: false })
  const keys = (e) => {
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive((n) => Math.min(shown.length - 1, n + 1)) }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive((n) => Math.max(-1, n - 1)) }
    else if (e.key === 'Enter' && shown.length) { e.preventDefault(); open(shown[Math.max(0, active)].doc) }
    else if (e.key === 'Escape') { e.preventDefault(); if (q) navigate(format(null, { name: 'search', q: '' }), { quiet: true }); else e.target.blur() }
  }
  let n = -1
  return (
    <div className="shell">
      {header(<SearchField q={q} courses={courses} onKeyDown={keys} active={active >= 0 ? id(active) : null} here />)}
      <main>
        <section className="card search-page">
          <h1>{t('search.title')}</h1>
          <p className="muted" role="status" aria-live="polite">
            {!q.trim() ? t('search.empty') : results.length ? t('search.count', { n: results.length, q: q.trim() }) : t('search.none', { q: q.trim() })}
          </p>
          <div id="search-results" role="listbox" aria-label={t('search.results')}>
            {groups.map((g) => (
              <div key={g.kind} role="group" aria-labelledby={`search-group-${g.kind}`} className="search-group">
                <h2 id={`search-group-${g.kind}`}>{t(`search.kind.${g.kind}`)} <span className="pill">{g.hits.length}</span></h2>
                <ul>
                  {(all[g.kind] ? g.hits : g.hits.slice(0, SHOWN)).map(({ doc }) => {
                    const m = ++n
                    return (
                      <li key={`${doc.course}:${doc.kind}:${doc.ref.k || doc.ref.id}:${doc.ref.at || ''}`}>
                        <a id={id(m)} role="option" aria-selected={m === active} className={`search-hit ${m === active ? 'on' : ''}`} href={format(doc.course, doc.ref)}
                          onMouseEnter={() => setActive(m)}
                          onClick={(e) => { if (e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return; e.preventDefault(); open(doc) }}>
                          <strong>{LABEL[doc.title] ? t(LABEL[doc.title]) : doc.title}</strong>
                          <span className="muted small">{several ? `${title(doc.course)} · ` : ''}{doc.context}</span>
                          <span className="snippet"><Snip parts={snippet(doc, q)} /></span>
                        </a>
                      </li>
                    )
                  })}
                </ul>
                {!all[g.kind] && g.hits.length > SHOWN && <button className="mini" onClick={() => setAll({ ...all, [g.kind]: true })}>{t('search.more', { n: g.hits.length })}</button>}
              </div>
            ))}
          </div>
        </section>
      </main>
    </div>
  )
}
