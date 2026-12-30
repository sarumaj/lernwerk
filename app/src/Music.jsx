import React, { useEffect, useId, useRef, useState } from 'react'
import { t } from './i18n.js'
import { audioFormat, musicMode, nextTrack, readMusicPrefs, readTracks } from './music.js'

// The optional background music: one audio element for the whole app, created at the first press
// of play, playing the tracks the app server lists in /music/tracks.json (server/music.mjs). Off
// until the learner presses play, never started by itself (also not after a reload); it plays in
// lessons and free practice only and pauses everywhere else (music.js). Without the server's list
// (the offline file, a server without music) the control is not shown.
const PREFS = 'lernwerk:music'
const MAX_ERRORS = 3          // tracks in a row that fail to load before the player gives up

let prefs = readMusicPrefs(safeGet())
let tracks = null             // null: not asked yet; false: no music here; else the list
let asked = null
let audio = null
let mode = 'off'
let errors = 0
let attempt = 0               // the latest play() call: an older one's failure (a skip aborted it) is ignored
let ownPauses = 0             // pause events the player caused itself (a view without music, a new track)
let state = { available: null, playing: false, wanted: false, failed: false, track: null, volume: prefs.volume }
const listeners = new Set()

function safeGet() { try { return localStorage.getItem(PREFS) } catch { return null } }
function store() { try { localStorage.setItem(PREFS, JSON.stringify(prefs)) } catch { /* private mode */ } }
function set(patch) { state = { ...state, ...patch }; listeners.forEach((f) => f(state)) }

/** Asks the server for the list once; the control appears only if there is one. */
function loadTracks() {
  if (asked) return asked
  asked = (location.protocol === 'file:' ? Promise.resolve(null)
    : fetch('./music/tracks.json', { cache: 'no-cache' }).then((r) => (r.ok ? r.json() : null)).then(readTracks, () => null))
    .then((list) => { tracks = list || false; set({ available: !!list }); return tracks })
  return asked
}

function player() {
  if (audio) return audio
  audio = new Audio()
  // Nothing is loaded before play() asks for it.
  audio.preload = 'none'
  audio.volume = prefs.volume
  audio.addEventListener('ended', () => { errors = 0; skip() })
  audio.addEventListener('playing', () => { errors = 0; set({ playing: true, failed: false }) })
  // Paused by the browser or the system (headphones unplugged, another app): the learner's pause.
  audio.addEventListener('pause', () => {
    if (ownPauses > 0) { ownPauses--; return }
    if (audio.ended) return
    set({ playing: false, wanted: false })
  })
  // A track that cannot be loaded is skipped; after a few in a row the music stops.
  audio.addEventListener('error', () => {
    if (++errors >= MAX_ERRORS) { set({ wanted: false, playing: false, failed: true }); return }
    skip()
  })
  // The system's media keys and lock screen; a browser may lack some actions.
  for (const [action, fn] of [['play', () => play()], ['pause', () => pause()], ['nexttrack', () => next()]]) {
    try { navigator.mediaSession?.setActionHandler(action, fn) } catch { /* not supported */ }
  }
  return audio
}

/** Pauses without it counting as the learner's pause (the pause event comes later, once). */
function hold() {
  if (!audio || audio.paused) return
  ownPauses++
  audio.pause()
}

function load(track) {
  const a = player()
  const format = audioFormat((type) => a.canPlayType(type))
  // The file's hash in the URL: the server lets the browser keep such a URL for good.
  const v = track.v?.[format]
  hold()
  a.src = `./music/${track.id}.${format}${v ? `?v=${encodeURIComponent(v)}` : ''}`
  set({ track, playing: false })
  try {
    if (typeof MediaMetadata === 'function') navigator.mediaSession.metadata = new MediaMetadata({ title: track.title, artist: track.artist, album: 'Lernwerk' })
  } catch { /* no media session */ }
}

function resume() {
  if (!state.wanted || mode !== 'play' || !audio) return
  const mine = ++attempt
  audio.play().then(() => { if (mine === attempt) set({ playing: true, failed: false }) }, (err) => {
    // Aborted by a newer track or a pause: not a failure. Refused (no user action, no source): off.
    if (mine !== attempt || err?.name === 'AbortError') return
    set({ playing: false, wanted: false })
  })
}

/** The next track of the shuffle (without repeats until all were heard, kept across reloads). */
function skip() {
  if (!tracks) return
  const next = nextTrack(tracks.map((x) => x.id), prefs.played)
  prefs = { ...prefs, played: next.played }
  store()
  load(tracks.find((x) => x.id === next.id))
  resume()
}

/** Starts the music (a learner's action only). */
export function play() {
  if (!tracks || mode !== 'play') return
  set({ wanted: true, failed: false })
  errors = 0
  if (!state.track) skip()
  else resume()
}

/** The next track, playing (a learner's action: it starts the music too). */
export function next() {
  if (!tracks || mode !== 'play') return
  set({ wanted: true, failed: false })
  errors = 0
  skip()
}

export function pause() {
  attempt++
  hold()
  set({ wanted: false, playing: false })
}

export function setVolume(volume) {
  prefs = { ...prefs, volume }
  store()
  if (audio) audio.volume = volume
  set({ volume })
}

