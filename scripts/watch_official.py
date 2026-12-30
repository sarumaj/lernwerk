#!/usr/bin/env python3
"""Watches the official pages a course relies on and reports changes in one issue.

    watch_official.py [--course tmsnat]           fetch every page of the course's
                                                  watch/pages.json, compare it with its snapshot
                                                  in watch/snapshots/ and open, update or close
                                                  the course's issue (FORGEJO_TOKEN, FORGEJO_API,
                                                  REPOSITORY from the environment)
    watch_official.py --dry-run                   the same, but print the issue body instead
    watch_official.py --update                    fetch every page and rewrite the snapshots

It never changes course content. The issue (its title is "issue" in pages.json) lists each page
whose text differs from its snapshot, with the diff and the lessons and facts the page backs. The
snapshots change only by a commit: whoever updates the course from the issue runs --update and
commits the new snapshots with the course change; the next run then finds no difference and
closes the issue.

HTML pages are reduced to the text of their <main> element (or <body> without navigation, header
and footer), one block per line, with the address of every linked PDF, so a new document shows
up. A PDF is recorded by its SHA-256 and size: the standard library cannot read its text, and a
new version is what matters.

Fetching is polite: robots.txt is read once per host and obeyed, every page is requested once,
with a timeout and a generic User-Agent. A page that cannot be fetched (network error, timeout,
server error, robots.txt) is not a change: it is noted in the issue when there is one, and the
run still succeeds. A page that is gone (HTTP 404 or 410) is a change. The run fails only when
the configuration is broken or the issue cannot be written.
"""
import argparse, datetime, difflib, hashlib, html.parser, json, os, pathlib, re, sys
import urllib.error, urllib.parse, urllib.request, urllib.robotparser

ROOT = pathlib.Path(__file__).resolve().parent.parent
USER_AGENT = 'lernwerk-watch/1.0 (course source watcher; one request per page per week)'
TIMEOUT = 30
MARK = '<!-- lernwerk-watch'
MAX_DIFF_LINES = 150
MAX_BODY = 60000


# ---- Normalising

BLOCKS = {'address', 'article', 'aside', 'blockquote', 'br', 'dd', 'div', 'dl', 'dt', 'figcaption',
          'figure', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'hr', 'li', 'ol', 'p', 'pre', 'section',
          'table', 'td', 'th', 'tr', 'ul'}
DROPPED = {'script', 'style', 'noscript', 'template', 'svg', 'iframe', 'nav', 'header', 'footer', 'form'}


class _Text(html.parser.HTMLParser):
    """Collects the text of a page, separately for <main> and for <body>."""

    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base, self.drop, self.main = base, 0, 0
        self.body, self.in_main, self.main_seen = [], [], False

    def _out(self, s):
        if self.drop: return
        self.body.append(s)
        if self.main: self.in_main.append(s)

    def handle_starttag(self, tag, attrs):
        if tag == 'main':
            self.main += 1
            self.main_seen = True
        if tag in DROPPED: self.drop += 1
        if tag in BLOCKS: self._out('\n')
        if tag == 'a':
            href = dict(attrs).get('href') or ''
            if urllib.parse.urlsplit(href).path.lower().endswith('.pdf'):
                self._out(f' [PDF: {urllib.parse.urljoin(self.base, href)}] ')

    def handle_startendtag(self, tag, attrs):
        if tag in BLOCKS: self._out('\n')

    def handle_endtag(self, tag):
        if tag in DROPPED and self.drop: self.drop -= 1
        if tag in BLOCKS: self._out('\n')
        if tag == 'main' and self.main: self.main -= 1

    def handle_data(self, data):
        self._out(re.sub(r'\s', ' ', data))  # line breaks come from block elements only


