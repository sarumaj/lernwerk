import React, { useEffect, useState } from 'react'
import { say, setSubject } from './Mascot.jsx'
import { api, currentUser } from './auth.js'
import { K, subjectStyle } from './course.js'
import { t, unit } from './i18n.js'
import { Rich } from './Question.jsx'
import { canShare } from './share.js'
import { ShareButton } from './Share.jsx'

/** YouTube embed that is only loaded after a click; from file:// YouTube refuses playback, so a new tab opens instead. */
function Video({ video, topic }) {
  const [playing, setPlaying] = useState(false)
  const local = window.location.protocol === 'file:'
  const search = `https://www.youtube.com/results?search_query=${encodeURIComponent(t('video.query', { t: topic }))}`
  if (!video) return <p className="muted small">{t('video.none')} <a href={search} target="_blank" rel="noreferrer">{t('video.search')}</a></p>
  const url = `https://www.youtube.com/watch?v=${video.id}`
  return (
    <div className="video">
      {playing && !local
        ? <iframe src={`https://www.youtube-nocookie.com/embed/${video.id}?autoplay=1&rel=0`} title={video.title} allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowFullScreen />
        : <button className="video-play" onClick={() => { say('video'); local ? window.open(url, '_blank', 'noopener') : setPlaying(true) }}><span>▶</span>{video.title}</button>}
      <p className="muted small">
        {t(local ? 'video.local' : 'video.click')}
        <a href={url} target="_blank" rel="noreferrer">{t('video.open')}</a> · <a href={search} target="_blank" rel="noreferrer">{t('video.more')}</a>
      </p>
    </div>
  )
}

/**
 * The download of a study sheet (the PDF of a lesson or a collection of lessons). A public course's
 * sheets lie next to the app; a protected course's come from the API (its course lists the files
 * it has: files), with the sign-in, and are missing from an offline copy.
 */
function Sheet({ id, name, className = 'btn', label = t('learn.sheet') }) {
  const file = `sheets/${K.course.id}/${id}.pdf`
  if (!K.course.files) return <a className={className} href={`./${file}`} download={name}>{label}</a>
  // A course shared by a link: its sheets within the share's scope, by the share's cookie.
  const shared = Boolean(K.course.shared)
  if (!K.course.files.includes(file) || (!api() && !shared)) return null
  const open = async (e) => {
    e.preventDefault()
    const r = await (shared ? fetch(`./s/files/${file}`, { credentials: 'same-origin' }) : api()(`courses/${encodeURIComponent(K.course.id)}/files/${file}`, { profile: currentUser().id })).catch(() => null)
    if (!r?.ok) return
    const a = document.createElement('a')
    a.href = URL.createObjectURL(await r.blob())
    a.download = name
    a.click()
    URL.revokeObjectURL(a.href)
  }
  return <a className={className} href="#" onClick={open}>{label}</a>
}

/** The self-test; a link to one of its cards (from the search) opens that card's answer. */
function Quiz({ items, open: linked = -1 }) {
  const [open, setOpen] = useState(linked >= 0 ? { [linked]: true } : {})
  return (
    <ol className="quiz">
      {items.map(([question, answer], n) => (
        <li key={n} id={`at-q${n + 1}`}>
          <Rich className="quiz-q" html={question} />
          {open[n] ? <Rich as="p" className="answer" html={answer} /> : <button className="mini noprint" onClick={() => setOpen({ ...open, [n]: true })}>{t('lesson.reveal')}</button>}
          <Rich as="p" className="answer printonly" html={answer} />
        </li>
      ))}
    </ol>
  )
}

/** Practice of a lesson: each exercise reveals its hint first, then its worked solution; printing shows both. */
function Exercises({ items, open: linked = -1 }) {
  // A link to one exercise (from the search) shows its hint.
  const [open, setOpen] = useState(linked >= 0 ? { [linked]: 1 } : {})
  const reveal = (n, level) => setOpen({ ...open, [n]: level })
  return (
    <ol className="quiz exercises">
      {items.map(([task, hint, solution], n) => (
        <li key={n} id={`at-e${n + 1}`}>
          <Rich className="quiz-q" html={task} />
          {(open[n] || 0) >= 1 && <div className="hint"><b>{t('lesson.hint')}</b><Rich html={hint} /></div>}
          {(open[n] || 0) >= 2 && <div className="answer"><b>{t('lesson.solution')}</b><Rich html={solution} /></div>}
          <div className="row tight noprint">
            {(open[n] || 0) < 1 && <button className="mini" onClick={() => reveal(n, 1)}>{t('lesson.showHint')}</button>}
            {(open[n] || 0) < 2 && <button className="mini" onClick={() => reveal(n, 2)}>{t('lesson.showSolution')}</button>}
          </div>
          {(open[n] || 0) < 2 && <div className="printonly"><div className="hint"><b>{t('lesson.hint')}</b><Rich html={hint} /></div><div className="answer"><b>{t('lesson.solution')}</b><Rich html={solution} /></div></div>}
        </li>
      ))}
    </ol>
  )
}

