// The background music's decisions, without the browser: where it may play, the shuffled order,
// the file format and the settings kept per browser. The player and its control are in Music.jsx;
// tested in server/test/music-rules.test.mjs.

/** Views where music plays: the lessons and free practice. */
export const PLAY_VIEWS = ['learn', 'lesson', 'session', 'recall', 'blitz']
/** Timed views: music is muted there, as the real test is silent; the control says why. */
export const TIMED_VIEWS = ['exam', 'testday', 'facts']

/** 'play' (the music may play), 'muted' (a timed view: paused, with a hint) or 'off' (paused, control hidden). */
export function musicMode(view) {
  if (PLAY_VIEWS.includes(view)) return 'play'
  if (TIMED_VIEWS.includes(view)) return 'muted'
  return 'off'
}

/**
 * The next track of a shuffle without repeats: one not in played (the ids already heard in this
 * round), drawn with random(); once all were heard a new round starts, whose first track is not
 * the one just heard. Returns { id, played } (played with id added), or null without tracks.
 */
export function nextTrack(ids, played, random = Math.random) {
  if (!ids.length) return null
  const known = played.filter((id) => ids.includes(id))
  let left = ids.filter((id) => !known.includes(id))
  let round = known
  if (!left.length) {
    const last = known.at(-1)
    left = ids.length > 1 ? ids.filter((id) => id !== last) : ids
    round = []
  }
  const id = left[Math.min(left.length - 1, Math.floor(random() * left.length))]
  return { id, played: [...round, id] }
}

/** The file type to ask for: Opus in WebM where the browser plays it, else AAC in MP4. */
export function audioFormat(canPlayType) {
  return canPlayType('audio/webm; codecs="opus"') ? 'webm' : 'm4a'
}

export const DEFAULT_VOLUME = 0.4
/** The two kinds of music: the server's tracks, or lo-fi generated in the browser (lofi.js). */
export const SOURCES = ['tracks', 'generated']
export const MOODS = ['focus', 'night', 'dreamy']

/**
 * The stored settings, cleaned: { volume (0..1), played (ids heard in this round), source (null
 * until chosen), mood }.
 */
export function readMusicPrefs(raw) {
  let p = {}
  try { p = JSON.parse(raw) || {} } catch { /* damaged */ }
  const volume = Number.isFinite(p.volume) ? Math.min(1, Math.max(0, p.volume)) : DEFAULT_VOLUME
  const played = Array.isArray(p.played) ? p.played.filter((id) => typeof id === 'string').slice(-500) : []
  return { volume, played, source: SOURCES.includes(p.source) ? p.source : null, mood: MOODS.includes(p.mood) ? p.mood : 'focus' }
}

/**
 * The source to play: the chosen one if it is here, else the tracks where the server has them and
 * the generator otherwise (the offline file); null without either.
 */
export function musicSource(chosen, { tracks, generator }) {
  if (chosen === 'tracks' && tracks) return 'tracks'
  if (chosen === 'generated' && generator) return 'generated'
  return tracks ? 'tracks' : generator ? 'generated' : null
}

/** Checks a parsed tracks.json; returns its tracks (id, title, artist, license, ...) or null. */
export function readTracks(list) {
  if (!Array.isArray(list?.tracks)) return null
  const ok = list.tracks.filter((x) => x && typeof x.id === 'string' && /^[a-z0-9][a-z0-9-]*$/.test(x.id) && typeof x.title === 'string' && typeof x.artist === 'string')
  return ok.length ? ok : null
}
