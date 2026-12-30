"""The lesson parts that teach in connected text and practice: P paragraphs inside a section (shown
as prose between its bullets) and U exercises (task | hint | worked solution).

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content  # noqa: E402

HEAD = '''#BZ1
Z Ein Ziel
E Einleitung
= Abschnitt
'''
TAIL = '''
! Merke: kurz
? Falle: kurz'''


class LessonParts(unittest.TestCase):
    def read(self, body):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = pathlib.Path(tmp.name)
        (root/'lessons').mkdir()
        (root/'videos.tsv').write_text('', encoding='utf8')
        (root/'lessons/l.txt').write_text('\n' + HEAD + body + TAIL + '\n', encoding='utf8')
        errors = []
        lessons, *_ = build_content.read_lessons(root, 'c', {'BZ1': {}}, errors)
        return lessons.get('BZ1'), errors

    def test_paragraphs_keep_their_place_between_the_bullets(self):
        lesson, errors = self.read('P Erst ein Absatz.\n- eins\n- zwei\nP Dann noch einer.\n- drei')
        self.assertEqual(errors, [])
        section = lesson['sections'][0]
        self.assertEqual(section['points'], ['Erst ein Absatz.', 'eins', 'zwei', 'Dann noch einer.', 'drei'])
        self.assertEqual(section['prose'], [0, 3])

    def test_a_paragraph_continues_over_several_lines(self):
        lesson, errors = self.read('P Erste Zeile\n+ zweite Zeile\n- eins\n- zwei')
        self.assertEqual(errors, [])
        self.assertEqual(lesson['sections'][0]['points'][0], 'Erste Zeile' + build_content.LINE_BREAK + 'zweite Zeile')

    def test_paragraphs_count_towards_a_complete_lesson(self):
        _, errors = self.read('P Absatz eins.\nP Absatz zwei.\n- eins')
        self.assertEqual(errors, [])

    def test_an_exercise_has_task_hint_and_solution(self):
        lesson, errors = self.read('- eins\n- zwei\n- drei\nU Wie viel ist 2 · 3? | Dreimal die Zwei. | 6, denn 2 + 2 + 2 = 6.')
        self.assertEqual(errors, [])
        self.assertEqual(lesson['exercises'], [['Wie viel ist 2 · 3?', 'Dreimal die Zwei.', '6, denn 2 + 2 + 2 = 6.']])

    def test_a_solution_may_hold_a_table(self):
        lesson, errors = self.read('- eins\n- zwei\n- drei\nU Aufgabe | Tipp | So:\n+ | a | b |\n+ |---|---|\n+ | 1 | 2 |')
        self.assertEqual(errors, [])
        self.assertIn('| a | b |', lesson['exercises'][0][2])

    def test_an_exercise_without_a_hint_fails(self):
        _, errors = self.read('- eins\n- zwei\n- drei\nU Aufgabe | Lösung')
        self.assertTrue(any('needs task | hint | solution' in e for e in errors), errors)

    def test_an_exercise_with_an_empty_part_fails(self):
        _, errors = self.read('- eins\n- zwei\n- drei\nU Aufgabe |  | Lösung')
        self.assertTrue(any('needs task | hint | solution' in e for e in errors), errors)


if __name__ == '__main__':
    unittest.main()
