// The app's own version and the check for a newer one. The build (app/vite.config.js, buildInfo)
// puts { version, commit, source, notes } into the bundle as __LERNWERK_BUILD__ and writes the same
// version and commit to version.json next to index.html; a tab compares the two (About.jsx) and
// offers a reload when the server has a newer build than the one it runs. Pure functions, also used
// by the build itself (tested in server/test/version.test.mjs).

/** This bundle's build: version (a release's x.y.z), commit (short, may be empty), source URL, release notes. */
export const BUILD = typeof __LERNWERK_BUILD__ === 'object' ? __LERNWERK_BUILD__ : { version: 'dev', commit: '', source: '', notes: '' }

const SEMVER = /^v?(\d+)\.(\d+)\.(\d+)$/

/** The numbers of a release version (x.y.z, an optional v before it), or null. */
export const parseVersion = (v) => { const m = SEMVER.exec(String(v ?? '').trim()); return m ? m.slice(1).map(Number) : null }

/** -1, 0 or 1 for two release versions; null when either is not one. */
export function compareVersions(a, b) {
  const x = parseVersion(a), y = parseVersion(b)
  if (!x || !y) return null
  for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] < y[i] ? -1 : 1
  return 0
}

/**
 * Whether the build the server serves now (`served`, version.json) is newer than the one this tab
 * runs: a later release, or the same release built from another commit (main between releases).
 * An older release (a rollback) or a build that cannot tell (no commit, no release number) is not.
 */
export function isNewer(running, served) {
  if (!running || !served || typeof served.version !== 'string') return false
  const order = compareVersions(served.version, running.version)
  if (order !== null && order !== 0) return order > 0
  if (order === null && served.version !== running.version) return false
  return Boolean(served.commit && running.commit && served.commit !== running.commit)
}

/** The short form of a commit shown to people (7 characters). */
export const shortCommit = (commit) => String(commit || '').slice(0, 7)

/** "0.5.0 (60c9513)", or the version alone without a commit. */
export const versionLabel = ({ version, commit } = {}) => (commit ? `${version} (${shortCommit(commit)})` : String(version || ''))

// A version's heading in CHANGELOG.md: "## 0.5.0 - 2026-12-31" (the release bot's form).
const HEADING = /^## v?(\d+\.\d+\.\d+)\b.*$/

/** The newest released version in a changelog's text (its first x.y.z heading), or null. */
export function changelogVersion(text) {
  for (const line of String(text || '').split('\n')) { const m = HEADING.exec(line.trim()); if (m) return m[1] }
  return null
}

/** The Markdown of one version's section of a changelog (without its heading), or ''. */
export function releaseNotes(text, version) {
  const lines = String(text || '').split('\n'), out = []
  let inside = false
  for (const line of lines) {
    if (/^## /.test(line)) { if (inside) break; inside = HEADING.exec(line.trim())?.[1] === version; continue }
    if (inside) out.push(line)
  }
  return out.join('\n').replace(/<!--[\s\S]*?-->/g, '').trim()
}

/**
 * The blocks of release notes for the About page: { h: heading } for "### …", { p: text } for a
 * paragraph, { li: text } for a list item (its continuation lines joined). Inline Markdown stays
 * in the text; notesInline() splits **bold** and `code` out of it.
 */
export function notesBlocks(markdown) {
  const blocks = []
  let last = null
  for (const raw of String(markdown || '').split('\n')) {
    const line = raw.trim()
    if (!line) { last = null; continue }
    const h = /^#{3,6}\s+(.*)$/.exec(line)
    const li = /^[-*]\s+(.*)$/.exec(line)
    if (h) { blocks.push({ h: h[1] }); last = null } else if (li) { last = { li: li[1] }; blocks.push(last) } else if (last) { last[last.li !== undefined ? 'li' : 'p'] += ` ${line}` } else { last = { p: line }; blocks.push(last) }
  }
  return blocks
}

/** A line of notes as parts: { text }, { strong }, { code }. */
export function notesInline(text) {
  const parts = []
  const re = /\*\*([^*]+)\*\*|`([^`]+)`/g
  let at = 0, m
  while ((m = re.exec(text))) {
    if (m.index > at) parts.push({ text: text.slice(at, m.index) })
    parts.push(m[1] !== undefined ? { strong: m[1] } : { code: m[2] })
    at = re.lastIndex
  }
  if (at < text.length) parts.push({ text: text.slice(at) })
  return parts
}

/**
 * A repository's web address from a Git remote URL: https as it is (without user, password or
 * ".git"), ssh://git@host/owner/repo.git and git@host:owner/repo.git as https://host/owner/repo.
 * '' for anything else (a local path, a file: URL).
 */
export function webUrl(remote) {
  const s = String(remote || '').trim()
  const scp = /^[\w.-]+@([\w.-]+):(?!\/)(.+)$/.exec(s)
  let url
  try {
    url = scp ? new URL(`https://${scp[1]}/${scp[2]}`) : new URL(s)
    if (url.protocol === 'ssh:') url = url.hostname ? new URL(`https://${url.hostname}${url.pathname}`) : null
  } catch { return '' }
  if (!url?.hostname || (url.protocol !== 'https:' && url.protocol !== 'http:')) return ''
  return `${url.protocol}//${url.host}${url.pathname.replace(/\/+$/, '').replace(/\.git$/, '')}`
}
