// Keyword search through the course contents, entirely in the browser (guests, the offline file).
// The index is built from the course data the app already holds, on the first search, so the
// bundle carries no second copy of the texts: lessons (topic, goals, introduction, sections,
// terms, example, key point, pitfall, self-test), figure captions and questions (stem, statements,
// options, solution, explanations). Matching folds case and umlauts (ä = ae, ß = ss), takes every
// query word as a prefix (with a light stemming of longer words), and needs every word (AND).
// Pure functions, tested in server/test/search.test.mjs.

/** Folds a text for matching: lower case, ä/ö/ü to ae/oe/ue, ß to ss, other accents dropped. */
export function fold(s) {
  // NFC first: an "ä" pasted as "a" plus a combining mark folds like the composed one.
  return String(s).normalize('NFC').toLowerCase()
    .replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss')
    .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
}

const WORD = /[\p{L}\p{N}]+/gu

/** The folded words of a text. */
export const words = (s) => (fold(s).match(WORD) || [])

const ENTITIES = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', '#39': "'" }

// TeX commands read as the sign they show; the others (\text, \mathrm, \ce, \left …) drop out.
const SIGNS = {
  cdot: '·', times: '×', div: '÷', pm: '±', approx: '≈', le: '≤', leq: '≤', ge: '≥', geq: '≥', ne: '≠', neq: '≠',
  to: '→', rightarrow: '→', leftarrow: '←', infty: '∞', circ: '°', degree: '°', pi: 'π', alpha: 'α', beta: 'β',
  gamma: 'γ', delta: 'δ', Delta: 'Δ', epsilon: 'ε', varepsilon: 'ε', eta: 'η', theta: 'θ', lambda: 'λ', mu: 'μ',
  nu: 'ν', rho: 'ρ', sigma: 'σ', Sigma: 'Σ', tau: 'τ', phi: 'φ', varphi: 'φ', omega: 'ω', Omega: 'Ω',
}

