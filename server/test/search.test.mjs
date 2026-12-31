// The content search (app/src/search.js): folding, stemming, matching every word, the ranking
// and the snippet, on a small made-up course.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { buildIndex, fold, plain, queryWords, search, snippet, stem, texText } from '../../app/src/search.js'

const COURSE = {
  id: 'demo',
  catalog: {
    M4: { subject: 'Mathematik', section: 'Mathematik', topic: 'Wahrscheinlichkeit, Kombinatorik, Statistik' },
    B2: { subject: 'Biologie', section: 'Genetik', topic: 'Meiose' },
  },
  lessons: {
    M4: {
      goals: ['Du kannst Anzahlen von Möglichkeiten berechnen.'], intro: 'Medizin arbeitet mit Wahrscheinlichkeiten.',
      sections: [{ title: 'Kombinatorik', points: ['Mit Reihenfolge: n! Anordnungen', 'Die <strong>Fakultät</strong> wächst schnell'] }],
      terms: [['Fakultät n!', 'Produkt aller ganzen Zahlen von 1 bis n']], example: '<p>Aus 8 Studierenden …</p>',
      remember: 'Und: multiplizieren.', pitfall: 'Oder: nicht doppelt zählen.', quiz: [['Was ist 4!?', '24']], figures: [],
    },
    B2: {
      goals: [], intro: 'Bei der Meiose entstehen vier Keimzellen.', sections: [{ title: 'Quellen der Vielfalt', points: ['Crossing-over in der Prophase I'] }],
      terms: [['Crossing-over', 'Austausch zwischen homologen Chromosomen']], remember: 'Zwei Teilungen.', pitfall: 'Nicht mit Mitose verwechseln.', quiz: [],
      figures: [{ caption: 'Ablauf der Meiose in acht Schritten.' }],
    },
  },
  questions: [
    { id: 'M4-1', cat: 'M4', q: 'Wie viele Anordnungen gibt es für fünf Bücher?', opts: ['5', '25', '120', '60', '24'], sol: 'Die Fakultät: 5! = 120.', why: ['', 'a', '', 'b', 'c'] },
    { id: 'B2-1', cat: 'B2', q: 'Wann findet das Crossing-over statt?', opts: ['Prophase I', 'Anaphase II', 'Telophase', 'Interphase', 'Mitose'], sol: 'In der Prophase I.', why: ['', '', '', '', ''] },
  ],
}

const index = buildIndex([COURSE])
const titles = (q) => search(index, q).map((r) => `${r.doc.kind}:${r.doc.title}`)

test('folding: case, umlauts written either way, ß and accents', () => {
  assert.equal(fold('Fakultät'), 'fakultaet')
  assert.equal(fold('FAKULTÄT'), fold('fakultaet'))
  assert.equal(fold('Größe'), 'groesse')
  assert.equal(fold('Café'), 'cafe')
  assert.equal(fold('Fakulta\u0308t'), 'fakultaet')               // a decomposed umlaut too
})

test('the readable text of rendered markup: tags, MathML and entities', () => {
  assert.equal(plain('<p>Die <strong>Fakultät</strong> &amp; mehr</p>'), 'Die Fakultät & mehr')
  assert.equal(plain('a <span class="katex"><math><mi>x</mi></math><span aria-hidden="true">x²</span></span> b'), 'a x² b')
  assert.equal(plain('&#39;n&#x21;&nbsp;'), "'n!")
  // A formula's placeholder (render.mjs) reads as its signs.
  assert.equal(plain('a <span class="tex">x^2 \\cdot \\pi</span> b'), 'a x 2 · π b')
  assert.equal(plain('<span class="tex-display">\\frac{1}{2} &lt; \\sqrt{3} \\&amp; \\text{m}</span>'), '1/2 < √3 & m')
  assert.equal(plain('<span class="tex">\\ce{H2O}</span>'), 'H2O')
  // Groups inside a fraction: decimal commas, text, a fraction in a fraction.
  assert.equal(texText('\\frac{0{,}4}{0{,}04}'), '0,4/0,04')
  assert.equal(texText('\\frac{\\text{m}}{\\text{s}^{2}}').replace(/\s+/g, ''), 'm/s2')
  assert.equal(texText('\\frac{\\frac{a}{b}}{c}'), 'a/b/c')
})

