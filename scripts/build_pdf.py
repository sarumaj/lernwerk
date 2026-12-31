#!/usr/bin/env python3
"""Renders the printable PDFs of one course from app/src/data.json.

    dist/pdf/<Course>-Modul<N>-Aufgaben.pdf   question booklet: questions, answer sheet, key, worked solutions
    dist/pdf/<Course>-Lernskript.pdf          all lessons in one script
    dist/app/sheets/<course>/<id>.pdf         study sheets: one per lesson (<key>.pdf) and one per subject/section

Usage: build_pdf.py [course-id]. Must run after the app build, because that build empties dist/app.
The printed labels are German because the course itself is German; they are not user-interface strings.
"""
import base64, html, json, os, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
course_id = sys.argv[1] if len(sys.argv) > 1 else 'tmsnat'
course = next(c for c in json.loads((ROOT/'app/src/data.json').read_text(encoding='utf8'))['courses'] if c['id'] == course_id)
# The formulas arrive as placeholders with their TeX, which the app renders when it shows them; the
# PDFs get them rendered here, with the same KaTeX (scripts/markup/render.mjs --expand).
course = json.loads(subprocess.run(['node', str(ROOT/'scripts/markup/render.mjs'), '--expand'], input=json.dumps(course),
                                   capture_output=True, text=True, check=True).stdout)
catalog, lessons, title, passages = course['catalog'], course['lessons'], course['title'], course['passages']
SUBJECTS = [s['name'] for s in course['subjects']]
COLOR = {s['name']: s['color'] for s in course['subjects']}
e = html.escape
# Text fields of questions, passages and lessons arrive as HTML, rendered and escaped by
# build_content.py (scripts/markup/render.mjs); r marks the places that insert them as they are.
r = str


def par(h, cls='', label=''):
    """A paragraph of rendered text after an optional label; a div when the text is block Markdown
    (paragraphs, a list, a table …), which a p must not contain."""
    tag = 'div' if re.match(r'<(p|ul|ol|table|pre|h[1-6]|blockquote)\b', h) else 'p'
    return f'<{tag}' + (f' class="{cls}"' if cls else '') + f'>{label}{h}</{tag}>'


# KaTeX's style sheet with its fonts and the code colours, written by build_content.py.
MARKUP_CSS = (ROOT/'app/src/markup.css').read_text(encoding='utf8')
LETTERS = 'ABCDE'

