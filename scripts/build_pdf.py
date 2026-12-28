#!/usr/bin/env python3
"""Erzeugt aus app/src/data.json das druckfertige PDF eines Moduls (Aufgaben, Antwortbogen, Lösungen)."""
import json, html, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
modul = int(sys.argv[1]) if len(sys.argv) > 1 else 1
TITEL = {1: 'Naturwissenschaftliche Kenntnisse'}
data = json.loads((ROOT/'app/src/data.json').read_text(encoding='utf8'))
kat = data['katalog']; qs = [q for q in data['fragen'] if q['modul'] == modul]
FAECHER = ['Biologie', 'Chemie', 'Physik', 'Mathematik']
qs.sort(key=lambda q: (FAECHER.index(kat[q['cat']]['fach']), list(kat).index(q['cat'])))
e = html.escape; L = 'ABCDE'
out = [f'''<!doctype html><html lang="de"><meta charset="utf-8"><title>TMSnat Modul {modul}</title><style>
@page {{ size: A4; margin: 18mm 17mm 18mm; }}
body {{ font: 10.5pt/1.42 "DejaVu Sans", Arial, sans-serif; color: #111; }}
h1 {{ font-size: 24pt; margin: 0 0 4mm; }} h2 {{ font-size: 15pt; margin: 0 0 4mm; padding-bottom: 2mm; border-bottom: 1.5pt solid #0f6e66; break-before: page; }}
h3 {{ font-size: 9pt; text-transform: uppercase; letter-spacing: .06em; color: #0f6e66; margin: 6mm 0 2mm; break-after: avoid; }}
.cover {{ padding-top: 45mm; }} .cover p {{ max-width: 150mm; }} .sub {{ font-size: 13pt; color: #0f6e66; margin-bottom: 14mm; }}
table {{ border-collapse: collapse; }} td, th {{ border: .5pt solid #999; padding: 1.5mm 3mm; text-align: left; font-size: 9.5pt; }}
.q {{ break-inside: avoid; margin: 0 0 5.5mm; }} .q p {{ margin: 0 0 1.5mm; }} .n {{ font-weight: 700; }}
.o {{ margin: 0 0 .6mm 6mm; display: flex; }} .o b {{ flex: none; width: 6mm; }}
.sheet {{ columns: 4; column-gap: 8mm; font-size: 10pt; }} .sheet div {{ break-inside: avoid; margin-bottom: 1.6mm; white-space: nowrap; }}
.box {{ display: inline-block; width: 3.6mm; height: 3.6mm; border: .6pt solid #333; margin-left: 1.6mm; vertical-align: -0.6mm; font-size: 6pt; text-align: center; line-height: 3.6mm; color: #999; }}
.key {{ columns: 6; font-size: 10pt; }} .s {{ break-inside: avoid; margin-bottom: 4.5mm; font-size: 9.5pt; }} .s p {{ margin: 0 0 1mm; }}
.s .w {{ margin-left: 5mm; color: #333; }} .meta {{ color: #666; font-size: 8.5pt; }}
</style>
<div class="cover"><h1>TMSnat-Vorbereitung</h1><div class="sub">Modul {modul}: {TITEL[modul]} · {len(qs)} Aufgaben mit Lösungswegen</div>
<p><b>So arbeitest du mit diesem Band.</b> Im Test stehen für 40 Aufgaben 60 Minuten zur Verfügung, also 90 Sekunden pro Aufgabe. Bearbeite die Aufgaben in Blöcken von 40 mit Stoppuhr, ohne Taschenrechner und ohne Formelsammlung. Kreuze auf dem Antwortbogen an und vergleiche erst danach mit dem Lösungsteil.</p>
<p>Lies im Lösungsteil auch die Erklärungen zu den falschen Antworten: Sie zeigen die typischen Denk- und Rechenfehler, auf die die Antwortoptionen gebaut sind.</p>
<p>Alle Aufgaben sind neu geschrieben und folgen dem HAM-Nat-Themenkatalog (Stand Juli 2024), der die Grundlage des naturwissenschaftlichen Teils bildet. Jedes der {len(kat)} Katalogthemen ist mit mindestens einer Aufgabe vertreten. Es sind keine offiziellen Testaufgaben.</p>
<table><tr><th>Fach</th><th>Aufgaben</th><th>Nummern</th></tr>''']
start = 1
for f in FAECHER:
    n = sum(1 for q in qs if kat[q['cat']]['fach'] == f)
    out.append(f'<tr><td>{f}</td><td>{n}</td><td>{start}–{start + n - 1}</td></tr>'); start += n
out.append('</table></div>')
last = None
for n, q in enumerate(qs, 1):
    f = kat[q['cat']]['fach']
    if f != last: out.append(f'<h2>{f}</h2>'); last = f
    out.append(f'<div class="q"><p><span class="n">{n}.</span> {e(q["q"])}</p>' + ''.join(f'<div class="o"><b>{L[i]}</b>{e(o)}</div>' for i, o in enumerate(q['opts'])) + '</div>')
out.append('<h2>Antwortbogen</h2><div class="sheet">' + ''.join(f'<div><b>{n:>3}</b>' + ''.join(f'<span class="box">{c}</span>' for c in L) + '</div>' for n in range(1, len(qs) + 1)) + '</div>')
out.append('<h2>Lösungsschlüssel</h2><div class="key">' + ''.join(f'<div>{n}. <b>{L[q["a"]]}</b></div>' for n, q in enumerate(qs, 1)) + '</div>')
out.append('<h2>Lösungswege und Distraktoren</h2>')
for n, q in enumerate(qs, 1):
    k = kat[q['cat']]
    out.append(f'<div class="s"><p><b>{n}. Richtig: {L[q["a"]]}</b> <span class="meta">{e(k["ober"])} · {e(k["thema"])}</span></p><p>{e(q["sol"])}</p>' + ''.join(f'<p class="w"><b>{L[i]}</b> {e(w)}</p>' for i, w in enumerate(q['why']) if i != q['a']) + '</div>')
d = ROOT/'dist/pdf'; d.mkdir(parents=True, exist_ok=True)
h = d/f'modul{modul}.html'; h.write_text('\n'.join(out), encoding='utf8')
pdf = d/f'TMSnat-Modul{modul}-Naturwissenschaften.pdf'
subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', h.as_uri()], check=True, capture_output=True)
h.unlink(); print('OK ->', pdf.relative_to(ROOT))
