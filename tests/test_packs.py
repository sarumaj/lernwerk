"""Protected courses kept out of the public (scripts/check_packs.py) and a course's visibility
(build_content.py). No key is needed for either.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import io, json, pathlib, sys, tarfile, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content, check_packs  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
CANARY = '0123456789abcdef0123456789abcdef'


def repo(tmp, visibility='public', packs=None, recipients='', pack_bytes=b'age-encryption.org/v1\n-> X25519 x\n'):
    """A small repository: one course, and packs named in content/packs/index.json."""
    root = pathlib.Path(tmp)
    (root/'content/courses/a').mkdir(parents=True)
    (root/'content/courses/a/course.json').write_text(json.dumps(dict(id='a', visibility=visibility)), encoding='utf8')
    (root/'content/packs').mkdir()
    listed = packs if packs is not None else [dict(id='kurs-b', visibility='signed-in', canary=CANARY)]
    (root/'content/packs/index.json').write_text(json.dumps(dict(courses=listed)), encoding='utf8')
    (root/'content/packs/recipients.txt').write_text(recipients, encoding='utf8')
    for c in listed: (root/f'content/packs/{c["id"]}.age').write_bytes(pack_bytes)
    return root


class Repository(unittest.TestCase):
    def test_this_repository_passes(self):
        self.assertEqual(check_packs.check_repo(), [])

    def test_a_clean_repository_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(check_packs.check_repo(repo(tmp), tracked=['content/courses/a/course.json']), [])

    def test_a_protected_course_in_the_courses_is_refused(self):
        for visibility in ('signed-in', dict(groups=['x']), None):
            with tempfile.TemporaryDirectory() as tmp:
                self.assertIn('public courses only', '\n'.join(check_packs.check_repo(repo(tmp, visibility), tracked=[])))

    def test_tracked_plaintext_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIn('never committed', '\n'.join(check_packs.check_repo(repo(tmp), tracked=['private/courses/b/course.json'])))

    def test_a_pack_must_be_ciphertext_and_listed(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIn('not age ciphertext', '\n'.join(check_packs.check_repo(repo(tmp, pack_bytes=b'{"lernwerkPack": 1}'), tracked=[])))
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(tmp)
            (root/'content/packs/other.age').write_bytes(b'age-encryption.org/v1\n')
            (root/'content/packs/notes.txt').write_text('x', encoding='utf8')
            errors = '\n'.join(check_packs.check_repo(root, tracked=[]))
            self.assertIn('other.age: not in index.json', errors)
            self.assertIn('notes.txt: only packs', errors)

    def test_the_test_key_is_never_a_recipient(self):
        test = check_packs.recipients(ROOT/'e2e/fixtures/packs/recipients.txt')[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(tmp, recipients=f'# owner\n{test}\n')
            (root/'e2e/fixtures/packs').mkdir(parents=True)
            (root/'e2e/fixtures/packs/recipients.txt').write_text(test + '\n', encoding='utf8')
            self.assertIn('the test key is a recipient', '\n'.join(check_packs.check_repo(root, tracked=[])))


class Scan(unittest.TestCase):
    def test_the_canaries_include_the_test_course(self):
        self.assertTrue(check_packs.canaries())

    def test_a_canary_or_a_decrypted_pack_is_found(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp)
            (d/'app').mkdir()
            (d/'app/index.html').write_text('<html>public only</html>', encoding='utf8')
            self.assertEqual(check_packs.scan([d], [CANARY.encode()]), [])
            (d/'app/sheet.pdf').write_bytes(b'%PDF ' + CANARY.encode())
            (d/'pack.json').write_text('{"lernwerkPack":1,"id":"x"}', encoding='utf8')
            found = '\n'.join(check_packs.scan([d], [CANARY.encode()]))
            self.assertIn('sheet.pdf: holds the canary', found)
            self.assertIn('pack.json: holds a decrypted course pack', found)

    def test_an_image_is_scanned_as_a_tar_stream(self):
        stream = io.BytesIO()
        with tarfile.open(fileobj=stream, mode='w') as tar:
            for name, data in (('srv/ok.txt', b'fine'), ('srv/leak.json', CANARY.encode())):
                info = tarfile.TarInfo(name); info.size = len(data); tar.addfile(info, io.BytesIO(data))
        stream.seek(0)
        self.assertEqual(check_packs.scan_tar(stream, [CANARY.encode()]), ['srv/leak.json: holds the canary of a protected course'])


class Visibility(unittest.TestCase):
    def test_what_a_course_may_say(self):
        for v in ('public', 'signed-in', dict(groups=['kurs-b', 'a.b_c'])):
            self.assertEqual(build_content.visibility_errors(v), [], v)
        for v in (None, 'private', dict(groups=[]), dict(groups=['a b']), dict(groups=['a'], x=1), ['a']):
            self.assertTrue(build_content.visibility_errors(v), v)

    def test_the_test_course_holds_no_canary_in_the_clear(self):
        # The canary is added when packing; the source in the repository is public test text.
        canaries = check_packs.canaries()
        for f in (ROOT/'e2e/fixtures/course-src').rglob('*'):
            if f.is_file(): self.assertFalse(any(c in f.read_bytes() for c in canaries), f)


if __name__ == '__main__':
    unittest.main()