/** A section's points: runs of bullets as a list, the points named in prose as paragraphs between them. */
function Points({ section }) {
  const runs = []
  section.points.forEach((html, n) => {
    const prose = (section.prose || []).includes(n)
    if (prose) runs.push({ prose, items: [html] })
    else if (runs.length && !runs.at(-1).prose) runs.at(-1).items.push(html)
    else runs.push({ prose, items: [html] })
  })
  return runs.map((run, n) => run.prose
    ? <Rich key={n} as="div" className="prose" html={run.items[0]} />
    : <ul key={n} className="points">{run.items.map((p, m) => <li key={m}><Rich html={p} /></li>)}</ul>)
}

/** One lesson: goals, introduction, sections with figures, terms, example, key point, pitfall, exercises, self-test, video, mini check. */
export function Lesson({ k, at, state, setState, go }) {
  const { CAT, LESSONS, QUESTIONS, ICON } = K
  const entry = CAT[k], lesson = LESSONS[k], i = K.PATH.indexOf(k)
  const inSubject = K.PATH.filter((x) => CAT[x].subject === entry.subject)
  const qs = QUESTIONS.filter((q) => q.cat === k)
  const isFacts = K.FACTS && K.FACTS.subject === entry.subject
  const minutes = Math.max(2, Math.round((JSON.stringify(lesson).replace(/<svg.*?<\/svg>/g, '').replace(/<[^>]*>/g, '').split(' ').length) / 130))
  useEffect(() => { say('learn', 'think'); setSubject(entry.subject); return () => setSubject(null) }, [k])
  const markRead = () => {
    if (!state.read[k]) say('read', 'happy')
    setState((s) => ({ ...s, read: { ...s.read, [k]: true } }))
  }
  return (
    <section className="card lesson" style={subjectStyle(entry.subject)}>
      <div className="row tight noprint">
        <button className="link" onClick={() => go('learn', { subject: entry.subject }, { exit: true })}>← {entry.subject}</button>
        <span className="spacer" />
        {state.read[k] && <span className="pill ok">{t('lesson.read')}</span>}
        <Sheet id={k} name={`Lernzettel ${entry.topic}.pdf`} />
      </div>
      <p className="eyebrow">{ICON[entry.subject]} {entry.section} · {t('lesson.eyebrow', { i: inSubject.indexOf(k) + 1, n: inSubject.length, m: minutes })}</p>
      <h1>{entry.topic}</h1>
      {lesson.goals.length > 0 && <div className="box goals"><b>{t('lesson.goals')}</b><ul>{lesson.goals.map((g, n) => <li key={n}><Rich html={g} /></li>)}</ul></div>}
      {lesson.intro && <Rich as="p" className="intro" html={lesson.intro} />}
      {lesson.sections.map((section, n) => (
        <React.Fragment key={n}>
          <h2 className="section-title" id={`at-s${n + 1}`}><i>{n + 1}</i><Rich html={section.title} /></h2>
          <Points section={section} />
          {lesson.figures.filter((f) => f.after === n).map((f, m) => (
            <figure key={m} id={`at-f${lesson.figures.indexOf(f) + 1}`}>
              {f.src ? <div><img src={f.src} alt={f.alt} loading="lazy" /></div> : <div dangerouslySetInnerHTML={{ __html: f.svg }} />}
              <figcaption><Rich html={f.caption} /> <span className="credit">{t('lesson.figure')} {f.link ? <a href={f.link} target="_blank" rel="noreferrer">{f.credit}</a> : f.credit}{f.licenseLink && <> · <a href={f.licenseLink} target="_blank" rel="noreferrer">{f.license}</a></>}</span></figcaption>
            </figure>
          ))}
        </React.Fragment>
      ))}
      {lesson.terms.length > 0 && (<><h3>{t('lesson.terms')}</h3><dl className="terms">{lesson.terms.map(([term, text], n) => <div key={term} id={`at-t${n + 1}`}><dt><Rich html={term} /></dt><dd><Rich html={text} /></dd></div>)}</dl></>)}
      {lesson.example && <div className="box example" id="at-example"><b>{t('lesson.example')}</b><Rich html={lesson.example} /></div>}
      <div className="box remember" id="at-remember"><b>{t('lesson.remember')}</b><Rich html={lesson.remember} /></div>
      <div className="box pitfall" id="at-pitfall"><b>{t('lesson.pitfall')}</b><Rich html={lesson.pitfall} /></div>
      {lesson.exercises?.length > 0 && (<><h3>{t('lesson.exercises')}</h3><p className="muted small noprint">{t('lesson.exercises.sub')}</p><Exercises items={lesson.exercises} open={/^e\d+$/.test(at || '') ? Number(at.slice(1)) - 1 : -1} /></>)}
      {lesson.quiz.length > 0 && (<><h3>{t('lesson.quiz')}</h3><p className="muted small noprint">{t('lesson.quiz.sub')}</p><Quiz items={lesson.quiz} open={/^q\d+$/.test(at || '') ? Number(at.slice(1)) - 1 : -1} /></>)}
      <div className="noprint">
        <h3>{t('lesson.video')}</h3>
        <Video video={lesson.video} topic={entry.topic} />
        <div className="row">
          {qs.length > 0 && <button className="primary" onClick={() => { markRead(); go('session', { kind: 'lesson', of: k }) }}>{t('lesson.check', { n: qs.length, unit: unit('question', qs.length) })}</button>}
          {qs.length === 0 && isFacts && <button className="primary" onClick={() => { markRead(); go('facts') }}>{t('modes.facts')}</button>}
          {K.PATH[i + 1] && <button onClick={() => { markRead(); go('lesson', { k: K.PATH[i + 1] }) }}>{t('lesson.next')}</button>}
          <button onClick={() => window.print()}>{t('lesson.print')}</button>
        </div>
      </div>
    </section>
  )
}