def normalise_html(markup, base=''):
    """The visible text of a page's main content: one block per line, whitespace collapsed, no
    blank lines. Links to PDFs are kept as `[PDF: absolute URL]`."""
    p = _Text(base)
    p.feed(markup)
    p.close()
    text = ''.join(p.in_main if p.main_seen else p.body)
    text = re.sub('[\u00ad\u200b\u200c\u200d\u2060\ufeff]', '', text)  # soft hyphens and zero-width marks come and go
    lines = (re.sub(r'\s+', ' ', l).strip() for l in text.split('\n'))
    return '\n'.join(l for l in lines if l) + '\n'


def normalise_binary(data):
    """A document the watcher cannot read: its digest and size."""
    return f'sha256 {hashlib.sha256(data).hexdigest()}\nbytes {len(data)}\n'


def normalise(data, content_type, url):
    """Snapshot text of a fetched document: PDFs (by type or by their first bytes) as a digest,
    everything else as HTML text."""
    if data[:5] == b'%PDF-' or 'pdf' in (content_type or '').lower():
        return normalise_binary(data)
    charset = re.search(r'charset=([\w-]+)', content_type or '')
    try:
        text = data.decode(charset.group(1) if charset else 'utf-8')
    except (LookupError, UnicodeDecodeError):
        text = data.decode('utf-8', 'replace')
    return normalise_html(text, url)


# ---- Comparing

def diff(old, new, name):
    """A unified diff of two snapshots, at most MAX_DIFF_LINES lines (the rest counted)."""
    lines = list(difflib.unified_diff(old.splitlines(), new.splitlines(), f'{name} (snapshot)',
                                      f'{name} (now)', lineterm='', n=1))
    if len(lines) > MAX_DIFF_LINES:
        lines = lines[:MAX_DIFF_LINES] + [f'… {len(lines) - MAX_DIFF_LINES} more diff lines']
    return '\n'.join(lines)


def compare(page, result, snapshot):
    """What one page's fetch means against its snapshot (None: no snapshot yet).

    result: dict(text=…) for a fetched page, dict(gone=status) for 404/410, dict(error=reason).
    Returns dict(kind='same'|'changed'|'failed', …)."""
    if 'error' in result:
        return dict(kind='failed', page=page, reason=result['error'])
    if 'gone' in result:
        return dict(kind='changed', page=page, diff=f'The page is gone (HTTP {result["gone"]}).')
    if snapshot is None:
        return dict(kind='changed', page=page, diff='No snapshot yet: run `python3 scripts/watch_official.py --update`.')
    if result['text'] == snapshot:
        return dict(kind='same', page=page)
    return dict(kind='changed', page=page, diff=diff(snapshot, result['text'], page['id']))


# ---- The issue

def fence(text):
    """A code fence longer than any run of backticks in the text."""
    run = max((len(m) for m in re.findall(r'`+', text)), default=0)
    return '`' * max(3, run + 1)


def affects(page):
    parts = []
    if page.get('lessons'): parts.append('lessons ' + ', '.join(page['lessons']))
    if page.get('course'): parts.append(page['course'])
    return '; '.join(parts) or 'nothing named'


def findings_text(findings):
    """The part of the issue body that depends on the findings only (no date), so its digest
    tells whether anything is new since the last run."""
    changed = [f for f in findings if f['kind'] == 'changed']
    failed = [f for f in findings if f['kind'] == 'failed']
    out = []
    for f in changed:
        p = f['page']
        fen = fence(f['diff'])
        out += [f'### {p["title"]}', '', f'<{p["url"]}>', '',
                f'- Backs: {p["facts"]}', f'- May affect: {affects(p)}', '',
                f'{fen}diff', f['diff'], fen, '']
    if failed:
        out += ['## Could not check', '',
                'Not a change: these pages could not be fetched in this run and are tried again next time.', '']
        out += [f'- {f["page"]["title"]} (<{f["page"]["url"]}>): {f["reason"]}' for f in failed]
        out.append('')
    return '\n'.join(out)


