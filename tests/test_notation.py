"""The notation rule (scripts/notation_rule.py) and the figure rule (build_content.figure_shortfalls).

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content, notation_rule  # noqa: E402


def found(text):
    return notation_rule.findings(text, 'f.txt')


class Notation(unittest.TestCase):
    def test_plain_subscripts_and_superscripts_are_errors_with_file_and_line(self):
        out = found('#PM4A\n- Volumen V = (m − m_s) : ρ_W\nP Fläche in cm^2 und 10^-3 und (a+b)^2 und U_{eff}')
        self.assertEqual([e.split(': ')[0] for e in out], ['f.txt:2'] * 2 + ['f.txt:3'] * 4)
        self.assertIn("'m_s'", out[0])

    def test_math_code_and_links_are_exempt(self):
        self.assertEqual(found('- $V = (m - m_s) : \\rho_W$ und $$x^2$$ und `snake_case` und `a^b`'), [])
        self.assertEqual(found('P Quelle: https://example.org/Datei_Name.svg'), [])
        self.assertEqual(found('P ein Preis von \\$5 und $x_1$'), [])

    def test_fenced_code_is_exempt(self):
        self.assertEqual(found('P Code:\n+ ```python\n+ x_1 = y**2 ^ z_2\n+ ```\n+ danach'), [])
        self.assertEqual(len(found('P Code:\n+ ```\n+ ok_1\n+ ```\n+ aber v_0')), 1)

    def test_hidden_lines_are_fine(self):
        self.assertEqual(found('#PM4A\nI PM4A-1x2y3z\nY tag:auf_trieb\nG {"x_label": 1}\nK 2^3 ~ 8'), [])

    def test_unicode_sub_superscripts_and_roots_are_errors(self):
        out = found('- H₂O und Na⁺\nP Fläche 12 m², Wert 10⁻³ m/s², v₀, R₁, √2 und ∛8, 2ⁿ')
        self.assertEqual([e.split(': ')[0] for e in out], ['f.txt:1'] * 2 + ['f.txt:2'] * 8)
        self.assertIn("'⁻³'", out[3])
        self.assertIn('Unicode sub/superscript or root', out[0])

    def test_unicode_inside_math_or_code_is_exempt(self):
        self.assertEqual(found('P $12\\ \\text{m}^2$ und `x²` und $$\\sqrt{2}$$'), [])

    def test_number_glued_to_a_variable_is_an_error(self):
        out = found('- Ausmultiplizieren: 3 · (x + 4) = 3x + 12, Umfang 2π · r, Anteil 0,5a')
        self.assertEqual([e.split("'")[1] for e in out], ['3x', '2π', '0,5a'])
        self.assertIn('number times a variable', out[0])

    def test_words_units_and_plain_arithmetic_are_not_coefficients(self):
        self.assertEqual(found('- die 3d-Orbitale, 80S-Ribosomen, 5 m, 3 + 4 · 2 = 11, H2O, Vitamin B12, 10 %'), [])

    def test_ordinary_text_is_not_flagged(self):
        self.assertEqual(found('- Kurs-Nr. 5, „x“ und A_ allein, ^ allein, ein Gruß _hervorgehoben_'), [])


class PlainFields(unittest.TestCase):
    def test_tips_and_titles_without_math_renderer_take_no_unicode_formulas(self):
        course = {'subjects': [{'name': 'Chemie', 'tips': ['Ein Mol sind etwa 6 · 10²³ Teilchen.', 'Ganz in Worten.']}]}
        out = notation_rule.plain_findings(course, 'BM4\tBiologie\tStoffwechsel\tElektronen durch NAD⁺\nBM5\tBiologie\tS\tNAD\n')
        self.assertEqual(len(out), 2)
        self.assertTrue(out[0].startswith('course.json subjects[0].tips[0]:'), out[0])
        self.assertTrue(out[1].startswith('catalog.tsv:1:'), out[1])
        self.assertEqual(notation_rule.plain_findings({'note': 'Δ und · sind keine Formelzeichen'}, ''), [])


class Figures(unittest.TestCase):
    def test_required_subjects_fail_others_warn(self):
        catalog = {'P1': dict(subject='Physik'), 'P2': dict(subject='Physik'), 'B1': dict(subject='Biologie')}
        lessons = {'P1': dict(figures=[]), 'P2': dict(figures=[{}]), 'B1': dict(figures=[])}
        subjects = {'Physik': {'figures': 'required'}, 'Biologie': {}}
        errors, warnings = build_content.figure_shortfalls(catalog, lessons, subjects)
        self.assertEqual(errors, ['lesson P1: no figure (B line)'])
        self.assertEqual(warnings, ['lesson B1: no figure (B line)'])


if __name__ == '__main__':
    unittest.main()
