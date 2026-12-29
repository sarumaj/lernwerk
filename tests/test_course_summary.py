"""README.md's course counts: written by the build between marker lines, checked by `--check`.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import course_summary  # noqa: E402

COURSE = dict(
    subjects=[dict(name='Bio'), dict(name='Text'), dict(name='Fakten', generated=True), dict(name='Hinweise', generated=True)],
    exams=[dict(name='NaWi', subjects=['Bio'], count=2, minutes=10),
           dict(name='Text', subjects=['Text'], count=2, minutes=20, kind='grouped'),
           dict(name='Fakten', subjects=['Fakten'], count=4, minutes=3, kind='facts')],
    testDay=[{'exam': 'NaWi'}, {'break': 30}, {'memorize': 'Fakten'}, {'exam': 'Text'}, {'exam': 'Fakten'}],
    facts=dict(minutes=5))
CATALOG = {'B1': dict(subject='Bio'), 'T1': dict(subject='Text'), 'F1': dict(subject='Fakten'), 'H1': dict(subject='Hinweise')}
QUESTIONS = [dict(cat='B1', checked=True), dict(cat='B1'), dict(cat='T1', passage='P1'), dict(cat='T1', passage='P2')]
LESSONS = {'B1': dict(figures=[dict(svg=''), dict(src='x', link='https://commons')], video=dict(id='v')),
           'T1': dict(figures=[]), 'F1': dict(figures=[]), 'H1': dict(figures=[])}


class Summary(unittest.TestCase):
    def test_the_table_has_one_row_per_part(self):
        text = course_summary.markdown(COURSE, CATALOG, QUESTIONS, LESSONS)
        rows = [[c.strip() for c in line.split('|')[1:-1]] for line in text.splitlines()[2:6]]
        self.assertEqual(rows, [['Bio', '1', '2'], ['Text', '1', '2 (2 texts)'], ['Fakten', '1', 'generated in the app'],
                                ['Hinweise', '1', 'none']])

    def test_the_totals(self):
        text = ' '.join(course_summary.markdown(COURSE, CATALOG, QUESTIONS, LESSONS).split())
        self.assertIn('4 lessons', text)
        self.assertIn('2 figures (1 of them from Wikimedia Commons); 1 embedded videos', text)
        self.assertIn('4 questions', text)
        self.assertIn('1 carry an arithmetic check', text)
        # Exams plus the memorising phase; the break does not count.
        self.assertIn('All 3 task groups', text)
        self.assertIn('(8 questions, 38 minutes, 1 break)', text)

    def test_lines_stay_within_the_readme_width(self):
        text = course_summary.markdown(COURSE, CATALOG, QUESTIONS, LESSONS)
        self.assertTrue(all(len(l) <= 100 for l in text.splitlines() if not l.startswith('|')))


class Readme(unittest.TestCase):
    def readme(self, text):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = pathlib.Path(tmp.name)/'README.md'
        path.write_text(text, encoding='utf8')
        return path

    def test_the_block_goes_between_the_markers_and_nothing_else_changes(self):
        path = self.readme('# Title\n\n<!-- counts:c -->\nold\n<!-- /counts:c -->\n\nRest\n')
        self.assertIsNone(course_summary.update(path, {'c': 'new'}, check=False))
        self.assertEqual(path.read_text(encoding='utf8'), '# Title\n\n<!-- counts:c -->\n\nnew\n\n<!-- /counts:c -->\n\nRest\n')

    def test_check_fails_on_stale_counts_and_leaves_the_file(self):
        path = self.readme('<!-- counts:c -->\nold\n<!-- /counts:c -->\n')
        error = course_summary.update(path, {'c': 'new'}, check=True)
        self.assertIn('out of date', error)
        self.assertIn('old', path.read_text(encoding='utf8'))

    def test_check_passes_when_up_to_date(self):
        path = self.readme('<!-- counts:c -->\n\nnew\n\n<!-- /counts:c -->\n')
        self.assertIsNone(course_summary.update(path, {'c': 'new'}, check=True))

    def test_missing_markers_fail(self):
        path = self.readme('# Title\n')
        self.assertIn('has no "<!-- counts:c -->"', course_summary.update(path, {'c': 'new'}, check=True))


    def test_without_a_readme_the_build_writes_nothing(self):
        # The image's build copies only scripts/ and content/: no README.md to update there.
        path = pathlib.Path(tempfile.mkdtemp())/'README.md'
        self.assertIsNone(course_summary.update(path, {'c': 'new'}, check=False))
        self.assertFalse(path.exists())

    def test_check_needs_the_readme(self):
        path = pathlib.Path(tempfile.mkdtemp())/'README.md'
        self.assertEqual(course_summary.update(path, {'c': 'new'}, check=True), 'README.md is missing')

if __name__ == '__main__':
    unittest.main()
