#!/usr/bin/env python3
"""Fetches the figures listed in figures/external.tsv from Wikimedia Commons together with their licence data.

    python3 scripts/fetch_figures.py [course-id]

Each line of external.tsv: figure name used in the lessons <tab> file title on Commons [<tab> language
code for a multilingual SVG]. A rendering 1280 pixels wide is stored under figures/external/; author,
licence and source page are read from the Commons metadata and written to figures/external/credits.json. The content build then uses a fetched file instead of the
course's own drawing of the same name and prints the credit below the figure.

Stops if a file is missing or its licence is not freely reusable (allowed: public domain, CC0, CC BY,
CC BY-SA).
"""
import html, json, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
course_id = sys.argv[1] if len(sys.argv) > 1 else 'tmsnat'
FIGURES = ROOT/'content/courses'/course_id/'figures'
TARGET = FIGURES/'external'
TARGET.mkdir(exist_ok=True)
UA = {'User-Agent': 'Lernwerk-figure-import/1.0 (private study project)'}
FREE = re.compile(r'^(public domain|pd\b|cc0|cc by(-sa)? \d)', re.I)

def fetch(url):
    """GET with a growing wait on HTTP 429 (Wikimedia throttles anonymous requests)."""
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read()
        except urllib.error.HTTPError as err:
            if err.code != 429 or attempt == 4: sys.exit(f'{url}: HTTP {err.code}')
            time.sleep(min(60, int(err.headers.get('Retry-After') or 0) or 5 * 2 ** attempt))

def plain(value):
    """A Commons metadata field (HTML) as plain text."""
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', value or ''))).strip()

WIDTH = 1280   # one of the standard thumbnail widths; Wikimedia throttles downloads of original files and of odd sizes

credits = {}
for line in (FIGURES/'external.tsv').read_text(encoding='utf8').splitlines():
    if not line.strip(): continue
    local, title, *lang = line.split('\t')
    time.sleep(2)
    params = dict(action='query', titles=f'File:{title}', prop='imageinfo', iiprop='url|extmetadata', iiurlwidth=WIDTH, format='json', redirects=1)
    if lang: params['iiurlparam'] = f'lang{lang[0]}-{WIDTH}px'      # multilingual SVG: render the labels in this language
    page = next(iter(json.loads(fetch('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(params)))['query']['pages'].values()))
    if 'imageinfo' not in page: sys.exit(f'{title}: not found on Commons')
    info = page['imageinfo'][0]
    meta = info['extmetadata']
    licence = plain(meta.get('LicenseShortName', {}).get('value'))
    if not FREE.match(licence): sys.exit(f'{title}: licence "{licence}" is not on the list of allowed licences')
    url = info.get('thumburl') or info['url']
    stored = pathlib.Path(local).stem + pathlib.Path(urllib.parse.urlparse(url).path).suffix.lower()
    (TARGET/stored).write_bytes(fetch(url))
    credits[local] = dict(title=title, file=stored, author=plain(meta.get('Artist', {}).get('value')) or 'unbekannt', license=licence,
                          license_url=plain(meta.get('LicenseUrl', {}).get('value')), page=info['descriptionurl'])
    print(f'OK  {stored:22} {licence:16} {credits[local]["author"][:60]}')
(TARGET/'credits.json').write_text(json.dumps(credits, ensure_ascii=False, indent=2), encoding='utf8')
print(f'{len(credits)} figures fetched. Now run "make".')