CSS = '''
@page { size: A4; margin: 18mm 17mm 18mm; }
body { font: 10.5pt/1.42 "DejaVu Sans", Arial, sans-serif; color: #111; }
h1 { font-size: 24pt; margin: 0 0 4mm; } h2 { font-size: 15pt; margin: 0 0 4mm; padding-bottom: 2mm; border-bottom: 1.5pt solid #444; break-before: page; }
h3 { font-size: 9pt; text-transform: uppercase; letter-spacing: .06em; color: #444; margin: 6mm 0 2mm; break-after: avoid; }
.cover { padding-top: 45mm; } .cover p { max-width: 150mm; } .sub { font-size: 13pt; color: #444; margin-bottom: 14mm; }
table { border-collapse: collapse; } td, th { border: .5pt solid #999; padding: 1.5mm 3mm; text-align: left; font-size: 9.5pt; }
.q { break-inside: avoid; margin: 0 0 5.5mm; } .q p { margin: 0 0 1.5mm; } .n { font-weight: 700; }
.o { margin: 0 0 .6mm 6mm; display: flex; } .o b { flex: none; width: 6mm; }
.sheet { columns: 4; column-gap: 8mm; font-size: 10pt; } .sheet div { break-inside: avoid; margin-bottom: 1.6mm; white-space: nowrap; }
.box { display: inline-block; width: 3.6mm; height: 3.6mm; border: .6pt solid #333; margin-left: 1.6mm; vertical-align: -0.6mm; font-size: 6pt; text-align: center; line-height: 3.6mm; color: #999; }
.key { columns: 6; font-size: 10pt; } .s { break-inside: avoid; margin-bottom: 4.5mm; font-size: 9.5pt; } .s p { margin: 0 0 1mm; }
.s .w { margin-left: 5mm; color: #333; } .meta { color: #666; font-size: 8.5pt; }
.t { margin: 0 0 6mm; } .t h4 { font-size: 11.5pt; margin: 0 0 1.5mm; } .t ul { margin: 0 0 1.5mm; padding-left: 5mm; } .t li { margin-bottom: .7mm; }
.b { margin: 0 0 1mm; padding: 1.2mm 2.5mm; border-left: 2.5pt solid #999; } .b.m { border-color: #e0a800; background: #fff6d6; } .b.f { border-color: #d9480f; background: #ffe8e0; }
.v { font-size: 8.5pt; color: #555; }
.t h5 { font-size: 10pt; margin: 2.5mm 0 1mm; break-after: avoid; } .ab { break-inside: avoid; } .ein { margin: 0 0 2mm; } .pr { margin: 0 0 1.5mm; } .pr p { margin: 0 0 1mm; }
.b.z { border-color: #666; background: #f1f3f5; } .b.z ul { margin: .5mm 0 0; }
figure { margin: 2mm 0 3mm; break-inside: avoid; } figure svg, figure img { width: 100%; height: auto; border: .5pt solid #999; border-radius: 2mm; } figcaption { font-size: 8pt; color: #555; }
.bg { width: 100%; margin: 0 0 2mm; break-inside: avoid; } .bg th { width: 28%; background: #f1f3f5; }
.st { break-inside: avoid; margin-top: 2mm; } .st ol { margin: 1mm 0 0; padding-left: 5mm; } .st li { margin-bottom: 1mm; } .st .a { color: #555; font-size: 8.5pt; }
table.data { margin: 1mm 0 2mm; } table.data th { background: #eee; } table.data td, table.data th { text-align: right; } table.data td:first-child, table.data th:first-child { text-align: left; } table.data caption { text-align: left; font-weight: 700; font-size: 9pt; padding-bottom: 1mm; }
svg.chart { width: 105mm; height: auto; display: block; margin: 1mm 0 2mm; }
.multi { display: flex; flex-wrap: wrap; gap: 2mm; } .multi svg.chart { width: 80mm; }
.passage { border: .6pt solid #666; padding: 2.5mm 4mm; margin: 0 0 5mm; font-size: 10pt; } .passage h4 { margin: 0 0 1.5mm; font-size: 11pt; } .passage p { margin: 0 0 1.6mm; }
.stem p { margin: 0 0 1.2mm; } .claims { margin: 0 0 1.5mm; padding: 0; list-style: none; } .claims li { margin: 0 0 .8mm 5mm; padding-left: 7mm; text-indent: -7mm; } .claims b { display: inline-block; width: 7mm; } .q.wide { break-inside: auto; }
'''

from playwright.sync_api import sync_playwright
_playwright = sync_playwright().start()
# Playwright's own Chromium (python3 -m playwright install chromium), or the browser CHROME_PATH names.
_browser = _playwright.chromium.launch(executable_path=os.environ.get('CHROME_PATH') or None, args=['--no-sandbox'])
_page = _browser.new_page()


def print_pdf(parts, pdf, extra_css=''):
    """Prints the HTML parts as a PDF with Chrome (one browser session for all files)."""
    pdf.parent.mkdir(parents=True, exist_ok=True)
    _page.set_content(f'<!doctype html><html lang="{course.get("lang", "de")}"><meta charset="utf-8"><title>{e(pdf.stem)}</title><style>{MARKUP_CSS}{CSS}{extra_css}</style>' + '\n'.join(parts))
    _page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)


def figure_markup(figure):
    """The course's own SVG drawing inline, an external file as an embedded image."""
    if 'svg' in figure: return figure['svg']
    f = ROOT/figure['file']
    mime = 'svg+xml' if f.suffix == '.svg' else f.suffix[1:].replace('jpg', 'jpeg')
    return f'<img alt="" src="data:image/{mime};base64,{base64.b64encode(f.read_bytes()).decode()}">'


def points_html(section):
    """A section's points: runs of bullets as lists, the points its prose names as paragraphs."""
    out, items = [], []
    for n, x in enumerate(section['points']):
        if n in section.get('prose', []):
            if items: out.append('<ul>' + ''.join(items) + '</ul>'); items = []
            out.append(f'<div class="pr">{r(x)}</div>')
        else: items.append(f'<li>{r(x)}</li>')
    if items: out.append('<ul>' + ''.join(items) + '</ul>')
    return ''.join(out)


