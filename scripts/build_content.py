#!/usr/bin/env python3
"""Liest alle Kurse (content/kurse/<id>/), prüft sie und schreibt app/src/data.json.

Prüfungen: genau 5 Optionen, genau eine richtige, keine doppelten Optionen,
Erklärung zu jedem Distraktor, Rechenkontrolle (K-Zeile), Katalogabdeckung.
"""
import json, re, shutil, sys, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
def build(KD):
    meta = json.loads((KD/'kurs.json').read_text(encoding='utf8'))
    print(f"== Kurs {meta['id']} ==")
    kat = {}
    for line in (KD/'katalog.tsv').read_text(encoding='utf8').splitlines():
        k, fach, ober, thema = line.split('\t'); kat[k] = dict(fach=fach, ober=ober, thema=thema)
    errors, qs, count = [], [], collections.Counter()
    for f in sorted(KD.glob('modul*/*.txt')):
        modul = int(re.search(r'modul(\d+)', str(f)).group(1))
        for block in re.split(r'\n\s*\n', f.read_text(encoding='utf8').strip()):
            lines = block.strip().split('\n'); key = lines[0][1:].strip()
            count[key] += 1; qid = f'{key}-{count[key]}'
            q = dict(id=qid, modul=modul, cat=key, opts=[], why=[''] * 5, a=None, q='', sol='')
            calc = None
            for l in lines[1:]:
                tag, _, text = l.partition(' ')
                if tag == 'Q': q['q'] = text
                elif tag == 'L': q['sol'] = text
                elif tag == 'K': calc = text
                elif tag.rstrip('*') in list('ABCDE'):
                    if tag.endswith('*'):
                        if q['a'] is not None: errors.append(f'{qid}: mehrere richtige Antworten')
                        q['a'] = len(q['opts'])
                    q['opts'].append(text)
                elif tag in list('abcde'): q['why']['abcde'.index(tag)] = text
                else: errors.append(f'{qid}: unbekannte Zeile {l[:30]!r}')
            if key not in kat: errors.append(f'{qid}: Schlüssel nicht im Katalog')
            if len(q['opts']) != 5: errors.append(f'{qid}: {len(q["opts"])} Optionen')
            if len(set(q['opts'])) != len(q['opts']): errors.append(f'{qid}: doppelte Option')
            if q['a'] is None: errors.append(f'{qid}: keine richtige Antwort')
            if not q['q'] or not q['sol']: errors.append(f'{qid}: Frage oder Lösung fehlt')
            for i in range(5):
                if i != q['a'] and not q['why'][i]: errors.append(f'{qid}: Erklärung zu {"ABCDE"[i]} fehlt')
                if i == q['a'] and q['why'][i]: errors.append(f'{qid}: Erklärung bei richtiger Option')
            if calc:
                expr, _, want = calc.partition('~')
                got, want = eval(expr), eval(want)
                if abs(got - want) > 0.01 * abs(want) + 1e-12: errors.append(f'{qid}: Rechnung {expr.strip()} = {got}, erwartet {want}')
                q['calc'] = True
            qs.append(q)
    missing = [k for k in kat if count[k] == 0]
    pos = collections.Counter('ABCDE'[q['a']] for q in qs if q['a'] is not None)
    fach = collections.Counter(kat[q['cat']]['fach'] for q in qs if q['cat'] in kat)
    print(f'{len(qs)} Aufgaben | {dict(fach)}')
    print(f'Katalogabdeckung: {len(kat) - len(missing)}/{len(kat)} Themen' + (f' | fehlend: {missing}' if missing else ''))
    print(f'Rechenkontrollen: {sum(1 for q in qs if q.get("calc"))} | Lage der richtigen Antwort: {dict(sorted(pos.items()))}')
    if errors:
        print('\n'.join(errors)); return None
    # Lektionen: Lernziele (Z), Einstieg (E), Abschnitte (=) mit Stichpunkten (-), Abbildungen (B datei | Text),
    # Begriffe (T Begriff | Erklärung), Beispiel (>), Merksatz (!), Falle (?), Selbsttest (F Frage | Antwort), optional Video.
    videos = {}
    for line in (KD/'videos.tsv').read_text(encoding='utf8').splitlines():
        k, vid, titel = line.split('\t'); videos[k] = dict(id=vid, titel=titel)
        if k not in kat: errors.append(f'Video: Schlüssel {k} nicht im Katalog')
    lernen = {}; offen = set()
    extern = dict(l.split('\t') for l in (KD/'bilder/extern.tsv').read_text(encoding='utf8').splitlines() if l.strip()) if (KD/'bilder/extern.tsv').exists() else {}
    nf = KD/'bilder/extern/nachweise.json'
    nachweise = json.loads(nf.read_text(encoding='utf8')) if nf.exists() else {}
    for f in sorted((KD/'lernen').glob('*.txt')):
        for block in re.split(r'\n\s*\n', f.read_text(encoding='utf8').strip()):
            lines = block.strip().split('\n'); key = lines[0][1:].strip()
            e = dict(ziele=[], einstieg='', abschnitte=[], bilder=[], begriffe=[], beispiel='', merke='', falle='', test=[])
            for l in lines[1:]:
                tag, _, text = l.partition(' ')
                teil = [x.strip() for x in text.split(' | ')]
                if tag == '=': e['abschnitte'].append(dict(titel=text, punkte=[]))
                elif tag == '-':
                    if not e['abschnitte']: e['abschnitte'].append(dict(titel='Das Wichtigste', punkte=[]))
                    e['abschnitte'][-1]['punkte'].append(text)
                elif tag == 'Z': e['ziele'].append(text)
                elif tag == 'E': e['einstieg'] = text
                elif tag == 'B':
                    # Reihenfolge: von Commons geladene Datei (bilder/extern/, mit Nachweis) vor eigener Zeichnung (bilder/).
                    ext = KD/'bilder/extern'/teil[0]; eigen = KD/'bilder'/teil[0]
                    if teil[0] in nachweise and ext.exists():
                        n = nachweise[teil[0]]
                        ziel = ROOT/'app/public/bilder'/meta['id']; ziel.mkdir(parents=True, exist_ok=True); shutil.copy(ext, ziel/teil[0])
                        e['bilder'].append(dict(src=f"./bilder/{meta['id']}/{teil[0]}", datei=str(ext), text=teil[1] if len(teil) > 1 else '',
                                                nachweis=f"{n['autor']}, {n['lizenz']}, via Wikimedia Commons", link=n['seite'], nach=len(e['abschnitte']) - 1))
                    elif eigen.exists():
                        if eigen.suffix != '.svg': errors.append(f'Lernen {key}: eigene Abbildungen müssen SVG sein ({teil[0]})'); continue
                        e['bilder'].append(dict(svg=eigen.read_text(encoding='utf8'), text=teil[1] if len(teil) > 1 else '', nachweis='Eigene Darstellung', nach=len(e['abschnitte']) - 1))
                    elif teil[0] in extern: offen.add(teil[0])          # in extern.tsv vorgesehen, aber noch nicht geladen
                    else: errors.append(f'Lernen {key}: Abbildung {teil[0]} fehlt')
                elif tag == 'T' and len(teil) == 2: e['begriffe'].append(teil)
                elif tag == 'F' and len(teil) == 2: e['test'].append(teil)
                elif tag == '>': e['beispiel'] = text.removeprefix('Beispiel: ')
                elif tag == '!': e['merke'] = text.removeprefix('Merke: ')
                elif tag == '?': e['falle'] = text.removeprefix('Falle: ')
                else: errors.append(f'Lernen {key}: unbekannte Zeile {l[:30]!r}')
            e['punkte'] = [p for a in e['abschnitte'] for p in a['punkte']]
            if key in videos: e['video'] = videos[key]
            if key not in kat or key in lernen: errors.append(f'Lernen {key}: unbekannt oder doppelt')
            if len(e['punkte']) < 3 or not e['merke'] or not e['falle']: errors.append(f'Lernen {key}: unvollständig')
            lernen[key] = e
    ohne = [k for k in kat if k not in lernen]
    voll = sum(1 for e in lernen.values() if e['ziele'] and e['test'])
    print(f'Lektionen: {len(lernen)}/{len(kat)} (davon {voll} ausgebaut, {sum(len(e["bilder"]) for e in lernen.values())} Abbildungen)' + (f' | fehlend: {ohne}' if ohne else '') + f' | Videos: {len(videos)}')
    if extern: print(f'Fremde Abbildungen: {len(nachweise)} geladen' + (f' | noch nicht geladen (scripts/hole_bilder.py): {sorted(set(extern) - set(nachweise))}' if set(extern) - set(nachweise) else ''))
    if errors or ohne:
        print('\n'.join(errors)); return None
    faecher = {f['name'] for f in meta['faecher']}
    fremd = {k['fach'] for k in kat.values()} - faecher
    if fremd: print('Fach ohne Eintrag in kurs.json:', fremd); return None
    # Abschnitte für Lernzettel: je Fach (f1, f2 …) und je Oberthema (s01, s02 …), sofern ein Fach mehrere hat.
    zettel = []
    for i, f in enumerate(meta['faecher'], 1):
        keys = [k for k in kat if kat[k]['fach'] == f['name']]
        zettel.append(dict(id=f'f{i}', fach=f['name'], titel=f['name'], keys=keys))
        ober = list(dict.fromkeys(kat[k]['ober'] for k in keys))
        if len(ober) > 1:
            for o in ober: zettel.append(dict(id=f's{len(zettel):02d}', fach=f['name'], titel=o, keys=[k for k in keys if kat[k]['ober'] == o]))
    return dict(meta, katalog=kat, fragen=qs, lernen=lernen, zettel=zettel)

kurse = [build(d) for d in sorted((ROOT/'content/kurse').iterdir()) if (d/'kurs.json').exists()]
if None in kurse: sys.exit(1)
out = ROOT/'app/src/data.json'; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(dict(kurse=kurse), ensure_ascii=False), encoding='utf8')
print('OK ->', out.relative_to(ROOT))
