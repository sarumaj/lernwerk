"""The watcher of the official pages (scripts/watch_official.py): normalising, comparing, the issue
body and what it does with the issue. Nothing here touches the network.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import io, pathlib, sys, unittest, urllib.error
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import watch_official as w  # noqa: E402

PAGE = dict(id='termine', title='Termine und Fristen', url='https://example.org/termine',
            facts='registration windows', lessons=['ST4'], course='course.json exams')

HTML = '''<html><head><title>T</title><script>var x = "<p>no</p>";</script><style>p{}</style></head>
<body><header>Logo</header><nav><ul><li>Menu</li></ul></nav>
<main><h1>Termine   und
Fristen</h1><p>Anmeldung: <b>02.02.2027</b>&nbsp;bis 02.03.2027</p>
<div><p>Gebühr</p><p>100,-&euro;</p></div><p>Ausschluss&shy;frist</p>
<a href="/docs/Katalog.pdf">Katalog</a></main>
<footer>Impressum</footer></body></html>'''


class Normalise(unittest.TestCase):
    def test_main_only_one_block_per_line(self):
        text = w.normalise_html(HTML, 'https://example.org/info/termine')
        self.assertEqual(text, 'Termine und Fristen\nAnmeldung: 02.02.2027 bis 02.03.2027\n'
                               'Gebühr\n100,-€\nAusschlussfrist\n[PDF: https://example.org/docs/Katalog.pdf] Katalog\n')

    def test_without_main_the_body_without_navigation_header_footer(self):
        text = w.normalise_html('<body><nav>Menu</nav><header>Logo</header><p>Inhalt</p><footer>F</footer></body>')
        self.assertEqual(text, 'Inhalt\n')

    def test_scripts_and_styles_are_dropped(self):
        text = w.normalise_html('<main><script>alert(1)</script><p>a</p><style>.x{}</style><noscript>n</noscript></main>')
        self.assertEqual(text, 'a\n')

    def test_layout_whitespace_does_not_count(self):
        a = w.normalise_html('<main><p>Ein   Satz</p>\n\n<p>Zwei</p></main>')
        b = w.normalise_html('<main>\n  <p>Ein Satz</p><p>  Zwei </p>\n</main>')
        self.assertEqual(a, b)

    def test_a_pdf_is_its_digest_and_size(self):
        text = w.normalise(b'%PDF-1.7 abc', 'application/octet-stream', 'https://example.org/x')
        self.assertEqual(text, 'sha256 ' + __import__('hashlib').sha256(b'%PDF-1.7 abc').hexdigest() + '\nbytes 12\n')

    def test_html_in_its_declared_charset(self):
        text = w.normalise('<main><p>Gebühr</p></main>'.encode('latin-1'), 'text/html; charset=ISO-8859-1', 'u')
        self.assertEqual(text, 'Gebühr\n')


class Compare(unittest.TestCase):
    def test_same(self):
        self.assertEqual(w.compare(PAGE, dict(text='a\n'), 'a\n')['kind'], 'same')

    def test_changed_with_a_diff(self):
        f = w.compare(PAGE, dict(text='Anmeldung 03.02.2027\n'), 'Anmeldung 02.02.2027\n')
        self.assertEqual(f['kind'], 'changed')
        self.assertIn('-Anmeldung 02.02.2027', f['diff'])
        self.assertIn('+Anmeldung 03.02.2027', f['diff'])

    def test_a_page_that_is_gone_is_a_change(self):
        f = w.compare(PAGE, dict(gone=404), 'a\n')
        self.assertEqual((f['kind'], f['diff']), ('changed', 'The page is gone (HTTP 404).'))

    def test_a_failed_fetch_is_not_a_change(self):
        self.assertEqual(w.compare(PAGE, dict(error='timed out'), 'a\n'), dict(kind='failed', page=PAGE, reason='timed out'))

    def test_no_snapshot_asks_for_update(self):
        f = w.compare(PAGE, dict(text='a\n'), None)
        self.assertEqual(f['kind'], 'changed')
        self.assertIn('--update', f['diff'])

    def test_a_long_diff_is_cut(self):
        old = ''.join(f'{i}\n' for i in range(1000))
        new = ''.join(f'x{i}\n' for i in range(1000))
        lines = w.diff(old, new, 'p').split('\n')
        self.assertEqual(len(lines), w.MAX_DIFF_LINES + 1)
        self.assertTrue(lines[-1].endswith('more diff lines'))


class IssueBody(unittest.TestCase):
    def findings(self):
        return [w.compare(PAGE, dict(text='neu\n'), 'alt\n'),
                w.compare(dict(PAGE, id='regeln', title='Regeln', url='https://example.org/regeln'), dict(error='HTTP 503'), 'x\n'),
                w.compare(dict(PAGE, id='inhalt', title='Inhalt'), dict(text='x\n'), 'x\n')]

    def test_names_the_change_its_facts_and_lessons_and_the_failure(self):
        body, _ = w.issue_body(self.findings(), 'tmsnat', '2027-01-04', 'https://example.org/run/1')
        self.assertTrue(body.startswith(w.MARK + ' digest='))
        self.assertIn('**1 of 3 pages differ.**', body)
        self.assertIn('### Termine und Fristen', body)
        self.assertIn('- Backs: registration windows', body)
        self.assertIn('- May affect: lessons ST4; course.json exams', body)
        self.assertIn('```diff\n--- termine (snapshot)\n+++ termine (now)', body)
        self.assertIn('-alt\n+neu', body)
        self.assertIn('## Could not check', body)
        self.assertIn('- Regeln (<https://example.org/regeln>): HTTP 503', body)
        self.assertNotIn('### Inhalt', body)
        self.assertIn('([run](https://example.org/run/1))', body)

    def test_the_digest_ignores_the_date_and_the_run(self):
        a = w.issue_body(self.findings(), 'tmsnat', '2027-01-04', 'r1')
        b = w.issue_body(self.findings(), 'tmsnat', '2027-01-11', None)
        self.assertEqual(a[1], b[1])
        self.assertEqual(w.body_digest(a[0]), a[1])

    def test_the_digest_follows_the_findings(self):
        a = w.issue_body(self.findings(), 'tmsnat', 'd')[1]
        b = w.issue_body(self.findings()[:1], 'tmsnat', 'd')[1]
        self.assertNotEqual(a, b)

    def test_backticks_in_a_diff_get_a_longer_fence(self):
        f = w.compare(PAGE, dict(text='```code```\n'), 'alt\n')
        body, _ = w.issue_body([f], 'tmsnat', 'd')
        self.assertIn('````diff\n', body)

    def test_a_huge_body_is_cut(self):
        big = [w.compare(dict(PAGE, id=f'p{i}'), dict(text='y' * 2000 + '\n'), 'x\n') for i in range(60)]
        body, _ = w.issue_body(big, 'tmsnat', 'd')
        self.assertLessEqual(len(body), w.MAX_BODY + 200)
        self.assertIn('… cut', body)


class Plan(unittest.TestCase):
    changed = [dict(kind='changed')]
    failed = [dict(kind='same'), dict(kind='failed')]
    same = [dict(kind='same')]

    def test_no_issue(self):
        self.assertEqual(w.plan(self.changed, None, 'd'), ['open'])
        self.assertEqual(w.plan(self.failed, None, 'd'), [], 'a failed fetch alone opens no issue')
        self.assertEqual(w.plan(self.same, None, 'd'), [])

    def test_an_open_issue(self):
        issue = dict(number=7, body=f'{w.MARK} digest=d -->\n…')
        self.assertEqual(w.plan(self.changed, issue, 'd'), [], 'nothing new: stay quiet')
        self.assertEqual(w.plan(self.changed, issue, 'e'), ['edit', 'comment-new'])
        self.assertEqual(w.plan(self.failed, issue, 'e'), ['edit', 'comment-new'], 'the failure is noted in the issue')
        self.assertEqual(w.plan(self.same, issue, 'e'), ['comment-clear', 'close'])


class Fetch(unittest.TestCase):
    """fetch() with urlopen replaced: robots.txt is obeyed and read once per host."""

    def run_fetch(self, robots_txt, pages, urls):
        calls = []

        def urlopen(req, timeout):
            calls.append(req.full_url)
            self.assertEqual(req.get_header('User-agent'), w.USER_AGENT)
            self.assertEqual(timeout, w.TIMEOUT)
            if req.full_url.endswith('/robots.txt'):
                if isinstance(robots_txt, Exception): raise robots_txt
                return Response(robots_txt.encode(), req.full_url)
            got = pages[req.full_url]
            if isinstance(got, Exception): raise got
            return Response(got, req.full_url)

        robots = {}
        with mock.patch.object(w.urllib.request, 'urlopen', urlopen):
            results = [w.fetch(u, robots) for u in urls]
        return results, calls

    def test_robots_read_once_and_obeyed(self):
        results, calls = self.run_fetch('User-agent: *\nDisallow: /privat/\n',
                                        {'https://e.org/a': b'<main>A</main>'},
                                        ['https://e.org/a', 'https://e.org/privat/b'])
        self.assertEqual(results, [dict(text='A\n'), dict(error='robots.txt does not allow it')])
        self.assertEqual(calls, ['https://e.org/robots.txt', 'https://e.org/a'])

    def test_gone_and_errors(self):
        err = lambda code: urllib.error.HTTPError('u', code, 'x', {}, io.BytesIO(b''))  # noqa: E731
        results, _ = self.run_fetch('', {'https://e.org/a': err(404), 'https://e.org/b': err(503),
                                         'https://e.org/c': urllib.error.URLError('timed out')},
                                    ['https://e.org/a', 'https://e.org/b', 'https://e.org/c'])
        self.assertEqual(results, [dict(gone=404), dict(error='HTTP 503'), dict(error='timed out')])

    def test_unreadable_robots_is_a_failure_not_a_change(self):
        results, calls = self.run_fetch(urllib.error.URLError('timed out'), {}, ['https://e.org/a', 'https://e.org/b'])
        self.assertEqual(results, [dict(error='robots.txt not readable (timed out)')] * 2)
        self.assertEqual(calls, ['https://e.org/robots.txt'])


class Response(io.BytesIO):
    def __init__(self, data, url, ctype='text/html; charset=utf-8'):
        super().__init__(data)
        self.url, self.headers = url, {'Content-Type': ctype}

    def geturl(self): return self.url
    def __enter__(self): return self
    def __exit__(self, *a): self.close()


class Config(unittest.TestCase):
    def test_every_page_has_a_snapshot_and_names_its_facts(self):
        d, config = w.load('tmsnat')
        for p in config['pages']:
            self.assertTrue((d/'snapshots'/f'{p["id"]}.txt').exists(), p['id'])
            self.assertTrue(p['facts'], p['id'])
            self.assertTrue(p.get('lessons') or p.get('course'), p['id'])


if __name__ == '__main__':
    unittest.main()
