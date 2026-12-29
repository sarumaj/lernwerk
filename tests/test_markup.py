"""Markup in the course text: LaTeX math (KaTeX, mhchem) and Markdown, rendered at build time by
scripts/markup/render.mjs through build_content.render_markup. Needs `npm ci --prefix scripts/markup`.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content  # noqa: E402

QUESTION = '''#BZ1
I BZ1-1
Q {q}
A* richtig
B falsch eins
C falsch zwei
D falsch drei
E falsch vier
L Lösung
b weil b
c weil c
d weil d
e weil e'''


class Markup(unittest.TestCase):
    def build(self, q):
        """Reads one question with the given Q text and renders its markup; returns (question, errors)."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)/'questions/1'
        folder.mkdir(parents=True)
        (folder/'q.txt').write_text(QUESTION.format(q=q) + '\n', encoding='utf8')
        errors = []
        questions, passages = build_content.read_questions(pathlib.Path(tmp.name), {'BZ1': {}}, errors)
        build_content.render_markup(pathlib.Path(tmp.name), questions, passages, {}, errors)
        return questions[0], errors

    def test_inline_math_becomes_html_and_mathml(self):
        q, errors = self.build(r'Was ist $6{,}02 \cdot 10^{23}$?')
        self.assertEqual(errors, [])
        self.assertIn('class="katex"', q['q'])
        self.assertIn('<math', q['q'])
        self.assertIn('<mn>6,02</mn>', q['q'])

    def test_chemistry_with_mhchem(self):
        q, errors = self.build(r'$\ce{2 H2 + O2 -> 2 H2O}$')
        self.assertEqual(errors, [])
        self.assertIn('class="katex"', q['q'])

    def test_a_formula_katex_cannot_parse_fails_with_file_and_line(self):
        _, errors = self.build(r'Kaputt: $\frac{1}{$')
        self.assertTrue(any(e.startswith('questions/1/q.txt:3: KaTeX parse error') for e in errors), errors)

    def test_an_unpaired_dollar_fails_and_an_escaped_one_is_literal(self):
        _, errors = self.build('Das kostet 5 $')
        self.assertTrue(any('unpaired $' in e for e in errors), errors)
        q, errors = self.build(r'Das kostet 5 \$ und $x$')
        self.assertEqual(errors, [])
        self.assertTrue(q['q'].startswith('Das kostet 5 $ und <span class="katex">'), q['q'])

    def test_html_is_escaped_and_markdown_inline_applies(self):
        q, errors = self.build('<b>roh</b> & **fett** a < b')
        self.assertEqual(errors, [])
        self.assertEqual(q['q'], '&lt;b&gt;roh&lt;/b&gt; &amp; <strong>fett</strong> a &lt; b')

    def test_continuation_lines_make_block_markdown(self):
        q, errors = self.build('Liste:\n+ \n+ - eins\n+ - zwei\n+ \n+ ```python\n+ x = 1\n+ ```')
        self.assertEqual(errors, [])
        self.assertIn('<ul>\n<li>eins</li>\n<li>zwei</li>\n</ul>', q['q'])
        self.assertIn('<code class="language-python">', q['q'])
        self.assertIn('hljs-', q['q'])

    def test_code_stays_literal_and_escapes_count_backslashes(self):
        q, errors = self.build(r'`$HOME` und `$x$`')
        self.assertEqual(errors, [])
        self.assertEqual(q['q'], '<code>$HOME</code> und <code>$x$</code>')
        q, errors = self.build(r'\\$x$')
        self.assertEqual(errors, [])
        self.assertTrue(q['q'].startswith('\\<span class="katex">'), q['q'])

    def test_math_never_lands_in_an_attribute_and_images_are_off(self):
        q, errors = self.build('[a](https://example.org "$x$") ![b](x.png) [c](javascript:alert(1))')
        self.assertEqual(errors, [])
        self.assertIn('title="$x$"', q['q'])
        self.assertNotIn('<img', q['q'])
        self.assertNotIn('href="javascript', q['q'])

    def test_options_that_render_alike_fail(self):
        """Distinct in the source, the same on screen: an HTML entity spells out "richtig"."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)/'questions/1'
        folder.mkdir(parents=True)
        (folder/'q.txt').write_text(QUESTION.format(q='Frage').replace('B falsch eins', 'B &#114;ichtig') + '\n', encoding='utf8')
        errors = []
        questions, passages = build_content.read_questions(pathlib.Path(tmp.name), {'BZ1': {}}, errors)
        self.assertEqual(errors, [])
        build_content.render_markup(pathlib.Path(tmp.name), questions, passages, {}, errors)
        self.assertIn('BZ1-1: two options look the same once rendered', errors)

    def test_plain_text_stays_as_it_is(self):
        q, errors = self.build('Wie viel H₂O entsteht (in „mol“)?')
        self.assertEqual(errors, [])
        self.assertEqual(q['q'], 'Wie viel H₂O entsteht (in „mol“)?')


if __name__ == '__main__':
    unittest.main()
