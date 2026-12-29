"""The coverage rule (scripts/coverage_rule.py): targets.tsv against a course's catalog and questions.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import contextlib, io, pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content, coverage_rule  # noqa: E402

HEADER = 'id\tgroup\ttopic\tsource\tpage\tconf\tkeys\tfloor\tmin\tform'
SOURCES = 'id\tconf\turl\ttitle\nP1\tO\thttps://example.org/p1.pdf\tOfficial\nS1\tS\thttps://example.org/s1\tSecondary\nX1\tS\t-\tNo URL'
CATALOG = {'BZ1': {'subject': 'Biologie'}, 'BZ2': {'subject': 'Biologie'}, 'MN1': {'subject': 'MedNat'}}
LESSONS = {'BZ1': {}, 'BZ2': {}, 'MN1': {}}
FACTS = {'name': 'Fakten', 'subjects': [], 'count': 20, 'kind': 'facts'}
COURSE = {'exams': [FACTS], 'facts': {'minutes': 6, 'shuffle': False}, 'testDay': [{'exam': 'Bio'}, {'memorize': 'Fakten'}]}
# The Bio exam's pool (BZ1, BZ2: 2 questions) is under four test days.
SMALL_POOL = dict(COURSE, exams=[{'name': 'Bio', 'subjects': ['Biologie'], 'count': 1}, FACTS])
POOL_ERROR = 'exam Bio: pool 2 is under 4 test days (4)'


def row(tid='T1', keys='BZ*,MN1', floor=3, minimum=3, form='', conf='O', source='P1', group='1'):
    return '\t'.join([tid, group, 'Thema', source, 'S. 1', conf, keys, str(floor), str(minimum), form])


QUESTIONS = [dict(id='BZ1-1', cat='BZ1', labels=['tag:keimzellen'], chart='bar'),
             dict(id='BZ2-1', cat='BZ2', stem=['eins zwei drei vier']),
             dict(id='MN1-1', cat='MN1', passage='T1')]
PASSAGES = {'T1': {'title': 'Text', 'text': ['a b c', 'd e']}}


class CoverageRule(unittest.TestCase):
    def run_rule(self, *rows, raise_floors=False, lessons=LESSONS, questions=QUESTIONS, course=COURSE):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)
        (folder/'targets.tsv').write_text('# comment\n' + HEADER + '\n' + '\n'.join(rows) + '\n', encoding='utf8')
        (folder/'sources.tsv').write_text(SOURCES + '\n', encoding='utf8')
        errors = []
        with contextlib.redirect_stdout(io.StringIO()):
            targets, pools = coverage_rule.check(folder, course, CATALOG, lessons, questions, PASSAGES, errors, raise_floors)
        return targets, pools, errors, folder

    def test_a_complete_table_passes(self):
        targets, _, errors, _ = self.run_rule(row())
        self.assertEqual(errors, [])
        self.assertEqual(targets[0]['keys'], ['BZ1', 'BZ2', 'MN1'])
        self.assertEqual(targets[0]['count'], 3)

    def test_a_course_without_targets_is_not_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(coverage_rule.check(pathlib.Path(tmp), COURSE, CATALOG, LESSONS, QUESTIONS, PASSAGES, []), (None, []))

    def test_a_key_no_target_names_fails(self):
        *_, errors, _ = self.run_rule(row(keys='BZ*', floor=2))
        self.assertIn('MN1: no target in targets.tsv names it', errors)

    def test_a_pattern_without_a_catalog_key_fails(self):
        *_, errors, _ = self.run_rule(row(), row('T2', keys='QF*', floor=0))
        self.assertIn('target T2: key QF* matches no catalog key', errors)

    def test_a_key_without_a_lesson_fails(self):
        *_, errors, _ = self.run_rule(row(), lessons={'BZ1': {}, 'BZ2': {}})
        self.assertIn('target T1: MN1 has no lesson', errors)

    def test_a_count_below_the_floor_fails(self):
        *_, errors, _ = self.run_rule(row(floor=4))
        self.assertIn('target T1: 3 questions, below its floor 4', errors)

    def test_a_count_above_the_floor_asks_for_the_ratchet(self):
        *_, errors, _ = self.run_rule(row(floor=2))
        self.assertTrue(any('raise its floor from 2' in e for e in errors), errors)

    def test_the_ratchet_raises_floors(self):
        _, _, errors, folder = self.run_rule(row(floor=1), row('T2', keys='BZ1', floor=1, form='tag:keimzellen'), raise_floors=True)
        text = (folder/'targets.tsv').read_text(encoding='utf8')
        self.assertEqual(errors, [])
        self.assertEqual(text, '# comment\n' + HEADER + '\n' + row(floor=3) + '\n' + row('T2', keys='BZ1', floor=1, form='tag:keimzellen') + '\n')

    def test_the_ratchet_writes_nothing_while_the_content_has_errors(self):
        for rows in ([row(floor=1), row('T2', keys='BZ1', floor=5)], [row(floor=1), row('T2', keys='QF*', floor=0)]):
            *_, errors, folder = self.run_rule(*rows, raise_floors=True)
            self.assertTrue(errors)
            self.assertIn(row(floor=1), (folder/'targets.tsv').read_text(encoding='utf8'))

    def test_a_lowered_or_dropped_floor_is_reported(self):
        old = HEADER + '\n' + row(floor=3) + '\n' + row('T2', floor=2) + '\n' + row('T3', floor=1)
        new = '# moved\n' + HEADER + '\n' + row('T2', floor=1) + '\n' + row(floor=4) + '\n' + row('T3', floor=1)
        self.assertEqual(coverage_rule.floor_drops(old, new), ['T2: floor 2 lowered to 1'])
        self.assertEqual(coverage_rule.floor_drops(old, HEADER + '\n' + row(floor=3) + '\n' + row('T2', floor=2)), ['T3: dropped'])

    def test_forms_filter_the_counted_questions(self):
        rows = [row(), row('L', keys='BZ*', floor=1, form='tag:keimzellen'), row('F', floor=0, form='format:i-iii'),
                row('C', floor=1, form='chart:any'), row('B', floor=1, form='chart:bar'), row('N', floor=0, form='chart:line'),
                row('W', floor=2, form='words:4'), row('W5', floor=1, form='words:5'), row('WR', floor=1, form='words:1-4'),
                row('S', keys='BZ1', floor=1, form='setting:facts.minutes=6'), row('S2', keys='BZ1', floor=0, form='setting:facts.cases=20'),
                row('S3', keys='BZ1', floor=1, form='setting:testDay.1.memorize=Fakten'), row('S4', keys='BZ1', floor=0, form='setting:testDay.7.exam=Bio'),
                row('S5', keys='BZ1', floor=0, form='setting:facts.missing=None'), row('S6', keys='BZ1', floor=1, form='setting:facts.shuffle=false'),
                row('S7', keys='BZ1', floor=0, form='setting:facts.minutes=6.5')]
        targets, _, errors, _ = self.run_rule(*rows)
        self.assertEqual(errors, [])
        self.assertEqual({t['id']: t['count'] for t in targets},
                         dict(T1=3, L=1, F=0, C=1, B=1, N=0, W=2, W5=1, WR=1, S=1, S2=0, S3=1, S4=0, S5=0, S6=1, S7=0))

    def test_an_unknown_form_fails(self):
        *_, errors, _ = self.run_rule(row(), row('T2', floor=0, form='colour:red'), row('T3', floor=0, form='words:x'))
        self.assertIn("target T2: unknown form 'colour:red'", errors)
        self.assertIn("target T3: unknown form 'words:x'", errors)

    def test_a_duplicate_source_fails(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = pathlib.Path(tmp.name)/'sources.tsv'
        path.write_text(SOURCES + '\nP1\tS\t-\tAgain\n', encoding='utf8')
        errors = []
        self.assertEqual(coverage_rule.read_sources(path, errors)['P1']['conf'], 'O')
        self.assertEqual(errors, ["source 'P1': missing or duplicate id"])

    def test_a_graphic_type_the_renderer_lacks_fails(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name)/'questions/1'
        folder.mkdir(parents=True)
        block = '#BZ1\nI BZ1-1\nY tag:x format:y-z\nG {"t":"pie","x":[1],"s":{"a":[1]}}\nQ q\nA* a\nB b\nC c\nD d\nE e\nL l\nb 1\nc 2\nd 3\ne 4\n'
        (folder/'q.txt').write_text(block + '\n' + block.replace('BZ1-1', 'BZ1-2').replace('tag:x', 'colour:red').replace('pie', 'bar'), encoding='utf8')
        errors = []
        questions, _ = build_content.read_questions(pathlib.Path(tmp.name), CATALOG, errors)
        self.assertTrue(any(e.startswith('BZ1-1: graphic:') and 'pie' in e for e in errors), errors)
        self.assertIn("BZ1-2: label 'colour:red' is not format:<x>, tag:<x> or source:<x>", errors)
        self.assertEqual((questions[0]['labels'], questions[1]['chart']), (['tag:x', 'format:y-z'], 'bar'))

    def test_an_official_target_needs_an_official_source_with_url(self):
        *_, errors, _ = self.run_rule(row(), row('T2', floor=3, source='S1'), row('T3', floor=3, conf='S', source='X1'),
                                      row('T4', floor=3, conf='S', source='-'), row('T5', floor=3, conf='A', source='-'), row('T6', floor=3, source='P9'))
        self.assertIn('target T2: an official target needs an official source with a URL', errors)
        self.assertIn('target T4: only an assumption (A) may have no source', errors)
        self.assertIn("target T6: source 'P9' not in sources.tsv", errors)
        self.assertFalse([e for e in errors if e.startswith(('target T3', 'target T5'))], errors)

    def test_malformed_rows_fail(self):
        *_, errors, _ = self.run_rule(row(), row(), row('T2', floor='x'), row('T3', group='9', floor=3))
        self.assertIn("target 'T1': missing or duplicate id", errors)
        self.assertIn('target T2: floor and min must be whole numbers', errors)
        self.assertIn("target T3: group '9' is not 1-8 or -", errors)

    def test_a_pool_under_four_test_days_fails(self):
        _, pools, errors, _ = self.run_rule(row(), course=SMALL_POOL)
        self.assertEqual(pools, [dict(name='Bio', count=1, pool=2)])
        self.assertEqual(errors, [POOL_ERROR])

    def test_the_ratchet_writes_nothing_while_a_pool_is_too_small(self):
        _, _, errors, folder = self.run_rule(row(floor=1), raise_floors=True, course=SMALL_POOL)
        self.assertIn(POOL_ERROR, errors)
        self.assertIn(row(floor=1), (folder/'targets.tsv').read_text(encoding='utf8'))

    def test_the_report_shows_the_gap_per_target(self):
        targets, pools, _, _ = self.run_rule(row(minimum=5), row('T2', keys='BZ1', floor=1, minimum=1))
        text = coverage_rule.report({'title': 'Kurs'}, targets, pools)
        self.assertIn('2 targets: 1 OK, 1 thin, 0 without a question.\nSum of the gaps: 2 (one question can close the gap of several targets).', text)
        line = next(l for l in text.splitlines() if l.startswith('| T1 '))
        self.assertEqual([c.strip() for c in line.split('|')[6:11]], ['3', '3', '5', '2', 'THIN'])
        widths = {len(l) for l in text.split('### Targets')[1].splitlines() if l.startswith('|')}
        self.assertEqual(len(widths), 1, 'table pipes line up')


if __name__ == '__main__':
    unittest.main()