test('stemming takes common endings off longer words only, and keeps a stem of five letters', () => {
  assert.equal(stem('wahrscheinlichkeiten'), 'wahrscheinlich')
  assert.equal(stem('enzyme'), 'enzym')
  assert.equal(stem('meiose'), 'meios')
  assert.equal(stem('zelle'), 'zelle')
  assert.deepEqual(queryWords('Die  Meiose, die MEIOSE!'), ['die', 'meios'])
  assert.deepEqual(queryWords('a'), [])                        // one letter alone finds nothing
  assert.deepEqual(queryWords('Vitamin C'), ['vitami', 'c'])    // next to a word it counts
})

test('every query word must match, as the start of a word, in any spelling of the umlauts', () => {
  assert.deepEqual(titles('Fakultaet zahlen'), ['term:Fakultät n!'])
  assert.ok(titles('fakultät').includes('term:Fakultät n!'))
  assert.ok(titles('FAKULT').includes('question:Wie viele Anordnungen gibt es für fünf Bücher?'))
  assert.deepEqual(titles('Kombinatorik Meiose'), [])
  assert.deepEqual(titles('ultät'), [])                    // not inside a word
  assert.deepEqual(titles(''), [])
  assert.deepEqual(titles('a'), [])
  // A single letter next to a word is a whole word: "Prophase I" is not "Prophase Interphase".
  assert.deepEqual(new Set(titles('Prophase I')), new Set(['question:Wann findet das Crossing-over statt?', 'section:Quellen der Vielfalt']))
  assert.deepEqual(titles('Prophase X'), [])
})

test('ranking: a lesson title before its section, a term before the question that names it', () => {
  assert.deepEqual(titles('Kombinatorik').slice(0, 2), ['lesson:Wahrscheinlichkeit, Kombinatorik, Statistik', 'section:Kombinatorik'])
  const crossing = titles('crossing over')
  assert.equal(crossing[0], 'term:Crossing-over')
  assert.ok(crossing.includes('question:Wann findet das Crossing-over statt?'))
  assert.ok(crossing.includes('section:Quellen der Vielfalt'))
})

test('every kind is found and opens its place: lesson sections, terms, cards, figures, questions', () => {
  const ref = (q, kind) => search(index, q).find((r) => r.doc.kind === kind)?.doc.ref
  assert.deepEqual(ref('Kombinatorik', 'section'), { name: 'lesson', k: 'M4', at: 's1' })
  assert.deepEqual(ref('Produkt', 'term'), { name: 'lesson', k: 'M4', at: 't1' })
  assert.deepEqual(ref('Studierenden', 'section'), { name: 'lesson', k: 'M4', at: 'example' })
  assert.deepEqual(ref('24', 'card'), { name: 'lesson', k: 'M4', at: 'q1' })
  assert.deepEqual(ref('acht Schritten', 'figure'), { name: 'lesson', k: 'B2', at: 'f1' })
  assert.deepEqual(ref('Bücher', 'question'), { name: 'question', id: 'M4-1' })
  assert.deepEqual(ref('Telophase', 'question'), { name: 'question', id: 'B2-1' })   // an option
})

test('the snippet marks the hits around the first one in the best field and cuts at word ends', () => {
  const doc = search(index, 'Fakultät').find((r) => r.doc.kind === 'question').doc
  const parts = snippet(doc, 'fakultaet')
  assert.deepEqual(parts.filter((p) => p.hit).map((p) => p.text), ['Fakultät'])
  assert.equal(parts.map((p) => p.text).join(''), 'Die Fakultät: 5! = 120.')
  const long = { fields: [[`${'wort '.repeat(60)}Ziel ${'wort '.repeat(60)}`, 1]] }
  const cut = snippet(long, 'ziel', 80).map((p) => p.text).join('')
  assert.ok(cut.startsWith('… ') && cut.endsWith(' …') && cut.includes('Ziel') && cut.length < 100, cut)
})