/** The view on screen decides whether the music may play: it pauses outside lessons and practice. */
function setMode(next) {
  if (next === mode) return
  mode = next
  if (next !== 'play') { attempt++; hold(); set({ playing: false }) } else resume()
}

/** The player's state, re-rendered on every change; loads the list on first use. */
export function useMusic() {
  const [s, setS] = useState(state)
  useEffect(() => { listeners.add(setS); loadTracks(); return () => listeners.delete(setS) }, [])
  return s
}

/**
 * The music control in the header: a button that opens a small panel (play or pause, next track,
 * volume, what is playing, the credits). In a timed view only a note that the music is paused, if
 * it was on. view: the name of the view on screen.
 */
export function MusicControl({ view, openCredits }) {
  const s = useMusic()
  const [open, setOpen] = useState(false)
  const box = useRef(null), id = useId()
  const now = musicMode(view)
  useEffect(() => { setMode(now); if (now !== 'play') setOpen(false) }, [now])
  useEffect(() => () => setMode('off'), [])
  useEffect(() => {
    if (!open || now !== 'play') return
    const outside = (e) => { if (!box.current?.contains(e.target)) setOpen(false) }
    const key = (e) => { if (e.key === 'Escape') { setOpen(false); box.current?.querySelector('button')?.focus() } }
    document.addEventListener('pointerdown', outside)
    document.addEventListener('keydown', key)
    return () => { document.removeEventListener('pointerdown', outside); document.removeEventListener('keydown', key) }
  }, [open])
  if (!s.available) return null
  if (now === 'muted') return s.wanted ? <span className="music-muted" role="status">🔇 {t('music.muted')}</span> : null
  if (now !== 'play') return null
  return (
    // Closes when the focus leaves it (tabbing away), as on a click outside.
    <div className="music" ref={box} onBlur={(e) => { if (e.relatedTarget && !box.current?.contains(e.relatedTarget)) setOpen(false) }}>
      <button className={`music-toggle ${s.playing ? 'playing' : ''}`} aria-expanded={open} aria-controls={id} onClick={() => setOpen(!open)}
        aria-label={s.wanted ? t('music.openOn') : t('music.open')} title={t('music.open')}>
        <span aria-hidden="true">♪</span>{s.playing && <span className="eq" aria-hidden="true"><i /><i /><i /></span>}
      </button>
      {open && (
        <div className="music-panel" id={id} role="group" aria-label={t('music.open')}>
          <div className="row tight">
            <button className="primary" onClick={() => (s.wanted ? pause() : play())}>{s.wanted ? `⏸ ${t('music.pause')}` : `▶ ${t('music.play')}`}</button>
            <button onClick={next} aria-label={t('music.next')} title={t('music.next')}>⏭</button>
          </div>
          <label className="music-volume">{t('music.volume')}
            <input type="range" min="0" max="1" step="0.05" value={s.volume} onChange={(e) => setVolume(Number(e.target.value))} />
          </label>
          <p className="small muted" aria-live="polite">
            {s.failed ? t('music.failed') : !s.track ? t('music.idle') : t(s.wanted ? 'music.now' : 'music.paused', { title: s.track.title, artist: s.track.artist })}
          </p>
          <button className="link small" onClick={() => { setOpen(false); openCredits() }}>{t('music.credits')}</button>
        </div>
      )}
    </div>
  )
}

const hours = (secs) => `${Math.floor(secs / 3600)} h ${String(Math.round((secs % 3600) / 60)).padStart(2, '0')} min`

/** Settings → Music credits: every track with its artist, licence, source and changes. */
export function MusicCredits({ back }) {
  const s = useMusic()
  const [list, setList] = useState(tracks || null)
  useEffect(() => { loadTracks().then((x) => setList(x || [])) }, [])
  const total = (list || []).reduce((sum, x) => sum + (x.duration || 0), 0)
  return (
    <section className="card">
      <div className="row tight"><button className="link" onClick={back}>{t('back')}</button></div>
      <h1>{t('music.credits')}</h1>
      {list === null ? <p className="muted">{t('loading')}</p> : !s.available ? <p className="muted">{t('music.none')}</p> : (<>
        <p className="muted">{t('music.credits.sub', { n: list.length, h: hours(total) })}</p>
        <ol className="music-credits">
          {list.map((x) => (
            <li key={x.id}>
              <strong>{x.title}</strong> · {x.artistUrl ? <a href={x.artistUrl} target="_blank" rel="noreferrer">{x.artist}</a> : x.artist}
              <span className="small"> · <a href={x.url} target="_blank" rel="noreferrer">{x.source}</a> · <a href={x.licenseUrl} target="_blank" rel="noreferrer">{x.license}</a></span>
              {x.basedOn?.map((b) => <span key={b.url} className="small muted"> · {t('music.basedOn')} <a href={b.url} target="_blank" rel="noreferrer">{b.title}</a> ({b.artist}, <a href={b.licenseUrl} target="_blank" rel="noreferrer">{b.license}</a>)</span>)}
              {x.changes && <span className="small muted"> · {t('music.changes')}</span>}
            </li>
          ))}
        </ol>
      </>)}
    </section>
  )
}
