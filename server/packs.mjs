// Protected courses (docs/DESIGN-protected-courses.md): each one an age-encrypted pack,
// content/packs/<id>.age, decrypted here at runtime with the server's identity and kept in memory
// only; served through the API to whom its visibility names, never as a static file.
//
// A pack decrypts to { lernwerkPack: 1, id, visibility, canary, course, source, files }: course is
// the built course (what data.json holds for a public one), source its folder (paths and base64,
// for editing: scripts/packs.mjs unpack), files what the API serves below the course (study sheets).
import { readdir, readFile } from 'node:fs/promises'
import path from 'node:path'
import { Decrypter, Encrypter, generateX25519Identity, identityToRecipient } from 'age-encryption'

const COURSE = /^[a-z0-9][a-z0-9-]{0,39}$/
const GROUP = /^[\w.-]{1,64}$/
const FILE = /^sheets\/[a-z0-9][a-z0-9-]{0,39}\/[\w.-]{1,80}\.pdf$/
export const AGE_HEADER = 'age-encryption.org/v1\n'

/** Whether a visibility is one of "public", "signed-in" or { groups: [names] }. */
export function validVisibility(v) {
  if (v === 'public' || v === 'signed-in') return true
  return v !== null && typeof v === 'object' && !Array.isArray(v) && Object.keys(v).length === 1 && Array.isArray(v.groups)
    && v.groups.length > 0 && v.groups.length <= 20 && v.groups.every((g) => typeof g === 'string' && GROUP.test(g))
}

/** Whether a person (or null, a guest) may see a course of this visibility. Admins see every course. */
export function mayRead(visibility, person) {
  if (visibility === 'public') return true
  if (!person) return false
  if (visibility === 'signed-in' || person.admin) return true
  return visibility.groups.some((g) => (person.groups || []).includes(g))
}

/** The identity (AGE-SECRET-KEY-1…): COURSE_PACKS_KEY, or the first such line of COURSE_PACKS_KEY_FILE; '' for none. */
export async function packKey(env, read = readFile) {
  if (env.COURSE_PACKS_KEY && env.COURSE_PACKS_KEY_FILE) throw new Error('set COURSE_PACKS_KEY or COURSE_PACKS_KEY_FILE, not both')
  const text = env.COURSE_PACKS_KEY_FILE ? await read(env.COURSE_PACKS_KEY_FILE, 'utf8') : env.COURSE_PACKS_KEY || ''
  const key = text.split(/\r?\n/).map((l) => l.trim()).find((l) => l.startsWith('AGE-SECRET-KEY-'))
  if (text.trim() && !key) throw new Error('COURSE_PACKS_KEY(_FILE) holds no age identity (AGE-SECRET-KEY-…)')
  return key || ''
}

/** Validates a decrypted pack; returns it, or throws naming what is wrong. */
export function checkPack(pack, id) {
  const fail = (why) => { throw new Error(`pack ${id}: ${why}`) }
  if (!pack || pack.lernwerkPack !== 1) fail('not a Lernwerk pack')
  if (pack.id !== id || !COURSE.test(id)) fail(`its id ${JSON.stringify(pack.id)} is not its file name`)
  if (!validVisibility(pack.visibility) || pack.visibility === 'public') fail('a pack holds a protected course: visibility signed-in or groups')
  if (typeof pack.canary !== 'string' || !/^[0-9a-f]{32}$/.test(pack.canary)) fail('no canary')
  const c = pack.course
  if (!c || c.id !== id || c.canary !== pack.canary || JSON.stringify(c.visibility) !== JSON.stringify(pack.visibility)) fail('its course does not match it')
  if (!Array.isArray(c.questions) || !c.catalog || !c.lessons || !Array.isArray(c.subjects)) fail('its course is not a built course')
  const files = pack.files || {}
  for (const name of Object.keys(files)) if (!FILE.test(name) || typeof files[name] !== 'string') fail(`not a file it may serve: ${name}`)
  return pack
}

/**
 * Reads and decrypts every pack in dir (<id>.age) with the identity; returns a Map id → pack.
 * Without an identity none is read (the public courses alone); a pack that does not decrypt or
 * validate stops the server, rather than leaving a course silently missing.
 */
export async function loadPacks(dir, identity, { log = console } = {}) {
  let names
  try { names = (await readdir(dir)).filter((f) => f.endsWith('.age')).sort() } catch (err) { if (err.code === 'ENOENT') return new Map(); throw err }
  if (!names.length) return new Map()
  if (!identity) { log.info?.(`${names.length} protected course pack(s) in ${dir}, no COURSE_PACKS_KEY: served without them`); return new Map() }
  const d = new Decrypter()
  d.addIdentity(identity)
  const packs = new Map()
  for (const name of names) {
    const id = name.slice(0, -4)
    let pack
    try { pack = JSON.parse(await d.decrypt(await readFile(path.join(dir, name)), 'text')) } catch (err) {
      throw new Error(`pack ${id}: does not decrypt with the server's key (${err.message}); is the server a recipient (content/packs/recipients.txt)?`)
    }
    packs.set(id, checkPack(pack, id))
  }
  return packs
}

/** The course as the API serves it: the built course and the files the API has of it (GET …/files/<name>). */
export const served = (pack) => ({ ...pack.course, files: Object.keys(pack.files || {}) })

/** What the course list shows of a pack, nothing more. */
export const summary = ({ course: c }) => ({ id: c.id, lang: c.lang, title: c.title, subtitle: c.subtitle, description: c.description, icon: c.icon, color: c.color })

/** Encrypts text to every recipient (age1…); for scripts/packs.mjs. */
export async function encrypt(text, recipients) {
  if (!recipients.length) throw new Error('no recipients')
  const e = new Encrypter()
  for (const r of recipients) e.addRecipient(r)
  return e.encrypt(text)
}

/** Decrypts a pack's bytes with an identity; for scripts/packs.mjs. */
export async function decrypt(bytes, identity) {
  const d = new Decrypter()
  d.addIdentity(identity)
  return d.decrypt(bytes, 'text')
}

/** A new X25519 identity and its recipient (compatible with the age command line tool). */
export async function keygen() {
  const identity = await generateX25519Identity()
  return { identity, recipient: await identityToRecipient(identity) }
}
