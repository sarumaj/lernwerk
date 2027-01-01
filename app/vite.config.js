import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs'
import { mkdtemp, readdir, readFile, rename, rm, writeFile } from 'node:fs/promises'
import path from 'node:path'
import { promisify } from 'node:util'
import zlib from 'node:zlib'
import { build, defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { viteSingleFile } from 'vite-plugin-singlefile'
import { changelogVersion, releaseNotes, webUrl } from './src/version.js'

/**
 * The build's identity: the version (LERNWERK_VERSION, else the newest release of CHANGELOG.md,
 * which the release bot writes in the release commit it tags), the commit (LERNWERK_COMMIT, else
 * Git's HEAD), the source repository's web address (LERNWERK_SOURCE_URL, else Git's origin) and
 * that version's release notes. The image build has no .git: CI passes the three as build
 * arguments (Dockerfile); without them the image still knows its version from the changelog.
 */
function resolveBuild(env = process.env) {
  const root = path.resolve(import.meta.dirname, '..')
  const git = (...args) => { try { return execFileSync('git', args, { cwd: root, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim() } catch { return '' } }
  const changelog = existsSync(path.join(root, 'CHANGELOG.md')) ? readFileSync(path.join(root, 'CHANGELOG.md'), 'utf8') : ''
  const version = (env.LERNWERK_VERSION || '').replace(/^v/, '') || changelogVersion(changelog) || 'dev'
  const commit = (env.LERNWERK_COMMIT || git('rev-parse', 'HEAD')).slice(0, 12)
  const source = webUrl(env.LERNWERK_SOURCE_URL || git('remote', 'get-url', 'origin'))
  return { version, commit, source, notes: releaseNotes(changelog, version) }
}

/**
 * Writes version.json next to index.html ({ version, commit }): what the server serves now, which
 * an open tab compares with the build it runs (About.jsx) to offer a reload.
 */
function versionFile(build) {
  return {
    name: 'lernwerk-version',
    writeBundle(options) {
      writeFileSync(path.join(options.dir, 'version.json'), JSON.stringify({ version: build.version, commit: build.commit }) + '\n')
    },
  }
}

/**
 * Writes csp.json next to index.html: the SHA-256 hashes of the inline scripts of the finished
 * single-file bundle. The app server sends them in its Content-Security-Policy (script-src), so
 * the inline bundle runs and no other script does.
 */
function cspHashes({ self = false } = {}) {
  return {
    name: 'lernwerk-csp-hashes',
    // After writing: vite-plugin-singlefile inlines the scripts in its own generateBundle step.
    writeBundle(options) {
      const html = readFileSync(path.join(options.dir, 'index.html'), 'utf8')
      const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).filter(Boolean)
      const script = scripts.map((s) => `'sha256-${createHash('sha256').update(s, 'utf8').digest('base64')}'`)
      // The hosted page's loader adds the app's script files: 'self' (the server serves nothing else).
      writeFileSync(path.join(options.dir, 'csp.json'), JSON.stringify({ script: self ? ["'self'", ...script] : script }) + '\n')
    },
  }
}

/**
 * Writes courses.json next to index.html: the ids of the courses the bundle was built with. The app
 * server stores progress for these (COURSES may narrow them down).
 */
function courseIds() {
  return {
    name: 'lernwerk-course-ids',
    writeBundle(options) {
      const { courses } = JSON.parse(readFileSync(path.resolve(import.meta.dirname, 'src/data.json'), 'utf8'))
      writeFileSync(path.join(options.dir, 'courses.json'), JSON.stringify({ courses: courses.map((c) => c.id) }) + '\n')
    },
  }
}

/**
 * Puts the SVG favicon into index.html as a data: URL, so the single file shows its icon when opened
 * on its own (file://); the other icons (favicon.ico, the PNGs of the manifest) come from public/.
 */
function inlineFavicon() {
  return {
    name: 'lernwerk-inline-favicon',
    transformIndexHtml(html) {
      const svg = readFileSync(path.resolve(import.meta.dirname, 'icons/favicon.svg'), 'utf8').replace(/<!--[\s\S]*?-->/g, '').replace(/\s+/g, ' ').trim()
      return html.replace('href="./favicon.svg"', `href="data:image/svg+xml,${encodeURIComponent(svg)}"`)
    },
  }
}

/**
 * The licences of the third-party code and fonts the bundle carries: written as
 * THIRD-PARTY-NOTICES.txt next to index.html and as a comment at the end of index.html, so the
 * single file keeps them when it is copied on its own. The packages are those of the module graph
 * (KaTeX's code among them) plus KaTeX and highlight.js, whose style sheet and fonts reach the
 * bundle through markup.css,
 * Vite, whose helper for loading the OIDC client on demand is part of the bundle, and Rolldown,
 * Vite's bundler, whose runtime helpers (CommonJS interop for React) are too.
 * KaTeX's fonts are under the SIL OFL 1.1 (their copyright is in the fonts' metadata), not under
 * KaTeX's MIT licence; the OFL's text is taken from Nunito's package, which ships it.
 */
function thirdPartyNotices({ comment = true } = {}) {
  const markup = path.resolve(import.meta.dirname, '../scripts/markup/node_modules')
  const read = (dir, file) => readFileSync(path.join(dir, file), 'utf8')
  const licence = (dir) => {
    const file = readdirSync(dir).find((f) => /^(licen[cs]e|copying)(\.(md|txt))?$/i.test(f))
    if (!file) throw new Error(`no licence file in ${dir}`)
    return read(dir, file).trim()
  }
  return {
    name: 'lernwerk-third-party-notices',
    enforce: 'post',
    generateBundle(_, bundle) {
      // Keyed by the package's directory: two versions of one package keep both notices.
      const dirs = new Set([path.join(markup, 'katex'), path.join(markup, 'highlight.js'), path.resolve(import.meta.dirname, 'node_modules/vite'), path.resolve(import.meta.dirname, 'node_modules/rolldown')])
      for (const id of this.getModuleIds()) {
        const m = /^(.*\/node_modules\/(?:@[^/]+\/)?[^/]+)\//.exec(id.replace(/^\0/, '').replace(/\\/g, '/'))
        if (m) dirs.add(m[1])
      }
      const notices = [...dirs].map((dir) => {
        const pkg = JSON.parse(read(dir, 'package.json'))
        return { name: pkg.name, text: `${pkg.name} ${pkg.version} (${pkg.license})\n\n${licence(dir)}\n` }
      })
      const nunito = path.resolve(import.meta.dirname, 'node_modules/@fontsource-variable/nunito')
      const ofl = licence(nunito).slice(licence(nunito).indexOf('-----'))
      if (!ofl.includes('SIL OPEN FONT LICENSE Version 1.1')) throw new Error('no OFL text in Nunito\'s licence file')
      notices.push({ name: 'katex fonts', text: `KaTeX fonts (OFL-1.1)\n\nCopyright (c) 2009-2010, Design Science, Inc. (<www.mathjax.org>)\nCopyright (c) 2014-2018 Khan Academy (<www.khanacademy.org>),\nwith Reserved Font Names KaTeX_*.\n\nThis Font Software is licensed under the SIL Open Font License, Version 1.1.\n\n${ofl}\n` })
      notices.sort((a, b) => a.name.localeCompare(b.name))
      const text = `Lernwerk includes the following third-party software and fonts.\n\n${notices.map((n) => n.text).join('\n' + '-'.repeat(72) + '\n\n')}`
      this.emitFile({ type: 'asset', fileName: 'THIRD-PARTY-NOTICES.txt', source: text })
      const html = bundle['index.html']
      if (html && comment) html.source = String(html.source).replace(/<\/html>\s*$/, `<!--\n${text.replaceAll('--', '- -')}-->\n</html>\n`)
    },
  }
}

/**
 * Moves the inlined bundle (its module script and style sheets, several MB) from the head to the
 * end of the body, behind the loading indicator (index.html), so the browser paints that while the
 * rest of the file still arrives. A module script runs after parsing wherever it stands; the CSP
 * hashes are of the scripts' text, which stays the same.
 */
function bundleAfterIndicator() {
  return {
    name: 'lernwerk-bundle-after-indicator',
    enforce: 'post',
    // After vite-plugin-singlefile's own generateBundle (order post too, listed before this one),
    // which inlines the style sheet and the script.
    generateBundle: { order: 'post', handler(_, bundle) {
      const html = bundle['index.html']
      if (!html) return
      let source = String(html.source)
      const [head] = source.split('</head>')
      const big = [...head.matchAll(/<script type="module"[^>]*>[\s\S]*?<\/script>|<style\b[^>]*>[\s\S]*?<\/style>/g)].map((m) => m[0])
        .filter((tag) => !/<style\b[^>]*>[^<]*\.boot\b/.test(tag))   // the indicator's styles (minified) stay first
      if (!big.some((tag) => tag.startsWith('<script'))) throw new Error('index.html: no inlined module script in the head to move')
      // Functions, not strings: the bundle's text holds $& and $' (replacement patterns).
      for (const tag of big) source = source.replace(tag, () => '')
      source = source.replace(/<\/body>/, () => `${big.join('\n')}</body>`)
      html.source = source
    } },
  }
}

/**
 * Writes compressed copies of the build's text files next to them: name.br (Brotli, quality 11),
 * name.zst (zstd, level 19) and name.gz (gzip, level 9). The app server (server/static.mjs) sends
 * the best one the browser accepts; compressing once here lets it use the slowest, smallest levels.
 * Only files of 1 KB and more, and a copy only where it is smaller. Not for the offline file
 * (offline.html, make offline: mode offline), which is copied on its own.
 */
function precompress() {
  const TEXT = new Set(['.html', '.js', '.css', '.json', '.svg', '.txt', '.webmanifest'])
  const { constants: c } = zlib
  const coders = [
    ['.br', promisify(zlib.brotliCompress), (size) => ({ params: { [c.BROTLI_PARAM_QUALITY]: 11, [c.BROTLI_PARAM_SIZE_HINT]: size } })],
    // Window at most 8 MB (log 23): browsers refuse zstd frames that need a larger one.
    ...(zlib.zstdCompress ? [['.zst', promisify(zlib.zstdCompress), () => ({ params: { [c.ZSTD_c_compressionLevel]: 19, [c.ZSTD_c_windowLog]: 23 } })]] : []),
    ['.gz', promisify(zlib.gzip), () => ({ level: 9 })],
  ]
  let dir
  return {
    name: 'lernwerk-precompress',
    apply: (_, { command, mode }) => command === 'build' && mode !== 'offline',
    configResolved(config) { dir = path.resolve(config.root, config.build.outDir) },
    // After every file is written, and only for a build that succeeded.
    writeBundle: { order: 'post', sequential: true, async handler() {
      const files = (await readdir(dir, { recursive: true, withFileTypes: true }))
        .filter((e) => e.isFile() && TEXT.has(path.extname(e.name)) && e.name !== 'offline.html').map((e) => path.join(e.parentPath, e.name))
      await Promise.all(files.map(async (file) => {
        const body = await readFile(file)
        if (body.length < 1024) return
        await Promise.all(coders.map(async ([suffix, compress, options]) => {
          const packed = await compress(body, options(body.length))
          if (packed.length < body.length) await writeFile(file + suffix, packed)
        }))
      }))
    } },
  }
}

/**
 * The hosted page (mode other than offline): index.html is the loading indicator and a small
 * inline loader (app/loader.js), which fetches the app's script and style sheet (content-hashed in
 * assets/, cached for good by the server) with a progress bar and then starts the app. The tags
 * Vite writes for them are taken out; the loader gets their URLs and uncompressed sizes.
 */
function loader() {
  const source = readFileSync(path.resolve(import.meta.dirname, 'loader.js'), 'utf8').replace(/^\s*\/\/.*\n/gm, '')
  return {
    name: 'lernwerk-loader',
    enforce: 'post',
    generateBundle: { order: 'post', handler(_, bundle) {
      const html = bundle['index.html']
      if (!html) return
      let page = String(html.source)
      const files = []
      const tags = /<script type="module"[^>]*\ssrc="([^"]+)"[^>]*><\/script>|<link rel="(stylesheet|modulepreload)"[^>]*\shref="([^"]+)"[^>]*>/g
      page = page.replace(tags, (_tag, script, rel, href) => {
        const url = script || href
        const item = bundle[url.replace(/^\.?\//, '')]
        if (!item) throw new Error(`index.html: ${url} is not a file of the build`)
        const size = Buffer.byteLength(item.type === 'chunk' ? item.code : item.source)
        files.push({ url, size, kind: script ? 'script' : rel === 'stylesheet' ? 'style' : 'preload' })
        return ''
      })
      // A preloaded chunk is fetched (and counted) like the others; the entry script imports it.
      for (const f of files) if (f.kind === 'preload') f.kind = 'fetch'
      if (!files.some((f) => f.kind === 'script')) throw new Error('index.html: no module script for the loader')
      const code = source.replace('__LERNWERK_FILES__', () => JSON.stringify(files))
      html.source = page.replace(/<\/body>/, () => `<script>${code}</script></body>`)
    } },
  }
}

/**
 * The offline copy of the hosted build: the single-file page (mode offline) as offline.html, which
 * the server hands out with the person's courses added (GET /api/offline) and never serves itself.
 */
function offlineCopy() {
  let dir
  return {
    name: 'lernwerk-offline-copy',
    configResolved(config) { dir = path.resolve(config.root, config.build.outDir) },
    writeBundle: { sequential: true, async handler() {
      // A folder of its own next to the build (rename stays on one file system).
      const tmp = await mkdtemp(`${dir}-offline-`)
      try {
        await build({ configFile: path.resolve(import.meta.dirname, 'vite.config.js'), mode: 'offline', logLevel: 'warn', build: { outDir: tmp, emptyOutDir: true } })
        await rename(path.join(tmp, 'index.html'), path.join(dir, 'offline.html'))
      } finally { await rm(tmp, { recursive: true, force: true }) }
    } },
  }
}

const KATEX = path.resolve(import.meta.dirname, '../scripts/markup/node_modules/katex')

// Two builds. Mode offline (make offline, and offline.html of the hosted build): one HTML file that
// runs by double-click (file://) and on any static host. Otherwise the hosted app: a small page
// with the loader, the code and styles in assets/. No module preload polyfill. KaTeX (math.js) is
// the content build's own (scripts/markup), so the formulas it checked are rendered by the same
// release as its style sheet.
// Both builds carry the version (__LERNWERK_BUILD__, version.js); only the hosted one writes
// version.json, which its tabs poll.
export default defineConfig(({ mode }) => {
  const build = resolveBuild()
  return {
    base: './',
    define: { __LERNWERK_BUILD__: JSON.stringify(build) },
    plugins: mode === 'offline'
      ? [react(), viteSingleFile(), bundleAfterIndicator(), thirdPartyNotices(), cspHashes(), courseIds(), inlineFavicon()]
      : [react(), loader(), thirdPartyNotices({ comment: false }), cspHashes({ self: true }), courseIds(), inlineFavicon(), versionFile(build), offlineCopy(), precompress()],
    resolve: { alias: [
      { find: /^katex$/, replacement: path.join(KATEX, 'dist/katex.mjs') },
      { find: /^katex\/contrib\/mhchem$/, replacement: path.join(KATEX, 'dist/contrib/mhchem.mjs') },
    ] },
    build: { outDir: '../dist/app', emptyOutDir: true, modulePreload: { polyfill: false } },
  }
})
