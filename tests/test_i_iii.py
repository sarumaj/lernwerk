"""The generator of "Aussagen I–III" questions (scripts/i_iii.py): its blocks pass the build's
checks, the key matches the statements, and splice keeps the ids.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import collections, pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content, i_iii  # noqa: E402

SPEC = '''#MN1
X Ein kurzer Text.
S+ Eins folgt. | Grund eins. | Fehler eins.
S- Zwei folgt nicht. | Grund zwei. | Fehler zwei.
S+ Drei folgt. | Grund drei. | Fehler drei.

#MN2
Y tag:test
Q Welche Aussagen folgen?
S- Eins. | G1. | F1.
S- Zwei. | G2. | F2.
S- Drei. | G3. | F3.
L Ein Zusatz.'''


def parsed(block):
    lines = block.split('\n')
    opts = [l[3:] if l[1] == '*' else l[2:] for l in lines if l[:1] in 'ABCDE' and l[1:2] in ('*', ' ')]
    key = next(i for i, l in enumerate(l for l in lines if l[:1] in 'ABCDE' and l[1:2] in ('*', ' ')) if l[1] == '*')
    labels = next(l[2:].split() for l in lines if l.startswith('Y '))
    return dict(id='MN1-1', labels=labels, claims=[l[2:] for l in lines if l.startswith('S ')], opts=opts, a=key, lines=lines)


class Generate(unittest.TestCase):
    def setUp(self):
        self.positions = collections.Counter({i: 0 for i in range(5)})
        self.blocks, _ = i_iii.generate(i_iii.parse(SPEC), self.positions)

    def test_blocks_pass_the_format_check_and_carry_the_labels(self):
        for block in self.blocks:
            q = parsed(block)
            self.assertEqual(build_content.check_i_iii(q), [])
            self.assertIn('source:ai-checked', q['labels'])
        self.assertIn('tag:test', parsed(self.blocks[1])['labels'])

    def test_the_key_says_which_statements_follow(self):
        self.assertEqual(parsed(self.blocks[0])['opts'][parsed(self.blocks[0])['a']], 'nur I und III')
        self.assertEqual(parsed(self.blocks[1])['opts'][parsed(self.blocks[1])['a']], 'keine der drei')

    def test_every_distractor_is_explained_and_the_solution_built(self):
        lines = parsed(self.blocks[1])['lines']
        self.assertEqual(sum(l[:2] in ('a ', 'b ', 'c ', 'd ', 'e ') for l in lines), 4)
        solution = next(l for l in lines if l.startswith('L '))
        self.assertTrue(solution.endswith('Keine der drei Aussagen ist ableitbar. Ein Zusatz.'), solution)
        self.assertEqual(sum(self.positions.values()), 2)

    def test_a_spec_without_three_statements_is_refused(self):
        with self.assertRaises(ValueError): i_iii.parse('#MN1\nS+ a | b | c')


class Splice(unittest.TestCase):
    OLD = ('#MN0\nI MN0-1\nQ alt\n\n'
           '#MN1\nI MN1-a\nY format:i-iii source:ai-checked\nQ alt a\n\n'
           '#MN1\nI MN1-b\nY format:i-iii source:ai-checked\nQ alt b\n')

    def test_only_the_named_question_changes_and_keeps_its_id(self):
        new = i_iii.splice(self.OLD, ['#MN1\nY format:i-iii source:ai-checked\nI MN1-b\nQ neu b'])
        self.assertEqual(new, self.OLD.replace('Q alt b', 'Q neu b'))

    def test_older_ai_checked_questions_stay_untouched(self):
        new = i_iii.splice(self.OLD, ['#MN1\nI MN1-a\nY format:i-iii source:ai-checked\nQ neu a'])
        self.assertIn('I MN1-b\nY format:i-iii source:ai-checked\nQ alt b', new)
        self.assertIn('#MN0\nI MN0-1\nQ alt', new)

    def test_slips_are_refused(self):
        cases = {
            'no id': '#MN1\nQ neu',
            'unknown id': '#MN1\nI MN1-x\nQ neu',
            'other key': '#MN2\nI MN1-a\nQ neu',
            'not i-iii': '#MN0\nI MN0-1\nQ neu',
        }
        for name, block in cases.items():
            with self.subTest(name), self.assertRaises(ValueError): i_iii.splice(self.OLD, [block])
        with self.assertRaises(ValueError):
            i_iii.splice(self.OLD, ['#MN1\nI MN1-a\nQ x', '#MN1\nI MN1-a\nQ y'])

    def test_gen_passes_the_id_through_for_splice(self):
        block = i_iii.generate(i_iii.parse('#MN1\nI MN1-b\n' + SPEC.split('\n', 1)[1].split('\n\n')[0]),
                               collections.Counter({i: 0 for i in range(5)}))[0][0]
        new = i_iii.splice(self.OLD, [block])
        self.assertIn('I MN1-a\nY format:i-iii source:ai-checked\nQ alt a', new)
        self.assertNotIn('Q alt b', new)
        self.assertEqual(new.count('I MN1-b'), 1)


if __name__ == '__main__':
    unittest.main()
