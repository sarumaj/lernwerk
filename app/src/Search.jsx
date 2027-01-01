import React, { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { t } from './i18n.js'
import { useViewChange } from './navigation.js'
import { format, keepData, navigate } from './router.js'
import { buildIndex, KINDS, search, snippet } from './search.js'
import { Icon, ICONS } from './Header.jsx'
import { Footer, UpdateNotice } from './About.jsx'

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
export function SearchField({ q = '', courses, onKeyDown, active, expanded = false, here = false }) {
  const input = useRef(null), box = useRef(null)
  // On a phone the field is an icon until it is opened; it closes again on Escape or when the
  // focus leaves it. Elsewhere (and on the search page) it is always open.
  const [opened, setOpened] = useState(false)
  const back = useRef(false)          // closed by Escape or its button: the focus goes back to the icon
  const close = () => { back.current = true; setOpened(false) }
  useEffect(() => {
    if (opened) input.current?.focus()
    else if (back.current) { back.current = false; box.current?.querySelector('.search-toggle')?.focus() }
  }, [opened])
  useEffect(() => {
    const slash = (e) => {
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input, textarea, select, [contenteditable]')) return
      if (document.querySelector('.account-panel, dialog[open]')) return   // a panel or dialog keeps the focus
      e.preventDefault()
      setOpened(true)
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
    <span className={`search ${opened ? 'open' : ''} ${here ? 'here' : ''}`} role="search" ref={box}
      onBlur={(e) => { if (!here && !box.current?.contains(e.relatedTarget)) setOpened(false) }}>
      <button type="button" className="search-toggle" aria-label={t('search.open')} title={t('search.open')} aria-expanded={opened} onClick={() => setOpened(true)}><Icon d={ICONS.search} /></button>
      <label htmlFor={FIELD} className="sr-only">{t('search.label')}</label>
      <input id={FIELD} ref={input} type="search" value={q} placeholder={t('search.placeholder')} autoComplete="off" spellCheck="false"
        role="combobox" aria-expanded={here && expanded} aria-controls={here ? 'search-results' : undefined} aria-autocomplete="list"
        aria-activedescendant={here && active ? active : undefined} aria-keyshortcuts="/"
        onFocus={() => setTimeout(() => indexOf(courses), 0)} onChange={(e) => type(e.target.value)}
        onKeyDown={(e) => { if (e.key === 'Escape' && opened && !here) close(); onKeyDown?.(e) }} />
      {opened && !here && <button type="button" className="search-close" aria-label={t('search.close')} title={t('search.close')} onClick={close}><Icon d={ICONS.close} /></button>}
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
  // Groups shown whole: kept in the history entry, so Back from a result finds the same list.
  const [all, setAll] = useState(() => now?.data?.all || {})
  const results = useMemo(() => (q.trim() ? search(indexOf(courses), q) : []), [q, courses])
  const first = useRef(true)
  useEffect(() => { if (first.current) { first.current = false; return } setActive(-1); setAll({}); keepData(null) }, [q])
  const expand = (kind) => { const next = { ...all, [kind]: true }; setAll(next); keepData({ all: next }) }
  // The options in order: the hits shown (with their snippets, made once per query and group
  // size, not per arrow key) and, after a group cut short, an option that shows the rest.
  const groups = useMemo(() => KINDS.map((kind) => {
    const hits = results.filter((r) => r.doc.kind === kind)
    const items = (all[kind] ? hits : hits.slice(0, SHOWN)).map(({ doc }) => ({ doc, snip: snippet(doc, q) }))
    if (!all[kind] && hits.length > SHOWN) items.push({ more: kind, n: hits.length })
    return { kind, count: hits.length, items }
  }).filter((g) => g.count), [results, all, q])
  const options = groups.flatMap((g) => g.items)
  const id = (n) => `search-hit-${n}`
  const several = courses.length > 1
  const title = (c) => courses.find((x) => x.id === c)?.title || c
  useEffect(() => { if (active >= 0) document.getElementById(id(active))?.scrollIntoView({ block: 'nearest' }) }, [active])
  useViewChange(now, `${q.trim() ? `${q.trim()} · ` : ''}${t('search.title')} · Lernwerk`, { focus: false })
  const choose = (item) => (item.more ? expand(item.more) : open(item.doc))
  const keys = (e) => {
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive((n) => Math.min(options.length - 1, n + 1)) }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive((n) => Math.max(-1, n - 1)) }
    else if (e.key === 'Enter' && options.length) { e.preventDefault(); choose(options[Math.max(0, active)]) }
    else if (e.key === 'Escape') { e.preventDefault(); if (q) navigate(format(null, { name: 'search', q: '' }), { quiet: true }); else e.target.blur() }
  }
  let n = -1
  return (
    <div className="shell">
      {header(<SearchField q={q} courses={courses} onKeyDown={keys} active={active >= 0 ? id(active) : null} expanded={options.length > 0} here />)}
      <UpdateNotice />
      <main>
        <section className="card search-page">
          <h1>{t('search.title')}</h1>
          <p className="muted" role="status" aria-live="polite">
            {!q.trim() ? t('search.empty') : results.length ? t('search.count', { n: results.length, q: q.trim() }) : t('search.none', { q: q.trim() })}
          </p>
          {/* The focus stays in the field (aria-activedescendant); the options are not tab stops. */}
          <div id="search-results" role="listbox" aria-label={t('search.results')}>
            {groups.map((g) => (
              <div key={g.kind} role="group" aria-labelledby={`search-group-${g.kind}`} className="search-group">
                <h2 id={`search-group-${g.kind}`}>{t(`search.kind.${g.kind}`)} <span className="pill">{g.count}</span></h2>
                <ul role="none">
                  {g.items.map((item) => {
                    const m = ++n
                    const common = { id: id(m), role: 'option', 'aria-selected': m === active, tabIndex: -1, onMouseEnter: () => setActive(m) }
                    if (item.more) return <li role="none" key="more"><button {...common} className={`mini ${m === active ? 'on' : ''}`} onClick={() => expand(item.more)}>{t('search.more', { n: item.n })}</button></li>
                    const { doc, snip } = item
                    return (
                      <li role="none" key={`${doc.course}:${doc.ref.k || doc.ref.id}:${doc.ref.at || ''}`}>
                        <a {...common} className={`search-hit ${m === active ? 'on' : ''}`} href={format(doc.course, doc.ref)}
                          onClick={(e) => { if (e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return; e.preventDefault(); open(doc) }}>
                          <strong>{LABEL[doc.title] ? t(LABEL[doc.title]) : doc.title}</strong>
                          <span className="muted small">{several ? `${title(doc.course)} · ` : ''}{doc.context}</span>
                          <span className="snippet"><Snip parts={snip} /></span>
                        </a>
                      </li>
                    )
                  })}
                </ul>
              </div>
            ))}
          </div>
        </section>
      </main>
      <Footer />
    </div>
  )
}
