"""The background music's rule (scripts/check_music.py): only listed tracks, both formats, CC0 or
CC BY with a source page, CREDITS.md written from tracks.json.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import json, pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import check_music  # noqa: E402

BY4 = 'https://creativecommons.org/licenses/by/4.0/'


def track(**changes):
    t = dict(id='calm', title='Calm', artist='Someone', source='Free Music Archive', url='https://example.org/calm',
             license='CC BY 4.0', licenseUrl=BY4, duration=120.5, changes='transcoded and loudness-normalised')
    t.update(changes)
    return t


def problems(tracks, names=('calm.webm', 'calm.m4a', 'tracks.json', 'CREDITS.md')):
    return check_music.problems_of(dict(tracks=tracks), set(names))


class Rule(unittest.TestCase):
    def test_this_repository_passes(self):
        self.assertEqual(check_music.main([]), 0)

    def test_a_good_track_passes(self):
        self.assertEqual(problems([track()]), [])
        self.assertEqual(problems([track(license='CC0 1.0', licenseUrl='https://creativecommons.org/publicdomain/zero/1.0/')]), [])

    def test_licences_other_than_cc0_and_cc_by_are_refused(self):
        for licence in ('CC BY-NC 4.0', 'CC BY-SA 4.0', 'CC BY-ND 4.0', 'Pixabay', None):
            self.assertTrue(any('licence' in p for p in problems([track(license=licence)])), licence)
        self.assertTrue(problems([track(licenseUrl='https://creativecommons.org/licenses/by-nc/4.0/')]))

    def test_a_sample_the_track_uses_needs_an_allowed_licence_too(self):
        sample = dict(title='S', artist='A', url='https://example.org/s', license='CC BY 3.0', licenseUrl='https://creativecommons.org/licenses/by/3.0/')
        self.assertEqual(problems([track(basedOn=[sample])]), [])
        self.assertTrue(problems([track(basedOn=[dict(sample, license='CC BY-NC 3.0')])]))

    def test_source_and_credits_are_required(self):
        for key in ('url', 'artist', 'title', 'source', 'changes'):
            self.assertTrue(problems([track(**{key: ''})]), key)
        self.assertTrue(problems([track(url='http://example.org/calm')]))

    def test_every_file_is_a_listed_track_and_every_track_has_both_files(self):
        self.assertTrue(any('not a track' in p for p in problems([track()], ['calm.webm', 'calm.m4a', 'other.webm'])))
        self.assertTrue(any('not a track' in p for p in problems([track()], ['calm.webm', 'calm.m4a', 'calm.mp3'])))
        self.assertTrue(any('calm.m4a missing' in p for p in problems([track()], ['calm.webm'])))

    def test_links_and_changes_are_checked(self):
        self.assertTrue(problems([track(artistUrl='javascript:alert(1)')]))
        self.assertEqual(problems([track(artistUrl='https://example.org/a')]), [])
        self.assertTrue(problems([track(changes='remixed')]))
        self.assertTrue(problems([track(basedOn=['not a work'])]))

    def test_the_version_is_the_files_hash(self):
        ok = check_music.problems_of(dict(tracks=[track(v=dict(webm='a1', m4a='b2'))]), {'calm.webm', 'calm.m4a'}, {'calm.webm': 'a1', 'calm.m4a': 'b2'})
        self.assertEqual(ok, [])
        stale = check_music.problems_of(dict(tracks=[track(v=dict(webm='a1', m4a='b2'))]), {'calm.webm', 'calm.m4a'}, {'calm.webm': 'a1', 'calm.m4a': 'c3'})
        self.assertTrue(any('v.m4a' in p for p in stale))

    def test_credits_name_every_track(self):
        text = check_music.credits(dict(tracks=[track(), track(id='b', title='Second', artist='Other')]))
        self.assertIn('**Calm** by Someone', text)
        self.assertIn('**Second** by Other', text)


if __name__ == '__main__':
    unittest.main()