/** A formula's TeX as text to search and show: signs for the common commands, fractions as a/b. */
export function texText(tex) {
  // Innermost first: a group or a command's argument unwrapped, then the fraction or root around it.
  let s = tex.replace(/\{,\}/g, ',')
  for (let before = ''; before !== s;) {
    before = s
    s = s.replace(/\\(?!d?t?frac\b|sqrt\b)[a-zA-Z]+\s*\{([^{}]*)\}/g, (m, inner) => (/^\\(left|right|big)/.test(m) ? m : ` ${inner}`))
      .replace(/(?<![\\a-zA-Z}])\{([^{}]*)\}/g, '$1')
      .replace(/\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}/g, '$1/$2').replace(/\\sqrt\s*\{([^{}]*)\}/g, '√$1')
  }
  return s.replace(/\\[,;:! ]|~|\\\\/g, ' ')
    .replace(/\\([a-zA-Z]+)/g, (_, name) => SIGNS[name] ?? ' ').replace(/(?<!\\)[{}]/g, '').replace(/(?<!\\)[\^_&]/g, ' ')
    .replace(/\\([%$#&{}_])/g, '$1')
}

/**
 * The readable text of the rendered markup of the content (rendered at build time): a formula's
 * placeholder (scripts/markup/render.mjs) as texText, MathML of a formula rendered already dropped
 * (KaTeX keeps a visible copy of each formula next to it), tags become spaces.
 */
export function plain(html) {
  return String(html || '')
    // Unescaped for texText, escaped again for the steps below, which take tags out.
    .replace(/<span class="tex(?:-display)?">([^<]*)<\/span>/g, (_, tex) => ` ${texText(tex.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'))
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')} `)
    .replace(/<math[\s\S]*?<\/math>/g, '').replace(/<(svg|style|script)[\s\S]*?<\/\1>/g, '')
    .replace(/<[^>]*>/g, ' ')
    .replace(/&(#\d+|#x[\da-f]+|\w+);/gi, (m, e) => (e[0] === '#' ? String.fromCodePoint(e[1] === 'x' || e[1] === 'X' ? parseInt(e.slice(2), 16) : Number(e.slice(1))) : ENTITIES[e] ?? m))
    .replace(/\s+/g, ' ').trim().normalize('NFC')
}

// Common endings that a query word loses before it is matched as a prefix (German and English),
// so "Wahrscheinlichkeiten" finds "Wahrscheinlichkeit" and "enzymes" finds "Enzym".
const ENDINGS = ['ungen', 'heiten', 'keiten', 'en', 'er', 'es', 'em', 'e', 'n', 's']

/** The prefix a folded query word matches: short words as they are, longer ones without an ending. */
export function stem(word) {
  if (word.length < 6) return word
  for (const end of ENDINGS) if (word.endsWith(end) && word.length - end.length >= 5) return word.slice(0, -end.length)
  return word
}

/**
 * The words of a query, folded and stemmed, without repeats. A word of one letter or digit
 * ("Vitamin C") counts only next to longer words, and then as a whole word, not as a prefix.
 */
export function queryWords(q) {
  const all = words(q)
  return all.some((w) => w.length > 1) ? [...new Set(all.map(stem))] : []
}

/** Whether a folded word (from the text) matches a query word: a prefix, or the letter itself. */
const matchesWord = (word, q) => (q.length === 1 ? word === q : word.startsWith(q))
/** What a field's folded words (between spaces) must contain for a query word. */
const needle = (q) => (q.length === 1 ? ` ${q} ` : ` ${q}`)

/** The kinds of documents, in the order of their groups in the results. */
export const KINDS = ['lesson', 'term', 'section', 'card', 'figure', 'question']

/**
 * Builds the index of the given courses. A document is one findable place:
 *   { course, kind, ref, title, context, fields: [[text, weight], …], folded: [" word word ", …], all }
 * ref is the route that opens it: { name: 'lesson', k, at } or { name: 'question', id }; folded
 * holds each field's folded words between spaces, so a prefix is found with includes(' ' + prefix),
 * and all the fields together for a first check.
 * A scan of every document per query word takes a few milliseconds for a course and needs no
 * vocabulary, which would cost more time to build than the search ever takes.
 */
export function buildIndex(courses) {
  const docs = []
  const add = (doc) => {
    const fields = doc.fields.map(([text, w]) => [plain(text), w]).filter(([text]) => text)
    const folded = fields.map(([text]) => ` ${words(text).join(' ')} `)
    docs.push({ ...doc, fields, folded, all: folded.join('') })
  }
  for (const c of courses) {
    const cat = c.catalog || {}
    for (const [k, lesson] of Object.entries(c.lessons || {})) {
      const entry = cat[k]
      if (!entry) continue
      add({ course: c.id, kind: 'lesson', ref: { name: 'lesson', k }, title: entry.topic, context: `${entry.subject} · ${entry.section}`,
        fields: [[entry.topic, 8], [entry.section, 2], ...(lesson.goals || []).map((g) => [g, 2]), [lesson.intro, 1]] })
      ;(lesson.sections || []).forEach((s, n) => add({ course: c.id, kind: 'section', ref: { name: 'lesson', k, at: `s${n + 1}` },
        title: plain(s.title), context: entry.topic, fields: [[s.title, 4], ...s.points.map((p) => [p, 1])] }))
      ;(lesson.terms || []).forEach(([term, text], n) => add({ course: c.id, kind: 'term', ref: { name: 'lesson', k, at: `t${n + 1}` },
        title: plain(term), context: entry.topic, fields: [[term, 6], [text, 1]] }))
      for (const at of ['example', 'remember', 'pitfall']) {
        if (lesson[at]) add({ course: c.id, kind: 'section', ref: { name: 'lesson', k, at }, title: at, context: entry.topic, fields: [[lesson[at], 1]] })
      }
      ;(lesson.exercises || []).forEach(([task, hint, solution], n) => add({ course: c.id, kind: 'card', ref: { name: 'lesson', k, at: `e${n + 1}` },
        title: plain(task), context: entry.topic, fields: [[task, 2], [hint, 1], [solution, 1]] }))
      ;(lesson.quiz || []).forEach(([q, a], n) => add({ course: c.id, kind: 'card', ref: { name: 'lesson', k, at: `q${n + 1}` },
        title: plain(q), context: entry.topic, fields: [[q, 2], [a, 1]] }))
      ;(lesson.figures || []).forEach((f, n) => add({ course: c.id, kind: 'figure', ref: { name: 'lesson', k, at: `f${n + 1}` },
        title: plain(f.caption), context: entry.topic, fields: [[f.caption, 2]] }))
    }
    for (const q of c.questions || []) {
      const entry = cat[q.cat]
      add({ course: c.id, kind: 'question', ref: { name: 'question', id: q.id }, title: plain(q.q), context: entry ? `${entry.subject} · ${entry.topic}` : '',
        fields: [[q.q, 3], ...(q.stem || []).map((p) => [p, 2]), ...(q.claims || []).map((s) => [s, 2]), ...q.opts.map((o) => [o, 2]), [q.sol, 1], ...(q.why || []).map((w) => [w, 1])] })
    }
  }
  return { docs }
}

/** How well a document holds a query word: the best weight of a field with it, doubled for a whole word. */
function hold(doc, q) {
  let best = 0
  const find = needle(q)
  doc.folded.forEach((f, n) => {
    let at = f.indexOf(find)
    if (at < 0) return
    const w = doc.fields[n][1]
    let s = w
    // A whole word, or one that is the query word plus an ending (stem), counts double.
    for (; at >= 0 && s === w; at = f.indexOf(find, at + 1)) {
      const end = f.indexOf(' ', at + 1)
      if (stem(f.slice(at + 1, end)) === q || end === at + 1 + q.length) s = w * 2
    }
    if (s > best) best = s
  })
  return best
}

/**
 * Searches the index: documents holding every query word (as a prefix of one of their words).
 * Score: the sum over the query words of hold(); ties by kind, then title. Best first, every hit
 * (the page shows a part of each group; the counts are those of all hits).
 */
export function search(index, query) {
  const qs = queryWords(query)
  if (!qs.length) return []
  const out = []
  for (const doc of index.docs) {
    let score = 0
    if (!qs.every((q) => doc.all.includes(needle(q)))) continue
    for (const q of qs) score += hold(doc, q)
    if (score) out.push({ doc, score })
  }
  return out.sort((a, b) => b.score - a.score || KINDS.indexOf(a.doc.kind) - KINDS.indexOf(b.doc.kind) || a.doc.title.localeCompare(b.doc.title))
}

/**
 * A snippet of a document around its first hit: [{ text, hit }] parts, at most about `size`
 * characters, with "…" where it was cut. The field with the best hit is used.
 */
export function snippet(doc, query, size = 160) {
  const qs = queryWords(query)
  const matches = (word) => { const f = fold(word); return qs.some((q) => matchesWord(f, q)) }
  let best = null
  for (const [text, w] of doc.fields) {
    let first = null
    for (const m of text.matchAll(WORD)) if (matches(m[0])) { first = m; break }
    if (first && (!best || w > best.w)) best = { text, w, at: first.index }
  }
  const text = best ? best.text : doc.fields[0]?.[0] || ''
  const at = best ? best.at : 0
  let from = Math.max(0, at - Math.floor(size / 3))
  if (from > 0) { const space = text.indexOf(' ', from); if (space >= 0 && space < at) from = space + 1 }
  let to = Math.min(text.length, from + size)
  if (to < text.length) { const space = text.lastIndexOf(' ', to); if (space > at) to = space }
  const part = text.slice(from, to), parts = []
  let last = 0
  for (const m of part.matchAll(WORD)) {
    if (!matches(m[0])) continue
    if (m.index > last) parts.push({ text: part.slice(last, m.index), hit: false })
    parts.push({ text: m[0], hit: true })
    last = m.index + m[0].length
  }
  if (last < part.length) parts.push({ text: part.slice(last), hit: false })
  if (from > 0) parts.unshift({ text: '… ', hit: false })
  if (to < text.length) parts.push({ text: ' …', hit: false })
  return parts
}
