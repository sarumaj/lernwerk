"""The answer-length cue (scripts/cue_rule.py) and an exam's formatShare check (build_content.py).

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import math, pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content, cue_rule  # noqa: E402

CATALOG = {'B1': dict(subject='Biologie'), 'C1': dict(subject='Chemie')}


def q(cat, a, longest, fmt=None, passage=None):
    """A question whose correct option (index a) is the longest one or not."""
    opts = ['kurz', 'mittel', 'etwas länger', 'noch etwas länger', 'Option']
    opts[a] = 'die bei weitem längste Option' if longest else 'x'
    out = dict(cat=cat, a=a, opts=opts)
    if fmt: out['format'] = fmt
    if passage: out['passage'] = passage
    return out


def binomial_tail(n, k, p=0.2):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


class Limit(unittest.TestCase):
    def test_the_limit_is_what_chance_still_reaches_at_five_percent(self):
        for n in (1, 5, 10, 36, 80, 200):
            k = cue_rule.limit(n)
            self.assertGreaterEqual(binomial_tail(n, k), 0.05, n)
            self.assertLess(binomial_tail(n, k + 1), 0.05, n)

    def test_large_subjects_do_not_overflow(self):
        self.assertTrue(300 < cue_rule.limit(1500) < 330)

    def test_markup_counts_as_read(self):
        self.assertEqual(cue_rule.visible_length(r'$\frac{m}{V}$'), 2)
        self.assertEqual(cue_rule.visible_length('**fett** und `x`'), 8)

    def test_a_tie_for_the_longest_option_is_no_cue(self):
        self.assertFalse(cue_rule.longest_correct(dict(a=0, opts=['abc', 'abc', 'a', 'b', 'c'])))
        self.assertTrue(cue_rule.longest_correct(dict(a=1, opts=['ab', 'abc', 'a', 'b', 'c'])))


class Ceilings(unittest.TestCase):
    def run_rule(self, questions, cues=None, ratchet=False):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d)/'targets.tsv').write_text('', encoding='utf8')
            if cues is not None: (pathlib.Path(d)/'cues.tsv').write_text('# note\nsubject\tceiling\n' + cues, encoding='utf8')
            errors = []
            rows = cue_rule.check(pathlib.Path(d), ['Biologie', 'Chemie'], CATALOG, questions, errors, ratchet)
            text = (pathlib.Path(d)/'cues.tsv').read_text(encoding='utf8') if (pathlib.Path(d)/'cues.tsv').exists() else None
            return rows, errors, text

    def biology(self, longest):
        return [q('B1', i % 5, i < longest) for i in range(20)]  # limit(20) = 7

    def test_within_chance_passes_with_an_empty_file(self):
        rows, errors, _ = self.run_rule(self.biology(7), '')
        self.assertEqual(errors, [])
        self.assertEqual(rows[0]['excess'], 0)

    def test_a_course_with_targets_must_keep_the_file(self):
        _, errors, _ = self.run_rule(self.biology(7))
        self.assertTrue(any('cues.tsv missing' in e for e in errors), errors)

    def test_above_chance_fails_without_a_ceiling(self):
        _, errors, _ = self.run_rule(self.biology(10), '')
        self.assertTrue(any('excess 3 is above its ceiling 0' in e for e in errors), errors)

    def test_a_ceiling_allows_the_old_excess_but_not_more(self):
        self.assertEqual(self.run_rule(self.biology(10), 'Biologie\t3\n')[1], [])
        _, errors, _ = self.run_rule(self.biology(11), 'Biologie\t3\n')
        self.assertTrue(any('above its ceiling 3' in e for e in errors), errors)

    def test_an_improvement_asks_for_the_ratchet_which_lowers_the_ceiling(self):
        _, errors, _ = self.run_rule(self.biology(9), 'Biologie\t3\n')
        self.assertTrue(any('lower its ceiling from 3' in e for e in errors), errors)
        _, errors, text = self.run_rule(self.biology(9), 'Biologie\t3\n', ratchet=True)
        self.assertEqual(errors, [])
        self.assertEqual(text, '# note\nsubject\tceiling\nBiologie\t2\n')

    def test_compare_fails_on_a_raised_or_new_ceiling(self):
        old = 'subject\tceiling\nBiologie\t3\n'
        self.assertEqual(cue_rule.raised(old, 'subject\tceiling\nBiologie\t2\n'), [])
        self.assertEqual(cue_rule.raised(old, 'subject\tceiling\n'), [])
        self.assertTrue(cue_rule.raised(old, 'subject\tceiling\nBiologie\t4\n'))
        self.assertTrue(cue_rule.raised(old, old + 'Chemie\t1\n'))
        self.assertTrue(cue_rule.raised('', 'subject\tceiling\nChemie\t1\n'))


class FormatShare(unittest.TestCase):
    def course(self, share, kind=None):
        exam = dict(name='B', subjects=['Biologie'], count=10, formatShare={'i-iii': share})
        if kind: exam['kind'] = kind
        return dict(exams=[exam])

    def test_enough_other_questions_pass(self):
        pool = [q('B1', 0, False, 'i-iii') for _ in range(10)] + [q('B1', 0, False) for _ in range(5)]
        self.assertEqual(build_content.check_format_shares(self.course(0.5), CATALOG, pool), [])

    def test_too_few_other_questions_fail(self):
        pool = [q('B1', 0, False, 'i-iii') for _ in range(10)] + [q('B1', 0, False) for _ in range(4)]
        errors = build_content.check_format_shares(self.course(0.5), CATALOG, pool)
        self.assertTrue(any('fills only 9 of 10' in e for e in errors), errors)

    def test_grouped_exams_count_whole_passages(self):
        pool = [q('B1', 0, False, 'i-iii', p) for p in 'ab' for _ in range(5)] + [q('B1', 0, False, None, 'c') for _ in range(5)]
        self.assertEqual(build_content.check_format_shares(self.course(0.5, 'grouped'), CATALOG, pool), [])
        errors = build_content.check_format_shares(self.course(0.4, 'grouped'), CATALOG, pool)
        self.assertTrue(any('fills only 5 of 10' in e for e in errors), errors)

    def test_grouped_exams_never_cut_a_passage(self):
        # Passages of six fill 10 with two (12 questions); the cap then counts 12: 6 capped of 12
        # is within 0.5, though over floor(0.5 x 10).
        pool = [q('B1', 0, False, 'i-iii' if i < 3 else None, p) for p in 'ab' for i in range(6)]
        self.assertEqual(build_content.check_format_shares(self.course(0.5, 'grouped'), CATALOG, pool), [])
        errors = build_content.check_format_shares(self.course(0.4, 'grouped'), CATALOG, pool)
        self.assertTrue(any('fills only 6 of 10' in e for e in errors), errors)

    def test_an_unknown_format_or_share_fails(self):
        pool = [q('B1', 0, False) for _ in range(10)]
        self.assertTrue(build_content.check_format_shares(self.course(0.5), CATALOG, pool))
        self.assertTrue(build_content.check_format_shares(self.course(1.5), CATALOG, pool + [q('B1', 0, False, 'i-iii')]))


if __name__ == '__main__':
    unittest.main()