def issue_body(findings, course, when, run_url=None):
    """The whole issue body: a marker with the digest of the findings, how to resolve the issue, the
    findings. Cut to MAX_BODY characters."""
    text = findings_text(findings)
    digest = hashlib.sha256(text.encode()).hexdigest()[:16]
    changed = sum(f['kind'] == 'changed' for f in findings)
    run = f' ([run]({run_url}))' if run_url else ''
    head = [f'{MARK} digest={digest} -->',
            f'The weekly watcher compared the official pages with the snapshots in '
            f'`content/courses/{course}/watch/snapshots/` on {when}{run}.',
            '',
            f'**{changed} of {len(findings)} pages differ.** Nothing in the course was changed. To resolve: check '
            'each change against the lessons and facts named below, update the course where needed, run '
            '`python3 scripts/watch_official.py --update` and commit the new snapshots in the same pull '
            'request. The next run closes this issue when every page matches its snapshot.',
            '']
    if changed: head += ['## Changed', '']
    body = '\n'.join(head) + text
    if len(body) > MAX_BODY:
        body = body[:MAX_BODY] + '\n\n… cut: the diff is longer than an issue holds. Run the watcher with --dry-run.\n'
    return body, digest


def body_digest(body):
    m = re.search(re.escape(MARK) + r' digest=([0-9a-f]+)', body or '')
    return m.group(1) if m else None


def plan(findings, issue, digest):
    """What to do with the issue: a list of actions (open, edit, comment, close).

    issue: the open issue (dict with number, body) or None."""
    changed = any(f['kind'] == 'changed' for f in findings)
    failed = any(f['kind'] == 'failed' for f in findings)
    if issue is None:
        return ['open'] if changed else []
    if not changed and not failed:
        return ['comment-clear', 'close']
    if body_digest(issue.get('body')) == digest:
        return []
    return ['edit', 'comment-new']


# ---- Fetching

def fetch(url, robots):
    """One GET of url, or why not: dict(text, final) or dict(gone=status) or dict(error=reason)."""
    parts = urllib.parse.urlsplit(url)
    host = f'{parts.scheme}://{parts.netloc}'
    if host not in robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(host + '/robots.txt', headers={'User-Agent': USER_AGENT})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                rp.parse(r.read().decode('utf-8', 'replace').splitlines())
        except urllib.error.HTTPError as e:
            # As robotparser does: no robots.txt (4xx) allows everything; a server error, nothing.
            rp.parse([] if 400 <= e.code < 500 else ['User-agent: *', 'Disallow: /'])
        except (urllib.error.URLError, OSError) as e:
            robots[host] = f'robots.txt not readable ({_reason(e)})'
        else:
            robots[host] = rp
    rp = robots[host]
    if isinstance(rp, str):
        return dict(error=rp)
    if not rp.can_fetch(USER_AGENT, url):
        return dict(error='robots.txt does not allow it')
    req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            data, ctype, final = r.read(), r.headers.get('Content-Type', ''), r.geturl()
    except urllib.error.HTTPError as e:
        if e.code in (404, 410): return dict(gone=e.code)
        return dict(error=f'HTTP {e.code}')
    except (urllib.error.URLError, OSError) as e:
        return dict(error=_reason(e))
    text = normalise(data, ctype, final)
    if final != url:
        text = f'[moved to {final}]\n' + text
    return dict(text=text)


def _reason(e):
    r = getattr(e, 'reason', None) or e
    return str(r) or type(r).__name__


# ---- The Forgejo API

