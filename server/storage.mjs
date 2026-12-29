// Progress files: DATA_DIR/<person key>/<course>.json holding { rev, updated, state }, and
// DATA_DIR/<person key>/person.json with the name and public id (for the admin's list).
// Deleting keeps a marker { rev, updated, state: null } per course, without any progress: devices
// that synced before then see a revision newer than theirs and drop their copy instead of
// uploading it again.
// Writes go to a temporary file and are renamed, so a crash never leaves a half-written file.
// Writes of one person are serialised, so the revision check and the write cannot interleave.
import { mkdir, readdir, readFile, rename, rm, writeFile } from 'node:fs/promises'
import path from 'node:path'
import { randomUUID } from 'node:crypto'

const KEY = /^[0-9a-f]{64}$/

export function storage(dir) {
  const locks = new Map()
  const folder = (key) => {
    if (!KEY.test(key)) throw new Error('bad person key')
    return path.join(dir, key)
  }
  const readJson = async (file) => {
    try { return JSON.parse(await readFile(file, 'utf8')) } catch (err) {
      if (err.code === 'ENOENT') return null
      throw err                                     // damaged: an error, never "nothing stored"
    }
  }
  const writeJson = async (file, data) => {
    await mkdir(path.dirname(file), { recursive: true })
    const partial = `${file}.${randomUUID()}.tmp`
    await writeFile(partial, JSON.stringify(data))
    await rename(partial, file)
  }
  /** Runs fn after every earlier call for the same person has finished. */
  const serial = (key, fn) => {
    const run = (locks.get(key) || Promise.resolve()).then(fn, fn)
    locks.set(key, run.catch(() => {}))
    return run
  }
  const tombstone = async (key, course) => {
    const file = path.join(folder(key), `${course}.json`)
    const current = await readJson(file).catch(() => null)
    if (current && current.state !== null) await writeJson(file, { rev: (current.rev || 0) + 1, updated: Date.now(), state: null })
  }
  return {
    get: (key, course) => readJson(path.join(folder(key), `${course}.json`)),
    /** Stores state if baseRev is the current revision; returns { rev } or { conflict: current }. */
    put: (key, course, baseRev, state, person) => serial(key, async () => {
      const file = path.join(folder(key), `${course}.json`)
      const current = await readJson(file)
      const rev = current?.rev || 0
      if (baseRev !== rev) return { conflict: current || { rev: 0, state: null } }
      // The name first: if it fails, nothing is stored and the client's retry starts from the same revision.
      if (person) await writeJson(path.join(folder(key), 'person.json'), { id: person.id, name: person.name, seen: Date.now() })
      await writeJson(file, { rev: rev + 1, updated: Date.now(), state })
      return { rev: rev + 1 }
    }),
    remove: (key, course) => serial(key, () => tombstone(key, course)),
    /** Deletes all of a person's progress and their name; keeps only the markers (revision numbers). */
    removePerson: (key) => serial(key, async () => {
      let files
      try { files = await readdir(folder(key)) } catch (err) { if (err.code === 'ENOENT') return; throw err }
      for (const f of files.filter((f) => f.endsWith('.json') && f !== 'person.json')) await tombstone(key, f.slice(0, -5))
      await rm(path.join(folder(key), 'person.json'), { force: true })
    }),
    /** Everyone with stored data: [{ key, id, name, seen, courses: [{ course, rev, updated }] }]. */
    async people() {
      let entries
      try { entries = await readdir(dir) } catch (err) { if (err.code === 'ENOENT') return []; throw err }
      const out = []
      for (const key of entries.filter((e) => KEY.test(e))) {
        const person = (await readJson(path.join(dir, key, 'person.json')).catch(() => null)) || {}
        const courses = []
        for (const f of (await readdir(path.join(dir, key))).filter((f) => f.endsWith('.json') && f !== 'person.json')) {
          const doc = await readJson(path.join(dir, key, f)).catch(() => null)
          if (doc && doc.state === null) continue          // deleted
          courses.push({ course: f.slice(0, -5), rev: doc?.rev ?? null, updated: doc?.updated ?? null, damaged: !doc })
        }
        if (!courses.length) continue
        out.push({ key, id: person.id || key.slice(0, 32), name: person.name || '', seen: person.seen || null, courses })
      }
      return out
    },
  }
}
