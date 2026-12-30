import React, { useEffect, useRef, useState } from 'react'
import { getLang, t } from './i18n.js'
import { active, createShare, dateIn, daysUntil, leaveShared, listShares, MAX_DAYS, PRESETS, revokeShare } from './share.js'

const when = (ms) => new Date(ms).toLocaleString(getLang(), { dateStyle: 'medium', timeStyle: 'short' })
const day = (ms) => new Date(ms).toLocaleDateString(getLang(), { dateStyle: 'medium' })

/** The modules a course can be shared by: its subjects with lessons (as the server counts them). */
export const modulesOf = (course) => course.subjects.map((s) => s.name).filter((name) => Object.values(course.catalog).some((e) => e.subject === name))

/**
 * The dialog that creates a share link: scope (the whole course or one module), expiry (7, 30 or
 * 90 days, or a date at most 90 days ahead), then the link to copy. The server checks all of it again.
 */
export function ShareDialog({ course, module = null, close }) {
  const ref = useRef(null)
  const modules = modulesOf(course)
  const [scope, setScope] = useState(module ? 'module' : 'course')
  const [picked, setPicked] = useState(module || modules[0])
  const [days, setDays] = useState(30)
  const [made, setMade] = useState(null)
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const [copied, setCopied] = useState(false)
  useEffect(() => { ref.current?.showModal?.() }, [])
  const submit = async (e) => {
    e.preventDefault()
    setBusy(true); setError('')
    try { setMade(await createShare({ course: course.id, module: scope === 'module' ? picked : null, days })) } catch (err) { setError(t('share.failed', { msg: err.message })) }
    setBusy(false)
  }
  const copy = async () => {
    try { await navigator.clipboard.writeText(made.url); setCopied(true) } catch { ref.current?.querySelector('input.share-link')?.select() }
  }
  return (
    <dialog ref={ref} className="share-dialog" onClose={close} aria-labelledby="share-title">
      <h2 id="share-title">{t('share.title', { c: course.title })}</h2>
      {!made && (
        <form onSubmit={submit}>
          <p className="muted small">{t('share.sub')}</p>
          <fieldset>
            <legend>{t('share.scope')}</legend>
            <label><input type="radio" name="scope" checked={scope === 'course'} onChange={() => setScope('course')} /> {t('share.scope.course')}</label>
            <label><input type="radio" name="scope" checked={scope === 'module'} onChange={() => setScope('module')} disabled={!modules.length} /> {t('share.scope.module')}</label>
            {scope === 'module' && (
              <select aria-label={t('share.module')} value={picked} onChange={(e) => setPicked(e.target.value)}>
                {modules.map((m) => <option key={m} value={m}>{m}</option>)}
              </select>
            )}
          </fieldset>
          <fieldset>
            <legend>{t('share.expiry')}</legend>
            <div className="row tight">
              {PRESETS.map((n) => <button type="button" key={n} className={days === n ? 'on mini' : 'mini'} onClick={() => setDays(n)}>{t('share.days', { n })}</button>)}
            </div>
            <label>{t('share.until')} <input type="date" value={dateIn(days)} min={dateIn(1)} max={dateIn(MAX_DAYS)}
              onChange={(e) => { const n = daysUntil(e.target.value); if (n) setDays(n) }} /></label>
            <p className="muted small">{t('share.expires', { d: when(Date.now() + days * 864e5) })}</p>
          </fieldset>
          {error && <p className="note warn" role="alert">{error}</p>}
          <div className="row">
            <button type="submit" className="primary" disabled={busy}>{t('share.create')}</button>
            <button type="button" onClick={close}>{t('share.cancel')}</button>
          </div>
        </form>
      )}
      {made && (<>
        <p>{t('share.made', { d: when(made.expires) })}</p>
        <input className="share-link" readOnly value={made.url} aria-label={t('share.link')} onFocus={(e) => e.target.select()} />
        <p className="muted small">{t('share.once')}</p>
        <div className="row">
          <button className="primary" onClick={copy}>{copied ? t('share.copied') : t('share.copy')}</button>
          <button onClick={close}>{t('share.done')}</button>
        </div>
      </>)}
    </dialog>
  )
}

/** A "Share" button that opens the dialog. */
export function ShareButton({ course, module, className = 'mini' }) {
  const [open, setOpen] = useState(false)
  return (<>
    <button className={className} onClick={(e) => { e.stopPropagation(); setOpen(true) }} aria-label={module ? t('share.moduleBtn', { m: module }) : undefined}>🔗 {t('share.btn')}</button>
    {open && <ShareDialog course={course} module={module} close={() => setOpen(false)} />}
  </>)
}

/** The list of one's share links (an admin's: everyone's) with expiry, uses and a revoke button. */
export function MyShares({ titles, admin }) {
  const [list, setList] = useState(null)
  const [error, setError] = useState('')
  const refresh = () => listShares().then(setList, () => setError(t('sync.error')))
  useEffect(() => { refresh() }, [])
  if (!list && !error) return null
  const revoke = async (s) => {
    if (!window.confirm(t('share.revoke.confirm'))) return
    try { await revokeShare(s.id); refresh() } catch { setError(t('sync.error')) }
  }
  return (<>
    <h3>{t(admin ? 'share.list.admin' : 'share.list')}</h3>
    <p className="muted">{t('share.list.sub')}</p>
    {error && <p className="note warn">{error}</p>}
    {list && !list.length && <p className="muted small">{t('share.list.none')}</p>}
    {list && list.length > 0 && (
      <ul className="share-list">
        {list.map((s) => (
          <li key={s.id} className={active(s) ? '' : 'ended'}>
            <span className="share-what"><b>{titles[s.course] || s.course}</b>{s.module ? ` · ${s.module}` : ` · ${t('share.scope.course')}`}{admin && !s.mine && <span className="muted small"> · {t('share.by', { n: s.creatorName })}</span>}</span>
            <span className="muted small">
              {s.revoked ? t('share.revoked', { d: day(s.revoked) }) : active(s) ? t('share.until.d', { d: when(s.expires) }) : t('share.expired', { d: day(s.expires) })}
              {' · '}{t('share.uses', { n: s.uses })}{s.lastUse ? ` · ${t('share.lastUse', { d: when(s.lastUse) })}` : ''}
            </span>
            {active(s) && <button className="mini danger" onClick={() => revoke(s)}>{t('share.revoke')}</button>}
          </li>
        ))}
      </ul>
    )}
  </>)
}

/** The note in a shared course: what was shared, until when, progress in this browser, and leaving it. */
export function SharedNote({ shared }) {
  return (
    <p className="note shared-note" role="note">
      {t(shared.module ? 'shared.module' : 'shared.course', { m: shared.module, d: when(shared.expires) })}{' '}
      <button className="mini" onClick={leaveShared}>{t('shared.leave')}</button>
    </p>
  )
}
