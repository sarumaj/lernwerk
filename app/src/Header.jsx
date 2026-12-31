// The header's controls: line icons, the sync state, the language switch and the account menu.
// The bar keeps what is needed at a glance (brand, course, search, music where it plays, sync
// state); the person, the language, the settings and signing in or out sit in the account menu.
import React, { useEffect, useId, useRef, useState } from 'react'
import { canSignIn, login, logout } from './auth.js'
import { t, getLang, setLang, LANGUAGES } from './i18n.js'

/** A line icon (24 × 24, drawn in the text colour); `d` lists SVG path data. */
export const Icon = ({ d }) => (
  <svg className="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round">
    {d.map((path) => <path key={path} d={path} />)}
  </svg>
)

const CLOUD = 'M7 19a4.5 4.5 0 0 1-.6-8.96 6 6 0 0 1 11.5 1.46A3.75 3.75 0 0 1 17.25 19Z'
export const ICONS = {
  synced: [CLOUD, 'M9.5 14.5l2 2 3.5-3.5'],
  syncing: [CLOUD, 'M12 17v-5', 'M9.75 14.25 12 12l2.25 2.25'],
  offline: [CLOUD, 'M4 4l16 16'],
  problem: [CLOUD, 'M12 12v2.5', 'M12 17h.01'],
  signIn: ['M14 4h4a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-4', 'M4 12h11', 'M11 8l4 4-4 4'],
  signOut: ['M10 4H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h4', 'M9 12h11', 'M16 8l4 4-4 4'],
  search: ['M10.5 17a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13Z', 'M15.5 15.5 20 20'],
  close: ['M6 6l12 12', 'M18 6 6 18'],
  settings: ['M4 7h10', 'M18 7h2', 'M4 17h4', 'M12 17h8', 'M16 5v4', 'M10 15v4'],
  chevron: ['M7 10l5 5 5-5'],
}

const SYNC_TEXT = { syncing: 'sync.syncing', synced: 'sync.synced', offline: 'sync.offline', error: 'sync.error', unsaved: 'sync.unsaved', 'user-changed': 'sync.userChanged', deleted: 'sync.deleted', expired: 'sync.expired' }
export const syncText = (status) => t(SYNC_TEXT[status])

/**
 * The sync state as an icon chip, told apart by icon and colour; its text is its name, its tooltip
 * and what a screen reader hears. `busy` (a request in flight) changes the icon alone, so the
 * announced state does not chatter with every answer.
 */
export function SyncState({ status, busy }) {
  const text = syncText(status)
  const icon = ['synced', 'syncing', 'offline'].includes(status) ? (busy ? 'syncing' : status) : 'problem'
  return (
    // Focusable, so the state can be read by keyboard too (shown as a tip while focused, data-tip).
    <span className={`sync-state ${status} ${busy || status === 'syncing' ? 'busy' : ''}`} role="status" tabIndex={0} title={text} aria-label={text} data-tip={text}>
      <Icon d={ICONS[icon]} /><span className="sr-only">{text}</span>
    </span>
  )
}

function LangSwitch() {
  return (
    <span className="lang" role="group" aria-label={t('account.language')}>
      {LANGUAGES.map((l) => <button key={l} className={getLang() === l ? 'on' : ''} aria-pressed={getLang() === l} onClick={() => setLang(l)}>{l.toUpperCase()}</button>)}
    </span>
  )
}

/**
 * The account: a button with the avatar (and the name on wider screens) that opens a panel with
 * the name, the language, the settings (`openSettings`, where a course is open) and signing in or
 * out. A guest who can sign in also gets "Sign in" beside it, so signing in stays one click.
 * The panel keeps the focus while open (Tab cycles in it); Escape, a click outside or a choice
 * that leaves closes it.
 */
export function Account({ name, auth, openSettings }) {
  const [open, setOpen] = useState(false)
  const box = useRef(null), panel = useRef(null), trigger = useRef(null), id = useId()
  const shown = name || t('guest')
  const signIn = !auth.user && canSignIn()
  const signOut = auth.user && (auth.mode === 'oidc' || auth.cfg.logoutUrl)
  useEffect(() => {
    if (!open) return
    panel.current?.querySelector('button')?.focus()
    const outside = (e) => { if (!box.current?.contains(e.target)) setOpen(false) }
    const key = (e) => {
      if (e.key === 'Escape') { e.preventDefault(); setOpen(false); trigger.current?.focus(); return }
      if (e.key !== 'Tab' || !panel.current) return
      const items = [...panel.current.querySelectorAll('button:not(:disabled)')]
      if (!items.length) return
      const first = items[0], last = items[items.length - 1]
      if (!panel.current.contains(document.activeElement)) { e.preventDefault(); first.focus() }
      else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus() }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus() }
    }
    document.addEventListener('pointerdown', outside)
    document.addEventListener('keydown', key)
    return () => { document.removeEventListener('pointerdown', outside); document.removeEventListener('keydown', key) }
  }, [open])
  // A choice that leaves closes the panel; when it did not move the focus (Settings while there, a
  // run that asks before it is left), the focus goes back to the account button.
  const leave = (fn) => () => {
    setOpen(false)
    fn()
    requestAnimationFrame(() => { if (!document.activeElement || document.activeElement === document.body) trigger.current?.focus() })
  }
  return (
    <span className="profile" ref={box}>
      {signIn && <button className="mini account-btn primary" onClick={login} title={t('signIn')}><Icon d={ICONS.signIn} /><span className="label">{t('signIn')}</span></button>}
      <button ref={trigger} className={`account-toggle ${open ? 'open' : ''}`} aria-expanded={open} aria-controls={open ? id : undefined} aria-haspopup="dialog"
        aria-label={t('account.open', { name: shown })} title={shown} onClick={() => setOpen(!open)}>
        <span className="avatar" aria-hidden="true">{shown.slice(0, 1).toUpperCase()}</span>
        <span className="profile-name" aria-hidden="true">{shown}</span>
        <Icon d={ICONS.chevron} />
      </button>
      {open && (
        <div className="account-panel" id={id} ref={panel} role="dialog" aria-label={t('account.title')}>
          <p className="account-who"><span className="avatar" aria-hidden="true">{shown.slice(0, 1).toUpperCase()}</span>
            <span><b>{shown}</b><small className="muted">{auth.user ? t('account.signedIn') : t('account.guest')}</small></span></p>
          <div className="account-row"><span>{t('account.language')}</span><LangSwitch /></div>
          {openSettings && <button className="account-item" onClick={leave(openSettings)}><Icon d={ICONS.settings} />{t('account.settings')}</button>}
          {signIn && <button className="account-item" onClick={leave(login)}><Icon d={ICONS.signIn} />{t('signIn')}</button>}
          {signOut && <button className="account-item" onClick={leave(logout)}><Icon d={ICONS.signOut} />{t('signOut')}</button>}
        </div>
      )}
    </span>
  )
}
