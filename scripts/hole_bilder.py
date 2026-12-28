#!/usr/bin/env python3
"""Lädt die in bilder/extern.tsv genannten Abbildungen von Wikimedia Commons samt Lizenzangaben.

    python3 scripts/hole_bilder.py [kurs-id]

Je Zeile in extern.tsv: lokaler Dateiname <Tab> Dateititel auf Commons. Die Datei landet unter
bilder/extern/<lokaler Dateiname>; Urheber, Lizenz und Quellseite werden aus den Metadaten von Commons
gelesen und in bilder/extern/nachweise.json geschrieben. Der Build verwendet eine geladene Datei anstelle
der gleichnamigen eigenen Zeichnung und setzt den Nachweis unter die Abbildung.

Abbruch, wenn eine Datei fehlt oder ihre Lizenz nicht frei verwendbar ist (erlaubt: gemeinfrei, CC0,
CC BY, CC BY-SA).
"""
import html, json, pathlib, re, sys, urllib.parse, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
kurs = sys.argv[1] if len(sys.argv) > 1 else 'tmsnat'
BILDER = ROOT/'content/kurse'/kurs/'bilder'
ZIEL = BILDER/'extern'; ZIEL.mkdir(exist_ok=True)
UA = {'User-Agent': 'Lernwerk-Bildimport/1.0 (privates Lernprojekt)'}
FREI = re.compile(r'^(public domain|pd\b|cc0|cc by(-sa)? \d)', re.I)

def hole(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read()

def text(wert):
    """Metadatenfeld von Commons (HTML) als einfacher Text."""
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', wert or ''))).strip()

nachweise = {}
for zeile in (BILDER/'extern.tsv').read_text(encoding='utf8').splitlines():
    if not zeile.strip(): continue
    lokal, titel = zeile.split('\t')
    api = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', titles=f'File:{titel}', prop='imageinfo', iiprop='url|extmetadata', format='json', redirects=1))
    seite = next(iter(json.loads(hole(api))['query']['pages'].values()))
    if 'imageinfo' not in seite: sys.exit(f'{titel}: auf Commons nicht gefunden')
    info = seite['imageinfo'][0]; meta = info['extmetadata']
    lizenz = text(meta.get('LicenseShortName', {}).get('value'))
    if not FREI.match(lizenz): sys.exit(f'{titel}: Lizenz „{lizenz}“ ist nicht in der Liste der erlaubten Lizenzen')
    (ZIEL/lokal).write_bytes(hole(info['url']))
    nachweise[lokal] = dict(titel=titel, autor=text(meta.get('Artist', {}).get('value')) or 'unbekannt', lizenz=lizenz,
                            lizenz_url=text(meta.get('LicenseUrl', {}).get('value')), seite=info['descriptionurl'])
    print(f'OK  {lokal:22} {lizenz:16} {nachweise[lokal]["autor"][:60]}')
(ZIEL/'nachweise.json').write_text(json.dumps(nachweise, ensure_ascii=False, indent=2), encoding='utf8')
print(f'{len(nachweise)} Abbildungen geladen. Jetzt „make“ ausführen.')
