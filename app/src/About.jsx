// The app's version on every page (the footer), the about page (#/about: what Lernwerk is, its
// version, licence, source, release notes and credits) and the notice that a newer version is
// served. The check: the hosted build serves version.json (app/vite.config.js), which an open tab
// fetches a few seconds after it starts, every hour, when it is shown again after ten minutes or
// more, and when the connection returns; a newer build than its own (version.js, isNewer) shows the
// notice with a reload. Same origin, nothing else is asked. The offline file has no server to ask.
import React, { useEffect, useState } from 'react'
import { getLang, t } from './i18n.js'
import { exit, mayLeave, navigate } from './router.js'
import { useViewChange } from './navigation.js'
import { BUILD, isNewer, notesBlocks, notesInline, shortCommit, versionLabel } from './version.js'

const POLLS = import.meta.env.MODE !== 'offline' && typeof window !== 'undefined' && /^https?:$/.test(window.location.protocol)
const FIRST = 3000, EVERY = 60 * 60 * 1000, AGAIN = 10 * 60 * 1000
const ABOUT = '#/about'

let served = null          // { version, commit } of the last version.json read
let dismissed = null       // the served build whose notice was closed: it stays closed until a newer one
let checkedAt = 0, started = false, inFlight = false
const listeners = new Set()
const changed = () => listeners.forEach((fn) => fn())
const key = (b) => `${b.version} ${b.commit}`

// One request at a time: an older answer arriving after a newer one would overwrite it.
async function check() {
  if (inFlight) return
  inFlight = true
  checkedAt = Date.now()
  try {
    const r = await fetch(new URL('version.json', document.baseURI), { cache: 'no-store' })
    if (!r.ok) return
    const v = await r.json()
    if (typeof v?.version !== 'string') return
    const next = { version: v.version, commit: typeof v.commit === 'string' ? v.commit : '' }
    if (!served || key(served) !== key(next)) { served = next; changed() }
  } catch { /* offline, or no version.json (the dev server): ask again later */ } finally { inFlight = false }
}

function start() {
  if (started || !POLLS) return
  started = true
  setTimeout(check, FIRST)
  setInterval(() => navigator.onLine !== false && check(), EVERY)
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && Date.now() - checkedAt >= AGAIN) check() })
  window.addEventListener('online', check)
}

/** The served build when it is newer than this tab's, else null; re-renders when that changes. */
function useNewer() {
  const [, setTick] = useState(0)
  useEffect(() => {
    start()
    const fn = () => setTick((n) => n + 1)
    listeners.add(fn)
    return () => listeners.delete(fn)
  }, [])
  return served && isNewer(BUILD, served) ? served : null
}

