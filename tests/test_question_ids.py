"""Question ids: the build reads and checks the `I` lines, scripts/assign_ids.py adds missing ones.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import assign_ids, build_content  # noqa: E402

QUESTION = '''#{key}
{id_line}Q {text}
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
CATALOG = {'BZ1': {}, 'BZ2': {}}


def question(key, text, qid=None):
    return QUESTION.format(key=key, text=text, id_line=f'I {qid}\n' if qid else '')


class QuestionIds(unittest.TestCase):
    def course(self, *blocks):
        """A course folder with one question file holding the given blocks."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)/'questions/1'
        folder.mkdir(parents=True)
        (folder/'q.txt').write_text('\n\n'.join(blocks) + '\n', encoding='utf8')
        return pathlib.Path(tmp.name)

    def read(self, course):
        errors = []
        questions, _ = build_content.read_questions(course, CATALOG, errors)
        return questions, errors

    def test_ids_come_from_the_id_line_not_the_position(self):
        course = self.course(question('BZ1', 'zwei', 'BZ1-2'), question('BZ1', 'eins', 'BZ1-1'))
        questions, errors = self.read(course)
        self.assertEqual(errors, [])
        self.assertEqual([q['id'] for q in questions], ['BZ1-2', 'BZ1-1'])

    def test_missing_duplicate_and_malformed_ids_fail(self):
        course = self.course(question('BZ1', 'a', 'BZ1-1'), question('BZ1', 'b', 'BZ1-1'), question('BZ2', 'c'), question('BZ2', 'd', 'BZ2 x'))
        _, errors = self.read(course)
        self.assertTrue(any('BZ1-1: duplicate id' in e for e in errors), errors)
        self.assertTrue(any('question BZ2 without id' in e for e in errors), errors)
        self.assertTrue(any('id must look like' in e for e in errors), errors)

    def test_assign_adds_ids_once_and_keeps_existing_ones(self):
        course = self.course(question('BZ1', 'alt', 'BZ1-1'), question('BZ1', 'neu'), '@T1 Ein Text\nAbsatz')
        self.assertEqual(assign_ids.assign(course), 1)
        text = (course/'questions/1/q.txt').read_text(encoding='utf8')
        self.assertEqual(assign_ids.assign(course), 0)
        self.assertEqual((course/'questions/1/q.txt').read_text(encoding='utf8'), text)
        questions, errors = self.read(course)
        self.assertEqual(errors, [])
        self.assertEqual(questions[0]['id'], 'BZ1-1')
        self.assertRegex(questions[1]['id'], r'^BZ1-[0-9a-f]{6}$')
        self.assertIn('@T1 Ein Text\nAbsatz', text)

    def test_assign_leaves_the_rest_of_the_file_as_it_was(self):
        course = self.course(question('BZ1', 'alt', 'BZ1-1'), question('BZ1', 'neu'))
        path = course/'questions/1/q.txt'
        original = path.read_text(encoding='utf8').replace('\n\n', '\n  \n\n', 1)
        path.write_text(original, encoding='utf8')
        assign_ids.assign(course)
        lines = path.read_text(encoding='utf8').split('\n')
        self.assertRegex(lines.pop(lines.index('#BZ1', 1) + 1), r'^I BZ1-[0-9a-f]{6}$')
        self.assertEqual('\n'.join(lines), original)

    def test_a_file_without_new_questions_is_not_rewritten(self):
        course = self.course(question('BZ1', 'alt', 'BZ1-1') + '\n')
        path = course/'questions/1/q.txt'
        before = path.read_text(encoding='utf8')
        self.assertEqual(assign_ids.assign(course), 0)
        self.assertEqual(path.read_text(encoding='utf8'), before)

    def test_a_second_id_line_fails(self):
        course = self.course(question('BZ1', 'a', 'BZ1-1').replace('I BZ1-1', 'I BZ1-1\nI BZ1-9'))
        _, errors = self.read(course)
        self.assertTrue(any('more than one id line' in e for e in errors), errors)

if __name__ == '__main__':
    unittest.main()
