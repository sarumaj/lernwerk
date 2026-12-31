// The course's formulas, rendered with KaTeX when a text is shown. The content build
// (scripts/markup/render.mjs) checks every formula and leaves it as a placeholder holding its TeX,
// <span class="tex">…</span> or, displayed, <span class="tex-display">…</span>; withMath replaces
// them by KaTeX's HTML and MathML. Texts without placeholders (a protected course packed before)
// pass through unchanged. KaTeX's style sheet and fonts come with markup.css.
import katex from 'katex'
import 'katex/contrib/mhchem'

// As render.mjs has them (KATEX, PLACEHOLDER): the same options give the same markup.
const OPTIONS = { output: 'htmlAndMathml', strict: 'ignore', throwOnError: false }
const PLACEHOLDER = /<span class="(tex|tex-display)">([^<]*)<\/span>/g
const unescape = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')

// Rendered formulas by their placeholder, so a text shown again costs a lookup. Bounded: a learner
// going through the whole course would otherwise keep every formula's markup.
const cache = new Map()
const LIMIT = 5000

function formula(placeholder, cls, tex) {
  let html = cache.get(placeholder)
  if (html === undefined) {
    html = katex.renderToString(unescape(tex), { ...OPTIONS, displayMode: cls === 'tex-display' })
    if (cache.size >= LIMIT) cache.clear()
    cache.set(placeholder, html)
  }
  return html
}

/** The HTML of a text field with its formulas rendered. */
export function withMath(html) {
  return html && html.includes('<span class="tex') ? html.replace(PLACEHOLDER, formula) : html
}
