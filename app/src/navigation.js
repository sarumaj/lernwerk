// React side of the router (router.js): the route on screen, and views that ask before they are left.
import { useEffect, useState } from 'react'
import { current, guard, onRoute } from './router.js'

/** The route on screen ({ route, data, id, how }, see router.js); re-renders on every change. */
export function useRoute() {
  const [, setTick] = useState(0)
  useEffect(() => onRoute(() => setTick((n) => n + 1)), [])
  return current()
}

/**
 * What a new view does once it is on screen: the document title, the scroll position (the stored
 * one on Back and Forward and after a reload, the top otherwise) and the focus on its heading (so
 * a screen reader announces the new view; not on the first load, where the page itself is new).
 * A quiet change (a tab within a view) keeps all of it.
 */
export function useViewChange(now, title, { focus = true } = {}) {
  useEffect(() => { document.title = title }, [title])
  useEffect(() => {
    if (!now || now.how === 'quiet') return
    const y = now.how === 'pop' || now.how === 'load' ? window.history.state?.scroll || 0 : 0
    // A link to a place in a view (a lesson's section): there, unless Back or Forward came back.
    const at = now.route?.view?.at && document.getElementById(`at-${now.route.view.at}`)
    if (at && now.how !== 'pop') {
      at.scrollIntoView({ block: 'start' })
      at.classList.add('found')
    } else window.scrollTo(0, y)
    if (now.how === 'load' || !focus) return
    const target = at || document.querySelector('main h1') || document.querySelector('main')
    if (!target) return
    if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex', '-1')
    target.setAttribute('data-view-focus', '')
    target.focus({ preventScroll: true })
  }, [now?.id, now?.how])   // not on keepData, which changes the snapshot but not the view
}

/**
 * While `message` is set, leaving the view asks it first (Back, Forward, the header's course list).
 * With unload, closing or reloading the tab asks too (the browser's own question): for timed runs,
 * which cannot be resumed.
 */
export function useLeaveGuard(message, { unload = false } = {}) {
  useEffect(() => {
    if (!message) return
    const release = guard(message)
    const warn = (e) => { e.preventDefault(); e.returnValue = '' }
    if (unload) window.addEventListener('beforeunload', warn)
    return () => { release(); window.removeEventListener('beforeunload', warn) }
  }, [message, unload])
}