def lesson_html(key):
    """One lesson as an HTML block: goals, introduction, sections with figures, terms, key point, self-test."""
    l = lessons[key]
    h = [f'<div class="t"><h4>{e(catalog[key]["topic"])}</h4>']
    if l['goals']: h.append('<div class="b z"><b>Lernziele</b><ul>' + ''.join(f'<li>{r(x)}</li>' for x in l['goals']) + '</ul></div>')
    if l['intro']: h.append(par(l['intro'], 'ein'))
    numbered = len(l['sections']) > 1
    for n, section in enumerate(l['sections']):
        h.append('<div class="ab">' + (f'<h5>{n + 1}. {r(section["title"])}</h5>' if numbered else '') + points_html(section) + '</div>')
        for figure in l['figures']:
            if figure['after'] == n:
                h.append(f'<figure>{figure_markup(figure)}<figcaption>{r(figure["caption"])} Abbildung: {e(figure["credit"])}' + (f' · {e(figure["link"])}' if figure.get('link') else '')
                         + (f' · {e(figure["license"])}: {e(figure["licenseLink"])}' if figure.get('licenseLink') else '') + '</figcaption></figure>')
    if l['terms']: h.append('<table class="bg">' + ''.join(f'<tr><th>{r(x)}</th><td>{r(y)}</td></tr>' for x, y in l['terms']) + '</table>')
    if l['example']: h.append(par(l['example'], 'b', '<b>Beispiel:</b> '))
    h.append(f'<div class="b m"><b>Merke:</b> {r(l["remember"])}</div><div class="b f"><b>Typische Falle:</b> {r(l["pitfall"])}</div>')
    if l.get('exercises'): h.append('<div class="st"><b>Übungen</b><ol>' + ''.join(f'<li>{r(q)}<br><span class="a">Tipp: {r(hint)}</span><br><span class="a">Lösung: {r(a)}</span></li>' for q, hint, a in l['exercises']) + '</ol></div>')
    if l['quiz']: h.append('<div class="st"><b>Selbsttest</b><ol>' + ''.join(f'<li>{r(q)}<br><span class="a">{r(a)}</span></li>' for q, a in l['quiz']) + '</ol></div>')
    if l.get('video'): h.append(f'<p class="v">Video: {e(l["video"]["title"])} · youtube.com/watch?v={l["video"]["id"]}</p>')
    return ''.join(h) + '</div>'


def question_html(n, q):
    """A question with its stimulus text and chart or table (the shared passage is printed once before its first question)."""
    stem = '<div class="stem">' + ''.join(par(p) for p in q['stem']) + '</div>' if q.get('stem') else ''
    wide = ' wide' if q.get('stem') or q.get('fig') else ''
    return (f'<div class="q{wide}">{stem}{q.get("fig", "")}<p><span class="n">{n}.</span> {r(q["q"])}</p>'
            + ('<ol class="claims">' + ''.join(f'<li><b>{num}</b>{r(c)}</li>' for num, c in zip(('I', 'II', 'III'), q['claims'])) + '</ol>' if q.get('claims') else '')
            + ''.join(f'<div class="o"><b>{LETTERS[i]}</b>{r(o)}</div>' for i, o in enumerate(q['opts'])) + '</div>')


# 1. One question booklet per module
for module in sorted({q['module'] for q in course['questions']}):
    m = course['modules'][str(module)]
    qs = sorted((q for q in course['questions'] if q['module'] == module), key=lambda q: (SUBJECTS.index(catalog[q['cat']]['subject']), q.get('passage', ''), list(catalog).index(q['cat'])))
    out = [f'<div class="cover"><h1>{e(title)}-Vorbereitung</h1><div class="sub">Modul {module}: {e(m["title"])} · {len(qs)} Aufgaben mit Lösungswegen</div>'
           f'<p><b>So arbeitest du mit diesem Band.</b> {e(m["pace"])} Arbeite ohne Taschenrechner und ohne Formelsammlung. Kreuze auf dem Antwortbogen an und vergleiche erst danach mit dem Lösungsteil.</p>'
           '<p>Lies im Lösungsteil auch die Erklärungen zu den falschen Antworten: Sie zeigen die typischen Denk- und Rechenfehler, auf die die Antwortoptionen gebaut sind.</p>'
           f'<p>Alle Aufgaben sind neu geschrieben. {e(m["basis"])} Es sind keine offiziellen Testaufgaben.</p>'
           '<table><tr><th>Bereich</th><th>Aufgaben</th><th>Nummern</th></tr>']
    first = 1
    for subject in SUBJECTS:
        n = sum(1 for q in qs if catalog[q['cat']]['subject'] == subject)
        if n: out.append(f'<tr><td>{e(subject)}</td><td>{n}</td><td>{first}–{first + n - 1}</td></tr>'); first += n
    out.append('</table></div>')
    last_subject = last_passage = None
    for n, q in enumerate(qs, 1):
        subject = catalog[q['cat']]['subject']
        if subject != last_subject: out.append(f'<h2>{e(subject)}</h2>'); last_subject = subject
        if q.get('passage') and q['passage'] != last_passage:
            p = passages[q['passage']]; last_passage = q['passage']
            out.append(f'<div class="passage"><h4>{r(p["title"])}</h4>' + ''.join(par(x) for x in p['text']) + '</div>')
        out.append(question_html(n, q))
    out.append('<h2>Antwortbogen</h2><div class="sheet">' + ''.join(f'<div><b>{n:>3}</b>' + ''.join(f'<span class="box">{c}</span>' for c in LETTERS) + '</div>' for n in range(1, len(qs) + 1)) + '</div>')
    out.append('<h2>Lösungsschlüssel</h2><div class="key">' + ''.join(f'<div>{n}. <b>{LETTERS[q["a"]]}</b></div>' for n, q in enumerate(qs, 1)) + '</div>')
    out.append('<h2>Lösungswege und Distraktoren</h2>')
    for n, q in enumerate(qs, 1):
        entry = catalog[q['cat']]
        out.append(f'<div class="s"><p><b>{n}. Richtig: {LETTERS[q["a"]]}</b> <span class="meta">{e(entry["section"])} · {e(entry["topic"])}</span></p>{par(q["sol"])}'
                   + ''.join(par(w, 'w', f'<b>{LETTERS[i]}</b> ') for i, w in enumerate(q['why']) if i != q['a']) + '</div>')
    pdf = ROOT/f'dist/pdf/{title}-Modul{module}-Aufgaben.pdf'
    print_pdf(out, pdf, '@page { size: A4; }')
    print('OK ->', pdf.relative_to(ROOT))