/** Opens the about page; a view that guards itself (a timed run) asks first. */
const openAbout = (e) => {
  if (e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return
  e.preventDefault()
  if (window.location.hash !== ABOUT && mayLeave()) navigate(ABOUT)
}

/** The page's footer: what the page passes (a course's note), then the version, linking to the about page. */
export function Footer({ children }) {
  const newer = useNewer()
  return (
    <footer>
      {children && <div>{children}</div>}
      <a className="app-version" href={ABOUT} onClick={openAbout} title={t('about.open')}>
        Lernwerk {!newer ? versionLabel(BUILD) : newer.version === BUILD.version ? `${versionLabel(BUILD)} → ${versionLabel(newer)}` : `${BUILD.version} → ${newer.version}`}
      </a>
    </footer>
  )
}

/** The notice that a newer version is served: reload, or close it until the next one. */
export function UpdateNotice() {
  const newer = useNewer()
  const [, setTick] = useState(0)
  if (!newer || dismissed === key(newer)) return null
  const label = newer.version === BUILD.version ? versionLabel(newer) : newer.version
  return (
    <p className="note update-note" role="status">
      <span>{t('update.ready', { v: label })}</span>
      <button className="mini" onClick={() => window.location.reload()}>{t('update.reload')}</button>
      <button className="mini update-close" aria-label={t('update.later')} title={t('update.later')} onClick={() => { dismissed = key(newer); setTick((n) => n + 1) }}>×</button>
    </p>
  )
}

/** Release notes (CHANGELOG.md's section of this version) as blocks: headings, paragraphs, list items. */
function Notes({ markdown }) {
  const inline = (text) => notesInline(text).map((p, i) => (p.strong ? <strong key={i}>{p.strong}</strong> : p.code ? <code key={i}>{p.code}</code> : <React.Fragment key={i}>{p.text}</React.Fragment>))
  const out = []
  let items = []
  const flush = () => { if (items.length) out.push(<ul key={`ul${out.length}`}>{items}</ul>); items = [] }
  notesBlocks(markdown).forEach((b, i) => {
    if (b.li !== undefined) { items.push(<li key={i}>{inline(b.li)}</li>); return }
    flush()
    out.push(b.h !== undefined ? <h3 key={i}>{inline(b.h)}</h3> : <p key={i}>{inline(b.p)}</p>)
  })
  flush()
  return <div className="release-notes">{out}</div>
}

/** The voice's credits, from content/voice/voices.json (loaded with the page, as Mito's audio loads it). */
function useVoice() {
  const [voice, setVoice] = useState(null)
  useEffect(() => { import('../../content/voice/voices.json').then((m) => setVoice(m.default), () => setVoice({})) }, [])
  return voice
}

const Link = ({ href, children }) => (href ? <a href={href} target="_blank" rel="noreferrer">{children}</a> : children)

/** #/about: what Lernwerk is, its version, licence and source, this version's notes, the credits. */
export function AboutPage({ now, header }) {
  useViewChange(now, `${t('about.title')} · Lernwerk`)
  const newer = useNewer()
  const voice = useVoice()
  const { engine, model, speaker } = voice || {}
  const back = () => exit(window.history.state?.from || '#/')
  return (
    <div className="shell">
      {header}
      <UpdateNotice />
      <main>
        <section className="card about">
          <div className="row tight"><button className="link" onClick={back}>{t('back')}</button></div>
          <h1>{t('about.title')}</h1>
          <p>{t('about.what')}</p>
          <p className="muted small">{t('about.ai')}</p>
          <h2>{t('about.version')}</h2>
          <dl className="about-facts">
            <dt>{t('about.version')}</dt><dd className="about-version">{BUILD.version}</dd>
            {BUILD.commit && (<><dt>{t('about.commit')}</dt><dd><code title={BUILD.commit}>{shortCommit(BUILD.commit)}</code></dd></>)}
            {newer && (<><dt>{t('about.served')}</dt><dd>{versionLabel(newer)} · <button className="link" onClick={() => window.location.reload()}>{t('update.reload')}</button></dd></>)}
          </dl>
          <h2>{t('about.licence')}</h2>
          <p>
            © 2026 Dawid Ciepiela · <a href="https://www.gnu.org/licenses/agpl-3.0.html" target="_blank" rel="noreferrer">GNU AGPL-3.0-or-later</a>
          </p>
          <p className="muted small">{t('about.agpl')}</p>
          {BUILD.source && <p><a className="btn mini" href={BUILD.source} target="_blank" rel="noreferrer">{t('about.source')}</a></p>}
          {BUILD.notes && (<>
            <h2>{t('about.notes', { v: BUILD.version })}</h2>
            {getLang() !== 'en' && <p className="muted small">{t('about.notes.lang')}</p>}
            <Notes markdown={BUILD.notes} />
          </>)}
          <h2>{t('about.credits')}</h2>
          <ul className="about-credits">
            {engine && model && speaker && (
              <li>
                {t('about.credits.voice')}{' '}
                <Link href={engine.url}>{engine.name}</Link> ({engine.by}, <Link href={engine.licenseUrl}>{engine.license}</Link>),{' '}
                {t('about.credits.model')} <Link href={model.url}>{model.attribution}</Link> (<Link href={model.licenseUrl}>{model.license}</Link>),{' '}
                {t('about.credits.speaker', { name: speaker.name, id: speaker.speaker })} <Link href={speaker.datasetUrl}>{speaker.dataset}</Link> (<Link href={speaker.licenseUrl}>{speaker.license}</Link>)
              </li>
            )}
            <li>{t('about.credits.music')}</li>
            <li>{t('about.credits.figures')}</li>
            <li>
              {t('about.credits.software')}
              {POLLS && <> <a href="THIRD-PARTY-NOTICES.txt" target="_blank" rel="noreferrer">{t('about.credits.notices')}</a></>}
            </li>
          </ul>
        </section>
      </main>
      <Footer />
    </div>
  )
}
