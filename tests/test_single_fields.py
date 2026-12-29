"""Fields that hold one text (a lesson's E, >, !, ?; a question's Q, L, K, P, Y, a–e): a second line
with the same tag fails the build with its file and line instead of replacing the first.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content  # noqa: E402

LESSON = '''#BZ1
Z Ein Ziel
E Einleitung
- eins
- zwei
- drei
> Beispiel: erstes
+ zweite Zeile des ersten Beispiels
! Merke: kurz
? Falle: kurz'''

QUESTION = '''#BZ1
I BZ1-1
Q Frage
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


class SingleFields(unittest.TestCase):
    def course(self, lessons='', questions=''):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = pathlib.Path(tmp.name)
        (root/'lessons').mkdir()
        (root/'questions/1').mkdir(parents=True)
        (root/'videos.tsv').write_text('', encoding='utf8')
        (root/'lessons/l.txt').write_text('\n' + lessons + '\n', encoding='utf8')
        (root/'questions/1/q.txt').write_text(questions + '\n', encoding='utf8')
        return root

    def lesson_errors(self, text):
        errors = []
        build_content.read_lessons(self.course(lessons=text), 'c', {'BZ1': {}}, errors)
        return errors

    def question_errors(self, text):
        errors = []
        build_content.read_questions(self.course(questions=text), {'BZ1': {}}, errors)
        return errors

    def test_a_lesson_with_one_line_per_field_passes(self):
        self.assertEqual(self.lesson_errors(LESSON), [])

    def test_a_second_key_point_fails_with_file_and_line(self):
        errors = self.lesson_errors(LESSON + '\n! Merke: noch einer')
        # The file starts with a blank line: the block's eleventh line is the file's line 12.
        self.assertIn("lessons/l.txt:12: a second '!' line in this block (only one is kept; merge them)", errors)

    def test_second_pitfall_example_and_intro_fail(self):
        for line in ('? Falle: noch eine', '> Beispiel: noch eins', 'E Noch eine Einleitung'):
            with self.subTest(line=line):
                errors = self.lesson_errors(LESSON + '\n' + line)
                self.assertTrue(any(f"a second '{line[0]}' line" in e for e in errors), errors)

    def test_continuation_lines_and_repeatable_tags_pass(self):
        text = LESSON.replace('- drei', '- drei\n- vier\nT a | b\nT c | d\nF f | g\nF h | i')
        self.assertEqual(self.lesson_errors(text), [])

    def test_a_question_with_one_line_per_field_passes(self):
        self.assertEqual(self.question_errors(QUESTION), [])

    def test_a_second_solution_or_explanation_fails_with_file_and_line(self):
        errors = self.question_errors(QUESTION.replace('L Lösung', 'L Lösung\nL andere Lösung'))
        self.assertIn("questions/1/q.txt:10: a second 'L' line in this block (only one is kept; merge them)", errors)
        errors = self.question_errors(QUESTION + '\nb noch einmal b')
        self.assertTrue(any("q.txt:14: a second 'b' line" in e for e in errors), errors)

    def test_repeatable_question_lines_pass(self):
        text = QUESTION.replace('Q Frage', 'X Absatz eins\nX Absatz zwei\nQ Frage')
        self.assertEqual(self.question_errors(text), [])


if __name__ == '__main__':
    unittest.main()
