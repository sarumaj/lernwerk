#!/usr/bin/env node
// Protected course packs (docs/DESIGN-protected-courses.md). Needs server/'s packages (npm ci in
// server/) and, for pack, scripts/markup's (the content build).
//
//   node scripts/packs.mjs keygen                 a new identity (secret key) and its recipient
//   node scripts/packs.mjs pack <id>              private/courses/<id>/ → content/packs/<id>.age
//   node scripts/packs.mjs unpack <id>            content/packs/<id>.age → private/courses/<id>/
//
// pack builds the course (build_content.py --pack: validated, figures inlined), adds the folder's
// sheets/*.pdf and the folder itself, and encrypts the whole to every recipient of
// recipients.txt; it needs no secret key. unpack needs the identity in LERNWERK_PACK_KEY_FILE.
// Options: --from <folder> (instead of private/courses/<id>), --packs <folder> (instead of
// content/packs; e2e/fixtures/packs for the test course). The plaintext stays in private/,
// which Git ignores; scripts/check_packs.py makes sure none of it reaches the repository or a build.
import { execFileSync } from 'node:child_process'
import { randomBytes } from 'node:crypto'
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { checkPack, decrypt, encrypt, keygen } from '../server/packs.mjs'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const COURSE = /^[a-z0-9][a-z0-9-]{0,39}$/

const [command, id, ...rest] = process.argv.slice(2)
const option = (name, fallback) => { const at = rest.indexOf(name); return at >= 0 ? path.resolve(rest[at + 1]) : fallback }
const fail = (msg) => { console.error(msg); process.exit(1) }

/** Every file below dir, as { relative path: base64 }. */
function folder(dir, base = dir, out = {}) {
  for (const name of readdirSync(dir)) {
    const file = path.join(dir, name)
    if (statSync(file).isDirectory()) folder(file, base, out)
    else out[path.relative(base, file).split(path.sep).join('/')] = readFileSync(file).toString('base64')
  }
  return out
}

/** The recipients (age1…) of a recipients file: one per line, # starts a comment. */
const recipients = (file) => readFileSync(file, 'utf8').split('\n').map((l) => l.replace(/#.*/, '').trim()).filter(Boolean)

async function pack() {
  const packs = option('--packs', path.join(ROOT, 'content/packs'))
  const from = option('--from', path.join(ROOT, 'private/courses', id))
  const to = recipients(path.join(packs, 'recipients.txt'))
  if (!to.every((r) => /^age1[0-9a-z]+$/.test(r))) fail(`${packs}/recipients.txt: not a list of age recipients (age1…)`)
  const indexFile = path.join(packs, 'index.json')
  const index = JSON.parse(readFileSync(indexFile, 'utf8'))
  const work = mkdtempSync(path.join(tmpdir(), 'lernwerk-pack-'))
  try {
    const built = path.join(work, 'course.json')
    execFileSync('python3', ['-I', path.join(ROOT, 'scripts/build_content.py'), '--pack', from, built], { stdio: 'inherit' })
    const course = JSON.parse(readFileSync(built, 'utf8'))
    if (course.id !== id) fail(`${from}/course.json names the course ${course.id}, not ${id}`)
    // Kept across packings: the canary names the course in every check, the old one would be lost.
    const canary = index.courses?.find((c) => c.id === id)?.canary || randomBytes(16).toString('hex')
    const files = {}
    const sheets = path.join(from, 'sheets')
    let names = []
    try { names = readdirSync(sheets).filter((f) => f.endsWith('.pdf')) } catch (err) { if (err.code !== 'ENOENT') throw err }
    for (const f of names) files[`sheets/${id}/${f}`] = readFileSync(path.join(sheets, f)).toString('base64')
    const source = folder(from)
    for (const name of Object.keys(source)) if (name.startsWith('sheets/')) delete source[name]
    const content = checkPack({ lernwerkPack: 1, id, visibility: course.visibility, canary, course: { ...course, canary }, source, files }, id)
    writeFileSync(path.join(packs, `${id}.age`), await encrypt(JSON.stringify(content), to))
    const courses = (index.courses || []).filter((c) => c.id !== id).concat({ id, visibility: course.visibility, canary })
    writeFileSync(indexFile, JSON.stringify({ ...index, courses: courses.sort((a, b) => a.id.localeCompare(b.id)) }, null, 2) + '\n')
    console.log(`packed ${id} for ${to.length} recipient(s) -> ${path.relative(ROOT, path.join(packs, `${id}.age`))}`)
  } finally { rmSync(work, { recursive: true, force: true }) }
}

async function unpack() {
  const packs = option('--packs', path.join(ROOT, 'content/packs'))
  const keyFile = process.env.LERNWERK_PACK_KEY_FILE || fail('LERNWERK_PACK_KEY_FILE: the file with your identity (AGE-SECRET-KEY-…)')
  const identity = readFileSync(keyFile, 'utf8').split('\n').map((l) => l.trim()).find((l) => l.startsWith('AGE-SECRET-KEY-')) || fail(`${keyFile}: no age identity`)
  const content = checkPack(JSON.parse(await decrypt(readFileSync(path.join(packs, `${id}.age`)), identity)), id)
  const to = option('--to', path.join(ROOT, 'private/courses', id))
  for (const [name, data] of [...Object.entries(content.source), ...Object.entries(content.files).map(([n, d]) => [n.replace(`sheets/${id}/`, 'sheets/'), d])]) {
    const file = path.join(to, name)
    if (!file.startsWith(to + path.sep)) fail(`pack ${id}: a path leads out of the folder: ${name}`)
    mkdirSync(path.dirname(file), { recursive: true })
    writeFileSync(file, Buffer.from(data, 'base64'))
  }
  console.log(`unpacked ${id} -> ${path.relative(ROOT, to) || to} (git-ignored; pack it again after editing)`)
}

if (command === 'keygen') {
  const { identity, recipient } = await keygen()
  console.log(`# secret key: keep it in a password manager or secret store, never in the repository\n${identity}\n# recipient (public key) for content/packs/recipients.txt\n${recipient}`)
} else if ((command === 'pack' || command === 'unpack') && COURSE.test(id || '')) {
  await (command === 'pack' ? pack() : unpack())
} else {
  fail('usage: node scripts/packs.mjs keygen | pack <id> | unpack <id> [--from <folder>] [--to <folder>] [--packs <folder>]')
}
