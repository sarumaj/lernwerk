"""Answer formats: the build's checks of the "Aussagen I–III" format (format:i-iii, S lines).

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content  # noqa: E402

OPTIONS = ['nur I', 'nur III', 'nur I und II', 'nur II und III', 'I, II und III']


def question(labels=('format:i-iii',), claims=('eins', 'zwei', 'drei'), opts=OPTIONS):
    return dict(id='MN1-1', labels=list(labels), claims=list(claims), opts=list(opts))


class StatementsFormat(unittest.TestCase):
    def test_a_well_formed_question_passes(self):
        self.assertEqual(build_content.check_i_iii(question()), [])

    def test_needs_exactly_three_statements(self):
        errors = build_content.check_i_iii(question(claims=('eins', 'zwei')))
        self.assertTrue(any('three S lines' in e for e in errors), errors)

    def test_options_come_from_the_fixed_set_in_its_order(self):
        errors = build_content.check_i_iii(question(opts=['nur I', 'nur II', 'nur III', 'nur I und II', 'alle drei']))
        self.assertTrue(any('options must be from' in e for e in errors), errors)
        errors = build_content.check_i_iii(question(opts=list(reversed(OPTIONS))))
        self.assertTrue(any('out of order' in e for e in errors), errors)

    def test_statements_without_the_label_fail(self):
        errors = build_content.check_i_iii(question(labels=('source:ai-checked',)))
        self.assertTrue(any('without the label' in e for e in errors), errors)

    def test_other_questions_are_not_affected(self):
        self.assertEqual(build_content.check_i_iii(dict(id='MN1-2', opts=['a', 'b', 'c', 'd', 'e'])), [])


if __name__ == '__main__':
    unittest.main()