/**
 * Lesson list of one subject, grouped by catalog section, with links to the printable collections.
 * The subject is part of the route (learn/<subject>); its tabs change the URL in place, so a
 * reload or Back from a lesson comes back to the same subject without a history entry per tab.
 */
export function Learn({ subject, state, go }) {
  const { CAT, QUESTIONS, ICON } = K
  const subjects = K.SUBJECTS.filter((s) => K.PATH.some((k) => CAT[k].subject === s))
  const current = subjects.includes(subject) ? subject : subjects[0]
  const setCurrent = (s) => go('learn', { subject: s }, { quiet: true })
  // The plain learn route names its subject, so a lesson's way back finds this entry.
  useEffect(() => { if (subject !== current) setCurrent(current) }, [])
  useEffect(() => { setSubject(current); return () => setSubject(null) }, [current])
  const keys = K.PATH.filter((k) => CAT[k].subject === current)
  const sections = [...new Set(keys.map((k) => CAT[k].section))]
  const read = keys.filter((k) => state.read[k]).length
  const sheet = (title, prefix) => K.SHEETS.find((s) => s.subject === current && s.title === title && s.id.startsWith(prefix))
  return (
    <>
      <section className="card" style={subjectStyle(current)}>
        <h1>{t('learn.title')}</h1>
        <p className="muted">{t('learn.sub')}</p>
        {K.BACKGROUND.includes(current) && <p className="note">{t('learn.background')}</p>}
        <div className="tabs">
          {subjects.map((s) => <button key={s} style={subjectStyle(s)} className={s === current ? 'on' : ''} onClick={() => setCurrent(s)}>{ICON[s]} {s}</button>)}
        </div>
        <div className="track big"><i style={{ width: `${(read / keys.length) * 100}%` }} /></div>
        <div className="row">
          <span className="muted small">{t('learn.read', { n: read, total: keys.length })}</span><span className="spacer" />
          {sheet(current, 'f') && <Sheet id={sheet(current, 'f').id} name={`Lernzettel ${current}.pdf`} label={t('learn.all', { s: current })} />}
          {canShare(K.course) && <ShareButton course={K.course} module={current} className="" />}
        </div>
      </section>
      {sections.map((section) => (
        <section key={section} className="card" style={subjectStyle(current)}>
          <div className="row tight"><h2>{section}</h2><span className="spacer" />
            {sheet(section, 's') && <Sheet id={sheet(section, 's').id} name={`Lernzettel ${section.replace('/', '-')}.pdf`} className="btn mini" />}
          </div>
          <div className="lesson-list">
            {keys.filter((k) => CAT[k].section === section).map((k) => {
              const qs = QUESTIONS.filter((q) => q.cat === k), solid = qs.filter((q) => (state.cards[q.id]?.box || 0) >= 3).length
              return (
                <button key={k} className={`lesson-link ${state.read[k] ? 'read' : ''}`} onClick={() => go('lesson', { k })}>
                  <span className="check">{state.read[k] ? '✓' : ''}</span>
                  <span className="name">{CAT[k].topic}</span>
                  {qs.length > 0 && <span className="pill">{solid}/{qs.length}</span>}
                </button>
              )
            })}
          </div>
        </section>
      ))}
    </>
  )
}
