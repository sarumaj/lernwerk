#!/usr/bin/env node
// Mito's voice: one audio file per spoken line and language, generated in advance with Piper
// (content/voice/voices.json names each voice, its source, licence and checksums).
//
//   node scripts/mito_voice.mjs list                 the lines, their spoken text and file (JSON)
//   node scripts/mito_voice.mjs check                every line has its files, every file a line (CI)
//   node scripts/mito_voice.mjs generate [options]   speak the lines that have no file yet, remove
//                                                    the files of lines that are gone
//   node scripts/mito_voice.mjs sample --out <dir> [--lang l] [--pitch p --formant f] [options]
//                                                    two lines per language for listening, with
//                                                    voices.json's character or the one given
//
// Mito's character: a voice's "character" in voices.json, { pitch, formant }, raises the pitch by
// pitch and the formants by formant (a smaller body, not a sped-up adult) at a natural tempo:
// resampled by formant (pitch, formants and tempo up), then Rubber Band brings the tempo back and
// the pitch on to pitch with the formants kept (ffmpeg's rubberband filter). Part of each file's
// name, so a new character speaks every line again.
//
// generate options: --models <dir> (the voice models, outside the repository; default
// $MITO_VOICE_MODELS), --python <path> (a Python with piper-tts; default $PIPER_PYTHON or
// python3), --download (fetch missing models from voices.json's URLs), --force (speak every line
// again; after a change of the encoding below, change voices.json's encoding instead, which renames
// every file, so no browser keeps a stale copy). Needs ffmpeg with libopus.
//
// The lines are the app's (mascot.* in app/src/i18n.js, per interface language) and the tips of
// every public course (content/courses/<id>/course.json, in the course's language). A line with a
// placeholder is spoken without the sentences that hold one (app/src/mitoLines.js). Protected
// courses (packs) are not spoken here: their text must not reach the public repository, so their
// tips have no files and the app falls back to the browser's speech for them.
//
// Output, all in content/voice/: files/<lang>/<name>.webm (Opus, 24 kbit/s mono) and .m4a (AAC,
// for browsers without Opus in WebM), committed through Git LFS; lines.json, each file's spoken
// text and loudness envelope (the mouth's movement); CREDITS.md, written from voices.json.
import { execFileSync, spawnSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { existsSync, lstatSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { FRAMES_PER_SECOND, allLines, pronounce, spokenText } from '../app/src/mitoLines.js'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const VOICE = path.join(ROOT, 'content/voice')
const FILES = path.join(VOICE, 'files')
const FORMATS = ['webm', 'm4a']
const LICENCES = new Set(['Public domain', 'CC0 1.0', 'CC BY 4.0'])
const NAME = /^[a-z]{2}\/[0-9a-f]{16}$/

const [command, ...rest] = process.argv.slice(2)
const flag = (name) => rest.includes(name)
const option = (name, fallback) => { const at = rest.indexOf(name); return at >= 0 ? rest[at + 1] : fallback }
const fail = (msg) => { console.error(msg); process.exit(1) }
const readJson = (file, fallback) => (existsSync(file) ? JSON.parse(readFileSync(file, 'utf8')) : fallback)

// i18n.js sets the page's language when it loads; outside a browser it gets a stand-in page.
globalThis.document ??= { documentElement: {} }
const { STRINGS } = await import('../app/src/i18n.js')

const voices = readJson(path.join(VOICE, 'voices.json'))
const courses = readdirSync(path.join(ROOT, 'content/courses'), { withFileTypes: true })
  .filter((d) => d.isDirectory() && existsSync(path.join(ROOT, 'content/courses', d.name, 'course.json')))
  .map((d) => readJson(path.join(ROOT, 'content/courses', d.name, 'course.json')))
const lines = allLines(STRINGS, courses, voices)

/** The audio files now in content/voice/files, as names ('de/0123…') per format. */
function filesOnDisk() {
  const found = new Map()
  if (!existsSync(FILES)) return found
  for (const lang of readdirSync(FILES)) {
    for (const file of readdirSync(path.join(FILES, lang))) {
      const ext = path.extname(file).slice(1)
      const name = `${lang}/${path.basename(file, path.extname(file))}`
      found.set(name, [...(found.get(name) || []), ext])
    }
  }
  return found
}

/** The credits of the voices, written from voices.json. */
function credits() {
  const rows = Object.entries(voices.voices).map(([lang, v]) => [
    `## ${lang}: ${v.id}`, '',
    `- Voice model: [${v.id}](${v.modelCard}), ${v.training}`,
    `- Dataset: [${v.dataset}](${v.datasetUrl}), speaker ${v.speaker}`,
    `- Licence: [${v.license}](${v.licenseUrl})`, '',
  ].join('\n'))
  return [
    '# Mito’s voice', '', '<!-- markdownlint-disable MD013 -->', '',
    `Mito’s lines are spoken by [${voices.engine.name}](${voices.engine.url}) ${voices.engine.version} with these`,
    'voices, generated in advance by `scripts/mito_voice.mjs`. Written from `voices.json`; do not edit.', '',
    'The voice models come from [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices) (MIT).', '',
    ...rows,
  ].join('\n').replace(/\n+$/, '\n')
}

/** Problems of content/voice: voices, lines, files, credits. */
function problems() {
  const out = []
  for (const [lang, v] of Object.entries(voices.voices)) {
    if (!LICENCES.has(v.license)) out.push(`voice ${lang}: licence ${v.license} is not public domain, CC0 1.0 or CC BY 4.0`)
    for (const part of ['model', 'config']) if (!/^[0-9a-f]{64}$/.test(v[part]?.sha256 || '') || !/^https:\/\//.test(v[part]?.url || '')) out.push(`voice ${lang}: ${part} needs url and sha256`)
  }
  const index = readJson(path.join(VOICE, 'lines.json'), {})
  const files = filesOnDisk()
  const wanted = new Set(lines.map((l) => l.name))
  for (const l of lines) {
    if (!index[l.name]) out.push(`no audio for ${l.from} (${l.lang}): ${l.spoken}`)
    else if (index[l.name].text !== l.spoken) out.push(`lines.json: ${l.name} says "${index[l.name].text}", not "${l.spoken}"`)
    for (const ext of FORMATS) if (!(files.get(l.name) || []).includes(ext)) out.push(`missing files/${l.name}.${ext} (${l.from}): ${l.spoken}`)
  }
  for (const [name, entry] of Object.entries(index)) {
    if (!wanted.has(name)) out.push(`lines.json: ${name} belongs to no line`)
    if (typeof entry?.envelope !== 'string' || !/^[0-9]*$/.test(entry.envelope)) out.push(`lines.json: ${name} has no envelope of digits`)
  }
  // Every language that has lines needs a voice: the interface's and every public course's with tips.
  const langs = new Set([...Object.entries(STRINGS).filter(([, t]) => Object.keys(t).some((k) => k.startsWith('mascot.'))).map(([l]) => l),
    ...courses.filter((c) => (c.subjects || []).some((x) => x.tips?.length)).map((c) => c.lang)])
  for (const lang of langs) if (!voices.voices[lang]) out.push(`no voice for ${lang} in voices.json, which has lines to say`)
  for (const c of courses) {
    for (const x of c.subjects || []) for (const tip of x.tips || []) if (!spokenText(tip)) out.push(`${c.id}: ${x.name}: a tip with nothing to say: ${tip}`)
  }
  for (const [name, exts] of files) {
    if (!NAME.test(name) || !wanted.has(name)) out.push(`files/${name}: belongs to no line`)
    for (const ext of exts) {
      if (!FORMATS.includes(ext)) { out.push(`files/${name}.${ext}: not a voice format`); continue }
      // A regular, non-empty file: the audio, or (a checkout without the LFS objects) its pointer.
      const file = path.join(FILES, `${name}.${ext}`)
      const info = lstatSync(file)
      const head = info.isFile() ? readFileSync(file).subarray(0, 200).toString('latin1') : ''
      if (!info.isFile() || info.size === 0) out.push(`files/${name}.${ext}: not a regular, non-empty file`)
      else if (head.startsWith('version https://git-lfs') && !/oid sha256:[0-9a-f]{64}/.test(head)) out.push(`files/${name}.${ext}: a broken Git LFS pointer`)
    }
  }
  for (const [lang, table] of Object.entries(STRINGS)) {
    for (const [key, value] of Object.entries(table)) {
      if (!key.startsWith('mascot.') || !Array.isArray(value)) continue
      for (const line of value) if (!spokenText(line)) out.push(`${lang} ${key}: nothing to say once the sentences with a placeholder are left out: ${line}`)
    }
  }
  const written = existsSync(path.join(VOICE, 'CREDITS.md')) ? readFileSync(path.join(VOICE, 'CREDITS.md'), 'utf8') : ''
  if (written !== credits()) out.push('CREDITS.md is not the one voices.json gives (run generate)')
  return [...new Set(out)]
}

const sha256 = (file) => createHash('sha256').update(readFileSync(file)).digest('hex')

/** The paths of a voice's model and config, checked against voices.json (downloaded with --download). */
function model(v, dir) {
  const out = {}
  for (const part of ['model', 'config']) {
    const file = path.join(dir, path.basename(new URL(v[part].url).pathname))
    if (!existsSync(file)) {
      if (!flag('--download')) fail(`${file} missing: run with --download, or fetch ${v[part].url}`)
      execFileSync('curl', ['-fsSL', '-o', file, v[part].url], { stdio: 'inherit' })
    }
    if (sha256(file) !== v[part].sha256) fail(`${file}: SHA-256 is not the one voices.json names`)
    out[part] = file
  }
  return out
}

/** ffmpeg's filters for a voice's character (see the header) on audio at rate Hz; [] without one. */
function characterFilters(character, rate) {
  if (!character?.pitch) return []
  const formant = character.formant || 1
  return [`asetrate=${Math.round(rate * formant)}`, `aresample=${rate}`,
    `rubberband=tempo=${(1 / formant).toFixed(4)}:pitch=${(character.pitch / formant).toFixed(4)}:formant=preserved:pitchq=quality`]
}

/** Encodes a WAV into a line's two files (base: the path without the extension). */
function encode(wav, base, character) {
  const rate = readFileSync(wav).readUInt32LE(24)
  // Loudness-normalised, so every line is as loud as the next; no metadata, so a file depends
  // only on its line.
  const filters = [...characterFilters(character, rate), 'loudnorm=I=-18:LRA=7:TP=-2'].join(',')
  const common = ['-v', 'error', '-y', '-i', wav, '-af', filters, '-ac', '1', '-map_metadata', '-1', '-fflags', '+bitexact']
  execFileSync('ffmpeg', [...common, '-ar', '48000', '-c:a', 'libopus', '-b:a', '24k', '-application', 'voip', '-flags', '+bitexact', `${base}.webm`])
  execFileSync('ffmpeg', [...common, '-ar', '24000', '-c:a', 'aac', '-b:a', '32k', '-flags', '+bitexact', '-movflags', '+faststart', `${base}.m4a`])
}

/** Speaks jobs ({ lang, text, wav }) with Piper, each voice's model loaded once. */
function speakAll(jobs, dir) {
  const models = Object.fromEntries([...new Set(jobs.map((j) => j.lang))].map((lang) => [lang, model(voices.voices[lang], dir)]))
  const input = jobs.map((j) => ({ ...models[j.lang], synthesis: voices.voices[j.lang].synthesis || {}, text: pronounce(j.text, voices.voices[j.lang].say), wav: j.wav }))
  const python = option('--python', process.env.PIPER_PYTHON || 'python3')
  const run = spawnSync(python, ['-I', path.join(ROOT, 'scripts/mito_voice_tts.py')], { input: JSON.stringify(input), stdio: ['pipe', 'inherit', 'inherit'] })
  if (run.status !== 0) fail('Piper failed')
}

function modelsDir() {
  const dir = option('--models', process.env.MITO_VOICE_MODELS)
  if (!dir) fail('--models <dir> or MITO_VOICE_MODELS: where the voice models are (outside the repository)')
  mkdirSync(dir, { recursive: true })
  return dir
}

/** Two lines per language, for listening to a character before it is chosen. */
function sample() {
  const out = option('--out')
  if (!out) fail('sample needs --out <dir>')
  mkdirSync(out, { recursive: true })
  const pitch = Number(option('--pitch', NaN)), formant = Number(option('--formant', 1))
  const picks = ['mascot.welcome', 'mascot.spin']
  const langs = option('--lang') ? [option('--lang')] : Object.keys(voices.voices)
  const jobs = langs.flatMap((lang) => picks.map((key, n) => ({ lang, text: spokenText(STRINGS[lang][key][0]), wav: path.join(out, `${lang}-${n + 1}.wav`) })))
  speakAll(jobs, modelsDir())
  for (const j of jobs) {
    const character = Number.isFinite(pitch) ? { pitch, formant } : voices.voices[j.lang].character
    encode(j.wav, j.wav.replace(/\.wav$/, ''), character)
    rmSync(j.wav)
  }
  console.log(`samples in ${out}`)
}

/** The loudness envelope of a 16-bit mono WAV: one digit (0–9) per frame, scaled to its loudest frame. */
function envelope(wav) {
  const data = readFileSync(wav)
  const rate = data.readUInt32LE(24)
  let at = 12
  while (data.toString('ascii', at, at + 4) !== 'data') at += 8 + data.readUInt32LE(at + 4)
  const pcm = new Int16Array(data.buffer.slice(data.byteOffset + at + 8, data.byteOffset + at + 8 + data.readUInt32LE(at + 4)))
  const step = Math.round(rate / FRAMES_PER_SECOND)
  const rms = []
  for (let i = 0; i < pcm.length; i += step) {
    let sum = 0
    const end = Math.min(pcm.length, i + step)
    for (let j = i; j < end; j++) sum += pcm[j] * pcm[j]
    rms.push(Math.sqrt(sum / (end - i)))
  }
  const top = Math.max(...rms, 1)
  // The square root opens the mouth for quieter syllables too; below a tenth it stays shut.
  return rms.map((x) => (x / top < 0.1 ? 0 : Math.min(9, Math.round(Math.sqrt(x / top) * 9)))).join('')
}

function generate() {
  const dir = modelsDir()
  const index = readJson(path.join(VOICE, 'lines.json'), {})
  const files = filesOnDisk()
  const todo = lines.filter((l) => flag('--force') || !index[l.name] || FORMATS.some((ext) => !(files.get(l.name) || []).includes(ext)))
  const tmp = mkdtempSync(path.join(tmpdir(), 'mito-voice-'))
  try {
    if (todo.length) {
      const jobs = todo.map((l, n) => ({ lang: l.lang, text: l.spoken, wav: path.join(tmp, `${n}.wav`) }))
      speakAll(jobs, dir)
      todo.forEach((l, n) => {
        const wav = jobs[n].wav
        mkdirSync(path.join(FILES, l.lang), { recursive: true })
        encode(wav, path.join(FILES, l.name), voices.voices[l.lang].character)
        index[l.name] = { text: l.spoken, envelope: envelope(wav) }
      })
    }
    // What belongs to no line any more goes.
    const wanted = new Set(lines.map((l) => l.name))
    for (const name of Object.keys(index)) if (!wanted.has(name)) delete index[name]
    for (const [name, exts] of filesOnDisk()) if (!wanted.has(name)) for (const ext of exts) rmSync(path.join(FILES, `${name}.${ext}`))
    const sorted = Object.fromEntries(Object.keys(index).sort().map((k) => [k, index[k]]))
    writeFileSync(path.join(VOICE, 'lines.json'), `${JSON.stringify(sorted, null, 1)}\n`)
    writeFileSync(path.join(VOICE, 'CREDITS.md'), credits())
    console.log(`${todo.length} spoken, ${Object.keys(sorted).length} lines`)
  } finally {
    rmSync(tmp, { recursive: true, force: true })
  }
}

if (command === 'list') console.log(JSON.stringify(lines, null, 1))
else if (command === 'check') {
  const found = problems()
  if (found.length) fail(`${found.join('\n')}\n\n${found.length} problem(s): run node scripts/mito_voice.mjs generate (see its header)`)
  console.log(`${lines.length} lines, each with its files`)
} else if (command === 'generate') generate()
else if (command === 'sample') sample()
else fail('usage: node scripts/mito_voice.mjs list | check | generate | sample (see the header)')