# 2. Script: all lessons in the order of the learning path
script = [f'<div class="cover"><h1>{e(title)}-Lernskript</h1><div class="sub">{len(lessons)} Lektionen</div>'
          '<p>Jede Lektion behandelt ein Thema: Lernziele, das Wichtigste in Abschnitten, Abbildungen, Begriffe, ein Beispiel, ein Merksatz, die typische Falle im Test und ein Selbsttest. Lies eine Lektion, decke sie ab und beantworte den Selbsttest aus dem Kopf. Bearbeite danach die passenden Aufgaben.</p>'
          '<p>Zu Themen mit Videoangabe gibt es ein Erklärvideo auf YouTube; in der App lässt es sich direkt abspielen.</p></div>']
for subject in SUBJECTS:
    keys = [k for k in catalog if catalog[k]['subject'] == subject]
    if not keys: continue
    script.append(f'<h2>{e(subject)}</h2>')
    section = None
    for k in keys:
        if catalog[k]['section'] != section and catalog[k]['section'] != subject:
            section = catalog[k]['section']
            script.append(f'<h3>{e(section)}</h3>')
        script.append(lesson_html(k))
pdf = ROOT/f'dist/pdf/{title}-Lernskript.pdf'
print_pdf(script, pdf)
print('OK ->', pdf.relative_to(ROOT))


# 3. Study sheets: one PDF per lesson, plus collections per subject and section
def sheet_css(color):
    return (f'@page {{ margin: 13mm 14mm 14mm; }} body {{ font-size: 10pt; }} .kopf {{ border-bottom: 3pt solid {color}; margin-bottom: 4mm; padding-bottom: 2mm; }}'
            f' .kopf h1 {{ font-size: 18pt; margin: 0; }} .kopf p {{ margin: 0; color: #555; font-size: 8.5pt; }}'
            f' .t h4 {{ font-size: 13pt; border-left: 4pt solid {color}; padding-left: 2.5mm; margin-bottom: 2.5mm; }} .t h5 {{ color: {color}; }}')


target = ROOT/f'dist/app/sheets/{course_id}'
for k, entry in catalog.items():
    header = f'<div class="kopf"><p>Lernzettel · {e(title)} · {e(entry["subject"])}' + (f' · {e(entry["section"])}' if entry['section'] != entry['subject'] else '') + '</p></div>'
    print_pdf([header + lesson_html(k)], target/f'{k}.pdf', sheet_css(COLOR[entry['subject']]))
for sheet in course['sheets']:
    header = f'<div class="kopf"><p>Lernzettel · {e(title)} · {e(sheet["subject"])}</p><h1>{e(sheet["title"])}</h1></div>'
    print_pdf([header + ''.join(lesson_html(k) for k in sheet['keys'])], target/f'{sheet["id"]}.pdf', sheet_css(COLOR[sheet['subject']]))
print(f'OK -> dist/app/sheets/{course_id}/ ({len(catalog)} lessons, {len(course["sheets"])} collections)')
_browser.close()
_playwright.stop()
