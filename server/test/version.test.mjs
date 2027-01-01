// The app's version (app/src/version.js): which served build counts as newer than the running one
// (the notice that offers a reload), the footer's label, the version and release notes the build
// takes from CHANGELOG.md, and the source address it takes from a Git remote.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { BUILD, changelogVersion, compareVersions, isNewer, notesBlocks, notesInline, parseVersion, releaseNotes, shortCommit, versionLabel, webUrl } from '../../app/src/version.js'

test('release versions compare by their numbers, not as text', () => {
  assert.deepEqual(parseVersion('v1.2.3'), [1, 2, 3])
  assert.equal(parseVersion('1.2'), null)
  assert.equal(parseVersion('1.2.3-rc.1'), null)
  assert.equal(parseVersion(undefined), null)
  assert.equal(compareVersions('0.10.0', '0.9.9'), 1)
  assert.equal(compareVersions('0.5.0', 'v0.5.0'), 0)
  assert.equal(compareVersions('1.0.0', '1.0.1'), -1)
  assert.equal(compareVersions('dev', '1.0.0'), null)
})

test('a later release on the server is newer; an older one (a rollback) is not', () => {
  const running = { version: '0.5.0', commit: 'aaaaaaaaaaaa' }
  assert.equal(isNewer(running, { version: '0.6.0', commit: 'bbbbbbbbbbbb' }), true)
  assert.equal(isNewer(running, { version: '0.10.0', commit: '' }), true)
  assert.equal(isNewer(running, { version: '0.4.9', commit: 'bbbbbbbbbbbb' }), false)
})

test('the same release counts as newer only when it was built from another commit', () => {
  const running = { version: '0.5.0', commit: 'aaaaaaaaaaaa' }
  assert.equal(isNewer(running, { version: '0.5.0', commit: 'aaaaaaaaaaaa' }), false)
  assert.equal(isNewer(running, { version: '0.5.0', commit: 'bbbbbbbbbbbb' }), true)
  // A build that does not know its commit (a plain docker build) cannot tell: no notice.
  assert.equal(isNewer(running, { version: '0.5.0', commit: '' }), false)
  assert.equal(isNewer({ version: '0.5.0', commit: '' }, { version: '0.5.0', commit: 'bbbbbbbbbbbb' }), false)
})

test('a build without a release number or an unreadable answer never shows the notice by its number', () => {
  assert.equal(isNewer({ version: 'dev', commit: 'a' }, { version: '0.5.0', commit: 'b' }), false)
  assert.equal(isNewer({ version: 'dev', commit: 'a' }, { version: 'dev', commit: 'b' }), true)
  assert.equal(isNewer({ version: '0.5.0', commit: 'a' }, null), false)
  assert.equal(isNewer({ version: '0.5.0', commit: 'a' }, { commit: 'b' }), false)
  assert.equal(isNewer(null, { version: '1.0.0' }), false)
})

test('the label names the version and the short commit', () => {
  assert.equal(shortCommit('60c9513abcdef'), '60c9513')
  assert.equal(versionLabel({ version: '0.5.0', commit: '60c9513abcdef' }), '0.5.0 (60c9513)')
  assert.equal(versionLabel({ version: '0.5.0', commit: '' }), '0.5.0')
  // Outside a build (these tests) the bundle's build is a placeholder, not an error.
  assert.equal(BUILD.version, 'dev')
})

const CHANGELOG = `# Changelog

Intro.

<!-- markdownlint-disable MD013 -->

## Unreleased

- not yet

## 0.5.0 - 2026-12-31

- **app:** a calmer header: one row; the \`sync\` state
  is an icon chip.
- **mascot:** Mito speaks.

## 0.4.0 - 2026-12-31

The course is complete.

### Added

- lessons
`

test('the build takes the newest release and its notes from the changelog', () => {
  assert.equal(changelogVersion(CHANGELOG), '0.5.0')
  assert.equal(changelogVersion('# Changelog\n\n## Unreleased\n'), null)
  assert.equal(releaseNotes(CHANGELOG, '0.5.0'), '- **app:** a calmer header: one row; the `sync` state\n  is an icon chip.\n- **mascot:** Mito speaks.')
  assert.equal(releaseNotes(CHANGELOG, '0.4.0'), 'The course is complete.\n\n### Added\n\n- lessons')
  assert.equal(releaseNotes(CHANGELOG, '9.9.9'), '')
})

test('release notes become headings, paragraphs and list items with bold and code', () => {
  assert.deepEqual(notesBlocks(releaseNotes(CHANGELOG, '0.5.0')), [
    { li: '**app:** a calmer header: one row; the `sync` state is an icon chip.' },
    { li: '**mascot:** Mito speaks.' },
  ])
  assert.deepEqual(notesBlocks(releaseNotes(CHANGELOG, '0.4.0')), [{ p: 'The course is complete.' }, { h: 'Added' }, { li: 'lessons' }])
  assert.deepEqual(notesInline('**app:** the `sync` state'), [{ strong: 'app:' }, { text: ' the ' }, { code: 'sync' }, { text: ' state' }])
  assert.deepEqual(notesInline('plain'), [{ text: 'plain' }])
})

test('the source address comes from a Git remote, without credentials or .git', () => {
  assert.equal(webUrl('ssh://git@git.example.org/owner/lernwerk.git'), 'https://git.example.org/owner/lernwerk')
  assert.equal(webUrl('ssh://git@git.example.org:2222/owner/lernwerk.git'), 'https://git.example.org/owner/lernwerk')
  assert.equal(webUrl('git@git.example.org:owner/lernwerk.git'), 'https://git.example.org/owner/lernwerk')
  assert.equal(webUrl('https://ci:secret@git.example.org/owner/lernwerk.git'), 'https://git.example.org/owner/lernwerk')
  assert.equal(webUrl('https://git.example.org/owner/lernwerk/'), 'https://git.example.org/owner/lernwerk')
  assert.equal(webUrl('/home/me/lernwerk'), '')
  assert.equal(webUrl('file:///home/me/lernwerk'), '')
  assert.equal(webUrl(''), '')
  // Malformed or hostless: nothing, never an exception.
  assert.equal(webUrl('ssh://'), '')
  assert.equal(webUrl('ssh:///home/me/lernwerk.git'), '')
  assert.equal(webUrl('https://ci:secret@git.example.org:8443/owner/lernwerk.git?token=x#y'), 'https://git.example.org:8443/owner/lernwerk')
})
