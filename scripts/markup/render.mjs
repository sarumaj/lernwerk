// Build-time rendering of course text: a small Markdown subset (emphasis, lists, tables, fenced
// code with highlighting) to HTML, and LaTeX math (KaTeX, mhchem for \ce{}) checked here but left
// as its source in a placeholder, <span class="tex">…</span> (displayed: class="tex-display"),
// the TeX escaped as text. The app renders the placeholders with KaTeX when it shows a text
// (app/src/math.js), which keeps the bundle small (KaTeX's markup is about 50 times its source);
// the booklets get them expanded here (--expand).
//
//   node render.mjs < jobs.json > results.json   jobs: [text, …]; results: [{html} | {error}, …]
//   node render.mjs --expand < in.json > out.json  any JSON: every string's placeholders replaced
//                                                by KaTeX's HTML and MathML
//   node render.mjs --svg < svgs.json > out.json  [svg, …]: each optimised by svgo (lossless
//                                                presets: viewBox, ids, titles and descriptions kept)
//   node render.mjs --css > markup.css           KaTeX's style sheet with its fonts inlined, plus
//                                                the code highlighting colours
//
// A text with a line break is rendered as block Markdown (paragraphs, lists, tables, code); a text
// on one line as inline Markdown, so a question or an option stays one line of HTML. Math:
// $…$ inline, $$…$$ displayed; \$ is a literal dollar sign. Raw HTML in the text is escaped;
// links are checked by markdown-it (no javascript: and the like); images are off (figures come
// with their credits through the lessons' B lines).
import { readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { dirname, join } from 'node:path'
import { pathToFileURL } from 'node:url'
import katex from 'katex'
import 'katex/contrib/mhchem'
import MarkdownIt from 'markdown-it'
import { optimize } from 'svgo'
import hljs from 'highlight.js/lib/core'
import bash from 'highlight.js/lib/languages/bash'
import java from 'highlight.js/lib/languages/java'
import javascript from 'highlight.js/lib/languages/javascript'
import python from 'highlight.js/lib/languages/python'
import sql from 'highlight.js/lib/languages/sql'

for (const [name, language] of Object.entries({ bash, java, javascript, python, sql })) hljs.registerLanguage(name, language)

const md = new MarkdownIt('commonmark', {
  html: false,
  highlight: (code, lang) => (lang && hljs.getLanguage(lang) ? hljs.highlight(code, { language: lang }).value : ''),
}).enable('table').disable('image')

// Math is an inline rule of the Markdown parser, so code spans and fenced code stay literal, \$ is
// handled by Markdown's own backslash escapes and a formula never lands inside an attribute.
// $$…$$ is displayed (also across the lines of a block field), $…$ inline. A $ without its
// closing partner is an error, so a price must be written \$.
function math(state, silent) {
  const { src, pos, posMax } = state
  if (src.charCodeAt(pos) !== 0x24) return false
  const display = src.charCodeAt(pos + 1) === 0x24
  const open = display ? 2 : 1
  let end = pos + open
  for (; end < posMax; end++) {
    const c = src.charCodeAt(end)
    if (c === 0x5c) { end++; continue }                 // \x inside TeX: never a delimiter
    if (c === 0x24 && (!display || src.charCodeAt(end + 1) === 0x24)) break
    if (c === 0x0a && !display) break
  }
  if (end >= posMax || src.charCodeAt(end) !== 0x24) throw new Error('unpaired $ (write \\$ for a dollar sign)')
  const tex = src.slice(pos + open, end).trim()
  if (!tex) throw new Error('empty formula')
  if (!silent) Object.assign(state.push('math', 'math', 0), { content: tex, meta: { display } })
  state.pos = end + open
  return true
}
md.inline.ruler.after('escape', 'math', math)

/** KaTeX's options, the same in the app (app/src/math.js). */
export const KATEX = { output: 'htmlAndMathml', strict: 'ignore' }
const escape = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const unescape = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')
/** A placeholder: the class names the mode, the text is the TeX (app/src/math.js reads it so). */
export const PLACEHOLDER = /<span class="(tex|tex-display)">([^<]*)<\/span>/g

md.renderer.rules.math = (tokens, i) => {
  const { content: tex, meta: { display } } = tokens[i]
  // Rendered once here so that a formula KaTeX cannot parse fails the build.
  katex.renderToString(tex, { ...KATEX, displayMode: display, throwOnError: true })
  return `<span class="${display ? 'tex-display' : 'tex'}">${escape(tex)}</span>`
}

/** The HTML with every placeholder replaced by KaTeX's rendering (the booklets). */
export function expand(html) {
  return html.replace(PLACEHOLDER, (_, cls, tex) => katex.renderToString(unescape(tex), { ...KATEX, displayMode: cls === 'tex-display', throwOnError: true }))
}

export function render(text) {
  return text.includes('\n') ? md.render(text).trim() : md.renderInline(text)
}

// svgo's default preset, which keeps the viewBox and the titles in svgo 4, without the two of its
// steps that would drop what the page or a screen reader may use: ids (a CSS or script reference
// to one would break) and descriptions.
const SVGO = { multipass: true, plugins: [{ name: 'preset-default', params: { overrides: { cleanupIds: false, removeDesc: false } } }] }

/** An SVG figure as svgo optimises it: the same drawing in fewer bytes. */
export function svg(text) {
  return optimize(text, SVGO).data
}

// The fonts the course's formulas need; the others (calligraphic, fraktur, script, sans-serif,
// typewriter, bold italic) fall back to the system's fonts, which keeps the single-file app small.
const FONTS = ['AMS-Regular', 'Main-Bold', 'Main-Italic', 'Main-Regular', 'Math-Italic', 'Size1-Regular', 'Size2-Regular', 'Size3-Regular', 'Size4-Regular']

export function css() {
  const require = createRequire(import.meta.url)
  const dist = dirname(require.resolve('katex/dist/katex.min.css'))
  const sheet = readFileSync(join(dist, 'katex.min.css'), 'utf8').replace(/src:url\(fonts\/KaTeX_([\w-]+)\.woff2\)[^;}]*/g, (_, font) =>
    FONTS.includes(font) ? `src:url(data:font/woff2;base64,${readFileSync(join(dist, 'fonts', `KaTeX_${font}.woff2`)).toString('base64')}) format("woff2")` : 'src:local("☺")')
  const code = readFileSync(require.resolve('highlight.js/styles/github.css'), 'utf8')
  return `/* Generated by scripts/markup/render.mjs: KaTeX ${katex.version} and highlight.js, do not edit. */\n${sheet}\n${code}`
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (process.argv.includes('--css')) process.stdout.write(css())
  else if (process.argv.includes('--svg')) process.stdout.write(JSON.stringify(JSON.parse(readFileSync(0, 'utf8')).map(svg)))
  else if (process.argv.includes('--expand')) {
    process.stdout.write(JSON.stringify(JSON.parse(readFileSync(0, 'utf8'), (_, v) => (typeof v === 'string' ? expand(v) : v))))
  } else {
    const jobs = JSON.parse(readFileSync(0, 'utf8'))
    process.stdout.write(JSON.stringify(jobs.map((text) => {
      try { return { html: render(text) } } catch (err) { return { error: err.message.split('\n')[0] } }
    })))
  }
}