class Forgejo:
    def __init__(self, api, repo, token):
        self.base, self.token = f'{api.rstrip("/")}/repos/{repo}', token

    def call(self, method, path, data=None):
        req = urllib.request.Request(self.base + path, method=method,
                                     data=None if data is None else json.dumps(data).encode(),
                                     headers={'Authorization': f'token {self.token}', 'Accept': 'application/json',
                                              'Content-Type': 'application/json', 'User-Agent': USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return json.loads(r.read() or 'null')
        except urllib.error.HTTPError as e:
            hint = (' The token may not write issues: add the secret WATCH_TOKEN (see README.md, "Watching the'
                    ' official pages").') if e.code in (401, 403) else ''
            sys.exit(f'{method} {path}: HTTP {e.code} {e.read()[:300]!r}.{hint}')

    def open_issue(self, title):
        """The open issue with exactly this title that the watcher wrote, or None."""
        for page in range(1, 20):
            items = self.call('GET', f'/issues?state=open&type=issues&limit=50&page={page}&q={urllib.parse.quote(title)}')
            for i in items:
                if i.get('title') == title and MARK in (i.get('body') or ''):
                    return i
            if len(items) < 50: return None
        return None


def apply(actions, api, title, issue, body):
    for a in actions:
        if a == 'open':
            n = api.call('POST', '/issues', dict(title=title, body=body))['number']
            print(f'opened issue #{n}')
        elif a == 'edit':
            api.call('PATCH', f'/issues/{issue["number"]}', dict(body=body))
            print(f'updated issue #{issue["number"]}')
        elif a == 'comment-new':
            api.call('POST', f'/issues/{issue["number"]}/comments',
                     dict(body='The findings changed since the last run; the description shows the current ones.'))
        elif a == 'comment-clear':
            api.call('POST', f'/issues/{issue["number"]}/comments',
                     dict(body='Every page matches its snapshot again.'))
        elif a == 'close':
            api.call('PATCH', f'/issues/{issue["number"]}', dict(state='closed'))
            print(f'closed issue #{issue["number"]}')


# ---- Main

def load(course):
    d = ROOT/'content/courses'/course/'watch'
    config = json.loads((d/'pages.json').read_text(encoding='utf8'))
    ids = [p['id'] for p in config['pages']]
    if len(set(ids)) != len(ids) or not all(re.fullmatch(r'[a-z0-9-]+', i) for i in ids):
        sys.exit(f'{d/"pages.json"}: page ids must be unique and [a-z0-9-]')
    for p in config['pages']:
        missing = {'id', 'title', 'url', 'facts'} - p.keys()
        if missing: sys.exit(f'{d/"pages.json"}: {p.get("id")}: missing {", ".join(sorted(missing))}')
    return d, config


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--course', default='tmsnat')
    ap.add_argument('--update', action='store_true', help='rewrite the snapshots from the pages')
    ap.add_argument('--dry-run', action='store_true', help='print the issue body, touch no issue')
    args = ap.parse_args(argv)
    d, config = load(args.course)
    snaps = d/'snapshots'
    robots, findings = {}, []
    for page in config['pages']:
        result = fetch(page['url'], robots)
        path = snaps/f'{page["id"]}.txt'
        if args.update:
            if 'text' in result:
                snaps.mkdir(exist_ok=True)
                path.write_text(result['text'], encoding='utf8')
                print(f'{page["id"]}: snapshot written')
            else:
                print(f'{page["id"]}: kept the old snapshot: {result.get("error") or "HTTP " + str(result.get("gone"))}')
            continue
        snapshot = path.read_text(encoding='utf8') if path.exists() else None
        f = compare(page, result, snapshot)
        print(f'{page["id"]}: {f["kind"]}' + (f' ({f["reason"]})' if f['kind'] == 'failed' else ''))
        findings.append(f)
    if args.update: return 0
    when = datetime.date.today().isoformat()
    body, digest = issue_body(findings, args.course, when, os.environ.get('RUN_URL'))
    if args.dry_run:
        print(body)
        return 0
    env = {k: os.environ.get(k) for k in ('FORGEJO_API', 'REPOSITORY', 'FORGEJO_TOKEN')}
    if not all(env.values()):
        sys.exit('FORGEJO_API, REPOSITORY and FORGEJO_TOKEN are needed (or --dry-run)')
    api = Forgejo(env['FORGEJO_API'], env['REPOSITORY'], env['FORGEJO_TOKEN'])
    issue = api.open_issue(config['issue'])
    apply(plan(findings, issue, digest), api, config['issue'], issue, body)
    return 0


if __name__ == '__main__':
    sys.exit(main())
