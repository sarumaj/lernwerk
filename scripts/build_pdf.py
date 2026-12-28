#!/usr/bin/env python3
"""Erzeugt aus app/src/data.json die druckfertigen PDFs eines Kurses.

    dist/pdf/<Kurs>-Modul<N>-Aufgaben.pdf    Aufgaben, Antwortbogen, Lösungsschlüssel, Lösungswege
    dist/pdf/<Kurs>-Lernskript.pdf           alle Lerneinheiten
    dist/app/lernzettel/<kurs>/<id>.pdf      Lernzettel: je Lektion (<Schlüssel>.pdf) und als Sammlung je Fach/Abschnitt

Aufruf: build_pdf.py [kurs-id]. Muss nach dem App-Build laufen, weil dieser dist/app leert.
"""
import base64, json, html, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
kurs_id = sys.argv[1] if len(sys.argv) > 1 else 'tmsnat'
data = next(k for k in json.loads((ROOT/'app/src/data.json').read_text(encoding='utf8'))['kurse'] if k['id'] == kurs_id)
kat, lernen, titel = data['katalog'], data['lernen'], data['titel']
FAECHER = [f['name'] for f in data['faecher']]
FARBE = {f['name']: f['farbe'] for f in data['faecher']}
e = html.escape; L = 'ABCDE'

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
.t h5 { font-size: 10pt; margin: 2.5mm 0 1mm; break-after: avoid; } .ab { break-inside: avoid; } .ein { margin: 0 0 2mm; }
.b.z { border-color: #666; background: #f1f3f5; } .b.z ul { margin: .5mm 0 0; }
figure { margin: 2mm 0 3mm; break-inside: avoid; } figure svg, figure img { width: 100%; height: auto; border: .5pt solid #999; border-radius: 2mm; } figcaption { font-size: 8pt; color: #555; }
.bg { width: 100%; margin: 0 0 2mm; break-inside: avoid; } .bg th { width: 28%; background: #f1f3f5; }
.st { break-inside: avoid; margin-top: 2mm; } .st ol { margin: 1mm 0 0; padding-left: 5mm; } .st li { margin-bottom: 1mm; } .st span { color: #555; font-size: 8.5pt; }
'''

from playwright.sync_api import sync_playwright
_pw = sync_playwright().start()
_browser = _pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
_page = _browser.new_page()

def drucke(teile, pdf, extra=''):
    """Druckt die HTML-Teile mit Chrome als PDF (eine Browser-Sitzung für alle Dateien)."""
    pdf.parent.mkdir(parents=True, exist_ok=True)
    _page.set_content(f'<!doctype html><html lang="de"><meta charset="utf-8"><title>{e(pdf.stem)}</title><style>{CSS}{extra}</style>' + '\n'.join(teile))
    _page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)

def grafik(bild):
    """Eigene SVG-Zeichnung direkt, fremde Datei als eingebettetes Bild."""
    if 'svg' in bild: return bild['svg']
    f = pathlib.Path(bild['datei']); typ = 'svg+xml' if f.suffix == '.svg' else f.suffix[1:].replace('jpg', 'jpeg')
    return f'<img alt="" src="data:image/{typ};base64,{base64.b64encode(f.read_bytes()).decode()}">'

def einheit(k):
    """Eine Lektion als HTML-Block: Lernziele, Einstieg, Abschnitte mit Abbildungen, Begriffe, Merksatz, Selbsttest."""
    le = lernen[k]; h = [f'<div class="t"><h4>{e(kat[k]["thema"])}</h4>']
    if le['ziele']: h.append('<div class="b z"><b>Lernziele</b><ul>' + ''.join(f'<li>{e(x)}</li>' for x in le['ziele']) + '</ul></div>')
    if le['einstieg']: h.append(f'<p class="ein">{e(le["einstieg"])}</p>')
    mehrere = len(le['abschnitte']) > 1
    for n, a in enumerate(le['abschnitte']):
        h.append('<div class="ab">' + (f'<h5>{n + 1}. {e(a["titel"])}</h5>' if mehrere else '') + '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in a['punkte']) + '</ul></div>')
        for bild in le['bilder']:
            if bild['nach'] == n: h.append(f'<figure>{grafik(bild)}<figcaption>{e(bild["text"])} Abbildung: {e(bild["nachweis"])}' + (f' · {e(bild["link"])}' if bild.get('link') else '') + '</figcaption></figure>')
    if le['begriffe']: h.append('<table class="bg">' + ''.join(f'<tr><th>{e(x)}</th><td>{e(y)}</td></tr>' for x, y in le['begriffe']) + '</table>')
    if le['beispiel']: h.append(f'<p class="b"><b>Beispiel:</b> {e(le["beispiel"])}</p>')
    h.append(f'<p class="b m"><b>Merke:</b> {e(le["merke"])}</p><p class="b f"><b>Typische Falle:</b> {e(le["falle"])}</p>')
    if le['test']: h.append('<div class="st"><b>Selbsttest</b><ol>' + ''.join(f'<li>{e(f)}<br><span>{e(a)}</span></li>' for f, a in le['test']) + '</ol></div>')
    if le.get('video'): h.append(f'<p class="v">Video: {e(le["video"]["titel"])} · youtube.com/watch?v={le["video"]["id"]}</p>')
    return ''.join(h) + '</div>'

# 1. Aufgabenband je Modul
for modul in sorted({q['modul'] for q in data['fragen']}):
    m = data['module'][str(modul)]
    qs = sorted((q for q in data['fragen'] if q['modul'] == modul), key=lambda q: (FAECHER.index(kat[q['cat']]['fach']), list(kat).index(q['cat'])))
    out = [f'<div class="cover"><h1>{e(titel)}-Vorbereitung</h1><div class="sub">Modul {modul}: {e(m["titel"])} · {len(qs)} Aufgaben mit Lösungswegen</div>'
           f'<p><b>So arbeitest du mit diesem Band.</b> {e(m["takt"])} Arbeite ohne Taschenrechner und ohne Formelsammlung. Kreuze auf dem Antwortbogen an und vergleiche erst danach mit dem Lösungsteil.</p>'
           '<p>Lies im Lösungsteil auch die Erklärungen zu den falschen Antworten: Sie zeigen die typischen Denk- und Rechenfehler, auf die die Antwortoptionen gebaut sind.</p>'
           f'<p>Alle Aufgaben sind neu geschrieben. {e(m["basis"])} Es sind keine offiziellen Testaufgaben.</p>'
           '<table><tr><th>Bereich</th><th>Aufgaben</th><th>Nummern</th></tr>']
    start = 1
    for f in FAECHER:
        n = sum(1 for q in qs if kat[q['cat']]['fach'] == f)
        if n: out.append(f'<tr><td>{e(f)}</td><td>{n}</td><td>{start}–{start + n - 1}</td></tr>'); start += n
    out.append('</table></div>')
    last = None
    for n, q in enumerate(qs, 1):
        f = kat[q['cat']]['fach']
        if f != last: out.append(f'<h2>{e(f)}</h2>'); last = f
        out.append(f'<div class="q"><p><span class="n">{n}.</span> {e(q["q"])}</p>' + ''.join(f'<div class="o"><b>{L[i]}</b>{e(o)}</div>' for i, o in enumerate(q['opts'])) + '</div>')
    out.append('<h2>Antwortbogen</h2><div class="sheet">' + ''.join(f'<div><b>{n:>3}</b>' + ''.join(f'<span class="box">{c}</span>' for c in L) + '</div>' for n in range(1, len(qs) + 1)) + '</div>')
    out.append('<h2>Lösungsschlüssel</h2><div class="key">' + ''.join(f'<div>{n}. <b>{L[q["a"]]}</b></div>' for n, q in enumerate(qs, 1)) + '</div>')
    out.append('<h2>Lösungswege und Distraktoren</h2>')
    for n, q in enumerate(qs, 1):
        k = kat[q['cat']]
        out.append(f'<div class="s"><p><b>{n}. Richtig: {L[q["a"]]}</b> <span class="meta">{e(k["ober"])} · {e(k["thema"])}</span></p><p>{e(q["sol"])}</p>' + ''.join(f'<p class="w"><b>{L[i]}</b> {e(w)}</p>' for i, w in enumerate(q['why']) if i != q['a']) + '</div>')
    pdf = ROOT/f'dist/pdf/{titel}-Modul{modul}-Aufgaben.pdf'; drucke(out, pdf, '@page { size: A4; }'); print('OK ->', pdf.relative_to(ROOT))

# 2. Lernskript: alle Einheiten in der Reihenfolge des Lernpfads
sk = [f'<div class="cover"><h1>{e(titel)}-Lernskript</h1><div class="sub">{len(lernen)} Lerneinheiten in Stichpunkten</div>'
      '<p>Jede Einheit fasst ein Thema zusammen: das Wichtigste in Stichpunkten, ein Rechen- oder Anwendungsbeispiel, ein Merksatz und die typische Falle im Test. Lies eine Einheit, decke sie ab und sage die Stichpunkte aus dem Kopf auf. Bearbeite danach die passenden Aufgaben.</p>'
      '<p>Zu Themen mit Videoangabe gibt es ein Erklärvideo auf YouTube; in der App lässt es sich direkt abspielen.</p></div>']
for f in FAECHER:
    sk.append(f'<h2>{e(f)}</h2>'); ober = None
    for k, t in kat.items():
        if t['fach'] != f: continue
        if t['ober'] != ober and t['ober'] != f: ober = t['ober']; sk.append(f'<h3>{e(ober)}</h3>')
        sk.append(einheit(k))
pdf = ROOT/f'dist/pdf/{titel}-Lernskript.pdf'; drucke(sk, pdf); print('OK ->', pdf.relative_to(ROOT))

# 3. Lernzettel: je Lektion eine PDF-Datei, dazu Sammlungen je Fach und Abschnitt
def zettel_css(farbe):
    return (f'@page {{ margin: 13mm 14mm 14mm; }} body {{ font-size: 10pt; }} .kopf {{ border-bottom: 3pt solid {farbe}; margin-bottom: 4mm; padding-bottom: 2mm; }}'
            f' .kopf h1 {{ font-size: 18pt; margin: 0; }} .kopf p {{ margin: 0; color: #555; font-size: 8.5pt; }}'
            f' .t h4 {{ font-size: 13pt; border-left: 4pt solid {farbe}; padding-left: 2.5mm; margin-bottom: 2.5mm; }} .t h5 {{ color: {farbe}; }}')
ziel = ROOT/f'dist/app/lernzettel/{kurs_id}'
for k, t in kat.items():
    kopf = f'<div class="kopf"><p>Lernzettel · {e(titel)} · {e(t["fach"])}' + (f' · {e(t["ober"])}' if t['ober'] != t['fach'] else '') + '</p></div>'
    drucke([kopf + einheit(k)], ziel/f'{k}.pdf', zettel_css(FARBE[t['fach']]))
for z in data['zettel']:
    kopf = f'<div class="kopf"><p>Lernzettel · {e(titel)} · {e(z["fach"])}</p><h1>{e(z["titel"])}</h1></div>'
    drucke([kopf + ''.join(einheit(k) for k in z['keys'])], ziel/f'{z["id"]}.pdf', zettel_css(FARBE[z['fach']]))
print(f'OK -> dist/app/lernzettel/{kurs_id}/ ({len(kat)} Lektionen, {len(data["zettel"])} Sammlungen)')
_browser.close(); _pw.stop()
