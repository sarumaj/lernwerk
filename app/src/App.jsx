import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { COURSES, K, OFFLINE, setCourse, subjectStyle, subjectOf, targetSecs } from './course.js'
import { api, canSignIn, initAuth, login } from './auth.js'
import { load, save, sync, markDirty, guestCopy, forget, empty, merge, grade, today, streak, shuffle, INTERVALS } from './store.js'
import { envelope, normalize, peopleBackup, readPeople, same, storable, takeIn, unwrap } from './progress.js'
import { t, unit, getLang, setLang, onLangChange, LANGUAGES } from './i18n.js'
import Mascot, { say, setBusy, setSubject, getPrefs, setPrefs, onPrefs } from './Mascot.jsx'
import { unlock as unlockVoice } from './mitoAudio.js'
import { TALK, DAY_MILESTONES, answerEvent, greetingEvent, isPersonalBest } from './mito.js'
import { Learn, Lesson } from './Learn.jsx'
import { Recall, Blitz } from './Practice.jsx'
import { LETTERS, QuestionBody, Rich, needsMaterial } from './Question.jsx'
import { generatePatients, factQuestions } from './facts.js'
import { drawExam } from './exam.js'
import { MusicControl, MusicCredits, useMusic } from './Music.jsx'
import { canShare, loadShared } from './share.js'
import { MyShares, ShareButton, SharedNote } from './Share.jsx'
import { current, exit, format, keepData, markDone, mayLeave, navigate, startHistory } from './router.js'
import { useLeaveGuard, useRoute, useViewChange } from './navigation.js'
import { SearchField, SearchPage } from './Search.jsx'
import { Account, SyncState, syncText } from './Header.jsx'
import { AboutPage, Footer, UpdateNotice } from './About.jsx'

const mmss = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`

/** Rotates through the subjects (interleaving) instead of asking them block by block. */
function interleave(qs) {
  const groups = K.SUBJECTS.map((s) => qs.filter((q) => subjectOf(q) === s))
  const out = []
  for (let i = 0; out.length < qs.length; i++) groups.forEach((g) => g[i] && out.push(g[i]))
  return out
}

/** Session: due repetitions first, then new questions, finally the weakest known ones. */
function buildSession(state, subject, size) {
  const now = today()
  const pool = K.QUESTIONS.filter((q) => !subject || subjectOf(q) === subject)
  const byBox = (a, b) => state.cards[a.id].box - state.cards[b.id].box
  const due = shuffle(pool.filter((q) => state.cards[q.id] && state.cards[q.id].due <= now)).sort(byBox)
  const fresh = interleave(shuffle(pool.filter((q) => !state.cards[q.id])))
  const later = shuffle(pool.filter((q) => state.cards[q.id] && state.cards[q.id].due > now)).sort(byBox)
  return interleave([...due, ...fresh, ...later].slice(0, size))
}

/** Draws the questions for one exam format of the active course (rules in exam.js). */
const buildExam = (exam) => drawExam(exam, K.QUESTIONS.filter((q) => exam.subjects.includes(subjectOf(q))), subjectOf, shuffle)

/**
 * An exam format's size and time for its card: a grouped exam takes whole passages, at least
 * exam.count questions, each with exam.minutes / exam.count minutes (the clock follows the draw).
 */
const examFormat = (exam) => (exam.kind === 'grouped'
  ? t('sim.format.grouped', { n: exam.count, per: (exam.minutes / exam.count).toLocaleString(getLang()) })
  : t('sim.format', { n: exam.count, min: exam.minutes }))

function stats(state) {
  const now = today()
  const per = Object.fromEntries(K.SUBJECTS.map((s) => [s, { total: 0, seen: 0, solid: 0 }]))
  let due = 0, sureRight = 0, sureAll = 0
  const traps = []                       // last answer wrong although marked "sure"
  for (const q of K.QUESTIONS) {
    const p = per[subjectOf(q)], card = state.cards[q.id]
    p.total++
    if (!card) continue
    p.seen++
    if (card.box >= 3) p.solid++
    if (card.due <= now) due++
    for (const entry of card.log) if (entry.conf === 'sure') { sureAll++; if (entry.ok) sureRight++ }
    const last = card.log[card.log.length - 1]
    if (last && !last.ok && last.conf === 'sure') traps.push(q)
  }
  const seen = K.SUBJECTS.reduce((sum, s) => sum + per[s].seen, 0)
  const solid = K.SUBJECTS.reduce((sum, s) => sum + per[s].solid, 0)
  return { per, due, seen, solid, sureRight, sureAll, traps, doneToday: state.days[now] || 0 }
}

const STORED = 'lernwerk:course'
const stored = () => { try { return localStorage.getItem(STORED) || localStorage.getItem('lernwerk:kurs') } catch { return null } }
const store = (id) => { try { id ? localStorage.setItem(STORED, id) : localStorage.removeItem(STORED) } catch { /* private mode */ } }

/**
 * Entry point: resolve sign-in, then show the route of the URL (router.js): the course list or a
 * view of a course. Opened without a route, the app starts in the course chosen last.
 */
export default function Root() {
  const [auth, setAuth] = useState(null)
  const [, setLanguage] = useState(getLang())
  // The history starts once the sign-in has rewritten the URL (the OIDC callback replaces it).
  // A share link just opened (shared.arrived) starts in its course.
  useEffect(() => {
    Promise.all([initAuth(), loadShared()]).then(([a, shared]) => {
      startHistory(shared?.arrived ? format(shared.course.id) : stored() ? format(stored()) : '#/')
      setAuth({ ...a, shared })
    })
  }, [])
  useEffect(() => onLangChange(setLanguage), [])
  const now = useRoute()
  const route = now?.route
  useEffect(() => { if (route?.bad) navigate(format(route.course), { replace: true }) }, [route])
  // The public courses of the bundle, the protected ones this person may see (from the API), and a
  // course shared with this browser by a link, unless the person sees that course anyway.
  const own = auth ? [...COURSES, ...(auth.courses || []).filter((c) => !COURSES.some((p) => p.id === c.id))] : []
  const shared = auth?.shared?.course
  const courses = shared && !own.some((c) => c.id === shared.id) ? [...own, shared] : own
  const course = courses.find((c) => c.id === route?.course)
  useEffect(() => { if (course) store(course.id) }, [course?.id])
  if (!auth || !now) return <Spinner />
  // A shared course is learnt as a guest: its progress stays in this browser.
  const profile = auth.user && !course?.shared ? `u:${auth.user.id}` : 'guest'
  const name = auth.user ? auth.user.name || t('profile') : null
  const choose = (id) => navigate(format(id))
  const header = (field) => (
    <header className="top"><button className="brand" onClick={() => navigate(format(null))} title={t('courses.back')}>Lern<span>werk</span></button><span className="top-mid">{field}</span><span className="top-end"><Account name={name} auth={auth} /></span></header>
  )
  if (route?.view?.name === 'search') return <SearchPage now={now} q={route.view.q} courses={courses} header={header} />
  if (route?.view?.name === 'about') return <AboutPage now={now} header={header(<SearchField courses={courses} />)} />
  // A link to a course this person cannot see (a protected one, as a guest): the list, with a note.
  if (!course) return <CourseList now={now} missing={Boolean(route?.course)} profile={profile} name={name} auth={auth} choose={choose} courses={courses} />
  setCourse(course)
  const leave = () => { if (!mayLeave()) return; store(null); navigate(format(null)) }
  return <CourseApp key={`${profile}:${course.id}`} now={now} profile={profile} name={name} auth={auth} leave={leave} courses={courses} />
}

/** The loading indicator, the same markup as index.html's before the app mounts (no jump). */
export function Spinner() {
  return <div className="boot" role="status" aria-live="polite"><span className="boot-ring" aria-hidden="true" /><span>{t('loading')}</span></div>
}

function CourseList({ now, missing, profile, name, auth, choose, courses }) {
  useViewChange(now, 'Lernwerk')
  return (
    <div className="shell">
      <header className="top"><span className="brand">Lern<span>werk</span></span><span className="top-mid"><SearchField courses={courses} /></span><span className="top-end"><Account name={name} auth={auth} /></span></header>
      <UpdateNotice />
      <main>
        <section className="card">
          <h1>{t('courses.hello', { name: name ? ` ${name}` : '' })}</h1>
          <p className="muted">{t('courses.intro')}{!auth.user && t('courses.guest')}</p>
          {missing && <p className="note warn">{t('courses.missing')}{!auth.user && canSignIn() && t('courses.missing.guest')}</p>}
          {auth.error && <p className="note warn">{t('auth.error', { msg: auth.error })}</p>}
          {OFFLINE && <p className="note">{t('offline.copy', { n: OFFLINE.name, d: new Date(OFFLINE.at).toLocaleString(getLang()) })}</p>}
          {auth.shared?.ended && <p className="note warn" role="status">{t('shared.ended')}</p>}
        </section>
        <div className="course-grid">
          {courses.map((c) => {
            const s = load(c.shared ? 'guest' : profile, c.id), seen = c.questions.filter((q) => s.cards[q.id]).length
            return (
              <div key={c.id} className="course-wrap">
              {canShare(c) && <span className="course-share"><ShareButton course={c} /></span>}
              <button className="course" style={{ '--f': c.color }} onClick={() => choose(c.id)}>
                <span className="course-icon">{c.icon}</span>
                <strong>{c.title}</strong>
                <span className="muted small">{c.subtitle}</span>
                <p>{c.description}</p>
                <span className="bar"><i style={{ width: `${(seen / c.questions.length) * 100}%` }} /></span>
                <span className="muted small">{t('courses.stats', { seen, total: c.questions.length, topics: Object.keys(c.catalog).length })}</span>
                {c.shared && <span className="pill">{t('shared.pill', { d: new Date(c.shared.expires).toLocaleDateString(getLang()) })}</span>}
              </button>
              </div>
            )
          })}
        </div>
      </main>
      <Footer />
    </div>
  )
}

/** A random id; crypto.randomUUID needs a secure context, which the offline file (file://) may not be. */
const randomId = () => Array.from(crypto.getRandomValues(new Uint8Array(12)), (b) => b.toString(16).padStart(2, '0')).join('')

const NAV = [['start', '🏠', 'nav.today'], ['learn', '📖', 'nav.learn'], ['progress', '📈', 'nav.progress'], ['sources', '🔗', 'nav.sources'], ['settings', '⚙️', 'nav.more'], ['admin', '👥', 'nav.admin']]
const RUN_VIEWS = ['session', 'exam', 'recall', 'blitz', 'testday', 'facts']

// The questions a view keeps in its history entry (router.js keepData): ids, and the generated
// questions of fact learning, which have none in the pool, whole.
const packQs = (qs) => qs.map((q) => (q.generated ? q : q.id))
const unpackQs = (list) => {
  const byId = new Map(K.QUESTIONS.map((q) => [q.id, q]))
  return (Array.isArray(list) ? list : []).map((x) => (typeof x === 'string' ? byId.get(x) : x)).filter(Boolean)
}
const packResult = (r) => ({ ...r, qs: packQs(r.qs) })
const unpackResult = (r) => ({ ...r, qs: unpackQs(r.qs) })

/** The questions that open with the free-recall and blitz modes: known ones once there are enough. */
function quickPool(state) {
  const quick = K.QUESTIONS.filter((q) => !needsMaterial(q))
  const known = quick.filter((q) => state.cards[q.id])
  return known.length >= 8 ? known : quick
}

/** Draws the questions of a practice route (a session of some kind, free recall, blitz). */
function drawRun(view, state) {
  if (view.name === 'recall') return interleave(shuffle(quickPool(state))).slice(0, 8)
  if (view.name === 'blitz') return shuffle(quickPool(state)).slice(0, 12)
  switch (view.kind) {
    case 'daily': { const left = Math.max(0, state.goal - (state.days[today()] || 0)); return buildSession(state, null, Math.max(5, left || state.goal)) }
    case 'subject': return buildSession(state, view.of, 10)
    case 'errors': return shuffle(K.QUESTIONS.filter((q) => state.cards[q.id]?.box === 1)).slice(0, 15)
    case 'traps': return shuffle(stats(state).traps)
    case 'lesson': return K.QUESTIONS.filter((q) => q.cat === view.of)
    default: return []
  }
}

const sessionTitle = (view) => ({ daily: t('session.daily'), subject: view.of, errors: t('modes.errors'), traps: t('prog.trap.title') })[view.kind]
  ?? t('minicheck', { t: K.CAT[view.of]?.topic })

/** Whether the course can show a route (a lesson key that exists, an exam it has, …). */
function canShow(view, admin) {
  const hasLessons = (subject) => K.PATH.some((k) => K.CAT[k].subject === subject)
  switch (view.name) {
    case 'learn': return !view.subject || hasLessons(view.subject)
    case 'lesson': return Object.hasOwn(K.CAT, view.k) && Object.hasOwn(K.LESSONS, view.k)
    case 'question': return K.QUESTIONS.some((q) => q.id === view.id)
    case 'session': return view.kind === 'subject' ? K.SUBJECTS.includes(view.of) : view.kind === 'lesson' ? Object.hasOwn(K.CAT, view.of) : true
    case 'exam': return K.EXAMS.some((e) => e.name === view.exam && e.kind !== 'facts')
    case 'facts': return Boolean(K.FACTS && K.EXAMS.some((e) => e.kind === 'facts'))
    case 'testday': return K.TESTDAY.length > 0
    case 'admin': return Boolean(admin)
    default: return true
  }
}

/**
 * The view of a route with what it needs beyond the URL: the questions of a practice run (kept in
 * the history entry, so a reload or Back asks the same ones; drawn anew when the entry has none:
 * a shared link), the exam of a simulation, a result (only from its entry). null: not showable.
 */
function resolve(now, state, admin, profile) {
  // An entry's data belongs to the person who made it: after a change of person in this tab
  // (sign-out, sign-in), their results and rounds are not shown to the next one.
  const view = now.route.view, data = now.data?.who === profile ? now.data : null
  if (!canShow(view, admin)) return null
  if (['session', 'recall', 'blitz'].includes(view.name)) {
    if (data?.done) return null
    const qs = data?.qs ? unpackQs(data.qs) : drawRun(view, state)
    return qs.length ? { ...view, qs, fresh: !data?.qs, title: view.name === 'session' ? sessionTitle(view) : '' } : null
  }
  // A simulation opened by a click starts at once; from the history or a link, its start card shows.
  if (view.name === 'exam') return { ...view, exam: K.EXAMS.find((e) => e.name === view.exam), autostart: now.how === 'push' || now.how === 'replace' }
  if (view.name === 'result') return data?.r ? { ...view, r: unpackResult(data.r) } : null
  if (view.name === 'testday') return { ...view, results: data?.results ? data.results.map(unpackResult) : null }
  return view
}

/** The document title of a view. */
function viewTitle(view) {
  const label = {
    question: t('question.title'), start: t('nav.today'), learn: view.subject ? `${t('nav.learn')}: ${view.subject}` : t('nav.learn'), lesson: K.CAT[view.k]?.topic,
    session: view.title, recall: t('modes.recall'), blitz: t('modes.blitz'), exam: view.exam?.name, facts: t('modes.facts'),
    testday: t('td.title'), result: t('res.title'), progress: t('nav.progress'), sources: t('nav.sources'), settings: t('nav.more'), music: t('music.credits'), admin: t('nav.admin'),
  }[view.name]
  return [label, K.course.title, 'Lernwerk'].filter(Boolean).join(' · ')
}

function CourseApp({ now, profile, name, auth, leave, courses }) {
  // The course id is fixed for this component (it is rebuilt on every switch); K follows the open course.
  const course = useRef(K.course.id).current
  const [state, setState] = useState(() => load(profile, course))
  // off | syncing (before the first answer of the server) | synced | offline | error | unsaved | user-changed | deleted | expired.
  // A signed-in person sees the state from the start, so the header does not shift when it arrives.
  const [status, setStatus] = useState(profile === 'guest' ? 'off' : 'syncing')
  // A request in flight: shown by the icon alone, the announced state stays (no chatter per answer).
  const [busy, setBusy] = useState(false)
  const latest = useRef(state), first = useRef(true), timer = useRef(null), stopped = useRef(false), inFlight = useRef(0)
  // Pull, merge and push (store.sync); answers given while it runs are merged in, not dropped.
  const runSync = useCallback(async () => {
    if (stopped.current) return
    inFlight.current += 1
    setBusy(true)
    const r = await sync(profile, course, latest.current).finally(() => { inFlight.current -= 1; if (!inFlight.current) setBusy(false) })
    if (r.status === 'user-changed' || r.status === 'expired') { stopped.current = true; setStatus(r.status); return }
    if (r.status === 'deleted') { stopped.current = true; forget(profile, course); setStatus(r.status); return }
    setStatus((old) => (old === 'unsaved' ? old : r.status))
    if (r.status === 'synced' && !same(r.state, latest.current)) setState((s) => merge(s, r.state))
  }, [profile, course])
  useEffect(() => {
    // Guest progress on this device is offered only after the account's own copy has been fetched,
    // and joins it at the account's epoch: a reset made as a guest must not wipe the account.
    const takeOver = guestCopy(profile, course)
    runSync().then(() => {
      if (takeOver && !stopped.current && window.confirm(t('sync.takeGuest'))) setState((s) => merge(s, { ...takeOver, epoch: s.epoch }))
    })
    const visible = () => document.visibilityState === 'visible' && runSync()
    // Another tab of the same profile saved: take its answers over instead of overwriting them later.
    // It deleted the data: stop here, so this tab does not store its copy again.
    const other = (e) => {
      if (e.key !== `lernwerk:${profile}:${course}`) return
      if (e.newValue === null) { stopped.current = true; setStatus('deleted'); return }
      try { const theirs = normalize(JSON.parse(e.newValue)); if (theirs) setState((s) => (same(merge(s, theirs), s) ? s : merge(s, theirs))) } catch { /* ignore */ }
    }
    document.addEventListener('visibilitychange', visible)
    window.addEventListener('online', runSync)
    window.addEventListener('storage', other)
    return () => {
      document.removeEventListener('visibilitychange', visible); window.removeEventListener('online', runSync)
      window.removeEventListener('storage', other)
    }
  }, [])
  useEffect(() => {
    if (first.current) { first.current = false; return }
    if (stopped.current) return
    const s = { ...state, updated: Date.now() }
    latest.current = s
    if (!save(profile, course, s)) setStatus('unsaved')
    markDirty(profile, course)
    clearTimeout(timer.current)
    timer.current = setTimeout(runSync, 1500)
  }, [state])
  // Mito greets once a day when the course opens (after the first sync has had a moment, so a new
  // device knows the learner's history); the day counts as greeted only once the line was shown.
  useEffect(() => {
    const id = setTimeout(() => {
      const event = greetingEvent({ hour: new Date().getHours(), today: today(), seen: getPrefs().seen, days: latest.current.days })
      if (event && say(event, event === 'night' ? 'think' : 'happy')) setPrefs({ seen: today() })
    }, 1200)
    return () => clearTimeout(id)
  }, [])
  // Milestones are celebrated when an answer here crosses them, not when the course opens on one:
  // the daily goal, a day streak, and a new record of answers in a day.
  const before = useRef({ days: streak(state), day: today(), done: state.days[today()] || 0 })
  useEffect(() => {
    const now = today(), done = state.days[now] || 0, days = streak(state), was = before.current
    const answered = now === was.day && done > was.done
    if (answered && was.done < state.goal && done >= state.goal) say('goal', 'party')
    else if (answered && days > was.days && DAY_MILESTONES.includes(days)) say('dayStreak', 'party', { n: days })
    else if (answered && isPersonalBest(state.days, now)) say('best', 'party', { n: done })
    before.current = { days, day: now, done }
  }, [state])
  // The view comes from the route; it is resolved once per history entry (its id) and URL, not per answer.
  const resolved = useMemo(() => resolve(now, state, auth.user?.admin, profile), [now.id, now.route])
  const view = resolved || { name: 'start' }
  useEffect(() => {
    if (!resolved) navigate(format(course), { replace: true })
    else if (resolved.fresh) keepData({ qs: packQs(resolved.qs), who: profile })
  }, [now.id])
  useViewChange(now, viewTitle(view))
  // Opens a view (a new history entry); replace: in place of this one; quiet: only the URL (a tab
  // within a view); data: what the view keeps beyond the URL; exit: leaves a run by its own button,
  // back in the history when the run was opened from that view.
  const go = (viewName, params = {}, opts = {}) => {
    const hash = format(course, { name: viewName, ...params })
    if (opts.exit) exit(hash); else navigate(hash, opts.data ? { ...opts, data: { ...opts.data, who: profile } } : opts)
  }
  const inRun = RUN_VIEWS.includes(view.name)
  const tab = view.name === 'lesson' ? 'learn' : view.name === 'music' ? 'settings' : view.name
  return (
    <div className={`shell ${inRun ? 'in-run' : ''}`} style={{ '--course': K.course.color }}>
      <header className="top">
        <button className="brand" onClick={leave} title={t('courses.back')}>Lern<span>werk</span></button>
        <span className="top-mid">
          <button className="course-switch" onClick={leave}>{K.course.icon} <span className="course-title">{K.course.title}</span> <i>▾</i></button>
          {!inRun && <SearchField courses={courses} />}
        </span>
        <span className="top-end">
          <MusicControl view={view.name} openCredits={() => go('music')} />
          {status !== 'off' && <SyncState status={status} busy={busy} />}
          <Account name={name} auth={auth} openSettings={() => view.name !== 'settings' && mayLeave() && go('settings')} />
        </span>
      </header>
      {['unsaved', 'user-changed', 'error', 'deleted', 'expired'].includes(status) && (
        <p className="note warn sync-note">{syncText(status)} {['user-changed', 'deleted'].includes(status) && <button className="mini" onClick={() => window.location.reload()}>{t('sync.reload')}</button>}{status === 'expired' && <button className="mini" onClick={login}>{t('signIn')}</button>}</p>
      )}
      {!inRun && <UpdateNotice />}
      {K.course.shared && !inRun && <SharedNote shared={K.course.shared} />}
      {!inRun && (
        <nav className="tabsbar">
          {NAV.filter(([id]) => id !== 'admin' || auth.user?.admin).map(([id, icon, label]) => <button key={id} className={tab === id ? 'on' : ''} onClick={() => view.name !== id && mayLeave() && go(id)}><span>{icon}</span>{t(label)}</button>)}
        </nav>
      )}
      <main>
        {/* Keyed by the history entry: a view opened again (or in place) starts afresh. */}
        <React.Fragment key={resolved ? now.id : 'start'}>
          {view.name === 'start' && <Start state={state} go={go} name={name} />}
          {view.name === 'learn' && <Learn subject={view.subject} state={state} go={go} />}
          {view.name === 'lesson' && <Lesson key={view.k} k={view.k} at={view.at} state={state} setState={setState} go={go} />}
          {view.name === 'question' && <QuestionView id={view.id} go={go} />}
          {view.name === 'session' && <Session state={state} setState={setState} qs={view.qs} title={view.title} go={go} />}
          {view.name === 'recall' && <Recall qs={view.qs} setState={setState} go={go} />}
          {view.name === 'blitz' && <Blitz qs={view.qs} setState={setState} go={go} />}
          {view.name === 'exam' && <ExamRoute setState={setState} exam={view.exam} autostart={view.autostart} go={go} />}
          {view.name === 'facts' && <FactsDrill setState={setState} go={go} />}
          {view.name === 'result' && <Result r={view.r} go={go} />}
          {view.name === 'testday' && <TestDay setState={setState} go={go} results={view.results} who={profile} />}
          {view.name === 'progress' && <Progress state={state} go={go} />}
          {view.name === 'sources' && <Sources />}
          {view.name === 'settings' && <Settings state={state} setState={setState} profile={profile} go={go} auth={auth} courses={courses} />}
          {view.name === 'music' && <MusicCredits back={() => go('settings', {}, { exit: true })} />}
          {view.name === 'admin' && auth.user?.admin && <Learners profile={profile} person={view.person} go={go} />}
        </React.Fragment>
      </main>
      <Footer>{K.course.note}{OFFLINE && ` · ${t('offline.copy', { n: OFFLINE.name, d: new Date(OFFLINE.at).toLocaleString(getLang()) })}`}</Footer>
      <Mascot active={state.mascot && !['testday', 'facts', 'exam'].includes(view.name)} />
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
      <text x="40" y="52" textAnchor="middle" className="ring-m">{t('of', { n: max })}</text>
    </svg>
  )
}

function Start({ state, go, name }) {
  const s = useMemo(() => stats(state), [state])
  const left = Math.max(0, state.goal - s.doneToday)
  const start = (subject) => go('session', subject ? { kind: 'subject', of: subject } : { kind: 'daily' })
  const wrong = K.QUESTIONS.filter((q) => state.cards[q.id]?.box === 1)
  const nextLesson = K.PATH.find((k) => !state.read[k])
  const hour = new Date().getHours(), greeting = t(hour < 11 ? 'greet.morning' : hour < 18 ? 'greet.day' : 'greet.evening')
  const days = streak(state), lastExam = state.exams.at(-1)
  return (
    <>
      <section className="card hero">
        <Ring value={s.doneToday} max={state.goal} label={t('goal.label')} />
        <div className="hero-text">
          <p className="eyebrow">{greeting}{name ? `, ${name}` : ''} · {t('streak', { n: days, unit: unit('day', days) })} 🔥</p>
          <h1>{left > 0 ? t('goal.left', { n: left }) : t('goal.done')}</h1>
          <p>
            {s.due > 0 ? t('due.some', { n: s.due }) : t('due.none')}
            {K.QUESTIONS.length - s.seen > 0 ? t('new.some', { n: K.QUESTIONS.length - s.seen }) : t('new.none')}
          </p>
          <div className="row"><button className="primary" onClick={() => start(null)}>{t('session.start')}</button></div>
        </div>
      </section>

      {nextLesson && (
        <section className="card next-lesson" style={subjectStyle(K.CAT[nextLesson].subject)}>
          <div>
            <p className="eyebrow">{K.ICON[K.CAT[nextLesson].subject]} {t('continue.eyebrow')} · {K.CAT[nextLesson].subject}</p>
            <h2>{K.CAT[nextLesson].topic}</h2>
            <p className="muted small">{t('continue.read', { n: Object.keys(state.read).length, total: K.PATH.length })}</p>
          </div>
          <button className="primary" onClick={() => go('lesson', { k: nextLesson })}>{t('continue.open')}</button>
        </section>
      )}

      <section className="card">
        <h2>{t('modes.title')}</h2>
        <div className="modes">
          <button onClick={() => start(null)}><span>🎯</span><strong>{t('modes.mc')}</strong><small>{t('modes.mc.sub')}</small></button>
          <button onClick={() => go('recall')}><span>🧠</span><strong>{t('modes.recall')}</strong><small>{t('modes.recall.sub')}</small></button>
          <button onClick={() => go('blitz')}><span>⚡</span><strong>{t('modes.blitz')}</strong><small>{t('modes.blitz.sub')}</small></button>
          <button disabled={!wrong.length} onClick={() => go('session', { kind: 'errors' })}><span>🩹</span><strong>{t('modes.errors')}</strong><small>{wrong.length ? t('modes.errors.some', { n: wrong.length }) : t('modes.errors.none')}</small></button>
          {K.FACTS && <button onClick={() => go('facts')}><span>🗂️</span><strong>{t('modes.facts')}</strong><small>{t('modes.facts.sub')}</small></button>}
        </div>
      </section>

      <section className="card">
        <h2>{t('sim.title')}</h2>
        <p className="muted small">{t('sim.sub')}{lastExam ? t('sim.last', { c: lastExam.correct, n: lastExam.total }) : ''}</p>
        <div className="modes">
          {K.EXAMS.map((exam) => (
            <button key={exam.name} onClick={() => (exam.kind === 'facts' ? go('facts') : go('exam', { exam: exam.name }))}>
              <span>⏱️</span><strong>{exam.name}</strong><small>{examFormat(exam)}</small>
            </button>
          ))}
        </div>
        {K.TESTDAY.length > 0 && <div className="row"><button className="primary" onClick={() => go('testday')}>{t('sim.testday')}</button></div>}
      </section>

      <section className="card">
        <h2>{t('subject.title')}</h2>
        <div className="subjects">
          {K.SUBJECTS.filter((subject) => s.per[subject].total > 0).map((subject) => (
            <button key={subject} className="subject" style={subjectStyle(subject)} onClick={() => start(subject)}>
              <strong>{K.ICON[subject]} {subject}</strong>
              <span className="bar"><i style={{ width: `${(s.per[subject].solid / s.per[subject].total) * 100}%` }} /></span>
              <span className="muted small">{t('subject.solid', { n: s.per[subject].solid, total: s.per[subject].total })}</span>
            </button>
          ))}
        </div>
      </section>
    </>
  )
}

/** Practice session with immediate feedback: pick an option, rate your confidence, read the solution. */
function Session({ state, setState, qs, title, go }) {
  const [queue, setQueue] = useState(qs)
  const [i, setI] = useState(0)
  const [pick, setPick] = useState(null)
  const [done, setDone] = useState(null)          // { ok, conf, secs }
  const [secs, setSecs] = useState(0)
  const [log, setLog] = useState([])
  const startedAt = useRef(Date.now()), warnedSlow = useRef(false), celebrated = useRef(false), runs = useRef({ right: 0, wrong: 0 })
  const q = queue[i]
  // While a question is open, Mito keeps spontaneous lines to itself; a tap brings tips for its subject.
  useEffect(() => { setBusy(!!q && !done); setSubject(q ? subjectOf(q) : null) }, [q, done])
  useEffect(() => () => { setBusy(false); setSubject(null) }, [])
  // Once something was answered, Back asks before the rest of the round is dropped.
  useLeaveGuard(q && log.length > 0 ? t('run.leave') : null)

  useEffect(() => {
    if (done || !q) return
    const id = setInterval(() => {
      const elapsed = (Date.now() - startedAt.current) / 1000
      if (elapsed > targetSecs(q) && !warnedSlow.current) { warnedSlow.current = true; say('slow', 'think') }
      setSecs(elapsed)
    }, 500)
    return () => clearInterval(id)
  }, [done, q])

  const submit = (conf) => {
    const ok = pick === q.a, used = (Date.now() - startedAt.current) / 1000
    setState((s) => grade(s, q.id, ok, conf, Math.round(used * 1000)))
    setDone({ ok, conf, secs: used })
    const subject = subjectOf(q)
    const firstInSubject = !K.QUESTIONS.some((x) => state.cards[x.id] && subjectOf(x) === subject)
    runs.current = ok ? { right: runs.current.right + 1, wrong: 0 } : { right: 0, wrong: runs.current.wrong + 1 }
    const r = answerEvent({ ok, conf, secs: used, target: targetSecs(q), run: runs.current.right, misses: runs.current.wrong, firstInSubject })
    say(r.event, r.mood, { n: runs.current.right, s: subject })
    setLog((l) => [...l, { q, ok, conf }])
    // A wrongly answered question returns exactly once at the end of the session.
    if (!ok && queue.filter((x) => x.id === q.id).length < 2) setQueue((old) => [...old, q])
  }
  const next = () => { setI(i + 1); setPick(null); setDone(null); setSecs(0); startedAt.current = Date.now(); warnedSlow.current = false; window.scrollTo(0, 0) }

  useEffect(() => {
    const onKey = (e) => {
      // Keys meant for a focused button elsewhere (Mito, the header) are not answers.
      if (!q || e.target.closest?.('.mascot, header')) return
      const key = e.key.toUpperCase(), n = LETTERS.indexOf(key) >= 0 ? LETTERS.indexOf(key) : '12345'.indexOf(key)
      if (!done && n >= 0) setPick(n)
      if (done && e.key === 'Enter') next()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  })

  if (!q) {
    if (!celebrated.current) { celebrated.current = true; markDone(); setTimeout(() => say('finished', 'party'), 200) }
    const firstTries = log.filter((entry, n) => log.findIndex((x) => x.q.id === entry.q.id) === n)
    const traps = firstTries.filter((entry) => !entry.ok && entry.conf === 'sure')
    return (
      <section className="card">
        <h1>{t('done.title', { title })}</h1>
        <p className="big">{t('done.first', { n: firstTries.filter((entry) => entry.ok).length, total: firstTries.length })}</p>
        {traps.length > 0 && (
          <div className="note warn">
            <strong>{t('done.trap', { n: traps.length })}</strong> {t('done.trap.sub')}
            <ul>{traps.map((entry) => <li key={entry.q.id}>{K.CAT[entry.q.cat].section}: {K.CAT[entry.q.cat].topic}</li>)}</ul>
          </div>
        )}
        <p className="muted">{t('done.note')}</p>
        <div className="row"><button className="primary" onClick={() => go('start', {}, { exit: true })}>{t('overview')}</button></div>
      </section>
    )
  }

  const entry = K.CAT[q.cat]
  return (
    <section className="card run" style={subjectStyle(entry.subject)}>
      <div className="run-head">
        <span className="chip">{K.ICON[entry.subject]} {entry.subject}</span>
        <span className="muted small">{entry.section} · {entry.topic}</span>
        <span className="spacer" />
        <span className={`clock ${!done && secs > targetSecs(q) ? 'late' : ''}`} title={t('run.target')}>{mmss(done ? done.secs : secs)}</span>
        <button className="link" onClick={() => go('start', {}, { exit: true })}>{t('quit')}</button>
      </div>
      <div className="track"><i style={{ width: `${(i / queue.length) * 100}%` }} /></div>
      <p className="muted small">{t('run.count', { i: i + 1, n: queue.length })}</p>
      <QuestionBody q={q} />

      <div className="opts">
        {q.opts.map((option, n) => {
          const cls = done ? (n === q.a ? 'right' : n === pick ? 'wrong' : 'dim') : n === pick ? 'sel' : ''
          return <button key={n} className={`opt ${cls}`} disabled={!!done} onClick={() => setPick(n)}><b>{LETTERS[n]}</b><Rich html={option} /></button>
        })}
      </div>

      {!done && (
        <div className="conf">
          <span>{t('conf.ask')}</span>
          {['sure', 'unsure', 'guess'].map((c) => <button key={c} disabled={pick === null} onClick={() => submit(c)}>{t(`conf.${c}`)}</button>)}
        </div>
      )}

      {done && (
        <div className="feedback">
          <div className={`verdict ${done.ok ? 'ok' : 'no'}`}>
            {done.ok ? t('fb.right') : t('fb.wrong', { l: LETTERS[q.a] })}
            {done.ok && done.conf === 'guess' && t('fb.guess')}
            {!done.ok && done.conf === 'sure' && t('fb.sure')}
            {done.secs > targetSecs(q) && t('fb.slow', { s: Math.round(done.secs), t: Math.round(targetSecs(q)) })}
          </div>
          <h3>{t('fb.solution')}</h3>
          <Rich as="p" html={q.sol} />
          <h3>{t('fb.why')}</h3>
          <ul className="why">
            {q.opts.map((_, n) => n !== q.a && <li key={n} className={n === pick ? 'mine' : ''}><b>{LETTERS[n]}</b> <Rich html={q.why[n]} /></li>)}
          </ul>
          <p className="muted small">{t('fb.study')} <a href={K.PRIMARY.url} target="_blank" rel="noreferrer">{K.PRIMARY.title}</a> · {t('fb.topic', { t: entry.topic })}</p>
          <div className="row"><button className="primary" onClick={next}>{i + 1 < queue.length ? t('next') : t('run.end')}</button><span className="muted small">Enter</span></div>
        </div>
      )}
    </section>
  )
}

/**
 * A simulation's route: opened by a click it starts at once; opened from the history (Back,
 * Forward, a reload) or a link it shows a start card first, so an attempt that was left never
 * resumes with a fresh clock, and a link never starts a clock by itself.
 */
function ExamRoute({ setState, exam, autostart, go }) {
  const [qs, setQs] = useState(() => (autostart ? buildExam(exam) : null))
  if (qs) return <Exam setState={setState} qs={qs} exam={exam} go={go} />
  return (
    <section className="card">
      <div className="row tight"><button className="link" onClick={() => go('start', {}, { exit: true })}>{t('back')}</button></div>
      <h1>{exam.name}</h1>
      <p>{examFormat(exam)}</p>
      <p className="muted small">{t('exam.intro')}</p>
      <div className="row"><button className="primary" onClick={() => setQs(buildExam(exam))}>{t('exam.start')}</button></div>
    </section>
  )
}

/** Timed exam without feedback. Hands the result to onFinish (test day) or opens the result view in its place. */
function Exam({ setState, qs, exam, go, onFinish }) {
  const TOTAL = Math.round((exam.minutes * 60 * qs.length) / exam.count)
  const [answers, setAnswers] = useState({})
  const [flags, setFlags] = useState({})
  const [i, setI] = useState(0)
  const [left, setLeft] = useState(TOTAL)
  const endsAt = useRef(Date.now() + TOTAL * 1000), home = useRef(current()?.id)
  // Leaving ends the attempt; inside the test day, the test day asks for itself.
  useLeaveGuard(onFinish ? null : t('exam.leave'), { unload: true })
  const finish = () => {
    const isRight = (q) => answers[q.id] === q.a
    const per = Object.fromEntries(K.SUBJECTS.map((s) => {
      const group = qs.filter((q) => subjectOf(q) === s)
      return [s, [group.filter(isRight).length, group.length]]
    }))
    const r = { id: randomId(), t: today(), name: exam.name, target: Math.round((exam.minutes * 60) / exam.count), correct: qs.filter(isRight).length, total: qs.length,
      secs: TOTAL - Math.max(0, Math.round((endsAt.current - Date.now()) / 1000)), per }
    setState((s) => {
      let next = { ...s, exams: [...s.exams, r].slice(-20) }
      // Generated questions (fact learning) have no card; everything else is filed into the card boxes.
      for (const q of qs) if (!q.generated) next = grade(next, q.id, isRight(q), isRight(q) ? 'unsure' : null, 0)
      return next
    })
    // The result takes the exam's place in the history: Back from it does not lead into the exam again.
    // Its clock may run out just after a confirmed Back, before it unmounts: then it is gone already.
    if (onFinish) onFinish({ ...r, qs, answers }); else if (current()?.id === home.current) go('result', {}, { replace: true, data: { r: packResult({ ...r, qs, answers }) } })
  }
  useEffect(() => {
    const id = setInterval(() => {
      const remaining = Math.round((endsAt.current - Date.now()) / 1000)
      setLeft(remaining)
      if (remaining <= 0) { clearInterval(id); finish() }
    }, 500)
    return () => clearInterval(id)
  })
  const q = qs[i], open = qs.length - Object.keys(answers).length
  return (
    <section className="card run">
      <div className="run-head">
        <span className="chip dark">{exam.name}</span>
        <span className="muted small">{t('exam.count', { i: i + 1, n: qs.length, open })}</span>
        <span className="spacer" />
        <span className={`clock ${left < TOTAL / 10 ? 'late' : ''}`}>{mmss(Math.max(0, left))}</span>
      </div>
      <div className="navgrid">
        {qs.map((x, n) => (
          <button key={x.id} className={`${n === i ? 'cur' : ''} ${answers[x.id] !== undefined ? 'done' : ''} ${flags[x.id] ? 'flag' : ''}`} onClick={() => setI(n)}>{n + 1}</button>
        ))}
      </div>
      <p className="muted small">{subjectOf(q)}</p>
      <QuestionBody q={q} />
      <div className="opts">
        {q.opts.map((option, n) => (
          <button key={n} className={`opt ${answers[q.id] === n ? 'sel' : ''}`} onClick={() => setAnswers({ ...answers, [q.id]: n })}><b>{LETTERS[n]}</b><Rich html={option} /></button>
        ))}
      </div>
      <div className="row">
        <button disabled={i === 0} onClick={() => setI(i - 1)}>{t('previous')}</button>
        <button onClick={() => setFlags({ ...flags, [q.id]: !flags[q.id] })}>{t(flags[q.id] ? 'exam.unflag' : 'exam.flag')}</button>
        <button disabled={i === qs.length - 1} onClick={() => setI(i + 1)}>{t('next')}</button>
        <span className="spacer" />
        <button className="primary" onClick={() => (open === 0 || window.confirm(t('exam.confirm', { n: open }))) && finish()}>{t('exam.submit')}</button>
      </div>
    </section>
  )
}

/** One question with its solution, opened from the search: the stem, the key, every explanation. */
function QuestionView({ id, go }) {
  const q = K.QUESTIONS.find((x) => x.id === id), entry = K.CAT[q.cat]
  return (
    <section className="card" style={subjectStyle(entry.subject)}>
      <p className="eyebrow">{K.ICON[entry.subject]} {entry.subject} · {entry.topic}</p>
      <h1>{t('question.title')}</h1>
      <QuestionBody q={q} />
      <div className="opts">
        {q.opts.map((option, n) => <div key={n} className={`opt ${n === q.a ? 'right' : 'dim'}`}><b>{LETTERS[n]}</b><Rich html={option} /></div>)}
      </div>
      <p><b>{t('res.correct')}</b> {LETTERS[q.a]} <Rich html={q.opts[q.a]} /></p>
      <div className="feedback">
        <h3>{t('fb.solution')}</h3>
        <Rich as="p" html={q.sol} />
        <h3>{t('fb.why')}</h3>
        <ul className="why">{q.opts.map((_, n) => n !== q.a && <li key={n}><b>{LETTERS[n]}</b> <Rich html={q.why[n]} /></li>)}</ul>
      </div>
      <div className="row"><button className="primary" onClick={() => go('lesson', { k: q.cat })}>{t('question.lesson', { t: entry.topic })}</button></div>
    </section>
  )
}

function Result({ r, go }) {
  const [open, setOpen] = useState(null)
  return (
    <>
      <section className="card">
        <h1>{t('res.title')}</h1>
        <p className="eyebrow">{r.name}</p>
        <p className="big">{t('res.score', { c: r.correct, n: r.total, p: Math.round((r.correct / r.total) * 100) })}</p>
        <p className="muted">{t('res.time', { t: mmss(r.secs), s: Math.round(r.secs / r.total), g: r.target })}</p>
        <div className="subjects">
          {K.SUBJECTS.filter((s) => r.per[s]?.[1] > 0).map((s) => (
            <div key={s} className="subject static" style={subjectStyle(s)}>
              <strong>{s}</strong>
              <span className="bar"><i style={{ width: `${(r.per[s][0] / r.per[s][1]) * 100}%` }} /></span>
              <span className="muted small">{r.per[s][0]} / {r.per[s][1]}</span>
            </div>
          ))}
        </div>
        <div className="row"><button className="primary" onClick={() => go('start', {}, { exit: true })}>{t('overview')}</button></div>
      </section>
      <section className="card">
        <h2>{t('res.items')}</h2>
        <p className="muted small">{t('res.items.sub')}</p>
        <ul className="review">
          {r.qs.map((q, n) => {
            const given = r.answers[q.id], ok = given === q.a
            return (
              <li key={q.id}>
                <button className="link" onClick={() => setOpen(open === n ? null : n)}>
                  <span className={`dot ${ok ? 'ok' : given === undefined ? 'skip' : 'no'}`} />{n + 1}. <Rich html={q.q} />
                </button>
                {open === n && (
                  <div className="feedback">
                    {needsMaterial(q) && <QuestionBody q={q} compact />}
                    <p><b>{t('res.yours')}</b> {given === undefined ? t('res.none') : <>{LETTERS[given]} <Rich html={q.opts[given]} /></>}<br /><b>{t('res.correct')}</b> {LETTERS[q.a]} <Rich html={q.opts[q.a]} /></p>
                    <Rich as="p" html={q.sol} />
                    {given !== undefined && !ok && q.why[given] && <Rich as="p" className="muted" html={q.why[given]} />}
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

/** Topics with the lowest share of correct answers in the stored answer logs (at least two answers). */
function weakTopics(state) {
  const per = {}
  for (const q of K.QUESTIONS) for (const entry of state.cards[q.id]?.log || []) {
    const p = (per[q.cat] ||= { ok: 0, n: 0 })
    p.n++; if (entry.ok) p.ok++
  }
  return Object.entries(per).filter(([, p]) => p.n >= 2 && p.ok / p.n < 0.75)
    .sort(([, a], [, b]) => a.ok / a.n - b.ok / b.n || b.n - a.n).slice(0, 8)
    .map(([k, p]) => ({ k, share: Math.round((p.ok / p.n) * 100), n: p.n }))
}

/** Progress of a state; readOnly for the admin's view of someone else's progress (no practice buttons). */
function Progress({ state, go, readOnly }) {
  const s = useMemo(() => stats(state), [state])
  const weak = useMemo(() => weakTopics(state), [state])
  const boxes = [0, 1, 2, 3, 4, 5].map((b) => K.QUESTIONS.filter((q) => (state.cards[q.id]?.box || 0) === b).length)
  const asked = new Set(K.QUESTIONS.map((q) => q.cat))
  const sections = [...new Set(K.PATH.filter((k) => asked.has(k)).map((k) => `${K.CAT[k].subject}|${K.CAT[k].section}`))]
  return (
    <>
      <section className="card">
        <h1>{t('prog.title')}</h1>
        <div className="kpis">
          <div><b>{s.seen}</b><span>{t('prog.worked', { n: K.QUESTIONS.length })}</span></div>
          <div><b>{s.solid}</b><span>{t('prog.solid')}</span></div>
          <div><b>{s.sureAll ? `${Math.round((s.sureRight / s.sureAll) * 100)} %` : '–'}</b><span>{t('prog.sure')}</span></div>
          <div><b>{streak(state)}</b><span>{t('prog.days')}</span></div>
        </div>
        <h3>{t('prog.boxes')}</h3>
        <div className="boxes">
          {boxes.map((n, b) => (
            <div key={b}><i style={{ height: `${6 + (n / K.QUESTIONS.length) * 90}px` }} /><b>{n}</b><span>{b === 0 ? t('prog.new') : t('prog.box', { n: b })}</span>
              <span className="muted small">{b === 0 ? '' : INTERVALS[b - 1] === 0 ? t('prog.now') : t('prog.d', { n: INTERVALS[b - 1] })}</span></div>
          ))}
        </div>
        <p className="muted small">{t('prog.boxes.sub')}</p>
      </section>
      {s.traps.length > 0 && (
        <section className="card">
          <h2>{t('prog.trap')}</h2>
          <p className="muted">{t('prog.trap.sub')}</p>
          <ul>{s.traps.map((q) => <li key={q.id}>{subjectOf(q)} · {K.CAT[q.cat].topic}</li>)}</ul>
          {!readOnly && <button onClick={() => go('session', { kind: 'traps' })}>{t('prog.trap.repeat')}</button>}
        </section>
      )}
      {weak.length > 0 && (
        <section className="card">
          <h2>{t('prog.weak')}</h2>
          <p className="muted">{t('prog.weak.sub')}</p>
          {weak.map((w) => <div key={w.k} className="topic"><span>{subjectOf({ cat: w.k })} · {K.CAT[w.k].topic}</span><span className="pill">{t('prog.weak.v', { p: w.share, n: w.n })}</span></div>)}
        </section>
      )}
      <section className="card">
        <h2>{t('prog.topics')}</h2>
        {sections.map((id) => {
          const [subject, section] = id.split('|')
          return (
            <div key={id} className="sec">
              <h3>{subject === section ? subject : `${subject} · ${section}`}</h3>
              {K.PATH.filter((k) => K.CAT[k].subject === subject && K.CAT[k].section === section && asked.has(k)).map((k) => {
                const qs = K.QUESTIONS.filter((q) => q.cat === k)
                const solid = qs.filter((q) => (state.cards[q.id]?.box || 0) >= 3).length
                const seen = qs.filter((q) => state.cards[q.id]).length
                return <div key={k} className="topic"><span>{K.CAT[k].topic}</span><span className={`pill ${solid === qs.length ? 'ok' : seen ? 'mid' : ''}`}>{solid}/{qs.length}</span></div>
              })}
            </div>
          )
        })}
      </section>
    </>
  )
}

function Sources() {
  if (!K.SOURCES.length) return <section className="card"><h1>{t('src.title')}</h1><p className="muted">{t('src.none')}</p></section>
  return (
    <section className="card">
      <h1>{t('src.title')}</h1>
      <p className="muted">{t('src.sub')}</p>
      <ul className="sources">
        {K.SOURCES.map((source) => (
          <li key={source.url}>
            <a href={source.url} target="_blank" rel="noreferrer">{source.title}</a>
            <span className={`pill ${source.cost === 'free' ? 'ok' : 'mid'}`}>{t(`src.${source.cost}`)}</span>
            <p>{source.text}</p>
            {source.links?.length > 0 && <p className="small">{source.links.map((link) => <a key={link.url} href={link.url} target="_blank" rel="noreferrer">{link.label}</a>)}</p>}
            <p className="muted small">{source.by} · {t('src.for', { f: source.for })}{source.checked && ` · ${t('src.checked', { d: source.checked })}`}</p>
          </li>
        ))}
      </ul>
    </section>
  )
}

/** Downloads JSON as a file. */
function download(name, data) {
  const a = document.createElement('a')
  a.href = URL.createObjectURL(new Blob([JSON.stringify(data)], { type: 'application/json' }))
  a.download = name
  a.click()
  URL.revokeObjectURL(a.href)
}

function Settings({ state, setState, profile, go, auth, courses }) {
  const music = useMusic()
  const [msg, setMsg] = useState('')
  const [mito, setMito] = useState(getPrefs())
  useEffect(() => onPrefs(setMito), [])
  const mitoPrefs = (patch) => setPrefs(patch)
  const file = useRef(null)
  const signedIn = profile !== 'guest'
  const importBackup = async (e) => {
    try {
      const r = unwrap(JSON.parse(await e.target.files[0].text()), K.course.id)
      if (r.error === 'course') setMsg(t('set.backup.wrongCourse', { c: r.course }))
      else if (r.error) setMsg(t('set.invalid'))
      // A backup's answers join this copy (and, signed in, the server's): nothing here is lost.
      // Merged with the copy as it is then (a sync may have changed it meanwhile).
      else if (!storable(takeIn(state, r.state))) setMsg(t('set.invalid'))
      else if (window.confirm(t('set.import.confirm'))) { setState((s) => (storable(takeIn(s, r.state)) ? takeIn(s, r.state) : s)); setMsg(t('set.loaded')) }
    } catch { setMsg(t('set.invalid')) }
    e.target.value = ''
  }
  // The server's offline file for this person: the app with the protected courses they may see.
  const offlineCopy = async () => {
    const r = await api()('offline', { profile }).catch(() => null)
    if (!r?.ok) return setMsg(t('sync.error'))
    const a = document.createElement('a')
    a.href = URL.createObjectURL(await r.blob())
    a.download = `lernwerk-offline-${new Date().toISOString().slice(0, 10)}.html`
    a.click()
    URL.revokeObjectURL(a.href)
  }
  const deleteServer = async () => {
    if (!window.confirm(t('set.server.confirm'))) return
    const r = await api()('me', { method: 'DELETE', profile }).catch(() => null)
    if (!r?.ok) return setMsg(t('sync.error'))
    // Also here: a local copy would otherwise be uploaded again at the next sync.
    forget(profile)
    window.alert(t('set.server.deleted'))
    window.location.reload()
  }
  return (
    <section className="card">
      <h1>{t('set.title')}</h1>
      <h3>{t('set.lang')}</h3>
      <div className="row">
        {LANGUAGES.map((l) => <button key={l} className={getLang() === l ? 'on' : ''} onClick={() => setLang(l)}>{{ en: 'English', de: 'Deutsch' }[l] || l}</button>)}
      </div>
      <h3>{t('set.goal')}</h3>
      <div className="row">
        {[10, 20, 30, 40].map((n) => <button key={n} className={state.goal === n ? 'on' : ''} onClick={() => setState({ ...state, goal: n, settingsAt: Date.now() })}>{t('set.goal.n', { n })}</button>)}
      </div>
      <h3>{t('set.mascot')}</h3>
      <div className="row">
        <button className={state.mascot ? 'on' : ''} onClick={() => setState({ ...state, mascot: true, settingsAt: Date.now() })}>{t('set.mascot.on')}</button>
        <button className={!state.mascot ? 'on' : ''} onClick={() => setState({ ...state, mascot: false, settingsAt: Date.now() })}>{t('set.mascot.off')}</button>
      </div>
      {state.mascot && (<>
        <h3>{t('set.talk')}</h3>
        <div className="row">
          {TALK.map((level) => <button key={level} className={mito.talk === level ? 'on' : ''} onClick={() => mitoPrefs({ talk: level })}>{t(`set.talk.${level}`)}</button>)}
        </div>
        <p className="muted small">{t('set.talk.sub')}</p>
        <h3>{t('set.voice')}</h3>
        <div className="row">
          {['on', 'off'].map((x) => <button key={x} className={mito.voice === x ? 'on' : ''} aria-pressed={mito.voice === x} onClick={() => { mitoPrefs({ voice: x }); unlockVoice() }}>{t(`set.voice.${x}`)}</button>)}
        </div>
        {mito.voice === 'on' && (
          <label className="music-volume">{t('set.voice.volume')}
            <input type="range" min="0" max="1" step="0.05" value={mito.volume} onChange={(e) => mitoPrefs({ volume: Number(e.target.value) })} />
          </label>
        )}
        <p className="muted small">{t('set.voice.sub')}</p>
        <h3>{t('set.side')}</h3>
        <div className="row">
          {['left', 'right'].map((side) => <button key={side} className={mito.side === side ? 'on' : ''} onClick={() => mitoPrefs({ side })}>{t(`set.side.${side}`)}</button>)}
        </div>
      </>)}
      {music.available && (<>
        <h3>{t('set.music')}</h3>
        <p className="muted">{t('set.music.sub')}</p>
        {music.tracks && <button onClick={() => go('music')}>{t('music.credits')}</button>}
      </>)}
      <h3>{t('set.backup')}</h3>
      <p className="muted">{t('set.backup.sub')}</p>
      <div className="row">
        <button onClick={() => download(`${K.course.id}-progress.json`, envelope(K.course.id, state))}>{t('set.export')}</button>
        <button onClick={() => file.current.click()}>{t('set.import')}</button>
        <input ref={file} type="file" accept="application/json" hidden onChange={importBackup} />
      </div>
      {msg && <p className="note" role="status">{msg}</p>}
      {!signedIn && canSignIn() && (<>
        <h3>{t('set.signIn')}</h3>
        <p className="muted">{t('set.signIn.sub')}</p>
        <button onClick={login}>{t('signIn')}</button>
      </>)}
      {signedIn && (<>
        <h3>{t('set.offline')}</h3>
        <p className="muted">{t('set.offline.sub')}</p>
        <button onClick={offlineCopy}>{t('set.offline.btn')}</button>
      </>)}
      {signedIn && (auth.user.admin || courses.some((c) => canShare(c))) && <MyShares admin={auth.user.admin} titles={Object.fromEntries(courses.map((c) => [c.id, c.title]))} />}
      {signedIn && (<>
        <h3>{t('set.server')}</h3>
        <p className="muted">{t('set.server.sub')}</p>
        <button className="danger" onClick={deleteServer}>{t('set.server.delete')}</button>
      </>)}
      <h3>{t('set.reset')}</h3>
      <button className="danger" onClick={() => window.confirm(t('set.reset.confirm')) && setState({ ...empty(), goal: state.goal, mascot: state.mascot, epoch: Date.now() })}>{t('set.reset.btn')}</button>
      <h3>{t('privacy.title')}</h3>
      <p className="muted small">{t('privacy.local')}</p>
      {signedIn && <p className="muted small">{t('privacy.server')}</p>}
      <p className="muted small">{t('privacy.delete')}</p>
    </section>
  )
}

/** Admin: the progress of everyone in every course, as one backup file (peopleBackup). */
async function everyone(people, profile) {
  const created = Date.now(), out = []
  for (const p of people) {
    const courses = {}
    for (const { course } of p.courses) {
      const r = await api()(`admin/people/${p.id}/progress/${course}`, { profile })
      if (r.ok) courses[course] = (await r.json()).state
      else if (r.status !== 404) throw new Error(`HTTP ${r.status}`)
    }
    out.push({ id: p.id, name: p.name, courses })
  }
  return peopleBackup(out, created)
}

/** Largest backup file the admin's restore reads (a whole family's progress is far smaller). */
const MAX_BACKUP = 50_000_000
const answered = (state) => Object.keys(state.cards).length

/**
 * Admin: restore from a backup file (everyone's, or one person's). The file is validated as a
 * whole, then previewed per person and course next to the server's copy; each row is merged into
 * it (the default), replaces it, or is skipped, and nothing runs before the admin types the
 * confirmation word. The server refuses a row whose copy changed since the preview.
 */
function Restore({ people, profile, done }) {
  const [plan, setPlan] = useState(null)              // { created, rows }
  const [typed, setTyped] = useState('')
  const [msg, setMsg] = useState('')
  const [busy, setBusy] = useState(false)
  const file = useRef(null)
  const pick = async (e) => {
    const f = e.target.files[0]
    e.target.value = ''
    setPlan(null); setTyped(''); setMsg('')
    if (!f) return
    if (f.size > MAX_BACKUP) return setMsg(t('admin.restore.tooLarge'))
    let data
    try { data = JSON.parse(await f.text()) } catch { return setMsg(t('set.invalid')) }
    const r = readPeople(data)
    if (r.error) return setMsg(t(r.error === 'person' ? 'admin.restore.noPerson' : 'set.invalid'))
    setBusy(true)
    try {
      const rows = []
      for (const p of r.people) for (const [course, state] of Object.entries(p.courses)) {
        const known = people.find((x) => x.id === p.id)
        const title = COURSES.find((c) => c.id === course)?.title
        const row = { key: `${p.id}:${course}`, id: p.id, name: known?.name || p.name || p.id, course, title: title || course, state,
          usable: Boolean(known && title), current: null, base: 0, mode: known && title ? 'merge' : 'skip', result: '' }
        if (row.usable) {
          const res = await api()(`admin/people/${p.id}/progress/${course}`, { profile })
          const body = await res.json().catch(() => ({}))
          if (res.ok) Object.assign(row, { current: normalize(body.state), base: body.rev })
          else if (res.status === 404) row.base = body.rev || 0
          else throw new Error(`HTTP ${res.status}`)
        }
        // Changed on the server after the backup was made: replacing would drop that.
        row.newer = Boolean(row.current && row.current.updated > (r.created || row.state.updated))
        rows.push(row)
      }
      setPlan({ created: r.created, rows })
    } catch (err) { setMsg(t('admin.failed', { msg: err.message })) } finally { setBusy(false) }
  }
  const setMode = (key, mode) => setPlan((p) => ({ ...p, rows: p.rows.map((r) => (r.key === key ? { ...r, mode } : r)) }))
  const chosen = plan ? plan.rows.filter((r) => r.mode !== 'skip') : []
  const run = async () => {
    setBusy(true)
    const results = {}
    for (const r of chosen) {
      const res = await api()(`admin/people/${r.id}/progress/${r.course}`, { method: 'PUT', profile, body: { mode: r.mode, base: r.base, state: r.state } }).catch(() => null)
      results[r.key] = res?.ok ? 'done' : res?.status === 409 ? 'changed' : 'failed'
    }
    setPlan((p) => ({ ...p, rows: p.rows.map((r) => ({ ...r, result: results[r.key] || '' })) }))
    setTyped(''); setBusy(false)
    done()
  }
  const word = t('admin.restore.word')
  return (
    <div className="restore">
      <h3>{t('admin.restore')}</h3>
      <p className="muted">{t('admin.restore.sub')}</p>
      <button disabled={busy} onClick={() => file.current.click()}>{t('admin.restore.pick')}</button>
      <input ref={file} type="file" accept="application/json" hidden onChange={pick} aria-label={t('admin.restore.pick')} />
      {msg && <p className="note warn" role="status">{msg}</p>}
      {plan && (<>
        <p className="muted small">{plan.created ? t('admin.restore.created', { d: new Date(plan.created).toLocaleString(getLang()) }) : t('admin.restore.undated')}</p>
        <table className="restore-plan">
          <thead><tr><th>{t('admin.restore.person')}</th><th>{t('admin.restore.course')}</th><th>{t('admin.restore.inFile')}</th><th>{t('admin.restore.onServer')}</th><th>{t('admin.restore.mode')}</th></tr></thead>
          <tbody>
            {plan.rows.map((r) => (
              <tr key={r.key}>
                <td>{r.name}</td>
                <td>{r.title}</td>
                <td>{answered(r.state)}</td>
                <td>{r.current ? answered(r.current) : '–'}{r.newer && <span className="warn small"> {t('admin.restore.newer')}</span>}</td>
                <td>
                  {r.usable ? (
                    <select aria-label={t('admin.restore.modeOf', { n: r.name, c: r.title })} value={r.mode} disabled={busy} onChange={(e) => setMode(r.key, e.target.value)}>
                      <option value="merge">{t('admin.restore.merge')}</option>
                      <option value="replace">{t('admin.restore.replace')}</option>
                      <option value="skip">{t('admin.restore.skip')}</option>
                    </select>
                  ) : <span className="muted small">{t('admin.restore.unknown')}</span>}
                  {r.result && <span className={`restore-result ${r.result}`}> {t(`admin.restore.${r.result}`)}</span>}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        <label className="restore-confirm">{t('admin.restore.type', { w: word })} <input value={typed} disabled={busy} onChange={(e) => setTyped(e.target.value)} /></label>
        <button className="danger" disabled={busy || !chosen.length || typed.trim() !== word} onClick={run}>{t('admin.restore.run', { n: chosen.length })}</button>
      </>)}
    </div>
  )
}

/** Admin: everyone with stored progress in this course, each viewable read-only, downloadable and deletable. */
function Learners({ profile, person, go }) {
  const [people, setPeople] = useState(null)
  const [viewing, setViewing] = useState(null)        // { person, state }: the person of the route, once loaded
  const [error, setError] = useState('')
  const call = async (path, options) => {
    const r = await api()(path, { ...options, profile })
    if (!r.ok) throw new Error(`HTTP ${r.status}`)
    return r.json()
  }
  const refresh = () => call('admin/people').then(setPeople).catch((e) => setError(e.message))
  useEffect(() => { refresh() }, [])
  const progressOf = async (person) => normalize((await call(`admin/people/${person.id}/progress/${K.course.id}`)).state)
  const act = (fn) => fn().catch((e) => setError(e.message))
  // A person's progress has its own route (admin/<id>), so Back closes it like a page.
  useEffect(() => {
    if (!person || !people) return
    const p = people.find((x) => x.id === person)
    if (!p) { setError('HTTP 404'); return }
    let live = true
    progressOf(p).then((state) => live && setViewing({ person: p, state })).catch((e) => setError(e.message))
    return () => { live = false }
  }, [person, people])
  if (person) return (
    <>
      <section className="card">
        <div className="row tight"><button className="link" onClick={() => go('admin', {}, { exit: true })}>{t('admin.back')}</button></div>
        {viewing ? <h1>{t('admin.viewing', { n: viewing.person.name || viewing.person.id })}</h1> : error ? <p className="note warn">{t('admin.failed', { msg: error })}</p> : <Spinner />}
      </section>
      {viewing && <Progress state={viewing.state} go={() => {}} readOnly />}
    </>
  )
  const here = (people || []).filter((p) => p.courses.some((c) => c.course === K.course.id))
  return (
    <section className="card">
      <h1>{t('admin.title')}</h1>
      <p className="muted">{t('admin.sub')}</p>
      {error && <p className="note warn">{t('admin.failed', { msg: error })}</p>}
      {!people && !error && <Spinner />}
      {people && !here.length && <p className="muted">{t('admin.none')}</p>}
      {people && (<div className="row">
        <button disabled={!people.length} onClick={() => act(async () => download(`lernwerk-backup-${new Date().toISOString().slice(0, 10)}.json`, await everyone(people, profile)))}>{t('admin.backupAll')}</button>
      </div>)}
      {people && <Restore people={people} profile={profile} done={refresh} />}
      <ul className="learners">
        {here.map((p) => {
          const c = p.courses.find((x) => x.course === K.course.id)
          return (
            <li key={p.id}>
              <strong>{p.name || p.id}</strong> <span className="muted small">{c.updated ? t('admin.updated', { d: new Date(c.updated).toLocaleString(getLang()) }) : ''}</span>
              <div className="row">
                <button className="primary" onClick={() => go('admin', { person: p.id })}>{t('admin.open')}</button>
                <button onClick={() => act(async () => download(`${K.course.id}-progress-${(p.name || p.id).replace(/[^\w.-]+/g, '_')}.json`, envelope(K.course.id, await progressOf(p), { person: { id: p.id, name: p.name } })))}>{t('admin.backup')}</button>
                <button className="danger" onClick={() => window.confirm(t('admin.delete.confirm', { n: p.name || p.id })) && act(async () => { await call(`admin/people/${p.id}`, { method: 'DELETE' }); refresh() })}>{t('admin.delete')}</button>
              </div>
            </li>
          )
        })}
      </ul>
    </section>
  )
}

/** Memorising phase of fact learning: the patient list with a countdown. onDone fires when the time is up (or on the optional button). */
function Memorize({ patients, minutes, onDone, allowSkip }) {
  const [left, setLeft] = useState(minutes * 60)
  const endsAt = useRef(Date.now() + minutes * 60000)
  useEffect(() => {
    const id = setInterval(() => {
      const remaining = Math.round((endsAt.current - Date.now()) / 1000)
      setLeft(remaining)
      if (remaining <= 0) { clearInterval(id); onDone() }
    }, 500)
    return () => clearInterval(id)
  }, [])
  return (
    <section className="card run">
      <div className="run-head"><span className="chip dark">{t('facts.title')}</span><span className="spacer" /><span className={`clock ${left < 60 ? 'late' : ''}`}>{mmss(Math.max(0, left))}</span></div>
      <h2>{t('facts.memorize', { t: mmss(Math.max(0, left)) })}</h2>
      <p className="muted small">{t('facts.memorize.sub')}</p>
      <table className="facts-table">
        <tbody>
          {patients.map((p, n) => (
            <React.Fragment key={p.name}>
              {n > 0 && p.age !== patients[n - 1].age && <tr className="gap"><td colSpan="5" /></tr>}
              <tr><td>{p.name}</td><td>{p.age}</td><td>{p.job}</td><td>{p.trait}</td><td>{p.diagnosis}</td></tr>
            </React.Fragment>
          ))}
        </tbody>
      </table>
      {allowSkip && <div className="row"><button onClick={onDone}>{t('facts.early')}</button></div>}
    </section>
  )
}

/** Stand-alone fact-learning drill: memorise, then answer the recall questions straight away. */
function FactsDrill({ setState, go }) {
  const exam = K.EXAMS.find((e) => e.kind === 'facts')
  const [phase, setPhase] = useState('intro')             // intro | memorize | recall
  const [cases, setCases] = useState(K.FACTS.cases)
  const patients = useMemo(() => generatePatients(K.FACTS, cases), [cases])
  const qs = useMemo(() => factQuestions(K.FACTS, patients, exam.count), [patients])
  useLeaveGuard(phase === 'memorize' ? t('exam.leave') : null, { unload: true })
  if (phase === 'memorize') return <Memorize patients={patients} minutes={K.FACTS.minutes} allowSkip onDone={() => { setPhase('recall'); window.scrollTo(0, 0) }} />
  if (phase === 'recall') return <><p className="muted small">{t('facts.gap')}</p><Exam setState={setState} qs={qs} exam={exam} go={go} /></>
  return (
    <section className="card">
      <div className="row tight"><button className="link" onClick={() => go('start', {}, { exit: true })}>{t('back')}</button></div>
      <h1>{t('facts.title')}</h1>
      <p>{t('facts.intro', { n: patients.length, m: K.FACTS.minutes, q: exam.count, r: exam.minutes })}</p>
      {K.FACTS.caseOptions?.length > 1 && (
        <div className="row">
          {K.FACTS.caseOptions.map((n) => <button key={n} className={cases === n ? 'on' : ''} onClick={() => setCases(n)}>{t('facts.cases', { n })}</button>)}
        </div>
      )}
      <div className="row"><button className="primary" onClick={() => setPhase('memorize')}>{t('facts.start')}</button></div>
    </section>
  )
}

/** Test day: all task groups in the order and with the times of the test, no feedback, evaluation at the end. */
function TestDay({ setState, go, results: kept, who }) {
  const steps = K.TESTDAY.map((step) => {
    if (step.break) return { type: 'break', name: t('td.break'), minutes: step.break }
    if (step.memorize) return { type: 'memorize', name: t('td.memorize', { name: step.memorize }), minutes: K.FACTS.minutes }
    const exam = K.EXAMS.find((e) => e.name === step.exam)
    return { type: 'exam', name: exam.kind === 'facts' ? t('td.recall', { name: exam.name }) : exam.name, exam, minutes: exam.minutes }
  })
  // A test day that was evaluated keeps its results in its history entry: Back from one of its
  // result views (or a reload) shows the evaluation again. One that was left starts anew.
  const [i, setI] = useState(kept ? steps.length : -1)   // -1 preparation, steps.length = evaluation
  const [breakMode, setBreakMode] = useState('test')   // test | short | none
  const [results, setResults] = useState(kept || [])
  const [left, setLeft] = useState(0)
  const endsAt = useRef(0), patients = useRef(null)
  const breakMinutes = (step) => (breakMode === 'short' ? 10 : step.minutes)
  const active = steps.map((step) => step.type !== 'break' || breakMode !== 'none')
  const advance = (from) => { let n = from + 1; while (n < steps.length && !active[n]) n++; setI(n); window.scrollTo(0, 0) }
  const step = steps[i]
  if (step?.type === 'memorize' && !patients.current) patients.current = generatePatients(K.FACTS)
  const qs = useMemo(() => {
    if (step?.type !== 'exam') return null
    if (step.exam.kind !== 'facts') return buildExam(step.exam)
    patients.current ||= generatePatients(K.FACTS)
    return factQuestions(K.FACTS, patients.current, step.exam.count)
  }, [i])
  useEffect(() => {
    if (step?.type !== 'break') return
    const total = breakMinutes(step) * 60
    endsAt.current = Date.now() + total * 1000; setLeft(total)
    const id = setInterval(() => { const remaining = Math.round((endsAt.current - Date.now()) / 1000); setLeft(remaining); if (remaining <= 0) { clearInterval(id); advance(i) } }, 500)
    return () => clearInterval(id)
  }, [i])
  useLeaveGuard(i >= 0 && i < steps.length ? t('td.abort.confirm') : null, { unload: true })
  useEffect(() => { if (i >= steps.length && !kept) keepData({ results: results.map(packResult), who }) }, [i >= steps.length])
  const Schedule = () => (
    <ol className="schedule">
      {steps.map((x, n) => (
        <li key={n} className={`${!active[n] ? 'off' : ''} ${n === i ? 'now' : ''} ${n < i && active[n] ? 'finished' : ''}`}>
          <span>{x.type === 'break' ? '☕' : x.type === 'memorize' ? '👀' : '📝'}</span>
          <span>{x.name}</span>
          <span className="spacer" />
          <span className="time">{x.type === 'exam' ? (x.exam.kind === 'grouped' ? `${x.exam.count}+ ${unit('question', x.exam.count)} · ${x.minutes}+ min` : `${x.exam.count} ${unit('question', x.exam.count)} · ${x.minutes} min`) : x.type === 'break' ? (breakMode === 'none' ? t('td.break.skipped') : `${breakMinutes(x)} min`) : `${x.minutes} min`}</span>
        </li>
      ))}
    </ol>
  )
  if (i < 0) {
    const total = steps.reduce((sum, x, n) => sum + (!active[n] ? 0 : x.type === 'break' ? breakMinutes(x) : x.minutes), 0)
    const testBreak = steps.find((x) => x.type === 'break')
    // A grouped exam may take a passage more than its count, and its time grows with it.
    const grouped = steps.some((x, n) => active[n] && x.exam?.kind === 'grouped')
    return (
      <section className="card">
        <div className="row tight"><button className="link" onClick={() => go('start', {}, { exit: true })}>{t('back')}</button></div>
        <h1>{t('td.title')}</h1>
        <p className="muted">{t('td.sub')}</p>
        <ul className="points">{[1, 2, 3, 4].map((n) => <li key={n}>{t(`td.rule${n}`)}</li>)}</ul>
        <h3>{t('td.schedule')}</h3>
        <Schedule />
        {testBreak && (<>
          <h3>{t('td.break')}</h3>
          <div className="row">
            {[['test', t('td.break.test', { n: testBreak.minutes })], ['short', t('td.break.short')], ['none', t('td.break.none')]].map(([mode, label]) => <button key={mode} className={breakMode === mode ? 'on' : ''} onClick={() => setBreakMode(mode)}>{label}</button>)}
          </div>
        </>)}
        <div className="row"><button className="primary" onClick={() => advance(-1)}>{t(grouped ? 'td.start.min' : 'td.start', { h: Math.floor(total / 60), m: total % 60 })}</button></div>
      </section>
    )
  }
  if (i >= steps.length) {
    const correct = results.reduce((sum, r) => sum + r.correct, 0), total = results.reduce((sum, r) => sum + r.total, 0)
    return (
      <section className="card">
        <h1>{t('td.eval')}</h1>
        <p className="big">{t('res.score', { c: correct, n: total, p: total ? Math.round((correct / total) * 100) : 0 })}</p>
        <table className="testday-table">
          <thead><tr><th>{t('td.group')}</th><th>{t('td.correct')}</th><th>{t('td.time')}</th><th>{t('td.per')}</th></tr></thead>
          <tbody>{results.map((r) => <tr key={r.name}><td>{r.name}</td><td>{r.correct} / {r.total}</td><td>{mmss(r.secs)}</td><td>{t('td.per.v', { s: Math.round(r.secs / r.total), g: r.target })}</td></tr>)}</tbody>
        </table>
        <p className="muted small">{t('td.norm')}</p>
        <h3>{t('td.view')}</h3>
        <div className="row">{results.map((r) => <button key={r.name} onClick={() => go('result', {}, { data: { r: packResult(r) } })}>{r.name}</button>)}</div>
        <div className="row"><button className="primary" onClick={() => go('start', {}, { exit: true })}>{t('overview')}</button></div>
      </section>
    )
  }
  if (step.type === 'break') return (
    <section className="card">
      <h1>{t('td.break')}</h1>
      <p className="muted">{t('td.break.sub')}</p>
      <div className="break-clock">{mmss(Math.max(0, left))}</div>
      <Schedule />
      <div className="row"><button onClick={() => advance(i)}>{t('td.break.end')}</button></div>
    </section>
  )
  const part = <p className="muted small">{t('td.part', { i: active.slice(0, i + 1).filter(Boolean).length, n: active.filter(Boolean).length })}</p>
  const abort = <div className="row"><button className="link" onClick={() => window.confirm(t('td.abort.confirm')) && go('start', {}, { exit: true })}>{t('td.abort')}</button></div>
  if (step.type === 'memorize') return <>{part}<Memorize key={i} patients={patients.current} minutes={step.minutes} onDone={() => advance(i)} />{abort}</>
  return (
    <>
      {part}
      <Exam key={i} setState={setState} qs={qs} exam={step.exam} go={go} onFinish={(r) => { setResults((old) => [...old, r]); advance(i) }} />
      {abort}
    </>
  )
}
