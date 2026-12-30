#!/usr/bin/env python3
"""Draws the figures of the TMSnat course as SVG into content/courses/tmsnat/figures/.

The files are committed; this script is only needed to change a figure or to add new ones in the same
style. All drawings are our own simplified diagrams. The labels are German because the course is German.
"""
import math, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent/'content/courses/tmsnat/figures'
INK = '#1c1642'
def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Nunito Variable, Nunito, DejaVu Sans, sans-serif" font-size="15" fill="{INK}">'
            f'<rect width="{w}" height="{h}" rx="14" fill="#ffffff"/>' + ''.join(body) + '</svg>')
def lab(px, py, tx, ty, text, anchor='start', bold=False):
    """Beschriftung bei (tx, ty) mit Hinweislinie zum Punkt (px, py)."""
    ex = tx - 6 if anchor == 'start' else tx + 6
    return (f'<line x1="{px}" y1="{py}" x2="{ex}" y2="{ty - 5}" stroke="{INK}" stroke-width="1.4"/><circle cx="{px}" cy="{py}" r="3.2" fill="{INK}"/>'
            f'<text x="{tx}" y="{ty}" text-anchor="{anchor}"{" font-weight=\"800\"" if bold else ""}>{text}</text>')
def txt(x, y, text, anchor='middle', size=15, bold=False, fill=INK):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"{" font-weight=\"800\"" if bold else ""}>{text}</text>'
def dots(points, r=3, fill='#495057'):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>' for x, y in points)
def mito(cx, cy, rot):
    return (f'<g transform="translate({cx} {cy}) rotate({rot})"><ellipse rx="44" ry="21" fill="#ffc9c9" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M-30 0 l8 -11 l8 22 l8 -22 l8 22 l8 -22 l8 22 l8 -11" fill="none" stroke="#e03131" stroke-width="2.5" stroke-linejoin="round"/></g>')
def chromo(cx, cy, col, s=1.0, rot=0):
    """Zwei-Chromatiden-Chromosom (X-Form)."""
    a = 13 * s
    return (f'<g transform="translate({cx} {cy}) rotate({rot})" stroke="{col}" stroke-width="{6*s}" stroke-linecap="round">'
            f'<line x1="{-a*.6}" y1="{-a}" x2="{a*.6}" y2="{a}"/><line x1="{a*.6}" y1="{-a}" x2="{-a*.6}" y2="{a}"/></g>')
def chromatid(cx, cy, col, rot=0, s=1.0):
    return f'<line x1="{cx}" y1="{cy-11*s}" x2="{cx}" y2="{cy+11*s}" transform="rotate({rot} {cx} {cy})" stroke="{col}" stroke-width="{6*s}" stroke-linecap="round"/>'
def arrow(x1, y1, x2, y2, w=2.5):
    ang = math.atan2(y2 - y1, x2 - x1); L = 10
    p = [(x2, y2), (x2 - L*math.cos(ang - .45), y2 - L*math.sin(ang - .45)), (x2 - L*math.cos(ang + .45), y2 - L*math.sin(ang + .45))]
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 6*math.cos(ang)}" y2="{y2 - 6*math.sin(ang)}" stroke="{INK}" stroke-width="{w}"/>'
            f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{INK}"/>')
PUR, ORA = '#7048e8', '#f76707'

# 1 Animal cell
b = [f'<ellipse cx="380" cy="215" rx="215" ry="175" fill="#fff3bf" stroke="{INK}" stroke-width="4"/>']
b += [f'<circle cx="340" cy="205" r="64" fill="#e5dbff" stroke="{INK}" stroke-width="3" stroke-dasharray="9 4"/><circle cx="352" cy="216" r="19" fill="#9775fa" stroke="{INK}" stroke-width="2"/>']
for i, (x, q) in enumerate([(414, 44), (434, 56), (454, 66)]):   # raues ER
    b.append(f'<path d="M{x} {150 - i*9} q{q} {55 + i*9} 0 {110 + i*18}" fill="none" stroke="#ffa94d" stroke-width="8" stroke-linecap="round"/>')
b.append(dots([(437, 165), (441, 205), (437, 245), (462, 160), (468, 205), (462, 252), (486, 170), (492, 212), (486, 250)], 3.2))
b += [f'<path d="M180 268 q16 -22 32 0 t32 0 t32 0" fill="none" stroke="#74c0fc" stroke-width="8" stroke-linecap="round"/><path d="M196 292 q16 -22 32 0 t32 0" fill="none" stroke="#74c0fc" stroke-width="8" stroke-linecap="round"/>']
for i in range(4):   # Golgi
    b.append(f'<path d="M{222 - i*4} {108 + i*13} q{44 + i*4} -20 {88 + i*8} 0" fill="none" stroke="#f06595" stroke-width="7" stroke-linecap="round"/>')
b.append(''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fcc2d7" stroke="{INK}" stroke-width="1.8"/>' for x, y in [(328, 96), (346, 112), (212, 92)]))
b += [mito(470, 318, -24), mito(400, 82, 12)]
b.append(''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b2f2bb" stroke="{INK}" stroke-width="2.2"/>' for x, y, r in [(222, 205, 15), (372, 330, 13)]))
b.append(f'<g stroke="{INK}" stroke-width="2" fill="#ced4da"><rect x="292" y="304" width="26" height="10" rx="3"/><rect x="322" y="294" width="10" height="26" rx="3"/></g>')
b.append(dots([(250, 240), (270, 160), (300, 340), (520, 250), (540, 200), (430, 350), (250, 330), (505, 130)], 3.2))
b += [lab(222, 124, 118, 96, 'Golgi-Apparat', 'end'), lab(208, 205, 118, 196, 'Lysosom', 'end'), lab(184, 268, 118, 262, 'glattes ER', 'end'),
      lab(300, 312, 118, 352, 'Zentriolen', 'end'), lab(250, 330, 118, 392, 'Ribosomen', 'end'),
      lab(430, 86, 640, 66, 'Mitochondrium'), lab(390, 170, 640, 112, 'Zellkern'), lab(360, 224, 640, 152, 'Nucleolus'),
      lab(492, 212, 640, 216, 'raues ER'), lab(545, 300, 640, 272, 'Zytoplasma'), lab(577, 290, 640, 330, 'Zellmembran')]
(OUT/'tierzelle.svg').write_text(svg(790, 420, b), encoding='utf8')

# 2 Bacterium
b = [f'<path d="M675 150 q30 -26 52 0 t50 0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' if False else '',
     f'<path d="M560 190 q26 -30 52 0 t52 0 t52 0" fill="none" stroke="#5c940d" stroke-width="4" stroke-linecap="round"/>',
     ''.join(f'<line x1="{x}" y1="{y}" x2="{x + dx}" y2="{y + dy}" stroke="#5c940d" stroke-width="2.5" stroke-linecap="round"/>' for x, y, dx, dy in [(260, 108, -6, -22), (320, 100, 0, -24), (390, 100, 4, -24), (460, 106, 8, -22), (280, 276, -6, 22), (350, 282, 0, 24), (430, 280, 6, 22)]),
     f'<rect x="200" y="100" width="370" height="180" rx="90" fill="#d8f5a2" stroke="{INK}" stroke-width="4"/>',
     f'<rect x="214" y="114" width="342" height="152" rx="76" fill="#fff9db" stroke="#e8590c" stroke-width="3.5"/>',
     f'<path d="M330 170 q30 -40 60 -4 q34 -30 52 8 q30 30 -8 46 q-20 34 -56 8 q-40 20 -52 -16 q-24 -22 4 -42z" fill="none" stroke="{PUR}" stroke-width="4" stroke-linejoin="round"/>',
     f'<circle cx="270" cy="160" r="12" fill="none" stroke="{PUR}" stroke-width="3.5"/><circle cx="500" cy="226" r="10" fill="none" stroke="{PUR}" stroke-width="3.5"/>',
     dots([(250, 210), (285, 236), (300, 140), (470, 150), (505, 180), (450, 240), (330, 245), (410, 138)], 3.4)]
b += [lab(260, 96, 150, 60, 'Pili (Haftfäden)', 'end'), lab(206, 150, 150, 130, 'Zellwand (Murein)', 'end'), lab(217, 215, 150, 215, 'Zellmembran', 'end'),
      lab(250, 210, 150, 290, 'Ribosomen (70S)', 'end'), lab(270, 172, 150, 350, 'Plasmid', 'end'),
      lab(420, 190, 600, 80, 'Nukleoid (ringförmige DNA)'), lab(400, 252, 600, 300, 'Zytoplasma'), lab(664, 190, 640, 250, 'Geißel')]
(OUT/'bakterium.svg').write_text(svg(830, 380, b), encoding='utf8')

# 3 Membrane with transport
b = [txt(30, 44, 'außen (extrazellulär): viel Na⁺', 'start', 15, True), txt(30, 396, 'innen (Zytosol): viel K⁺', 'start', 15, True)]
for x in range(40, 770, 26):
    if 218 < x < 284 or 440 < x < 548 or 620 < x < 702: continue
    b.append(f'<g stroke="{INK}" stroke-width="1.8"><line x1="{x-4}" y1="160" x2="{x-4}" y2="205"/><line x1="{x+4}" y1="160" x2="{x+4}" y2="205"/><line x1="{x-4}" y1="215" x2="{x-4}" y2="260"/><line x1="{x+4}" y1="215" x2="{x+4}" y2="260"/>'
             f'<circle cx="{x}" cy="150" r="10" fill="#ffd43b"/><circle cx="{x}" cy="270" r="10" fill="#ffd43b"/></g>')
b += [f'<g stroke="{INK}" stroke-width="2.5" fill="#a5d8ff"><rect x="224" y="132" width="24" height="156" rx="10"/><rect x="254" y="132" width="24" height="156" rx="10"/></g>',
      f'<rect x="454" y="124" width="74" height="172" rx="30" fill="#d0bfff" stroke="{INK}" stroke-width="2.5"/>',
      f'<rect x="632" y="132" width="58" height="156" rx="22" fill="#b2f2bb" stroke="{INK}" stroke-width="2.5"/>',
      arrow(251, 100, 251, 312), txt(251, 88, 'Ionenkanal', 'middle', 14, True), txt(251, 342, 'passiv, mit dem Gefälle', 'middle', 13),
      arrow(358, 112, 358, 300, 2), txt(358, 100, 'O₂, CO₂', 'middle', 14, True), txt(358, 364, 'einfache Diffusion', 'middle', 13),
      arrow(476, 300, 476, 100), txt(446, 122, '3 Na⁺', 'end', 14, True), arrow(506, 120, 506, 314), txt(536, 312, '2 K⁺', 'start', 14, True),
      txt(491, 88, 'Na⁺/K⁺-ATPase', 'middle', 14, True), txt(491, 342, 'aktiv, verbraucht ATP', 'middle', 13),
      arrow(661, 100, 661, 312), txt(661, 88, 'Carrier', 'middle', 14, True), txt(661, 364, 'erleichterte Diffusion', 'middle', 13),
      lab(66, 150, 36, 104, 'hydrophiler Kopf', 'start'), lab(92, 238, 36, 312, 'hydrophobe Schwänze', 'start')]
(OUT/'membran.svg').write_text(svg(790, 416, b), encoding='utf8')

# 4 Mitosis
b = []
namen = [('Prophase', 'Chromosomen verdichten sich,', 'Spindel entsteht'), ('Metaphase', 'Chromosomen in der', 'Äquatorialebene'), ('Anaphase', 'Schwesterchromatiden', 'werden getrennt'), ('Telophase', 'neue Kernhüllen,', 'Zelle schnürt sich ein')]
for i, (n, t1, t2) in enumerate(namen):
    cx = 110 + i * 195; cy = 150
    if i < 3: b.append(arrow(cx + 88, cy, cx + 108, cy))
    if i == 3:
        b.append(f'<path d="M{cx-78} {cy} a44 62 0 0 1 78 -40 a44 62 0 0 1 78 40 a44 62 0 0 1 -78 40 a44 62 0 0 1 -78 -40z" fill="#fff3bf" stroke="{INK}" stroke-width="3.5"/>')
        for dx in (-40, 40):
            b.append(f'<circle cx="{cx+dx}" cy="{cy}" r="27" fill="#e5dbff" stroke="{INK}" stroke-width="2.5" stroke-dasharray="7 4"/>')
            b += [chromatid(cx + dx - 9, cy - 4, PUR, 20, .8), chromatid(cx + dx + 8, cy + 3, ORA, -25, .8), chromatid(cx + dx, cy + 8, PUR, 70, .8), chromatid(cx + dx + 2, cy - 12, ORA, 95, .8)]
    else:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="78" fill="#fff3bf" stroke="{INK}" stroke-width="3.5"/>')
    if i == 0:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="50" fill="#e5dbff" stroke="{INK}" stroke-width="2.5" stroke-dasharray="7 5"/>')
        b += [chromo(cx - 20, cy - 16, PUR, 1, 15), chromo(cx + 18, cy - 20, ORA, 1, -20), chromo(cx - 14, cy + 22, ORA, 1, 40), chromo(cx + 22, cy + 18, PUR, 1, -10)]
    if i in (1, 2):
        for py in (cy - 66, cy + 66):
            b.append(f'<circle cx="{cx}" cy="{py}" r="5" fill="{INK}"/>')
            for dx in (-45, -15, 15, 45): b.append(f'<line x1="{cx}" y1="{py}" x2="{cx+dx}" y2="{cy + (-22 if (py < cy and i == 2) else 22 if i == 2 else 0)}" stroke="#868e96" stroke-width="1.3"/>')
    if i == 1:
        for dx, c in zip((-45, -15, 15, 45), (PUR, ORA, PUR, ORA)): b.append(chromo(cx + dx, cy, c, .85))
    if i == 2:
        for dx, c in zip((-45, -15, 15, 45), (PUR, ORA, PUR, ORA)):
            b.append(f'<path d="M{cx+dx-8} {cy-34} l8 12 l8 -12" fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>')
            b.append(f'<path d="M{cx+dx-8} {cy+34} l8 -12 l8 12" fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>')
    b += [txt(cx, 262, n, 'middle', 17, True), txt(cx, 284, t1, 'middle', 13), txt(cx, 301, t2, 'middle', 13)]
b.append(txt(402, 36, 'Mitose: aus einer Zelle werden zwei genetisch gleiche Zellen (hier mit 4 Chromosomen)', 'middle', 15, True))
(OUT/'mitose.svg').write_text(svg(805, 320, b), encoding='utf8')

# 5 Meiosis
def cell(cx, cy, r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff3bf" stroke="{INK}" stroke-width="3"/>'
b = [cell(240, 70, 46), chromo(224, 70, PUR), chromo(258, 70, ORA), arrow(215, 112, 150, 158), arrow(265, 112, 330, 158),
     cell(140, 196, 38), chromo(140, 196, PUR), cell(340, 196, 38), chromo(340, 196, ORA)]
for x0, c in ((140, PUR), (340, ORA)):
    b += [arrow(x0 - 14, 236, x0 - 44, 282), arrow(x0 + 14, 236, x0 + 44, 282), cell(x0 - 50, 314, 30), chromatid(x0 - 50, 314, c), cell(x0 + 50, 314, 30), chromatid(x0 + 50, 314, c)]
b += [txt(450, 58, 'Ausgangszelle: diploid (2n)', 'start', 15, True), txt(450, 78, 'DNA verdoppelt, jedes Chromosom hat 2 Chromatiden', 'start', 13),
      txt(450, 140, 'Meiose I (Reduktionsteilung)', 'start', 15, True, '#c2255c'), txt(450, 160, 'homologe Chromosomen werden getrennt', 'start', 13),
      txt(450, 192, 'haploid (n), noch 2 Chromatiden', 'start', 13), txt(450, 212, 'Mensch: 23 Chromosomen, 46 Chromatiden', 'start', 13),
      txt(450, 268, 'Meiose II (Äquationsteilung)', 'start', 15, True, '#c2255c'), txt(450, 288, 'Schwesterchromatiden werden getrennt', 'start', 13),
      txt(450, 320, '4 Keimzellen: haploid (n), 1 Chromatid', 'start', 13), txt(450, 340, 'Mensch: 23 Chromosomen, 23 Chromatiden', 'start', 13),
      f'<circle cx="466" cy="372" r="7" fill="{PUR}"/>', txt(480, 377, 'von der Mutter', 'start', 13), f'<circle cx="596" cy="372" r="7" fill="{ORA}"/>', txt(610, 377, 'vom Vater', 'start', 13)]
(OUT/'meiose.svg').write_text(svg(810, 400, b), encoding='utf8')

# 6 Blood groups
b = [txt(20, 34, 'AB0-System: Antigene auf den Erythrozyten, Antikörper im Plasma', 'start', 15, True)]
def antibody(x, y, col): return f'<path d="M{x} {y+16} v-14 l-9 -12 M{x} {y+2} l9 -12" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
BLAU, GRUEN = '#1c7ed6', '#2f9e44'
for i, (g, ag, ak) in enumerate([('A', 'A', ['B']), ('B', 'B', ['A']), ('AB', 'AB', []), ('0', '', ['A', 'B'])]):
    cx = 110 + i * 190
    b.append(f'<rect x="{cx-84}" y="52" width="168" height="300" rx="16" fill="#f8f9fa" stroke="{INK}" stroke-width="2"/>')
    b.append(txt(cx, 84, f'Blutgruppe {g}', 'middle', 17, True))
    b.append(f'<circle cx="{cx}" cy="150" r="38" fill="#ff8787" stroke="{INK}" stroke-width="3"/><circle cx="{cx}" cy="150" r="15" fill="#fa5252" opacity=".55"/>')
    k = 0
    for w in range(0, 360, 60):
        a = math.radians(w); x = cx + 46 * math.cos(a); y = 150 + 46 * math.sin(a)
        typ = (ag[k % len(ag)] if ag else None); k += 1
        if typ == 'A': b.append(f'<polygon points="{x:.0f},{y-8:.0f} {x-8:.0f},{y+6:.0f} {x+8:.0f},{y+6:.0f}" fill="{BLAU}" stroke="{INK}" stroke-width="1.5"/>')
        if typ == 'B': b.append(f'<rect x="{x-7:.0f}" y="{y-7:.0f}" width="14" height="14" fill="{GRUEN}" stroke="{INK}" stroke-width="1.5"/>')
    b.append(txt(cx, 226, 'Antigen: ' + (' und '.join(ag) if ag else 'keines'), 'middle', 14))
    if ak:
        for j, t in enumerate(ak): b.append(antibody(cx - 22 * (len(ak) - 1) + j * 44, 256, GRUEN if t == 'B' else BLAU))
    else: b.append(txt(cx, 276, '–', 'middle', 22))
    b.append(txt(cx, 310, 'Antikörper:', 'middle', 14)); b.append(txt(cx, 330, ' und '.join('Anti-' + t for t in ak) if ak else 'keine', 'middle', 14, True))
b += [f'<polygon points="40,372 32,386 48,386" fill="{BLAU}" stroke="{INK}" stroke-width="1.5"/>', txt(58, 386, 'Antigen A', 'start', 13), f'<rect x="150" y="372" width="14" height="14" fill="{GRUEN}" stroke="{INK}" stroke-width="1.5"/>', txt(172, 386, 'Antigen B', 'start', 13),
      txt(20, 414, 'Regel: Im Plasma sind die Antikörper gegen die Antigene, die man selbst nicht hat.', 'start', 14, True)]
(OUT/'blutgruppen.svg').write_text(svg(790, 432, b), encoding='utf8')

# 7 Virus: structure and replication
b = [txt(20, 34, 'Aufbau eines behüllten Virus', 'start', 15, True)]
cx, cy = 190, 170
for w in range(0, 360, 30):
    a = math.radians(w)
    b.append(f'<line x1="{cx+88*math.cos(a):.0f}" y1="{cy+88*math.sin(a):.0f}" x2="{cx+106*math.cos(a):.0f}" y2="{cy+106*math.sin(a):.0f}" stroke="#e03131" stroke-width="4" stroke-linecap="round"/><circle cx="{cx+110*math.cos(a):.0f}" cy="{cy+110*math.sin(a):.0f}" r="5" fill="#e03131"/>')
hexa = ' '.join(f'{cx+58*math.cos(math.radians(w)):.0f},{cy+58*math.sin(math.radians(w)):.0f}' for w in range(30, 390, 60))
b += [f'<circle cx="{cx}" cy="{cy}" r="88" fill="#ffec99" stroke="{INK}" stroke-width="3.5"/>', f'<polygon points="{hexa}" fill="#d0ebff" stroke="{INK}" stroke-width="3"/>',
      f'<path d="M{cx-30} {cy-10} q10 -26 20 0 t20 0 t20 0 M{cx-26} {cy+16} q10 -22 20 0 t20 0 t16 0" fill="none" stroke="{PUR}" stroke-width="4" stroke-linecap="round"/>',
      lab(cx + 96, cy - 55, 330, 70, 'Spikes (Oberflächenproteine)'), lab(cx + 76, cy - 20, 330, 120, 'Hülle (Lipidmembran)'), lab(cx + 48, cy + 26, 330, 196, 'Kapsid (Proteinhülle)'), lab(cx + 10, cy + 6, 330, 246, 'Erbgut: DNA oder RNA')]
schritte = ['Anheften', 'Eindringen', 'Vermehren', 'Zusammenbau', 'Freisetzung']
b.append(txt(20, 322, 'Vermehrung in der Wirtszelle', 'start', 15, True))
for i, s in enumerate(schritte):
    x = 20 + i * 156
    b.append(f'<rect x="{x}" y="336" width="138" height="44" rx="12" fill="#f3f0ff" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<circle cx="{x+20}" cy="358" r="12" fill="{PUR}"/>' + txt(x + 20, 363, str(i + 1), 'middle', 14, True, '#fff') + txt(x + 38, 363, s, 'start', 13))
    if i < 4: b.append(arrow(x + 140, 358, x + 156, 358, 2))
(OUT/'virus.svg').write_text(svg(800, 396, b), encoding='utf8')


def box(x, y, w, h, text, fill='#f3f0ff', size=14, bold=True, sub=None):
    t = txt(x + w/2, y + h/2 + (5 if not sub else -3), text, 'middle', size, bold)
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>' + t + (txt(x + w/2, y + h/2 + 15, sub, 'middle', 12) if sub else '')
def axes(x0, y0, x1, y1, xl, yl, dx=52):
    return arrow(x0, y0, x1 + 14, y0, 2.2) + arrow(x0, y0, x0, y1 - 14, 2.2) + txt((x0 + x1) / 2, y0 + 44, xl, 'middle', 14, True) + f'<text x="{x0-dx}" y="{(y0+y1)/2}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 {x0-dx} {(y0+y1)/2})">{yl}</text>'
def curve(pts, col, w=4, dash=''):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{" stroke-dasharray=\"" + dash + "\"" if dash else ""}/>'

# 8 Eye
b = [
     f'<path d="M470 282 L575 332" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M470 282 L575 332" stroke="#ffd8a8" stroke-width="16" stroke-linecap="round"/>',
     f'<circle cx="340" cy="215" r="150" fill="#f8f9fa" stroke="{INK}" stroke-width="4"/>',
     f'<path d="M366 78 A140 140 0 0 1 366 352" fill="none" stroke="#f08c00" stroke-width="7"/>',
     f'<path d="M226 120 Q150 215 226 310" fill="#e7f5ff" stroke="{INK}" stroke-width="4"/>',
     f'<ellipse cx="236" cy="215" rx="22" ry="50" fill="#a5d8ff" stroke="{INK}" stroke-width="3"/>',
     f'<line x1="212" y1="136" x2="222" y2="170" stroke="#845ef7" stroke-width="8" stroke-linecap="round"/><line x1="212" y1="294" x2="222" y2="260" stroke="#845ef7" stroke-width="8" stroke-linecap="round"/>',
     f'<circle cx="246" cy="146" r="11" fill="#ffa8a8" stroke="{INK}" stroke-width="2.2"/><circle cx="246" cy="284" r="11" fill="#ffa8a8" stroke="{INK}" stroke-width="2.2"/>',
     f'<line x1="244" y1="156" x2="238" y2="166" stroke="{INK}" stroke-width="1.6"/><line x1="244" y1="274" x2="238" y2="264" stroke="{INK}" stroke-width="1.6"/>',
     f'<line x1="40" y1="170" x2="236" y2="196" stroke="#f59f00" stroke-width="2.5" stroke-dasharray="7 5"/><line x1="236" y1="196" x2="486" y2="215" stroke="#f59f00" stroke-width="2.5" stroke-dasharray="7 5"/>',
     f'<line x1="40" y1="260" x2="236" y2="234" stroke="#f59f00" stroke-width="2.5" stroke-dasharray="7 5"/><line x1="236" y1="234" x2="486" y2="215" stroke="#f59f00" stroke-width="2.5" stroke-dasharray="7 5"/>',
     f'<circle cx="486" cy="215" r="6" fill="#e03131"/><circle cx="466" cy="282" r="6" fill="{INK}"/>', txt(360, 150, 'Glaskörper', 'middle', 14),
     lab(214, 150, 150, 70, 'Iris', 'end'), lab(196, 185, 150, 120, 'Hornhaut', 'end'), lab(220, 232, 150, 330, 'Pupille', 'end'), lab(236, 250, 150, 380, 'Linse', 'end'),
     lab(250, 138, 300, 40, 'Ziliarmuskel'), lab(241, 270, 300, 400, 'Zonulafasern'),
     lab(478, 150, 610, 110, 'Netzhaut'), lab(486, 215, 610, 190, 'Fovea (schärfstes Sehen)'), lab(466, 282, 610, 262, 'blinder Fleck'), lab(560, 325, 610, 340, 'Sehnerv'),
     txt(40, 150, 'Licht', 'start', 14, True, '#e67700')]
(OUT/'auge.svg').write_text(svg(810, 420, b), encoding='utf8')

# 9 Ear
spir = [(520 + (58 - 20 * t / math.pi) * math.cos(t), 252 + (58 - 20 * t / math.pi) * math.sin(t)) for t in [i * 0.15 for i in range(0, 54)]]
b = [f'<path d="M96 110 q-66 100 0 200 q34 -30 22 -100 q12 -70 -22 -100z" fill="#ffd8a8" stroke="{INK}" stroke-width="3"/>',
     f'<rect x="104" y="195" width="196" height="40" fill="#fff4e6" stroke="{INK}" stroke-width="2.5"/>',
     f'<rect x="300" y="150" width="122" height="130" rx="14" fill="#e7f5ff" stroke="{INK}" stroke-width="2.5"/>',
     f'<path d="M384 280 L420 362" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><path d="M384 280 L420 362" stroke="#a5d8ff" stroke-width="12" stroke-linecap="round"/>',
     f'<line x1="300" y1="182" x2="300" y2="248" stroke="#e03131" stroke-width="6" stroke-linecap="round"/>',
     f'<polyline points="304,216 336,194 366,206 414,215" fill="none" stroke="#495057" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>',
     f'<line x1="422" y1="198" x2="422" y2="232" stroke="{PUR}" stroke-width="6" stroke-linecap="round"/>',
     ''.join(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="22" transform="rotate({r} {x} {y})" fill="none" stroke="#0ca678" stroke-width="8"/>' for x, y, r in [(468, 150, -35), (516, 128, 25), (540, 168, 80)]),
     curve(spir, PUR, 10), f'<path d="M576 250 L690 226" stroke="#fab005" stroke-width="12" stroke-linecap="round"/>',
     lab(74, 150, 40, 70, 'Ohrmuschel'), lab(180, 197, 130, 150, 'Gehörgang'), lab(300, 186, 130, 104, 'Trommelfell'),
     lab(350, 200, 300, 56, 'Hammer, Amboss, Steigbügel'), lab(404, 330, 300, 356, 'Ohrtrompete', 'end'),
     lab(530, 112, 610, 84, 'Bogengänge'), lab(566, 290, 610, 320, 'Schnecke (Cochlea)'), lab(660, 232, 640, 190, 'Hörnerv'), lab(422, 228, 440, 348, 'ovales Fenster')]
for x0, x1, t in [(40, 298, 'Außenohr'), (302, 420, 'Mittelohr'), (424, 600, 'Innenohr')]:
    b.append(f'<path d="M{x0} 392 v10 H{x1} v-10" fill="none" stroke="{INK}" stroke-width="2"/>' + txt((x0 + x1) / 2, 424, t, 'middle', 14, True))
(OUT/'ohr.svg').write_text(svg(800, 440, b), encoding='utf8')

# 10 Action potential
Y = lambda mv: 330 - (mv + 90) / 130 * 270
b = [axes(110, 330, 560, 60, 'Zeit (ms)', 'Membranpotenzial (mV)')]
for mv, t in [(30, '+30'), (0, '0'), (-55, '−55'), (-70, '−70')]:
    b.append(f'<line x1="110" y1="{Y(mv):.0f}" x2="560" y2="{Y(mv):.0f}" stroke="#adb5bd" stroke-width="1.3" stroke-dasharray="5 5"/>' + txt(100, Y(mv) + 5, t, 'end', 13))
for i in range(6): b.append(txt(110 + i * 90, 350, str(i), 'middle', 13))
b += [f'<path d="M110 288 L196 288 C214 288 222 266 232 244 C250 200 256 81 272 81 C292 81 300 200 330 280 C345 312 365 312 385 308 C410 303 440 289 470 288 L560 288" fill="none" stroke="{PUR}" stroke-width="4.5" stroke-linecap="round"/>',
      txt(574, Y(-55) + 5, 'Schwelle', 'start', 13), txt(574, Y(-70) + 5, 'Ruhepotenzial', 'start', 13),
      txt(130, 276, '1 Ruhe', 'start', 14, True), txt(238, 150, '2 Depolarisation', 'end', 14, True), txt(238, 168, 'Na⁺ strömt ein', 'end', 13),
      txt(318, 150, '3 Repolarisation', 'start', 14, True), txt(318, 168, 'K⁺ strömt aus', 'start', 13), txt(398, 278, '4 Hyperpolarisation', 'start', 14, True)]
(OUT/'aktionspotenzial.svg').write_text(svg(790, 390, b), encoding='utf8')

# 11 Hormone action
b = [txt(200, 34, 'wasserlösliches Hormon (z. B. Adrenalin)', 'middle', 15, True), txt(600, 34, 'fettlösliches Hormon (z. B. Testosteron)', 'middle', 15, True), f'<line x1="400" y1="16" x2="400" y2="404" stroke="#adb5bd" stroke-width="1.5" stroke-dasharray="6 6"/>']
for x0 in (30, 430):
    b.append(f'<rect x="{x0}" y="118" width="340" height="14" fill="#ffd43b" stroke="{INK}" stroke-width="2"/>' + txt(x0 + 336, 108, 'Zellmembran', 'end', 12) + txt(x0 + 4, 108, 'außen', 'start', 12) + txt(x0 + 4, 152, 'innen', 'start', 12))
b += [f'<rect x="178" y="96" width="44" height="58" rx="10" fill="#d0bfff" stroke="{INK}" stroke-width="2.5"/>', f'<circle cx="200" cy="78" r="15" fill="#ff8787" stroke="{INK}" stroke-width="2.5"/>',
      txt(232, 82, 'bindet am Rezeptor', 'start', 13), arrow(200, 158, 200, 192), box(100, 196, 200, 44, 'second messenger', '#e7f5ff', 14, True, 'z. B. cAMP'), arrow(200, 242, 200, 272),
      box(100, 276, 200, 40, 'Enzyme werden aktiviert', '#e7f5ff', 13, False), arrow(200, 318, 200, 346), box(80, 350, 240, 40, 'schnelle Wirkung (Sekunden)', '#d8f5a2', 14)]
b += [f'<circle cx="600" cy="78" r="15" fill="#ffa94d" stroke="{INK}" stroke-width="2.5"/>', txt(632, 82, 'Hormon dringt ein', 'start', 13), arrow(600, 96, 600, 172),
      f'<rect x="574" y="176" width="52" height="34" rx="10" fill="#d0bfff" stroke="{INK}" stroke-width="2.5"/>', txt(636, 198, 'Rezeptor in der Zelle', 'start', 13), arrow(600, 212, 600, 246),
      f'<ellipse cx="600" cy="292" rx="150" ry="44" fill="#e5dbff" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8 4"/>', txt(600, 286, 'Zellkern: Gene werden abgelesen', 'middle', 14, True), txt(600, 306, 'neue Proteine entstehen', 'middle', 13),
      arrow(600, 338, 600, 348), box(480, 352, 240, 40, 'langsame Wirkung (Stunden)', '#d8f5a2', 14)]
(OUT/'hormone.svg').write_text(svg(800, 410, b), encoding='utf8')

# 12 Enzyme kinetics
X = lambda s: 110 + s * 44; V = lambda v: 330 - v * 250
mm = lambda vmax, km: [(X(s / 10), V(vmax * (s / 10) / (km + s / 10))) for s in range(0, 101)]
b = [axes(110, 330, 550, 60, 'Substratkonzentration', 'Reaktionsgeschwindigkeit', 86),
     f'<line x1="110" y1="{V(1)}" x2="550" y2="{V(1)}" stroke="#adb5bd" stroke-width="1.3" stroke-dasharray="5 5"/>' + txt(100, V(1) + 5, 'Vmax', 'end', 13, True),
     f'<line x1="110" y1="{V(.5)}" x2="{X(1)}" y2="{V(.5)}" stroke="#adb5bd" stroke-width="1.3" stroke-dasharray="5 5"/><line x1="{X(1)}" y1="{V(.5)}" x2="{X(1)}" y2="330" stroke="#adb5bd" stroke-width="1.3" stroke-dasharray="5 5"/>',
     txt(100, V(.5) + 5, '½ Vmax', 'end', 13), txt(X(1), 348, 'Km', 'middle', 13, True),
     curve(mm(1, 1), PUR), curve(mm(1, 3), '#f76707'), curve(mm(.5, 1), '#0ca678'),
     f'<line x1="580" y1="120" x2="610" y2="120" stroke="{PUR}" stroke-width="4"/>', txt(618, 125, 'ohne Hemmstoff', 'start', 13),
     f'<line x1="580" y1="170" x2="610" y2="170" stroke="#f76707" stroke-width="4"/>', txt(618, 168, 'kompetitiv:', 'start', 13, True), txt(618, 186, 'Km steigt, Vmax gleich', 'start', 13),
     f'<line x1="580" y1="232" x2="610" y2="232" stroke="#0ca678" stroke-width="4"/>', txt(618, 230, 'nichtkompetitiv:', 'start', 13, True), txt(618, 248, 'Vmax sinkt, Km gleich', 'start', 13)]
(OUT/'enzymkinetik.svg').write_text(svg(810, 390, b), encoding='utf8')

# 13 Cellular respiration
b = [txt(30, 34, 'Zytosol', 'start', 15, True), box(30, 60, 120, 44, 'Glucose', '#fff3bf'), arrow(152, 82, 196, 82), box(200, 52, 150, 60, 'Glykolyse', '#ffd8a8', 15, True, '2 ATP, 2 NADH'), arrow(352, 82, 396, 82), box(400, 60, 130, 44, '2 Pyruvat', '#fff3bf'),
     arrow(530, 70, 610, 50, 2), box(614, 26, 160, 44, 'Lactat', '#ffe3e3', 14, True, 'ohne O₂, NAD⁺ zurück'),
     f'<rect x="30" y="150" width="744" height="236" rx="26" fill="#fff5f5" stroke="{INK}" stroke-width="3"/>', txt(50, 180, 'Mitochondrium', 'start', 15, True),
     arrow(465, 106, 465, 196), txt(476, 142, 'mit O₂', 'start', 13),
     box(390, 200, 150, 50, 'Acetyl-CoA', '#fff3bf', 14, True, 'CO₂ + NADH'), arrow(388, 225, 304, 225),
     f'<circle cx="220" cy="262" r="80" fill="#d0bfff" stroke="{INK}" stroke-width="2.5"/>', txt(220, 246, 'Citratzyklus', 'middle', 16, True), txt(220, 268, 'je Acetyl-CoA:', 'middle', 12), txt(220, 286, '2 CO₂, 3 NADH,', 'middle', 12), txt(220, 302, '1 FADH₂, 1 GTP', 'middle', 12),
     f'<path d="M296 290 Q420 350 546 320" fill="none" stroke="{INK}" stroke-width="2.5"/>', arrow(540, 322, 552, 318), txt(420, 356, 'NADH und FADH₂ liefern Elektronen', 'middle', 13),
     box(556, 270, 200, 70, 'Atmungskette', '#b2f2bb', 15, True, 'O₂ → H₂O, etwa 26–28 ATP'), txt(656, 258, 'innere Membran', 'middle', 12)]
(OUT/'zellatmung.svg').write_text(svg(804, 410, b), encoding='utf8')

# 14 Energy systems over time (schematic)
X = lambda t: 100 + t * 3.0; V = lambda v: 320 - v * 230
ts = [i * 1.0 for i in range(0, 181)]
b = [axes(100, 320, 640, 70, 'Belastungsdauer bei maximalem Einsatz', 'Anteil an der Energie'),
     curve([(X(t), V(math.exp(-t / 9))) for t in ts], '#e03131'), curve([(X(t), V(.85 * (t / 28) * math.exp(1 - t / 28))) for t in ts], '#f59f00'), curve([(X(t), V(1 - math.exp(-t / 55))) for t in ts], '#1c7ed6')]
for t, l in [(0, '0'), (10, '10 s'), (60, '1 min'), (120, '2 min'), (180, '3 min')]: b.append(f'<line x1="{X(t)}" y1="320" x2="{X(t)}" y2="326" stroke="{INK}" stroke-width="2"/>' + txt(X(t), 342, l, 'middle', 13))
b += [txt(118, 62, 'Kreatinphosphat', 'start', 14, True, '#e03131'), txt(205, 112, 'anaerobe Glykolyse', 'start', 14, True, '#e67700'), txt(430, 96, 'aerob (Glucose, Fettsäuren)', 'start', 14, True, '#1c7ed6'),
      txt(660, 140, 'Sprint 100 m:', 'start', 13, True), txt(660, 158, 'Kreatinphosphat', 'start', 13), txt(660, 200, '400 m:', 'start', 13, True), txt(660, 218, 'Glykolyse, Laktat', 'start', 13), txt(660, 260, 'ab etwa 2 min:', 'start', 13, True), txt(660, 278, 'überwiegend aerob', 'start', 13),
      txt(100, 392, 'Schematische Darstellung; die Systeme arbeiten immer gleichzeitig, nur mit wechselndem Anteil.', 'start', 12)]
(OUT/'energiesysteme.svg').write_text(svg(810, 404, b), encoding='utf8')

# 15 Punnett square
b = [txt(250, 36, 'Kreuzung Aa × Aa', 'middle', 16, True), txt(290, 70, 'Keimzellen der Mutter', 'middle', 13), f'<text x="92" y="250" text-anchor="middle" font-size="13" transform="rotate(-90 92 250)">Keimzellen des Vaters</text>']
for i, g in enumerate('Aa'):
    b += [box(190 + i * 110, 84, 100, 46, g, '#e5dbff', 20), box(112, 140 + i * 110, 68, 100, g, '#e5dbff', 20)]
for r in range(2):
    for c in range(2):
        g = ''.join(sorted('Aa'[c] + 'Aa'[r])); b.append(box(190 + c * 110, 140 + r * 110, 100, 100, g, '#ffe3e3' if g == 'aa' else '#d8f5a2', 24))
b += [f'<rect x="460" y="92" width="24" height="24" rx="6" fill="#d8f5a2" stroke="{INK}" stroke-width="2"/>', txt(494, 110, 'dominanter Phänotyp (AA, Aa)', 'start', 14),
      f'<rect x="460" y="130" width="24" height="24" rx="6" fill="#ffe3e3" stroke="{INK}" stroke-width="2"/>', txt(494, 148, 'rezessiver Phänotyp (aa)', 'start', 14),
      txt(460, 210, 'Genotypen: AA : Aa : aa = 1 : 2 : 1', 'start', 14, True), txt(460, 240, 'Phänotypen: 3 : 1', 'start', 14, True),
      txt(460, 290, 'Jedes Feld hat die Wahrscheinlichkeit 1/4.', 'start', 13), txt(460, 312, 'Gesundes Kind zweier Träger:', 'start', 13), txt(460, 332, 'mit 2/3 selbst Träger (Aa).', 'start', 13)]
(OUT/'kreuzungsschema.svg').write_text(svg(800, 372, b), encoding='utf8')

# 16 Pedigree (autosomal recessive)
def person(x, y, mann, typ):
    f = {'krank': INK, 'gesund': '#fff', 'traeger': '#fff'}[typ]
    s = f'<rect x="{x-20}" y="{y-20}" width="40" height="40" fill="{f}" stroke="{INK}" stroke-width="3"/>' if mann else f'<circle cx="{x}" cy="{y}" r="21" fill="{f}" stroke="{INK}" stroke-width="3"/>'
    if typ == 'traeger': s += f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>'
    return s
b = [txt(30, 36, 'Stammbaum einer autosomal-rezessiven Erkrankung', 'start', 15, True),
     f'<path d="M160 100 H300 M230 100 V170 M110 170 H350 M110 170 V190 M190 170 V190 M270 170 V190 M350 170 V190" fill="none" stroke="{INK}" stroke-width="2.5"/>',
     person(140, 100, True, 'traeger'), person(320, 100, False, 'traeger'), person(110, 212, True, 'krank'), person(190, 212, False, 'traeger'), person(270, 212, True, 'gesund'), person(350, 212, False, 'traeger'),
     txt(60, 106, 'I', 'middle', 16, True), txt(60, 218, 'II', 'middle', 16, True), txt(140, 68, 'Aa', 'middle', 13), txt(320, 68, 'Aa', 'middle', 13),
     txt(110, 256, 'aa', 'middle', 13), txt(190, 256, 'Aa', 'middle', 13), txt(270, 256, 'AA', 'middle', 13), txt(350, 256, 'Aa', 'middle', 13),
     person(470, 80, True, 'gesund'), txt(500, 86, 'Mann', 'start', 14), person(470, 132, False, 'gesund'), txt(500, 138, 'Frau', 'start', 14),
     person(470, 184, True, 'krank'), txt(500, 190, 'betroffen', 'start', 14), person(470, 236, False, 'traeger'), txt(500, 242, 'gesunder Träger (Konduktor)', 'start', 14),
     txt(30, 300, 'Hinweis auf rezessiv: gesunde Eltern haben ein betroffenes Kind. Beide Eltern müssen dann Träger sein.', 'start', 13)]
(OUT/'stammbaum.svg').write_text(svg(800, 322, b), encoding='utf8')

# 17 DNA ladder
FARB = {'A': '#ff8787', 'T': '#74c0fc', 'G': '#8ce99a', 'C': '#ffd43b'}
b = [f'<rect x="120" y="70" width="18" height="290" rx="9" fill="#868e96"/><rect x="442" y="70" width="18" height="290" rx="9" fill="#868e96"/>',
     txt(129, 56, "5'", 'middle', 15, True), txt(129, 384, "3'", 'middle', 15, True), txt(451, 56, "3'", 'middle', 15, True), txt(451, 384, "5'", 'middle', 15, True)]
for i, (l, r) in enumerate(['AT', 'GC', 'TA', 'CG', 'AT', 'GC']):
    y = 92 + i * 46; n = 2 if l in 'AT' else 3
    b += [f'<rect x="138" y="{y-14}" width="128" height="28" rx="6" fill="{FARB[l]}" stroke="{INK}" stroke-width="2"/>' + txt(202, y + 5, {'A': 'Adenin', 'T': 'Thymin', 'G': 'Guanin', 'C': 'Cytosin'}[l], 'middle', 13, True),
          f'<rect x="314" y="{y-14}" width="128" height="28" rx="6" fill="{FARB[r]}" stroke="{INK}" stroke-width="2"/>' + txt(378, y + 5, {'A': 'Adenin', 'T': 'Thymin', 'G': 'Guanin', 'C': 'Cytosin'}[r], 'middle', 13, True)]
    for j in range(n): b.append(f'<line x1="270" y1="{y - 7 * (n - 1) / 2 + j * 7 - 0}" x2="310" y2="{y - 7 * (n - 1) / 2 + j * 7}" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
b += [lab(129, 200, 96, 200, 'Rückgrat', 'end'), txt(96, 218, '(Zucker +', 'end', 13), txt(96, 236, 'Phosphat)', 'end', 13),
      txt(500, 110, 'A paart mit T: 2 Wasserstoffbrücken', 'start', 14, True), txt(500, 150, 'G paart mit C: 3 Wasserstoffbrücken', 'start', 14, True),
      txt(500, 210, 'Die Stränge laufen gegenläufig', 'start', 14), txt(500, 230, "(antiparallel): 5'→3' und 3'→5'.", 'start', 14),
      txt(500, 290, 'In der Zelle ist die Leiter zur', 'start', 14), txt(500, 310, 'Doppelhelix verdreht.', 'start', 14)]
(OUT/'dna.svg').write_text(svg(810, 402, b), encoding='utf8')

# 18 Protein biosynthesis
b = [f'<ellipse cx="170" cy="150" rx="150" ry="112" fill="#e5dbff" stroke="{INK}" stroke-width="3" stroke-dasharray="9 4"/>', txt(170, 66, 'Zellkern', 'middle', 15, True),
     txt(60, 112, 'DNA (Matrize)', 'start', 13), box(60, 120, 220, 36, "3'- TAC GGA -5'", '#d0ebff', 16), arrow(170, 158, 170, 190), txt(182, 180, 'Transkription', 'start', 13, True),
     txt(60, 208, 'mRNA', 'start', 13), box(60, 214, 220, 36, "5'- AUG CCU -3'", '#ffe8cc', 16),
     arrow(284, 232, 408, 232), txt(346, 222, 'durch die Kernpore', 'middle', 12),
     txt(560, 66, 'Zytoplasma: Ribosom', 'middle', 15, True), f'<ellipse cx="560" cy="250" rx="150" ry="46" fill="#ffd8a8" stroke="{INK}" stroke-width="2.5"/><ellipse cx="560" cy="196" rx="110" ry="34" fill="#ffe8cc" stroke="{INK}" stroke-width="2.5"/>',
     box(450, 232, 220, 36, "5'- AUG CCU -3'", '#fff', 16), txt(505, 204, 'UAC', 'middle', 14, True), txt(615, 204, 'GGA', 'middle', 14, True), txt(560, 186, 'Anticodons der tRNA', 'middle', 12),
     arrow(560, 158, 560, 124), txt(572, 146, 'Translation', 'start', 13, True),
     box(450, 84, 100, 36, 'Met', '#b2f2bb', 16), f'<line x1="550" y1="102" x2="570" y2="102" stroke="{INK}" stroke-width="3"/>', box(570, 84, 100, 36, 'Pro', '#b2f2bb', 16), txt(684, 106, '… Protein', 'start', 14),
     txt(40, 320, 'Transkription: DNA → mRNA (komplementär, U statt T).', 'start', 14), txt(40, 344, 'Translation: je 3 Basen (Codon) → 1 Aminosäure; AUG ist das Startcodon (Methionin).', 'start', 14)]
(OUT/'proteinbiosynthese.svg').write_text(svg(800, 366, b), encoding='utf8')

# 19 PCR
T = lambda c: 300 - (c - 40) * 3.6
pts = [(90, T(72)), (120, T(95)), (200, T(95)), (240, T(55)), (320, T(55)), (350, T(72)), (450, T(72)), (480, T(95)), (520, T(95))]
b = [axes(90, 300, 520, 60, 'Zeit (ein Zyklus)', 'Temperatur (°C)'), curve(pts, '#e03131', 4.5)]
for c in (55, 72, 95): b.append(f'<line x1="90" y1="{T(c)}" x2="520" y2="{T(c)}" stroke="#adb5bd" stroke-width="1.2" stroke-dasharray="5 5"/>' + txt(80, T(c) + 5, str(c), 'end', 13))
b += [txt(160, T(95) - 12, '1 Denaturierung', 'middle', 13, True), txt(280, T(55) + 22, '2 Primer lagern sich an', 'middle', 13, True), txt(412, T(72) - 14, '3 Verlängerung', 'middle', 13, True),
      txt(560, 90, 'Kopien nach n Zyklen: 2ⁿ', 'start', 15, True)]
for i, n in enumerate([1, 2, 4, 8]):
    b.append(box(560 + i * 56, 110, 46, 40, str(n), '#d0bfff', 16)); 
    if i < 3: b.append(arrow(606 + i * 56, 130, 616 + i * 56, 130, 2))
b += [txt(560, 190, '1 Doppelstränge trennen sich', 'start', 13), txt(560, 214, '2 Primer binden an die Enden', 'start', 13), txt(560, 238, '3 Taq-Polymerase ergänzt', 'start', 13), txt(572, 256, 'den zweiten Strang', 'start', 13), txt(560, 296, '2¹⁰ ≈ 1000 · 2²⁰ ≈ 1 Million', 'start', 13, True)]
(OUT/'pcr.svg').write_text(svg(810, 360, b), encoding='utf8')

# ---------------------------------------------------------------- Chemistry
GRN, BLU, RED, YEL, GRY = '#0ca678', '#1c7ed6', '#e03131', '#ffd43b', '#adb5bd'
def save(name, w, h, body): (OUT/f'{name}.svg').write_text(svg(w, h, body), encoding='utf8')
def ring(cx, cy, r, col=INK, w=2, fill='none', dash=''): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="{w}"{" stroke-dasharray=\"" + dash + "\"" if dash else ""}/>'
def line(x1, y1, x2, y2, col=INK, w=2, dash=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"{" stroke-dasharray=\"" + dash + "\"" if dash else ""}/>'
def rect(x, y, w, h, fill, stroke=INK, sw=2, rx=6): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def on_ring(cx, cy, r, n, start=-90): return [(cx + r * math.cos(math.radians(start + 360 * k / n)), cy + r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]

# 20 Atom: shell model of sodium
b = [ring(230, 200, 34, INK, 2.5, '#ffe3e3'), txt(230, 196, '11 p⁺', size=13, bold=True), txt(230, 213, '12 n', size=13)]
for r, n, start in ((70, 2, -90), (115, 8, -90), (160, 1, -30)):
    b.append(ring(230, 200, r, GRY, 1.8)); b.append(dots(on_ring(230, 200, r, n, start), 7, BLU))
b += [lab(369, 120, 470, 95, 'M-Schale: 1 Valenzelektron', bold=True), lab(300, 200, 470, 175, 'K-Schale: 2 Elektronen'), lab(311, 281, 470, 255, 'L-Schale: 8 Elektronen'),
      txt(470, 320, 'Kern: 11 Protonen, 12 Neutronen', 'start', 14), txt(470, 345, 'Natrium ²³Na, Z = 11', 'start', 14, True)]
save('atom', 790, 400, b)

# 21 Periodic table: main groups up to period 4
rows = [['H', '', '', '', '', '', '', 'He'], ['Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne'], ['Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar'], ['K', 'Ca', 'Ga', 'Ge', 'As', 'Se', 'Br', 'Kr']]
metal = {'Li', 'Na', 'K', 'Be', 'Mg', 'Ca', 'Al', 'Ga'}; noble = {'He', 'Ne', 'Ar', 'Kr'}
b = [txt(110 + c * 66 + 29, 52, g, size=14, bold=True) for c, g in enumerate(['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'])]
b.append(txt(110 + 4 * 66 - 4, 28, 'Hauptgruppe = Zahl der Valenzelektronen', size=14))
for r, row in enumerate(rows):
    b.append(txt(92, 62 + r * 58 + 34, str(r + 1), 'end', 14, True))
    for c, el in enumerate(row):
        if el: b.append(rect(110 + c * 66, 62 + r * 58, 58, 50, '#ffe8cc' if el in metal else '#d0ebff' if el in noble else '#d3f9d8') + txt(139 + c * 66, 95 + r * 58, el, size=18, bold=True))
b += [f'<text x="52" y="178" text-anchor="middle" font-size="14" transform="rotate(-90 52 178)">Periode = Zahl der Schalen</text>',
      arrow(120, 318, 620, 318), txt(370, 342, 'Elektronegativität steigt · Atomradius sinkt', size=14),
      arrow(680, 70, 680, 286), f'<text x="704" y="178" text-anchor="middle" font-size="14" transform="rotate(90 704 178)">Atomradius steigt</text>',
      rect(110, 360, 22, 16, '#ffe8cc') + txt(140, 374, 'Metalle', 'start', 13), rect(250, 360, 22, 16, '#d3f9d8') + txt(280, 374, 'Nichtmetalle und Halbmetalle', 'start', 13), rect(520, 360, 22, 16, '#d0ebff') + txt(550, 374, 'Edelgase', 'start', 13)]
save('periodensystem', 740, 395, b)

# 22 Radioactive decay curve
X = lambda t: 100 + t * 120; Y = lambda f: 330 - f * 260
b = [axes(100, 330, 600, 50, 'Zeit in Halbwertszeiten', 'Anteil der Kerne', 62)]
for k in range(5):
    b.append(txt(X(k), 350, str(k), size=13))
    if k: b += [line(X(k), Y(0.5 ** k), X(k), 330, GRY, 1.3, '5 5'), line(100, Y(0.5 ** k), X(k), Y(0.5 ** k), GRY, 1.3, '5 5')]
for f, name in ((1, '100 %'), (.5, '50 %'), (.25, '25 %'), (.125, '12,5 %')): b.append(txt(92, Y(f) + 5, name, 'end', 13))
b += [curve([(X(t / 20), Y(0.5 ** (t / 20))) for t in range(0, 85)], PUR), dots([(X(k), Y(0.5 ** k)) for k in range(5)], 5, PUR),
      txt(420, 110, 'Nach n Halbwertszeiten', 'start', 14), txt(420, 132, 'bleibt (1/2)ⁿ übrig.', 'start', 14, True)]
save('zerfall', 660, 390, b)

# 23 Water: dipole and hydrogen bonds
def water(cx, cy, rot=0):
    a = [math.radians(rot + 38), math.radians(rot + 142)]
    hs = [(cx + 46 * math.cos(x), cy + 46 * math.sin(x)) for x in a]
    return ''.join(line(cx, cy, hx, hy, INK, 5) for hx, hy in hs) + ring(cx, cy, 24, INK, 2.5, '#ffc9c9') + txt(cx, cy + 6, 'O', size=17, bold=True) + ''.join(ring(hx, hy, 14, INK, 2.5, '#fff') + txt(hx, hy + 5, 'H', size=13, bold=True) for hx, hy in hs), hs
m, hs = water(150, 150)
b = [m, txt(150, 108, 'δ−', size=17, bold=True, fill=RED), txt(hs[0][0] + 26, hs[0][1] + 22, 'δ+', size=17, bold=True, fill=BLU), txt(hs[1][0] - 26, hs[1][1] + 22, 'δ+', size=17, bold=True, fill=BLU),
     txt(150, 250, 'Wassermolekül: gewinkelt, Dipol', size=14), txt(150, 270, 'Bindungswinkel 104,5°', size=13)]
for (cx, cy, rot) in ((470, 90, 0), (420, 230, 20), (600, 215, -25)):
    b.append(water(cx, cy, rot)[0])
h1 = water(470, 90, 0)[1]
b += [line(h1[1][0] - 6, h1[1][1] + 14, 425, 204, BLU, 2.5, '3 6'), line(h1[0][0] + 8, h1[0][1] + 13, 590, 190, BLU, 2.5, '3 6'),
      txt(520, 310, 'Wasserstoffbrücke: H (δ+) zieht ein freies', size=14), txt(520, 330, 'Elektronenpaar am O (δ−) des Nachbarn an', size=14)]
save('wasser', 720, 350, b)

# 24 Heating curve of water
pts = [(100, 320), (160, 270), (260, 270), (360, 150), (560, 150), (620, 90)]
b = [axes(100, 340, 640, 60, 'zugeführte Wärme', 'Temperatur', 62), curve(pts, ORA, 4.5),
     line(100, 270, 160, 270, GRY, 1.3, '5 5'), line(100, 150, 360, 150, GRY, 1.3, '5 5'), txt(92, 275, '0 °C', 'end', 13), txt(92, 155, '100 °C', 'end', 13),
     txt(168, 314, 'Eis', 'start', 13), txt(210, 258, 'Schmelzen', size=13, bold=True), txt(350, 226, 'Wasser', 'start', 13), txt(460, 138, 'Sieden', size=13, bold=True), txt(610, 78, 'Dampf', size=13),
     txt(460, 178, 'Temperatur bleibt gleich:', size=13), txt(460, 196, 'Wärme löst die Teilchen voneinander', size=13)]
save('heizkurve', 700, 395, b)

# 25 Micelle and bilayer
def lipid(x, y, ang, L=44):
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return line(x, y, x + L * dx, y + L * dy, '#f08c00', 3.5) + ring(x, y, 9, INK, 2, BLU)
b = [f'<rect width="740" height="330" rx="14" fill="#e7f5ff"/>']
for k in range(14):
    a = 360 * k / 14; x, y = 150 + 78 * math.cos(math.radians(a)), 160 + 78 * math.sin(math.radians(a)); b.append(lipid(x, y, a + 180, 50))
for k in range(8):
    b.append(lipid(480 + k * 30, 100, 90)); b.append(lipid(480 + k * 30, 222, -90))
b += [txt(150, 290, 'Mizelle', size=15, bold=True), txt(585, 290, 'Doppelschicht (Membran)', size=15, bold=True), txt(150, 40, 'Wasser', size=13), txt(600, 60, 'Wasser', size=13),
      lab(480, 100, 450, 45, 'polarer Kopf', 'end'), lab(495, 161, 455, 166, 'unpolarer Schwanz', 'end')]
save('mizelle', 740, 330, b)

# 26 Energy diagram with and without catalyst
e0, e1 = 230, 320
hill = lambda top: [(120 + t * 4.6, (e0 if t < 20 else e1 if t > 80 else None) or (e0 + (top - e0) * math.sin(math.pi * (t - 20) / 60) ** 1.0 if t <= 50 else e1 + (top - e1) * math.sin(math.pi * (t - 20) / 60))) for t in range(0, 101)]
b = [axes(120, 370, 600, 50, 'Reaktionsverlauf', 'Energie', 40), curve(hill(80), PUR), curve(hill(150), GRN, 4, '9 6'),
     txt(150, e0 - 12, 'Edukte', size=13, bold=True), txt(550, e1 - 12, 'Produkte', size=13, bold=True),
     line(212, e0, 330, e0, GRY, 1.3, '5 5'), arrow(350, e0, 350, 84, 2), arrow(350, 84, 350, e0, 2), txt(132, 112, 'Aktivierungsenergie', 'start', 13, True), line(262, 116, 346, 150, INK, 1.4),
     line(488, e0, 640, e0, GRY, 1.3, '5 5'), arrow(620, e0, 620, e1, 2), txt(632, 280, 'ΔH &lt; 0', 'start', 13, True),
     line(650, 96, 680, 96, PUR, 4), txt(688, 101, 'ohne Katalysator', 'start', 13), line(650, 126, 680, 126, GRN, 4, '9 6'), txt(688, 131, 'mit Katalysator', 'start', 13)]
save('energiediagramm', 830, 420, b)

# 27 Dilution series
b = []
for k, (c, col) in enumerate((('1 mol/l', '#7048e8'), ('0,1 mol/l', '#9775fa'), ('0,01 mol/l', '#b197fc'), ('0,001 mol/l', '#e5dbff'))):
    x = 70 + k * 165
    b += [f'<path d="M{x} 110 v150 a35 35 0 0 0 70 0 v-150" fill="none" stroke="{INK}" stroke-width="3"/>', f'<path d="M{x + 2} 170 v90 a33 33 0 0 0 66 0 v-90z" fill="{col}"/>',
          txt(x + 35, 330, c, size=14, bold=True), txt(x + 35, 96, 'Stammlösung' if k == 0 else f'1 : {10 ** k}', size=13)]
    if k < 3: b += [f'<path d="M{x + 50} 70 q57 -50 115 0" fill="none" stroke="{INK}" stroke-width="2.2"/>', arrow(x + 160, 66, x + 166, 72, 2.2), txt(x + 108, 30, '1 ml + 9 ml Wasser', size=12)]
save('verduennung', 700, 350, b)

# 28 Galvanic cell (Daniell)
b = []
for x, col, sol, name, ion in ((110, '#868e96', '#e9ecef', 'Zink', 'Zn → Zn²⁺ + 2 e⁻'), (430, '#e8590c', '#d0ebff', 'Kupfer', 'Cu²⁺ + 2 e⁻ → Cu')):
    b += [f'<path d="M{x} 170 v170 h180 v-170" fill="none" stroke="{INK}" stroke-width="3"/>', f'<rect x="{x + 2}" y="210" width="176" height="128" fill="{sol}"/>', rect(x + 75, 130, 30, 180, col),
          txt(x + 90, 372, name, size=15, bold=True), txt(x + 90, 392, ion, size=13)]
b += [f'<path d="M200 130 v-60 h320 v60" fill="none" stroke="{INK}" stroke-width="3"/>', ring(360, 70, 22, INK, 2.5, YEL), txt(360, 76, 'V', size=16, bold=True),
      arrow(230, 52, 320, 52, 2), txt(275, 40, 'e⁻', size=14, bold=True), arrow(400, 52, 490, 52, 2), txt(445, 40, 'e⁻', size=14, bold=True),
      f'<path d="M250 250 v-60 h220 v60" fill="none" stroke="#868e96" stroke-width="16" stroke-linejoin="round"/>', txt(360, 176, 'Salzbrücke', size=13),
      txt(200, 112, 'Anode (−)', 'end', 14, True), txt(100, 156, 'Oxidation', 'start', 13), txt(520, 112, 'Kathode (+)', 'start', 14, True), txt(620, 156, 'Reduktion', 'end', 13)]
save('galvanisch', 720, 410, b)

# 29 Functional groups
groups = [('–OH', 'Hydroxy', 'Alkohol', 'Ethanol'), ('–CHO', 'Aldehyd', 'Aldehyd', 'Ethanal'), ('&gt;C=O', 'Keto', 'Keton', 'Aceton'), ('–COOH', 'Carboxy', 'Carbonsäure', 'Essigsäure'),
          ('–COO–R', 'Ester', 'Ester', 'Fette'), ('–NH₂', 'Amino', 'Amin', 'Aminosäuren'), ('–CO–NH–', 'Amid', 'Amid', 'Peptidbindung'), ('–SH', 'Thiol', 'Thiol', 'Cystein')]
b = [txt(x, 34, h, 'start', 14, True) for x, h in ((40, 'Gruppe'), (190, 'Name'), (340, 'Stoffklasse'), (500, 'Beispiel'))] + [line(30, 46, 650, 46, INK, 2)]
for k, (g, n, cl, ex) in enumerate(groups):
    y = 78 + k * 38
    b += [rect(34, y - 24, 130, 30, '#f3f0ff' if k % 2 else '#fff3bf', INK, 1.8), txt(99, y - 3, g, size=16, bold=True), txt(190, y - 3, n, 'start', 14), txt(340, y - 3, cl, 'start', 14), txt(500, y - 3, ex, 'start', 14)]
save('gruppen', 680, 370, b)

# 30 Peptide bond
def aa(x, r, left=True, right=True):
    return (txt(x, 150, ('H₂N' if left else 'HN') + '–CH–' + ('COOH' if right else 'CO'), size=19, bold=True) + line(x - (2 if left and right else -6 if left else 4), 158, x - (2 if left and right else -6 if left else 4), 182, INK, 2.2)
            + txt(x - (2 if left and right else -6 if left else 4), 202, r, size=17, bold=True, fill=PUR))
b = [aa(120, 'R¹'), txt(215, 150, '+', size=22, bold=True), aa(320, 'R²'), arrow(410, 144, 470, 144), txt(440, 128, '− H₂O', size=13, bold=True),
     txt(598, 150, 'H₂N–CH–', 'end', 19, True), txt(632, 150, 'CO–NH', 'middle', 19, True, ORA), txt(666, 150, '–CH–COOH', 'start', 19, True),
     line(572, 158, 572, 182, INK, 2.2), txt(572, 202, 'R¹', size=17, bold=True, fill=PUR), line(692, 158, 692, 182, INK, 2.2), txt(692, 202, 'R²', size=17, bold=True, fill=PUR),
     rect(600, 126, 64, 34, 'none', ORA, 3), txt(632, 114, 'Peptidbindung', size=13, bold=True, fill=ORA),
     txt(220, 60, 'Aminosäure 1', size=14), txt(220, 80, 'Carboxygruppe + Aminogruppe der nächsten', size=13), txt(640, 250, 'Dipeptid: Aminoende links, Carboxyende rechts', size=13)]
save('peptid', 830, 280, b)

# 31 Triglyceride and phospholipid
def chain(x, y, n=9, kink=None, col='#f08c00'):
    pts = [(x, y)]
    for k in range(n):
        dy = 10 if k % 2 == 0 else -10
        if kink is not None and k >= kink: pts.append((pts[-1][0] + 20, pts[-1][1] + 14 + dy * .3))
        else: pts.append((pts[-1][0] + 22, y + (dy if k % 2 == 0 else 0)))
    return curve(pts, col, 4)
b = [rect(40, 70, 46, 190, '#d3f9d8'), f'<text x="63" y="165" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 63 165)">Glycerin</text>']
for k, kink in enumerate((None, None, 4)): b += [line(86, 100 + k * 65, 110, 100 + k * 65, INK, 3), chain(110, 100 + k * 65, 9, kink)]
b += [txt(200, 40, 'Triglycerid (Speicherfett)', size=15, bold=True), txt(330, 78, 'gesättigt: gerade Kette', 'start', 13), txt(318, 300, 'ungesättigt: cis-Knick', 'start', 13),
      rect(520, 70, 46, 190, '#d3f9d8'), f'<text x="543" y="165" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 543 165)">Glycerin</text>',
      line(566, 100, 590, 100, INK, 3), chain(590, 100, 7), line(566, 165, 590, 165, INK, 3), chain(590, 165, 7, 3), line(543, 260, 543, 282, INK, 3), ring(543, 304, 22, INK, 2.5, '#74c0fc'), txt(543, 309, 'P', size=16, bold=True),
      txt(640, 40, 'Phospholipid (Membran)', size=15, bold=True), txt(575, 309, 'polare Kopfgruppe mit Phosphat', 'start', 13), txt(600, 264, 'zwei unpolare Fettsäuren', 'start', 13)]
save('fett', 820, 345, b)

# 32 Chirality, in the Fischer projection (horizontal bonds point to the viewer, vertical ones away)
def fischer(cx, top, y0, rows, bottom, step=62, mark=None):
    """A Fischer projection: top group, chiral centres at y0, y0 + step, ... with (left, right) groups,
    bottom group; mark = index of a centre to highlight (the one that decides D/L). The vertical
    chain runs through every crossing, where the carbon atom sits."""
    yl = y0 + step * (len(rows) - 1)
    g = [rect(cx - 64, y0 + step * mark - 18, 128, 36, '#fff3bf', '#f08c00', 2, 10)] if mark is not None else []
    g += [line(cx, y0 - 38, cx, yl + 34, INK, 2.5), txt(cx, y0 - 44, top, size=15, bold=True), txt(cx, yl + 52, bottom, size=15, bold=True)]
    for k, (left, right) in enumerate(rows):
        y = y0 + step * k
        g += [line(cx - 42, y, cx + 42, y, INK, 2.5), txt(cx - 50, y + 5, left, 'end', 15, True), txt(cx + 50, y + 5, right, 'start', 15, True)]
    return ''.join(g)
b = [fischer(190, 'COOH', 150, [('HO', 'H')], 'CH₃'), fischer(530, 'COOH', 150, [('H', 'OH')], 'CH₃'), line(360, 40, 360, 250, INK, 2.5, '8 6'),
     txt(360, 28, 'Spiegelebene', size=13), txt(190, 260, 'L-Milchsäure', size=15, bold=True), txt(530, 260, 'D-Milchsäure', size=15, bold=True),
     txt(360, 300, 'Fischer-Projektion: Am Kreuzungspunkt sitzt das C-Atom; waagerechte Bindungen zeigen zum Betrachter,', size=13),
     txt(360, 320, 'senkrechte vom Betrachter weg. Bild und Spiegelbild lassen sich nicht zur Deckung bringen.', size=13)]
save('chiral', 720, 340, b)
g = [('H', 'OH'), ('HO', 'H'), ('H', 'OH'), ('H', 'OH')]
b = [fischer(110, 'CHO', 150, [('H', 'OH')], 'CH₂OH', mark=0), fischer(290, 'CHO', 150, [('HO', 'H')], 'CH₂OH', mark=0),
     fischer(520, 'CHO', 110, g, 'CH₂OH', 52, mark=3), fischer(730, 'CHO', 110, [({'OH': 'HO'}.get(r, r), {'HO': 'OH'}.get(l, l)) for l, r in g], 'CH₂OH', 52, mark=3),
     txt(110, 250, 'D-Glycerinaldehyd', size=14, bold=True), txt(290, 250, 'L-Glycerinaldehyd', size=14, bold=True),
     txt(520, 360, 'D-Glucose', size=14, bold=True), txt(730, 360, 'L-Glucose', size=14, bold=True), line(625, 60, 625, 340, INK, 2, '8 6'),
     txt(420, 398, 'Gelb: das chirale C-Atom, das am weitesten von der Aldehydgruppe entfernt ist. OH rechts = D, OH links = L.', size=13)]
save('fischer', 840, 420, b)

# 33 pH scale
cols = ['#e03131', '#f03e3e', '#fd7e14', '#fab005', '#ffd43b', '#d8f5a2', '#b2f2bb', '#69db7c', '#38d9a9', '#3bc9db', '#4dabf7', '#748ffc', '#7950f2', '#7048e8', '#5f3dc4']
b = [rect(40 + k * 46, 120, 46, 46, c, INK, 1.5, 0) + txt(63 + k * 46, 150, str(k), size=16, bold=True, fill='#fff' if k < 3 or k > 10 else INK) for k, c in enumerate(cols)]
for ph, name, up in ((1.5, 'Magensaft', True), (2.4, 'Cola', False), (4.7, 'Kaffee', False), (5.5, 'Haut', True), (7, 'Wasser', False), (7.4, 'Blut', True), (8.2, 'Darm', False), (10, 'Seife', True), (13, 'Natronlauge', False)):
    x = 63 + ph * 46
    b += [line(x, 120 if up else 166, x, 96 if up else 190, INK, 1.6), txt(x, 86 if up else 208, name, size=13)]
b += [arrow(330, 46, 60, 46, 2), txt(195, 34, 'sauer: mehr H⁺', size=14, bold=True), arrow(436, 46, 706, 46, 2), txt(571, 34, 'basisch: mehr OH⁻', size=14, bold=True), txt(383, 51, 'neutral', size=13),
      txt(385, 250, 'Eine pH-Stufe = Faktor 10 in der H⁺-Konzentration', size=14)]
save('phskala', 770, 270, b)

# 34 Buffer: titration curve of a weak acid
X = lambda f: 110 + f * 440; Y = lambda ph: 350 - (ph - 2) * 26
def tit(f): return 4.75 + math.log10(f / (1 - f)) if 0.01 < f < 0.99 else None
pts = [(X(0), Y(2.9))] + [(X(f / 100), Y(tit(f / 100))) for f in range(2, 99)] + [(X(1), Y(8.7)), (X(1.02), Y(11)), (X(1.1), Y(11.9)), (X(1.2), Y(12.3))]
b = [rect(X(.1), Y(5.75), X(.9) - X(.1), Y(3.75) - Y(5.75), '#fff3bf', 'none', 0, 0), axes(110, 350, 640, 40, 'zugegebene Base (Anteil der Säuremenge)', 'pH', 50), curve(pts, PUR),
     line(110, Y(4.75), X(.5), Y(4.75), GRY, 1.3, '5 5'), line(X(.5), Y(4.75), X(.5), 350, GRY, 1.3, '5 5'), txt(100, Y(4.75) + 5, 'pKs', 'end', 13, True), txt(X(.5), 368, '50 %', size=13), txt(X(1), 368, '100 %', size=13),
     dots([(X(.5), Y(4.75))], 6, ORA), txt(X(.5), Y(6.3), 'Pufferbereich: pH = pKs ± 1', size=13, bold=True), lab(X(1), Y(8.7), X(.78), Y(10.2), 'Äquivalenzpunkt', 'end')]
for ph in (2, 4, 6, 8, 10, 12): b.append(txt(100, Y(ph) + 5, str(ph), 'end', 12) if ph != 4 else '')
save('puffer', 720, 400, b)

# ---------------------------------------------------------------- Chemistry, added with the depth pass
# 58 Penetration of alpha, beta and gamma radiation
b = [rect(30, 70, 90, 230, '#e5dbff'), txt(75, 180, 'Quelle', size=15, bold=True), txt(75, 200, 'radioaktiv', size=12)]
for x, w, fill, name, sub in ((300, 8, '#fff9db', 'Papier', ''), (450, 22, '#dee2e6', 'Aluminium', 'einige mm'), (600, 46, '#868e96', 'Blei', 'einige cm')):
    b += [rect(x, 60, w, 250, fill), txt(x + w / 2, 334, name, size=14, bold=True)]
    if sub: b.append(txt(x + w / 2, 352, sub, size=12))
for y, col, name, sub, stop in ((110, RED, 'α', 'Heliumkern', 300), (185, BLU, 'β', 'e⁻ oder e⁺', 450), (260, PUR, 'γ', 'Welle', None)):
    b += [txt(160, y - 14, name, size=18, bold=True, fill=col), txt(190, y - 14, sub, 'start', 12)]
    if stop:
        b += [line(125, y, stop - 8, y, col, 5), f'<polygon points="{stop - 2},{y} {stop - 14},{y - 8} {stop - 14},{y + 8}" fill="{col}"/>']
    else:
        b += [line(125, y, 600, y, col, 5), line(646, y, 760, y, col, 3, '7 6'), f'<polygon points="{770},{y} {758},{y - 7} {758},{y + 7}" fill="{col}"/>',
              txt(705, y - 14, 'geschwächt', size=12)]
save('abschirmung', 800, 370, b)

# 59 Shapes of simple molecules (valence shell electron pair repulsion)
def atom(x, y, sym, r=22, fill='#ffc9c9'): return ring(x, y, r, INK, 2.5, fill) + txt(x, y + 6, sym, size=16 if r > 18 else 13, bold=True)
def pair(x, y, dx, dy):
    """Free electron pair: a lobe pointing from (x, y) along (dx, dy), with two dots."""
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; ang = math.degrees(math.atan2(uy, ux))
    cx, cy = x + ux * 42, y + uy * 42
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="22" ry="12" transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})" fill="#e5dbff" stroke="{PUR}" stroke-width="1.6"/>'
            + dots([(cx - uy * 5, cy + ux * 5), (cx + uy * 5, cy - ux * 5)], 3, INK))
def bond(x, y, dx, dy, kind='plain'):
    x2, y2 = x + dx, y + dy
    if kind == 'wedge':
        L = math.hypot(dx, dy); nx, ny = -dy / L * 8, dx / L * 8
        return f'<polygon points="{x},{y} {x2 + nx:.1f},{y2 + ny:.1f} {x2 - nx:.1f},{y2 - ny:.1f}" fill="{INK}"/>'
    return line(x, y, x2, y2, INK, 4, '4 5' if kind == 'dash' else '')
b = []
panels = (('CH₄', 'tetraedrisch', '109,5°', 0), ('NH₃', 'pyramidal', 'etwa 107°', 1), ('H₂O', 'gewinkelt', '104,5°', 2))
for k, (name, shape, ang, lp) in enumerate(panels):
    cx, cy = 115 + k * 215, 150
    centre = {'CH₄': 'C', 'NH₃': 'N', 'H₂O': 'O'}[name]
    if lp < 2:
        dirs = [((0, -78), 'plain'), ((-70, 38), 'plain'), ((44, 62), 'wedge'), ((76, 14), 'dash')]
        if lp == 1: b.append(pair(cx, cy, 0, -1)); dirs = dirs[1:]
    else:
        dirs = [((-62, 50), 'plain'), ((62, 50), 'plain')]
        b += [pair(cx, cy, -0.7, -0.8), pair(cx, cy, 0.7, -0.8)]
    for (dx, dy), kind in dirs: b += [bond(cx, cy, dx, dy, kind), atom(cx + dx, cy + dy, 'H', 14, '#fff')]
    b += [atom(cx, cy, centre), txt(cx, 262, name, size=17, bold=True), txt(cx, 284, shape, size=14), txt(cx, 304, ang, size=14, bold=True, fill=PUR),
          txt(cx, 324, f'freie Paare am {centre}: {lp}', size=12)]
cx, cy = 760, 150
for s in (-1, 1):
    ox = cx + s * 78
    b += [line(cx + s * 20, cy - 6, ox - s * 22, cy - 6, INK, 4), line(cx + s * 20, cy + 6, ox - s * 22, cy + 6, INK, 4),
          pair(ox, cy, s * 0.5, -0.87), pair(ox, cy, s * 0.5, 0.87), atom(ox, cy, 'O')]
b += [atom(cx, cy, 'C'), txt(cx, 262, 'CO₂', size=17, bold=True), txt(cx, 284, 'linear', size=14), txt(cx, 304, '180°', size=14, bold=True, fill=PUR),
      txt(cx, 324, 'freie Paare am C: 0', size=12), txt(440, 32, 'Elektronenpaare stoßen sich ab; freie Paare (violett) brauchen mehr Platz', size=14)]
save('molekuelbau', 880, 345, b)

# 60 Kinetics of zero and first order (CR5)
X = lambda t: 110 + t * 110; Y = lambda c: 330 - c * 2.6
b = [axes(110, 330, 590, 50, 'Zeit in Halbwertszeiten der Kurve 1. Ordnung', 'Konzentration in %', 66)]
for k in range(5): b.append(txt(X(k), 352, str(k), size=13))
for c in (100, 50, 25): b.append(txt(102, Y(c) + 5, f'{c} %', 'end', 13))
for k in (1, 2):
    b += [line(X(k), Y(100 * 0.5 ** k), X(k), 330, GRY, 1.3, '5 5'), line(110, Y(100 * 0.5 ** k), X(k), Y(100 * 0.5 ** k), GRY, 1.3, '5 5')]
b += [curve([(X(0), Y(100)), (X(4), Y(0))], ORA), dots([(X(k), Y(100 - 25 * k)) for k in range(5)], 5, ORA),
      curve([(X(t / 20), Y(100 * 0.5 ** (t / 20))) for t in range(0, 81)], PUR), dots([(X(k), Y(100 * 0.5 ** k)) for k in range(5)], 5, PUR),
      txt(350, 92, '0. Ordnung: gleiche Menge pro Zeit', 'start', 14, True, ORA), txt(350, 114, '(Gerade, hier je Schritt 25 % des Anfangswerts)', 'start', 13),
      txt(350, 150, '1. Ordnung: gleicher Anteil pro Zeit', 'start', 14, True, PUR), txt(350, 172, '(Hälfte des Restes je Halbwertszeit)', 'start', 13)]
save('kinetik', 720, 390, b)

# 61 Equilibrium A ⇌ B (K = 4) re-established after adding A (CR3)
X = lambda t: 100 + t * 5.2; Y = lambda c: 330 - c * 80
def relax(c0, c1, t0, t1, tau=9): return [(X(t), Y(c1 + (c0 - c1) * math.exp(-(t - t0) / tau))) for t in range(t0, t1 + 1)]
b = [axes(100, 330, 620, 60, 'Zeit', 'Konzentration in mol/l', 62)]
for c in (0, 1, 2, 3): b += [txt(92, Y(c) + 5, str(c), 'end', 13), line(100, Y(c), 620, Y(c), '#e9ecef', 1)] if c else [txt(92, Y(c) + 5, '0', 'end', 13)]
b += [curve(relax(2.0, 0.4, 0, 50) + [(X(50), Y(1.4))] + relax(1.4, 0.6, 50, 100), PUR),
      curve(relax(0.0, 1.6, 0, 50) + relax(1.6, 2.4, 50, 100), ORA),
      line(X(50), 70, X(50), 330, GRY, 1.5, '6 5'), txt(X(50), 62, '+ 1,0 mol/l A', size=13, bold=True),
      txt(X(30), Y(1.6) - 12, 'B: 1,6', size=13, bold=True, fill=ORA), txt(X(30), Y(0.4) + 22, 'A: 0,4', size=13, bold=True, fill=PUR),
      txt(X(88), Y(2.4) - 12, 'B: 2,4', size=13, bold=True, fill=ORA), txt(X(88), Y(0.6) + 22, 'A: 0,6', size=13, bold=True, fill=PUR),
      txt(X(25), Y(2.9), '[B]/[A] = 4', size=13), txt(X(80), Y(2.9), '[B]/[A] = 4', size=13)]
save('gleichgewicht', 660, 390, b)

# 62 Oxidation numbers of carbon: from methane to carbon dioxide
b = [txt(450, 34, 'Oxidationszahl des Kohlenstoffs', size=16, bold=True)]
steps = (('CH₄', 'Methan', '−4'), ('CH₃OH', 'Methanol', '−2'), ('HCHO', 'Methanal', '0'), ('HCOOH', 'Methansäure', '+2'), ('CO₂', 'Kohlenstoffdioxid', '+4'))
for k, (f, n, oz) in enumerate(steps):
    x = 30 + k * 172
    b += [box(x, 62, 150, 72, f, '#fff3bf' if k % 2 else '#f3f0ff', 18, True, n), ring(x + 75, 170, 22, INK, 2.5, '#e5dbff'), txt(x + 75, 177, oz, size=17, bold=True)]
    if k < 4: b += [arrow(x + 152, 98, x + 170, 98, 2.2)]
b += [arrow(80, 222, 820, 222, 3), txt(450, 248, 'Oxidation: mehr Bindungen zu O, weniger zu H', size=14, bold=True),
      txt(450, 270, 'Reduktion: in Gegenrichtung', size=13)]
save('oxidationszahlen', 900, 290, b)

# 63 Benzene: two resonance structures and the real state
def hexagon(cx, cy, r, doubles=(), circle=False):
    p = on_ring(cx, cy, r, 6, -90)
    out = [f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="#f3f0ff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>']
    for k in doubles:
        (x1, y1), (x2, y2) = p[k], p[(k + 1) % 6]
        # inner parallel line, shortened, for the second bond of a double bond
        f = 0.78; mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ix1, iy1 = cx + (x1 - cx) * f, cy + (y1 - cy) * f; ix2, iy2 = cx + (x2 - cx) * f, cy + (y2 - cy) * f
        sx, sy = (ix2 - ix1) * 0.12, (iy2 - iy1) * 0.12
        out.append(line(ix1 + sx, iy1 + sy, ix2 - sx, iy2 - sy, INK, 3))
    if circle: out.append(ring(cx, cy, r * 0.55, PUR, 3.5))
    return ''.join(out)
b = [hexagon(130, 140, 72, (0, 2, 4)), txt(285, 152, '↔', size=40, bold=True), hexagon(440, 140, 72, (1, 3, 5)),
     txt(600, 152, '≙', size=34, bold=True), hexagon(760, 140, 72, (), True),
     txt(130, 250, 'Grenzformel 1', size=14, bold=True), txt(440, 250, 'Grenzformel 2', size=14, bold=True), txt(760, 250, 'wahrer Zustand', size=14, bold=True),
     txt(285, 290, 'Nur Elektronen verschoben, Atome bleiben an ihrem Platz', size=13),
     txt(760, 274, '6 π-Elektronen delokalisiert', size=13), txt(760, 294, 'alle C–C-Bindungen 139 pm', size=13)]
save('benzol', 900, 320, b)

# 64 Protein structure levels
b = []
cols = ['#ff8787', '#74c0fc', '#8ce99a', '#ffd43b', '#b197fc', '#ffa94d']
# primary: a chain of beads
for k, a in enumerate(['Gly', 'Ala', 'Ser', 'Cys', 'Leu', 'Lys']):
    x = 40 + k * 34
    if k: b.append(line(x - 34 + 15, 120, x - 15, 120, INK, 3))
    b += [ring(x, 120, 15, INK, 2, cols[k]), txt(x, 124, a, size=10, bold=True)]
b += [txt(125, 196, 'Primärstruktur', size=15, bold=True), txt(125, 218, 'Reihenfolge der', size=13), txt(125, 236, 'Aminosäuren', size=13), txt(125, 260, 'Peptidbindungen', size=12, fill='#495057')]
# secondary: helix and sheet
hel = [(275 + 5 * math.sin(t / 3) * 0 + 22 * math.cos(t / 2.2), 52 + t * 4.2) for t in range(0, 36)]
b.append(curve(hel, PUR, 4))
for k in range(4):
    b.append(line(262, 72 + k * 32, 288, 72 + k * 32 + 18, BLU, 2, '3 4'))
for k in range(3):
    y = 72 + k * 34
    b.append(f'<path d="M330 {y} h62 v-8 l18 14 l-18 14 v-8 h-62z" fill="#ffd8a8" stroke="{INK}" stroke-width="1.8"/>' if k != 1 else f'<path d="M410 {y} h-62 v-8 l-18 14 l18 14 v-8 h62z" fill="#ffd8a8" stroke="{INK}" stroke-width="1.8"/>')
for k in range(2):
    for xx in (348, 372, 396):
        b.append(line(xx, 72 + k * 34 + 12, xx, 72 + (k + 1) * 34 - 12, BLU, 2, '3 4'))
b += [txt(275, 210, 'α-Helix', size=12), txt(370, 210, 'β-Faltblatt', size=12),
      txt(325, 236, 'Sekundärstruktur', size=15, bold=True), txt(325, 258, 'H-Brücken im Rückgrat', size=13)]
# tertiary: a folded chain
b += [f'<path d="M470 150 c-10 -60 50 -90 80 -60 c30 30 -40 40 -20 70 c20 30 70 -10 60 -50 c-8 -30 40 -40 50 -5 c12 40 -20 80 -70 85 c-40 5 -95 0 -100 -40z" fill="none" stroke="{PUR}" stroke-width="4" stroke-linejoin="round"/>',
      line(530, 135, 566, 152, '#f08c00', 3), txt(512, 160, 'S–S', size=11, bold=True, fill='#e8590c'),
      txt(545, 236, 'Tertiärstruktur', size=15, bold=True), txt(545, 258, 'Faltung durch', size=13), txt(545, 276, 'die Seitenketten', size=13)]
# quaternary: four subunits
for (x, y, c) in ((710, 95, '#ffc9c9'), (780, 95, '#d0ebff'), (710, 160, '#d0ebff'), (780, 160, '#ffc9c9')):
    b.append(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="30" fill="{c}" stroke="{INK}" stroke-width="2.2"/>')
b += [txt(710, 100, 'α', size=16, bold=True), txt(780, 100, 'β', size=16, bold=True), txt(710, 165, 'β', size=16, bold=True), txt(780, 165, 'α', size=16, bold=True),
      txt(745, 236, 'Quartärstruktur', size=15, bold=True), txt(745, 258, 'mehrere Ketten', size=13), txt(745, 276, '(Hämoglobin)', size=13)]
b += [txt(450, 312, 'Denaturierung zerstört die räumliche Struktur; die Primärstruktur bleibt erhalten.', size=13, bold=True)]
save('proteinebenen', 880, 336, b)

# 65 Acid or conjugate base: share of each form against the pH (acetic acid, pKs 4,75)
X = lambda ph: 100 + ph * 52; Y = lambda f: 320 - f * 250
def share(ph): return 1 / (1 + 10 ** (ph - 4.75))
b = [axes(100, 320, 620, 50, 'pH-Wert', 'Anteil', 56)]
for ph in range(0, 11, 2): b.append(txt(X(ph), 340, str(ph), size=12))
for f, name in ((0, '0 %'), (.5, '50 %'), (1, '100 %')): b.append(txt(92, Y(f) + 5, name, 'end', 12))
b += [line(X(4.75), Y(1), X(4.75), 320, GRY, 1.3, '5 5'), line(100, Y(.5), X(4.75), Y(.5), GRY, 1.3, '5 5'),
      curve([(X(p / 10), Y(share(p / 10))) for p in range(0, 101)], PUR), curve([(X(p / 10), Y(1 - share(p / 10))) for p in range(0, 101)], ORA),
      dots([(X(4.75), Y(.5))], 6, INK), txt(X(4.75) + 8, Y(.5) + 22, 'pH = pKs: je 50 %', 'start', 13, True),
      txt(X(1.2), Y(1) - 10, 'Essigsäure (HA)', 'start', 14, True, PUR), txt(X(10), Y(1) - 10, 'Acetat (A⁻)', 'end', 14, True, ORA),
      txt(X(4.75), Y(1) - 22, 'pKs = 4,75', size=13),
      txt(X(2.7), 300, 'pH &lt; pKs: HA überwiegt', size=12), txt(X(7.2), 300, 'pH &gt; pKs: A⁻ überwiegt', size=12)]
save('protonierung', 680, 390, b)

# ---------------------------------------------------------------- Physics
# 35 Uniformly accelerated motion: s-t and v-t
b = [axes(80, 300, 330, 60, 'Zeit t', 'Weg s', 36), curve([(80 + t * 2.4, 300 - 0.021 * t * t) for t in range(0, 101)], PUR), txt(210, 110, 's = ½·a·t²', size=15, bold=True),
     axes(470, 300, 720, 60, 'Zeit t', 'Geschwindigkeit v', 36), curve([(470, 300), (710, 90)], ORA), txt(530, 96, 'v = a·t', size=15, bold=True),
     f'<polygon points="470,300 650,300 650,142.5" fill="#ffe8cc" opacity=".8"/>', curve([(470, 300), (710, 90)], ORA), line(650, 142, 650, 300, GRY, 1.3, '5 5'),
     txt(596, 270, 'Fläche = Weg', size=13), txt(575, 142, 'Steigung = a', 'end', 13)]
save('bewegung', 780, 360, b)

# 36 Pressure with depth and buoyancy
b = [f'<rect x="60" y="90" width="620" height="250" fill="#d0ebff"/>', line(60, 90, 680, 90, BLU, 3), txt(90, 78, 'Luftdruck 1 bar', 'start', 13, True)]
for k, d in enumerate((10, 20, 30)):
    y = 90 + (k + 1) * 75
    b += [line(60, y, 300, y, GRY, 1.3, '5 5'), txt(70, y - 8, f'{d} m Tiefe', 'start', 13), txt(290, y - 8, f'{k + 2} bar', 'end', 13, True)]
b += [arrow(190, 100, 190, 150, 2), arrow(190, 175, 190, 235, 3.2), arrow(190, 250, 190, 318, 4.4),
      rect(430, 170, 120, 90, '#ffe066'), txt(490, 220, 'Körper', size=14, bold=True), arrow(490, 170, 490, 110, 4), txt(500, 135, 'Auftrieb = Gewicht des', 'start', 13), txt(500, 152, 'verdrängten Wassers', 'start', 13),
      arrow(490, 260, 490, 320, 4), txt(500, 300, 'Gewichtskraft', 'start', 13), txt(370, 368, 'p = Luftdruck + ρ·g·h: in Wasser etwa 1 bar mehr je 10 m', size=14)]
save('druck', 740, 385, b)

# 37 Levers: seesaw and forearm
b = [line(60, 170, 360, 170, INK, 6), f'<polygon points="160,176 140,215 180,215" fill="{GRY}" stroke="{INK}" stroke-width="2"/>', arrow(75, 110, 75, 164, 4), txt(75, 100, 'Last 300 N', size=13, bold=True),
     arrow(345, 130, 345, 164, 2.5), txt(345, 120, 'Kraft 130 N', size=13, bold=True), txt(118, 196, '0,85 m', size=12), txt(255, 196, '1,95 m', size=12),
     txt(210, 250, 'Zweiseitiger Hebel', size=15, bold=True), txt(210, 272, 'Kraft × Kraftarm = Last × Lastarm', size=13),
     line(520, 60, 520, 200, INK, 12), line(520, 200, 790, 200, INK, 12), ring(520, 200, 13, INK, 3, YEL), line(532, 80, 560, 196, RED, 7), ring(775, 228, 24, INK, 2.5, '#dee2e6'), txt(775, 233, '100 N', size=12, bold=True),
     arrow(562, 186, 545, 120, 3), txt(574, 150, 'Bizeps: 700 N', 'start', 13, True), txt(540, 232, '5 cm', size=12), line(520, 244, 775, 244, INK, 1.4), txt(650, 262, '35 cm', size=12),
     txt(655, 300, 'Einseitiger Hebel (Unterarm)', size=15, bold=True), txt(655, 322, 'kurzer Kraftarm → große Muskelkraft', size=13), txt(498, 208, 'Ellenbogen', 'end', 12)]
save('hebel', 850, 345, b)

# 38 Boyle-Mariotte
X = lambda v: 90 + v * 110; Y = lambda p_: 320 - p_ * 60
b = [axes(90, 320, 560, 50, 'Volumen V in Litern', 'Druck p in bar', 46), curve([(X(v / 10), Y(4 / (v / 10))) for v in range(10, 43)], PUR)]
for v, p_ in ((1, 4), (2, 2), (4, 1)):
    b += [dots([(X(v), Y(p_))], 6, ORA), line(X(v), Y(p_), X(v), 320, GRY, 1.3, '5 5'), line(90, Y(p_), X(v), Y(p_), GRY, 1.3, '5 5'), txt(X(v), 338, str(v), size=13), txt(82, Y(p_) + 5, str(p_), 'end', 13)]
b += [txt(420, 110, 'p · V = konstant', 'start', 15, True), txt(420, 134, '4 · 1 = 2 · 2 = 1 · 4', 'start', 13), txt(420, 158, 'halber Druck → doppeltes Volumen', 'start', 13)]
save('gas', 700, 380, b)

# 39 Refraction and reflection
b = [f'<rect x="40" y="200" width="620" height="170" fill="#d0ebff"/>', line(40, 200, 660, 200, INK, 2.5), line(350, 40, 350, 360, INK, 1.6, '7 5'), txt(358, 56, 'Lot', 'start', 13),
     arrow(190, 60, 350, 200, 3.2), arrow(350, 200, 500, 68, 2), arrow(350, 200, 440, 350, 3.2),
     f'<path d="M350 140 A60 60 0 0 0 305 161" fill="none" stroke="{ORA}" stroke-width="2.5"/>', txt(318, 132, 'α', size=17, bold=True, fill=ORA),
     f'<path d="M350 140 A60 60 0 0 1 395 160" fill="none" stroke="{GRY}" stroke-width="2.5"/>', txt(382, 132, 'α', size=17, bold=True, fill='#868e96'),
     f'<path d="M350 270 A70 70 0 0 0 386 260" fill="none" stroke="{GRN}" stroke-width="2.5"/>', txt(374, 292, 'β', size=17, bold=True, fill=GRN),
     txt(60, 184, 'Luft, n = 1,0', 'start', 14, True), txt(60, 226, 'Wasser, n = 1,33', 'start', 14, True), txt(200, 52, 'einfallender Strahl', size=13), txt(540, 62, 'reflektierter Strahl', size=13), txt(520, 340, 'gebrochener Strahl', size=13),
     txt(520, 260, 'n₁ · sin α = n₂ · sin β', size=14, bold=True), txt(520, 282, 'β &lt; α: zum Lot hin', size=13)]
save('brechung', 700, 385, b)

# 40 Ray diagram of a converging lens (g > 2f): f = 90, g = 250 -> b = 140.6, B/G = 0.5625
lx, ay, f_, g_ = 400, 200, 90, 250; bb = 1 / (1 / f_ - 1 / g_); G = 80; B = G * bb / g_
b = [line(40, ay, 760, ay, INK, 1.6), f'<path d="M{lx} 80 Q{lx + 34} {ay} {lx} 320 Q{lx - 34} {ay} {lx} 80Z" fill="#d0ebff" stroke="{INK}" stroke-width="2.5"/>',
     arrow(lx - g_, ay, lx - g_, ay - G, 4.5), txt(lx - g_, ay - G - 10, 'Gegenstand', size=13, bold=True), arrow(lx + bb, ay, lx + bb, ay + B, 4.5), txt(580, ay + B + 24, 'Bild: reell, umgekehrt, verkleinert', 'middle', 13, True)]
for x, name in ((lx - f_, 'F'), (lx + f_, 'F'), (lx - 2 * f_, '2F'), (lx + 2 * f_, '2F')): b += [dots([(x, ay)], 4.5, INK), txt(x, ay + 22, name, size=13)]
b += [curve([(lx - g_, ay - G), (lx, ay - G), (lx + bb, ay + B)], ORA, 2.6), curve([(lx - g_, ay - G), (lx + bb, ay + B)], GRN, 2.6), curve([(lx - g_, ay - G), (lx, ay + B), (lx + bb, ay + B)], PUR, 2.6),
      line(70, 300, 100, 300, ORA, 3) + txt(108, 305, 'Parallelstrahl → durch den Brennpunkt', 'start', 12), line(70, 322, 100, 322, GRN, 3) + txt(108, 327, 'Mittelpunktstrahl → geradeaus', 'start', 12),
      line(70, 344, 100, 344, PUR, 3) + txt(108, 349, 'Brennpunktstrahl → parallel', 'start', 12)]
save('linse', 800, 370, b)

# 41 Wave: wavelength and amplitude
W = lambda x: 200 - 70 * math.sin((x - 80) / 240 * 2 * math.pi)
b = [line(60, 200, 700, 200, INK, 1.6), curve([(x, W(x)) for x in range(80, 681, 4)], PUR), arrow(700, 200, 730, 200, 2), txt(735, 228, 'Ausbreitung mit c', 'end', 13),
     line(380, 118, 380, 96, INK, 1.4), line(620, 118, 620, 96, INK, 1.4), arrow(390, 104, 620, 104, 2), arrow(610, 104, 380, 104, 2), txt(500, 92, 'Wellenlänge λ', size=14, bold=True),
     arrow(140, 200, 140, 130, 2), arrow(140, 130, 140, 200, 2), txt(150, 176, 'A', 'start', 15, True), txt(380, 310, 'c = λ · f', size=18, bold=True), txt(380, 334, 'Geschwindigkeit = Wellenlänge × Frequenz · A = Amplitude (größte Auslenkung)', size=13)]
save('welle', 760, 365, b)

# 42 Interference
def sine(x0, y0, amp, phase=0, col=PUR, w=3): return curve([(x0 + t * 2.6, y0 - amp * math.sin(t / 50 * 2 * math.pi + phase)) for t in range(0, 101)], col, w)
b = [txt(170, 34, 'konstruktiv: Gangunterschied 0, λ, 2λ …', size=13, bold=True), sine(40, 80, 22), sine(40, 150, 22, 0, BLU), txt(310, 114, '+', size=20, bold=True), sine(40, 250, 44, 0, GRN, 4), txt(170, 322, 'Verstärkung: doppelte Amplitude', size=13),
     line(40, 195, 300, 195, INK, 1.4), txt(550, 34, 'destruktiv: Gangunterschied λ/2, 3λ/2 …', size=13, bold=True), sine(420, 80, 22), sine(420, 150, 22, math.pi, BLU), txt(690, 114, '+', size=20, bold=True),
     line(420, 195, 680, 195, INK, 1.4), line(420, 250, 680, 250, GRN, 4), txt(550, 322, 'Auslöschung', size=13)]
save('interferenz', 720, 345, b)

# 43 Series and parallel circuit
def res(x, y, label, vertical=False):
    return (rect(x - 13, y - 30, 26, 60, '#fff3bf') + txt(x + 22, y + 5, label, 'start', 13, True)) if vertical else (rect(x - 30, y - 13, 60, 26, '#fff3bf') + txt(x, y - 22, label, size=13, bold=True))
def battery(x, y): return line(x - 14, y - 6, x + 14, y - 6, INK, 3) + line(x - 7, y + 6, x + 7, y + 6, INK, 5)
b = [f'<path d="M70 200 V90 H330 V310 H70 V212" fill="none" stroke="{INK}" stroke-width="2.5"/>', battery(70, 206), res(150, 90, 'R₁'), res(250, 90, 'R₂'), txt(200, 40, 'Reihenschaltung', size=15, bold=True),
     txt(200, 250, 'R = R₁ + R₂', size=14, bold=True), txt(200, 272, 'gleicher Strom', size=13), txt(200, 290, 'U = U₁ + U₂', size=13), txt(52, 210, 'U', 'end', 14, True),
     f'<path d="M450 200 V90 H720 V310 H450 V212 M600 90 V310" fill="none" stroke="{INK}" stroke-width="2.5"/>', battery(450, 206), res(600, 200, 'R₁', True), res(720, 200, 'R₂', True), txt(585, 40, 'Parallelschaltung', size=15, bold=True),
     txt(525, 250, '1/R = 1/R₁ + 1/R₂', size=14, bold=True), txt(525, 272, 'gleiche Spannung', size=13), txt(525, 290, 'I = I₁ + I₂', size=13), txt(432, 210, 'U', 'end', 14, True), dots([(600, 90), (600, 310)], 5, INK)]
save('schaltung', 800, 345, b)

# 44 Alternating voltage
X = lambda t: 100 + t * 26; Y = lambda u: 200 - u * 0.42
b = [arrow(100, 200, 660, 200, 2.2), arrow(100, 350, 100, 40, 2.2), txt(380, 380, 'Zeit in ms', size=14, bold=True), f'<text x="42" y="200" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 42 200)">Spannung in V</text>',
     curve([(X(t / 5), Y(325 * math.sin(2 * math.pi * t / 100))) for t in range(0, 101)], PUR), line(100, Y(325), 660, Y(325), GRY, 1.3, '5 5'), line(100, Y(230), 660, Y(230), ORA, 1.8, '9 5'),
     txt(92, Y(325) + 5, '325', 'end', 13), txt(92, Y(230) + 5, '230', 'end', 13), txt(92, Y(-325) + 5, '−325', 'end', 13), txt(92, 205, '0', 'end', 13),
     txt(450, Y(325) - 8, 'Scheitelwert Û', 'start', 13, True), txt(450, Y(230) + 18, 'Effektivwert = Û : √2', 'start', 13, True, ORA)]
for t in (5, 10, 15, 20): b += [line(X(t), 196, X(t), 204, INK, 1.6), txt(X(t), 222 if t != 10 and t != 20 else 222, str(t), size=13)]
b += [txt(X(15), 160, 'eine Periode T = 20 ms', size=13), txt(X(15), 178, 'bei 50 Hz', size=13)]
save('wechselstrom', 720, 400, b)

# ---------------------------------------------------------------- Physics, added with the depth pass
# 66 Torque: the perpendicular lever arm of a weight on an inclined arm (PM2)
b = []
gx, gy, L, al = 150, 250, 300, math.radians(30)
hx, hy = gx + L * math.cos(al), gy - L * math.sin(al)
b += [line(gx, gy, gx + 380, gy, GRY, 2, '6 5'),
      f'<line x1="{gx}" y1="{gy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#f08c00" stroke-width="12" stroke-linecap="round"/>',
      ring(gx, gy, 14, INK, 3, '#fff3bf'), txt(gx - 20, gy - 24, 'Drehachse', 'end', 13, True),
      f'<path d="M{gx + 70} {gy} A70 70 0 0 0 {gx + 70 * math.cos(al):.1f} {gy - 70 * math.sin(al):.1f}" fill="none" stroke="{INK}" stroke-width="2"/>',
      txt(gx + 92, gy - 14, 'α', size=16, bold=True),
      txt(gx + 120, gy - 108, 'Arm, Länge L', size=13),
      rect(hx - 18, hy - 14, 36, 28, '#d0bfff', INK, 2.5), arrow(hx, hy + 14, hx, hy + 118, 3),
      txt(hx + 14, hy + 84, 'F (Gewichtskraft)', 'start', 14, True),
      line(hx, hy + 14, hx, gy, INK, 1.5, '4 4'),
      arrow((gx + hx) / 2, gy + 30, gx, gy + 30, 1.8), arrow((gx + hx) / 2, gy + 30, hx, gy + 30, 1.8),
      txt((gx + hx) / 2, gy + 58, 'senkrechter Hebelarm r⊥ = L · cos α', size=14, bold=True),
      txt(620, 70, 'M = F · r⊥', 'start', 18, True),
      txt(620, 100, 'Hebelarm = Abstand von der Achse', 'start', 13),
      txt(620, 120, 'zur Wirkungslinie der Kraft,', 'start', 13),
      txt(620, 140, 'senkrecht gemessen', 'start', 13),
      txt(620, 180, 'α: Winkel über der Waagerechten', 'start', 13), txt(620, 200, 'α = 0°: Hebelarm = L (größtes M)', 'start', 13),
      txt(620, 220, 'α = 90°: Hebelarm = 0 (kein M)', 'start', 13)]
save('hebelarm', 900, 340, b)

# 67 Pulleys: fixed pulley redirects, loose pulley halves the force (PM5)
b = []
b += [rect(40, 30, 780, 16, '#dee2e6', INK, 2, 3)]
# fixed pulley alone
b += [line(150, 46, 150, 90, INK, 3), ring(150, 110, 22, INK, 3, '#fff3bf'), ring(150, 110, 4, INK, 2, INK),
      line(128, 110, 128, 250, '#f08c00', 3), line(172, 110, 172, 210, '#f08c00', 3),
      f'<path d="M128 110 A22 22 0 0 1 172 110" fill="none" stroke="#f08c00" stroke-width="3"/>',
      rect(108, 250, 40, 40, '#d0bfff', INK, 2.5), txt(128, 276, 'G', size=15, bold=True),
      arrow(172, 210, 172, 262, 3), txt(182, 248, 'F = G', 'start', 14, True),
      txt(150, 330, 'feste Rolle', size=15, bold=True), txt(150, 350, 'lenkt nur um', size=13)]
# fixed + loose pulley (2 carrying ropes)
b += [line(560, 46, 560, 90, INK, 3), ring(560, 110, 22, INK, 3, '#fff3bf'), ring(560, 110, 4, INK, 2, INK),
      line(470, 46, 470, 230, '#f08c00', 3), line(538, 110, 538, 230, '#f08c00', 3), line(582, 110, 582, 190, '#f08c00', 3),
      f'<path d="M538 110 A22 22 0 0 1 582 110" fill="none" stroke="#f08c00" stroke-width="3"/>',
      ring(504, 230, 34, INK, 3, '#fff3bf'), ring(504, 230, 4, INK, 2, INK), f'<path d="M470 230 A34 34 0 0 0 538 230" fill="none" stroke="#f08c00" stroke-width="4"/>', line(504, 264, 504, 280, INK, 3),
      rect(484, 280, 40, 36, '#d0bfff', INK, 2.5), txt(504, 304, 'G', size=15, bold=True),
      arrow(582, 190, 582, 245, 3), txt(592, 228, 'F = G/2', 'start', 14, True),
      txt(456, 175, '1', size=14, bold=True), txt(522, 175, '2', size=14, bold=True),
      txt(560, 340, 'feste + lose Rolle: 2 tragende Seile', size=15, bold=True),
      txt(560, 360, 'halbe Kraft, doppelter Zugweg', size=13),
      txt(760, 150, 'n tragende Seile:', 'middle', 13, True), txt(760, 172, 'F = G/n', 'middle', 15, True), txt(760, 194, 'Zugweg = n · Hubweg', 'middle', 13)]
save('flaschenzug', 860, 380, b)

# 68 Energy flow in the muscle at 25 % efficiency (PW3)
b = [txt(450, 34, 'Energiefluss im Muskel (Wirkungsgrad 25 %)', size=16, bold=True),
     rect(40, 90, 150, 200, '#e5dbff', INK, 2.5, 8), txt(115, 180, 'chemische', size=15, bold=True), txt(115, 200, 'Energie (ATP)', size=15, bold=True), txt(115, 228, '100 %', size=16, bold=True, fill=PUR),
     f'<path d="M190 90 C 330 90, 360 60, 500 60 L 500 110 C 360 110, 330 140, 190 140 Z" fill="#b2f2bb" stroke="{INK}" stroke-width="2"/>',
     f'<path d="M190 140 C 330 140, 360 170, 500 170 L 500 320 C 360 320, 330 290, 190 290 Z" fill="#ffd8a8" stroke="{INK}" stroke-width="2"/>',
     arrow(500, 85, 560, 85, 3), arrow(500, 245, 560, 245, 3),
     txt(575, 80, 'mechanische Leistung', 'start', 15, True), txt(575, 102, '25 %, z. B. 200 W', 'start', 14, fill=GRN),
     txt(575, 240, 'Wärmeleistung', 'start', 15, True), txt(575, 262, '75 %, z. B. 600 W', 'start', 14, fill=ORA),
     txt(450, 362, 'Umsatz = Nutzleistung : Wirkungsgrad = 200 W : 0,25 = 800 W', size=14, bold=True)]
save('wirkungsgrad', 900, 390, b)

# 69 Total internal reflection from water into air (PO1)
b = [f'<rect x="20" y="190" width="860" height="200" fill="#d0ebff"/>', line(20, 190, 880, 190, INK, 2.5),
     txt(40, 176, 'Luft, n = 1,0', 'start', 14, True), txt(40, 380, 'Wasser, n = 1,33', 'start', 14, True)]
for cx, a_in, title, sub in ((160, 30, '30° &lt; Grenzwinkel', 'gebrochen, vom Lot weg'), (450, 49, '≈ 49° = Grenzwinkel', 'streifend (β = 90°)'), (740, 65, '65° &gt; Grenzwinkel', 'total reflektiert')):
    r = 150; s, c = math.sin(math.radians(a_in)), math.cos(math.radians(a_in))
    b += [line(cx, 60, cx, 360, INK, 1.4, '7 5'), arrow(cx - r * s, 190 + r * c, cx, 190, 3)]
    if a_in < 49:
        sb = min(1.0, 1.33 * s); cb = math.sqrt(1 - sb * sb)
        b += [arrow(cx, 190, cx + 130 * sb, 190 - 130 * cb, 3), arrow(cx, 190, cx + 0.6 * r * s, 190 + 0.6 * r * c, 1.4)]
    elif a_in == 49:
        b += [arrow(cx, 190, cx + 125, 190, 3), arrow(cx, 190, cx + 0.6 * r * s, 190 + 0.6 * r * c, 1.4)]
    else:
        b += [arrow(cx, 190, cx + r * s, 190 + r * c, 3)]
    b += [txt(cx, 418, title, size=14, bold=True), txt(cx, 438, sub, size=13)]
b += [txt(450, 36, 'Grenzwinkel: sin α = n₂ / n₁ = 1,0 : 1,33 ≈ 0,75, also α ≈ 49°', size=15, bold=True)]
save('totalreflexion', 900, 455, b)

# 70 Sound levels in decibels, from the threshold of hearing to the threshold of pain
b = []
X0, X1 = 60, 840
def dbx(d): return X0 + (X1 - X0) * d / 140
b += [rect(X0, 150, X1 - X0, 26, '#f3f0ff', INK, 2, 6)]
for d in range(0, 141, 10):
    x = dbx(d)
    b += [line(x, 176, x, 186, INK, 2), txt(x, 204, f'{d}', size=13, bold=d % 20 == 0)]
b += [f'<rect x="{dbx(85):.1f}" y="152" width="{dbx(140) - dbx(85):.1f}" height="22" fill="#ffc9c9"/>', rect(X0, 150, X1 - X0, 26, 'none', INK, 2, 6),
      txt(dbx(112), 168, 'Hörschäden bei langer Belastung', size=12, bold=True)]
for d, name, y in ((0, 'Hörschwelle', 110), (30, 'Flüstern', 70), (60, 'Gespräch', 110), (80, 'Straßenverkehr', 70), (100, 'Diskothek', 110), (130, 'Schmerzgrenze', 70)):
    x = dbx(d)
    b += [line(x, y + 8, x, 150, GRY, 1.6, '4 3'), txt(x, y, name, size=14, bold=True)]
b += [txt(X0 + (X1 - X0) / 2, 236, 'Schallpegel in dB', size=14, bold=True), txt(X0 + (X1 - X0) / 2, 30, 'Jede Stufe von 10 dB: zehnfache Intensität', size=15, bold=True)]
for d, fac in ((0, '1'), (20, '10²'), (40, '10⁴'), (60, '10⁶'), (80, '10⁸'), (100, '10¹⁰'), (120, '10¹²')):
    b += [txt(dbx(d), 268, fac, size=13, fill=PUR)]
b += [txt(X0 + (X1 - X0) / 2, 296, 'Intensität als Vielfaches der Hörschwelle (10⁻¹² W/m²)', size=13, fill=PUR)]
save('dezibel', 900, 315, b)

# 71 Plate capacitor with a homogeneous field, and the cell membrane as a capacitor
b = [rect(80, 60, 18, 220, '#ffc9c9'), rect(300, 60, 18, 220, '#d0ebff'), txt(89, 50, '+', size=22, bold=True), txt(309, 50, '−', size=22, bold=True)]
for y in range(85, 280, 38):
    b += [arrow(102, y, 294, y, 2)]
b += [line(98, 300, 300, 300, INK, 1.6), line(98, 292, 98, 308, INK, 1.6), line(300, 292, 300, 308, INK, 1.6), txt(199, 322, 'Abstand d', size=14, bold=True),
      txt(199, 352, 'homogenes Feld: E = U/d', size=15, bold=True), txt(199, 376, 'Feldlinien von + nach −', size=13)]
# membrane: two rows of lipid heads, charges outside (+) and inside (−)
mx = 520
for y in range(70, 290, 22):
    b += [ring(mx, y, 8, INK, 1.6, '#ffe8cc'), ring(mx + 90, y, 8, INK, 1.6, '#ffe8cc'), line(mx + 8, y, mx + 38, y, '#f08c00', 2), line(mx + 52, y, mx + 82, y, '#f08c00', 2)]
    b += [txt(mx - 30, y + 6, '+', size=16, bold=True, fill=RED), txt(mx + 122, y + 6, '−', size=16, bold=True, fill=BLU)]
b += [txt(mx - 30, 50, 'außen', size=14, bold=True), txt(mx + 122, 50, 'innen', size=14, bold=True),
      line(mx - 8, 300, mx + 98, 300, INK, 1.6), line(mx - 8, 292, mx - 8, 308, INK, 1.6), line(mx + 98, 292, mx + 98, 308, INK, 1.6),
      txt(mx + 45, 322, 'etwa 5 bis 10 nm', size=14, bold=True), txt(mx + 45, 352, 'Zellmembran: Lipidschicht isoliert', size=15, bold=True),
      txt(mx + 45, 376, 'Ruhepotenzial etwa −70 mV innen', size=13)]
save('kondensator', 760, 395, b)

# ---------------------------------------------------------------- Mathematics and quantitative reasoning
# 45 Exponential function and logarithm
X = lambda x: 90 + (x + 2) * 55; Y = lambda y: 330 - (y + 2) * 38
b = [arrow(X(-2), Y(0), X(8.4), Y(0), 2), arrow(X(0), Y(-2), X(0), Y(6.2), 2), txt(X(8.3), Y(0) + 22, 'x', size=14, bold=True), txt(X(0) - 14, Y(6), 'y', size=14, bold=True),
     curve([(X(x / 20), Y(2 ** (x / 20))) for x in range(-40, 52)], PUR), curve([(X(2 ** (x / 20)), Y(x / 20)) for x in range(-36, 61)], ORA), curve([(X(-2), Y(-2)), (X(5.6), Y(5.6))], GRY, 1.6, '6 5'),
     txt(X(2.7), Y(5.6), 'y = 2ˣ', 'start', 15, True, PUR), txt(X(6.3), Y(3.2), 'y = log₂ x', 'start', 15, True, ORA), txt(X(5.7), Y(5.6), 'y = x', 'start', 12),
     dots([(X(0), Y(1)), (X(1), Y(0)), (X(1), Y(2)), (X(2), Y(1)), (X(2), Y(4)), (X(4), Y(2))], 4.5, INK)]
for v in (2, 4): b += [txt(X(v), Y(0) + 18, str(v), size=12), txt(X(0) - 10, Y(v) + 5, str(v), 'end', 12)]
b += [txt(X(4.4), Y(-1.3), 'Umkehrung: Punkte (a | b) und (b | a)', size=13)]
save('funktionen', 720, 360, b)

# 46 Solids with formulas and scaling
b = [ring(100, 110, 55, INK, 2.5, '#e5dbff'), line(100, 110, 155, 110, INK, 2), txt(128, 102, 'r', size=14, bold=True), txt(100, 196, 'Kreis', size=14, bold=True), txt(100, 216, 'A = π·r²', size=13), txt(100, 234, 'U = 2π·r', size=13),
     f'<ellipse cx="290" cy="70" rx="50" ry="14" fill="#d0ebff" stroke="{INK}" stroke-width="2.5"/><path d="M240 70 V150 A50 14 0 0 0 340 150 V70" fill="#d0ebff" stroke="{INK}" stroke-width="2.5"/>',
     txt(352, 115, 'h', 'start', 14, True), txt(290, 196, 'Zylinder', size=14, bold=True), txt(290, 216, 'V = π·r²·h', size=13),
     ring(480, 110, 55, INK, 2.5, '#d3f9d8'), f'<ellipse cx="480" cy="110" rx="55" ry="15" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>', txt(480, 196, 'Kugel', size=14, bold=True), txt(480, 216, 'V = 4/3·π·r³', size=13), txt(480, 234, 'O = 4π·r²', size=13),
     rect(620, 120, 40, 40, '#ffe066', INK, 2.5, 2), rect(690, 80, 80, 80, '#ffe066', INK, 2.5, 2), txt(640, 180, 'a', size=13, bold=True), txt(730, 180, '2a', size=13, bold=True),
     txt(695, 206, 'Kante × 2', size=13, bold=True), txt(695, 224, 'Fläche × 4', size=13), txt(695, 242, 'Volumen × 8', size=13)]
save('geometrie', 810, 260, b)

# 47 Proportional and inversely proportional
b = [axes(80, 290, 320, 60, 'x', 'y', 30), curve([(80, 290), (310, 80)], PUR), txt(200, 40, 'proportional: y / x = konstant', size=14, bold=True), txt(200, 120, 'doppeltes x →', 'end', 12), txt(200, 136, 'doppeltes y', 'end', 12),
     axes(460, 290, 700, 60, 'x', 'y', 30), curve([(460 + v * 2.3, 290 - 4200 / (v + 0.0)) for v in range(20, 101)], ORA), txt(580, 40, 'antiproportional: x · y = konstant', size=14, bold=True), txt(600, 160, 'doppeltes x →', 'start', 12), txt(600, 176, 'halbes y', 'start', 12)]
save('proportional', 760, 345, b)

# 48 Two-by-two table
b = [txt(350, 36, '1000 Personen, 1 % krank, Sensitivität 90 %, Spezifität 90 %', size=14, bold=True)]
cells = [['', 'krank', 'gesund', 'Summe'], ['Test positiv', '9', '99', '108'], ['Test negativ', '1', '891', '892'], ['Summe', '10', '990', '1000']]
for r, row in enumerate(cells):
    for c, v in enumerate(row):
        x, y = 60 + c * 150, 60 + r * 52
        fill = '#f1f3f5' if r == 0 or c == 0 else '#d3f9d8' if (r, c) in ((1, 1), (2, 2)) else '#ffe3e3' if (r, c) in ((1, 2), (2, 1)) else '#fff'
        b += [rect(x, y, 150, 52, fill, INK, 1.8, 0), txt(x + 75, y + 32, v, size=15, bold=(r == 0 or c == 0 or (r, c) == (1, 1)))]
b += [txt(350, 300, 'Positiver Vorhersagewert = 9 : 108 ≈ 8 %', size=15, bold=True), txt(350, 324, 'Von 108 positiven Tests gehören nur 9 zu Kranken.', size=13)]
save('vierfelder', 720, 345, b)

# 49 Balance: inflow and outflow
b = [f'<path d="M220 110 V290 H480 V110" fill="none" stroke="{INK}" stroke-width="4"/>', f'<rect x="222" y="170" width="256" height="118" fill="#a5d8ff"/>', txt(350, 236, 'Menge im System', size=15, bold=True),
     arrow(60, 80, 300, 80, 5), f'<path d="M300 80 q22 0 22 30 v54" fill="none" stroke="{BLU}" stroke-width="7"/>', txt(140, 64, 'Zufuhr (z. B. 20 mg/h)', size=13, bold=True),
     f'<path d="M480 270 h60" fill="none" stroke="{BLU}" stroke-width="7"/>', arrow(540, 270, 680, 270, 5), txt(600, 254, 'Abgabe', size=13, bold=True), txt(600, 296, 'Clearance × Konzentration', size=12),
     txt(350, 334, 'Änderung = Zufuhr − Abgabe · Fließgleichgewicht: Zufuhr = Abgabe', size=14, bold=True)]
save('bilanz', 720, 355, b)

# ---------------------------------------------------------------- Mathematics and quantitative reasoning, added with the depth pass
# 72 Tree diagram: two children of heterozygous parents (M4)
b = [txt(450, 30, 'Zwei Kinder von Eltern Aa × Aa: entlang des Pfades multiplizieren', size=14, bold=True)]
def node(x, y, label, col): return ring(x, y, 24, INK, 2.5, col) + txt(x, y + 5, label, size=13, bold=True)
b += [node(70, 210, 'Start', '#f3f0ff')]
for y1, lab1, p1, c1 in ((110, 'gesund', '¾', '#d3f9d8'), (310, 'krank', '¼', '#ffc9c9')):
    b += [line(94, 210, 266, y1 + (8 if y1 < 210 else -8)), txt(170, (210 + y1) / 2 - 10, p1, size=16, bold=True, fill=PUR), node(290, y1, '', c1), txt(290, y1 - 34, f'Kind 1 {lab1}', size=13)]
    for dy, lab2, p2, c2 in ((-50, 'gesund', '¾', '#d3f9d8'), (50, 'krank', '¼', '#ffc9c9')):
        y2 = y1 + dy
        b += [line(314, y1, 506, y2), txt(410, (y1 + y2) / 2 - 10, p2, size=16, bold=True, fill=PUR), node(530, y2, '', c2), txt(566, y2 + 5, f'Kind 2 {lab2}', 'start', 13)]
        num = (3 if p1 == '¾' else 1) * (3 if p2 == '¾' else 1)
        b += [txt(700, y2 + 5, f'{p1} · {p2} = {num}/16', 'start', 14, True)]
b += [txt(450, 400, 'Summe der vier Pfade: 9/16 + 3/16 + 3/16 + 1/16 = 1', size=13),
      txt(450, 422, 'mindestens ein Kind krank: 1 − 9/16 = 7/16', size=13, bold=True)]
save('baumdiagramm', 900, 440, b)

# 73 Mixing cross: 40 % and 10 % to 20 % (QF4)
b = [txt(360, 30, 'Mischungskreuz: Abstände zum Ziel über Kreuz lesen', size=14, bold=True),
     line(210, 105, 520, 285, INK, 2.5, '7 5'), line(210, 285, 520, 105, INK, 2.5, '7 5')]
for x, y, t1, t2, fill in ((60, 70, '40 %', 'Lösung 1', '#e5dbff'), (60, 250, '10 %', 'Lösung 2', '#f3f0ff'),
                           (290, 160, '20 %', 'Ziel', YEL), (520, 70, '10 Teile', '20 − 10: von Lösung 1', '#e5dbff'), (520, 250, '20 Teile', '40 − 20: von Lösung 2', '#f3f0ff')):
    b += [box(x, y, 160 if x == 520 else 150, 70, t1, fill, 16, True, t2)]
b += [txt(360, 360, 'Verhältnis 10 : 20 = 1 : 2; für 300 ml: 100 ml von 40 % + 200 ml von 10 %', size=13, bold=True)]
save('mischungskreuz', 720, 385, b)

# 74 Catching up: distance-time diagram of a walker and a cyclist who starts one hour later (AP3)
b = [axes(90, 330, 650, 40, 'Zeit in Stunden', 'Weg in km')]
def ex(t): return 90 + t * 260
def ey(s): return 330 - s * 26
for t in (0, 0.5, 1, 1.5, 2):
    b += [line(ex(t), 330, ex(t), 336), txt(ex(t), 354, f'{t:g}'.replace('.', ','), size=13)]
for s in (0, 5, 10):
    b += [line(84, ey(s), 90, ey(s)), txt(78, ey(s) + 5, str(s), 'end', 13)]
b += [line(ex(1), ey(5), ex(1), 330, GRY, 1.5, '5 4'), line(90, ey(7.5), ex(1.5), ey(7.5), GRY, 1.5, '5 4'), txt(78, ey(7.5) + 5, '7,5', 'end', 13),
      curve([(ex(0), ey(0)), (ex(2), ey(10))], PUR), curve([(ex(1), ey(0)), (ex(1.75), ey(11.25))], ORA),
      txt(ex(2) + 8, ey(10) + 5, 'Wanderer, 5 km/h', 'start', 14, True, PUR), txt(ex(1.75) + 8, ey(11.25) + 5, 'Radfahrer, 15 km/h', 'start', 14, True, ORA),
      f'<path d="M{ex(1) + 8} {ey(5)} v{5 * 26}" fill="none" stroke="{INK}" stroke-width="2"/>', txt(ex(1) + 14, ey(2.5) + 5, 'Vorsprung 5 km', 'start', 13),
      ring(ex(1.5), ey(7.5), 7, INK, 2.5, YEL), txt(ex(1.5) - 12, ey(7.5) - 14, 'eingeholt nach 1,5 h', 'end', 14, True)]
save('einholen', 820, 380, b)

# 75 Tree diagram: drawing two balls without replacement from 3 red and 5 blue (AP4)
b = [ring(70, 200, 9, INK, 2.5, INK), txt(70, 236, 'Start', size=13, bold=True)]
first = ((RED, 'rot', 110, '3/8', ((RED, 'rot', 40, '2/7', 'rot-rot: 6/56'), (BLU, 'blau', 140, '5/7', 'rot-blau: 15/56'))),
         (BLU, 'blau', 290, '5/8', ((RED, 'rot', 260, '3/7', 'blau-rot: 15/56'), (BLU, 'blau', 360, '4/7', 'blau-blau: 20/56'))))
for col, name, y, p, second in first:
    b += [line(79, 200, 290, y, INK, 2.5), txt(185, (200 + y) / 2 + (-10 if y < 200 else 22), p, size=15, bold=True), ring(300, y, 16, INK, 2.5, col), txt(300, y + 38 if y > 200 else y - 24, name, size=13)]
    for col2, name2, y2, p2, res in second:
        b += [line(316, y, 530, y2, INK, 2.5), txt(423, (y + y2) / 2 + (-10 if y2 < y else 22), p2, size=15, bold=True), ring(546, y2, 16, INK, 2.5, col2),
              txt(574, y2 + 6, res, 'start', 15, True)]
b += [txt(450, 412, 'Entlang eines Pfades multiplizieren · die vier Pfade ergeben zusammen 56/56 = 1', size=14, bold=True)]
save('ziehen', 820, 430, b)

# ---------------------------------------------------------------- Modules 3 to 5
# 50 Chart types
b = [axes(60, 250, 240, 70, 'Zeit', 'Wert', 28), curve([(70, 230), (110, 180), (150, 190), (190, 120), (230, 100)], PUR), dots([(70, 230), (110, 180), (150, 190), (190, 120), (230, 100)], 5, PUR),
     txt(150, 40, 'Liniendiagramm', size=15, bold=True), txt(150, 318, 'Verlauf', size=13),
     axes(330, 250, 510, 70, 'Gruppe', 'Wert', 28)]
for k, (h1, h2) in enumerate(((90, 60), (130, 110), (70, 100))):
    b += [rect(350 + k * 52, 250 - h1, 18, h1, PUR, INK, 1.5, 0), rect(370 + k * 52, 250 - h2, 18, h2, ORA, INK, 1.5, 0)]
b += [txt(420, 40, 'Säulendiagramm', size=15, bold=True), txt(420, 318, 'Vergleich', size=13), axes(600, 250, 780, 70, 'Größe 1', 'Größe 2', 28),
      dots([(620, 225), (640, 200), (655, 210), (670, 180), (690, 170), (700, 150), (720, 155), (735, 120), (750, 125), (765, 95)], 5, GRN),
      txt(690, 40, 'Streudiagramm', size=15, bold=True), txt(690, 318, 'Zusammenhang', size=13)]
save('diagrammtypen', 830, 335, b)

# 51 Test day timeline (planning status published by the test organisation)
blocks = [('Naturwiss. Kenntnisse', 40, 60, '#d3f9d8'), ('MedNat', 20, 50, '#c5f6fa'), ('Quantitative Probleme', 20, 50, '#e9fac8'), ('Pause', 0, 60, '#f1f3f5'), ('Fakten: einprägen', 0, 6, '#dbe4ff'),
          ('Textverständnis', 20, 50, '#ffdeeb'), ('Fakten: abrufen', 20, 7, '#dbe4ff'), ('Diagramme und Tabellen', 20, 50, '#ffe8cc'), ('Arithmetik', 16, 25, '#eebefa')]
b = [txt(40, 34, 'Vormittag', 'start', 15, True), txt(40, 214, 'Nachmittag', 'start', 15, True)]
x, y = 40, 50
for k, (name, n, minutes, col) in enumerate(blocks):
    if k == 4: x, y = 40, 230
    w = max(100, minutes * 4.2) if k != 3 else 110
    b += [rect(x, y, w, 96, col, INK, 2.2, 10), txt(x + w / 2, y + 30, name if w > 150 else name.split(':')[0].split(' ')[0], size=13, bold=True),
          txt(x + w / 2, y + 52, (name.split(': ')[1] if ':' in name else f'{n} Aufgaben' if n else ''), size=12), txt(x + w / 2, y + 76, f'{minutes} min', size=14, bold=True)]
    if k == 6: b[-2] = txt(x + w / 2, y + 52, 'abrufen · 20', size=12)
    x += w + 10
b += [txt(40, 372, '156 Aufgaben · 298 Minuten reine Testzeit · 60 Minuten Pause', 'start', 14, True)]
save('zeitplan', 910, 395, b)
# ---------------------------------------------------------------- Biology, added with the depth pass
# 52 Hormone control loop with negative feedback (thyroid as the example)
b = [txt(30, 36, 'Hormoneller Regelkreis mit negativer Rückkopplung', 'start', 15, True)]
stufen = [('Hypothalamus', 'Releasing-Hormon (z. B. TRH)'), ('Hypophyse', 'glandotropes Hormon (z. B. TSH)'), ('Hormondrüse', 'z. B. Schilddrüse'), ('Endhormon im Blut', 'z. B. T₃/T₄ → Zielzellen')]
for i, (name, sub) in enumerate(stufen):
    y = 58 + i * 82
    b.append(box(200, y, 260, 56, name, ['#e5dbff', '#d0ebff', '#d3f9d8', '#fff3bf'][i], 15, True, sub))
    if i < 3: b.append(arrow(330, y + 56, 330, y + 82))
b += [f'<path d="M200 330 H120 V86 H192" fill="none" stroke="#e03131" stroke-width="2.5" stroke-dasharray="7 5"/>',
      f'<path d="M200 316 H150 V168 H192" fill="none" stroke="#e03131" stroke-width="2.5" stroke-dasharray="7 5"/>',
      txt(178, 80, '−', 'middle', 22, True, '#e03131'), txt(178, 162, '−', 'middle', 22, True, '#e03131'),
      txt(500, 100, 'Jede Stufe regt die nächste an.', 'start', 14),
      txt(500, 140, 'Das Endhormon hemmt Hypothalamus', 'start', 14, True, '#e03131'), txt(500, 160, 'und Hypophyse (rot gestrichelt).', 'start', 14, True, '#e03131'),
      txt(500, 210, 'Zu viel Endhormon → weniger Anregung', 'start', 14), txt(500, 230, '→ der Spiegel sinkt wieder.', 'start', 14),
      txt(500, 270, 'Zu wenig Endhormon → Hemmung fällt weg', 'start', 14), txt(500, 290, '→ mehr Anregung, der Spiegel steigt.', 'start', 14)]
save('regelkreis', 820, 370, b)

# 53 End-product inhibition of a pathway
b = [txt(30, 36, 'Endprodukthemmung eines Stoffwechselwegs', 'start', 15, True)]
for i, s in enumerate('ABCD'):
    b.append(box(60 + i * 190, 170, 90, 56, s, '#ffe3e3' if s == 'D' else '#f3f0ff', 20))
    if i < 3:
        b += [arrow(152 + i * 190, 198, 248 + i * 190, 198), box(166 + i * 190, 232, 68, 36, f'E{i + 1}', '#d0ebff', 14)]
b += [f'<path d="M615 168 C 600 110, 260 110, 200 228" fill="none" stroke="#e03131" stroke-width="3" stroke-dasharray="8 5"/>',
      f'<line x1="186" y1="232" x2="214" y2="232" stroke="#e03131" stroke-width="5"/>', txt(410, 66, '− Das Endprodukt D hemmt das erste Enzym E1', 'middle', 14, True, '#e03131'),
      txt(410, 86, '(allosterisch, außerhalb des aktiven Zentrums)', 'middle', 13, False, '#e03131'),
      txt(60, 310, 'Viel D → E1 gebremst → weniger D wird gebildet. Wird D verbraucht, fällt die Hemmung weg.', 'start', 14),
      txt(60, 334, 'Gehemmt wird ein früher Schritt: So entstehen auch keine unnötigen Zwischenprodukte B und C.', 'start', 14)]
save('endprodukthemmung', 820, 360, b)

# 54 Pedigree (X-linked recessive), three generations
b = [txt(30, 36, 'Stammbaum eines X-chromosomal-rezessiven Erbgangs', 'start', 15, True),
     f'<path d="M160 100 H300 M230 100 V150 M150 150 H310 M150 150 V170 M310 150 V170 M330 192 H430 M380 192 V250 M380 250 V262" fill="none" stroke="{INK}" stroke-width="2.5"/>',
     person(140, 100, False, 'traeger'), person(320, 100, True, 'gesund'), person(150, 192, True, 'krank'), person(310, 192, False, 'traeger'), person(450, 192, True, 'gesund'), person(380, 284, True, 'krank'),
     txt(60, 106, 'I', 'middle', 16, True), txt(60, 198, 'II', 'middle', 16, True), txt(60, 290, 'III', 'middle', 16, True),
     txt(140, 68, 'XᴬXᵃ', 'middle', 13), txt(320, 68, 'XᴬY', 'middle', 13), txt(150, 236, 'XᵃY', 'middle', 13), txt(282, 236, 'XᴬXᵃ', 'middle', 13), txt(478, 236, 'XᴬY', 'middle', 13), txt(380, 328, 'XᵃY', 'middle', 13),
     person(600, 80, True, 'gesund'), txt(630, 86, 'Mann', 'start', 14), person(600, 132, False, 'gesund'), txt(630, 138, 'Frau', 'start', 14),
     person(600, 184, True, 'krank'), txt(630, 190, 'betroffen', 'start', 14), person(600, 236, False, 'traeger'), txt(630, 242, 'Überträgerin', 'start', 14),
     txt(30, 366, 'Betroffen sind fast nur Männer, ihre Mütter meist Überträgerinnen; ein Vater gibt sein X nie an einen Sohn weiter.', 'start', 13)]
save('stammbaum-x', 820, 386, b)

# 55 Replication fork: leading and lagging strand
RED, BLU, GRY = '#e03131', '#1c7ed6', '#495057'
b = [txt(30, 36, 'Replikationsgabel', 'start', 15, True),
     f'<polyline points="60,110 430,110 500,190 770,190" fill="none" stroke="{GRY}" stroke-width="6" stroke-linejoin="round"/>',
     f'<polyline points="60,290 430,290 500,210 770,210" fill="none" stroke="{GRY}" stroke-width="6" stroke-linejoin="round"/>',
     txt(46, 116, "3'", 'end', 14, True), txt(46, 296, "5'", 'end', 14, True), txt(784, 196, "5'", 'start', 14, True), txt(784, 216, "3'", 'start', 14, True),
     f'<line x1="70" y1="134" x2="412" y2="134" stroke="{BLU}" stroke-width="6"/>', f'<polygon points="424,134 410,126 410,142" fill="{BLU}"/>',
     txt(64, 140, "5'", 'end', 13, True), txt(240, 158, 'Leitstrang: durchgehend, in Richtung der Gabel', 'middle', 13, True, BLU)]
for x0, x1 in ((420, 300), (290, 170), (160, 70)):
    b += [f'<line x1="{x0}" y1="266" x2="{x1 + 10}" y2="266" stroke="{BLU}" stroke-width="6"/>', f'<polygon points="{x1},266 {x1 + 14},258 {x1 + 14},274" fill="{BLU}"/>']
    if x0 > 200: b.append(f'<rect x="{x0 - 22}" y="259" width="22" height="14" fill="{RED}"/>')
b += [txt(240, 238, 'Folgestrang: Okazaki-Fragmente, von der Gabel weg', 'middle', 13, True, BLU),
      ring(500, 200, 22, INK, 2.5, '#ffd43b'), txt(500, 150, 'Helikase', 'middle', 13, True), line(500, 156, 500, 178, INK, 1.5),
      lab(165, 266, 120, 344, 'Ligase verbindet die Fragmente', 'start'), lab(409, 266, 430, 344, 'RNA-Primer (rot)', 'start'),
      txt(560, 300, 'Polymerase baut nur 5′ → 3′.', 'start', 13), txt(560, 320, 'Die Gabel wandert nach rechts →', 'start', 13),
      txt(30, 384, 'Grau: alte Stränge (Matrize), blau: neue Stränge. Jede Tochter-DNA besteht aus einem alten und einem neuen Strang.', 'start', 13)]
save('replikation', 840, 400, b)

# 56 Conjugation: an F plasmid copied into a recipient
def bact(x, y, plasmid, label):
    s = rect(x, y, 200, 110, '#d8f5a2', INK, 3, 50) + f'<path d="M{x+60} {y+55} q20 -30 40 -4 q26 -22 40 6 q20 24 -6 34 q-14 24 -40 6 q-30 14 -38 -12 q-16 -16 4 -30z" fill="none" stroke="{PUR}" stroke-width="3"/>'
    if plasmid: s += ring(x + 165, y + 35, 11, ORA, 4)
    return s + txt(x + 100, y + 136, label, 'middle', 14, True)
b = [txt(30, 36, 'Konjugation: Weitergabe eines Plasmids', 'start', 15, True),
     bact(30, 70, True, 'Spender (F⁺)'), bact(300, 70, False, 'Empfänger (F⁻)'),
     f'<path d="M230 112 C 260 100, 270 100, 300 112" fill="none" stroke="{INK}" stroke-width="5"/>', txt(265, 58, 'Plasmabrücke', 'middle', 12, True),
     f'<path d="M196 106 C 240 120, 270 124, 320 116" fill="none" stroke="{ORA}" stroke-width="2.5" stroke-dasharray="5 4"/>',
     arrow(520, 125, 580, 125), bact(600, 30, True, ''), bact(600, 170, True, ''), txt(812, 92, 'F⁺', 'start', 14, True), txt(812, 232, 'F⁺', 'start', 14, True),
     txt(30, 250, '1 Ein Sexpilus des Spenders stellt den Kontakt her, eine Plasmabrücke entsteht.', 'start', 13),
     txt(30, 272, '2 Ein Strang des Plasmids wandert hinüber, beide Zellen ergänzen den zweiten Strang.', 'start', 13),
     txt(30, 294, '3 Danach tragen beide Zellen das Plasmid; die Zahl der Zellen bleibt gleich.', 'start', 13),
     txt(30, 330, 'Violett: Bakterienchromosom · orange: Plasmid (z. B. mit einem Resistenzgen)', 'start', 13)]
save('konjugation', 850, 350, b)

# 57 Cloning a gene in a plasmid
b = [txt(30, 36, 'Klonierung eines Gens', 'start', 15, True)]
def plasmid(cx, cy, gap=False, insert=False):
    s = f'<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{PUR}" stroke-width="8"' + (' stroke-dasharray="250 39"' if gap else '') + '/>'
    s += f'<path d="M{cx - 46} {cy} A46 46 0 0 1 {cx - 23} {cy - 40}" fill="none" stroke="#2f9e44" stroke-width="8"/>'
    if insert: s += f'<path d="M{cx + 40} {cy - 23} A46 46 0 0 1 {cx + 40} {cy + 23}" fill="none" stroke="{ORA}" stroke-width="8"/>'
    return s
b += [plasmid(120, 130, gap=True), rect(200, 118, 70, 16, ORA, INK, 1.5, 3), txt(235, 160, 'Gen', 'middle', 13, True),
      txt(135, 205, '1 Plasmid und Gen mit demselben', 'middle', 13), txt(135, 223, 'Restriktionsenzym schneiden:', 'middle', 13), txt(135, 241, 'passende klebrige Enden', 'middle', 13),
      arrow(290, 130, 340, 130), plasmid(410, 130, insert=True),
      txt(410, 205, '2 Ligase verbindet:', 'middle', 13), txt(410, 223, 'rekombinantes Plasmid', 'middle', 13),
      arrow(480, 130, 530, 130), rect(550, 92, 120, 76, '#d8f5a2', INK, 3, 36), plasmid(610, 130, insert=True).replace('r="46"', 'r="20"').replace('stroke-width="8"', 'stroke-width="4"').replace('A46 46', 'A20 20').replace(f'{610 - 46}', f'{610 - 20}').replace(f'{610 - 23} {130 - 40}', f'{610 - 10} {130 - 17}').replace(f'{610 + 40} {130 - 23}', f'{610 + 17} {130 - 10}').replace(f'{610 + 40} {130 + 23}', f'{610 + 17} {130 + 10}'),
      txt(610, 205, '3 Transformation:', 'middle', 13), txt(610, 223, 'Bakterien nehmen es auf', 'middle', 13),
      arrow(680, 130, 720, 130), ring(780, 130, 52, INK, 3, '#fff3bf')]
b.append(dots([(760, 110), (795, 105), (770, 150), (805, 140), (785, 128)], 6, '#5c940d'))
b += [txt(780, 205, '4 Nährboden mit', 'middle', 13), txt(780, 223, 'Antibiotikum: nur Zellen', 'middle', 13), txt(780, 241, 'mit Plasmid wachsen', 'middle', 13),
      rect(40, 290, 24, 14, '#2f9e44', INK, 1, 3), txt(72, 302, 'Resistenzgen (Selektionsmarker)', 'start', 13),
      rect(330, 290, 24, 14, ORA, INK, 1, 3), txt(362, 302, 'eingebautes Gen', 'start', 13), rect(520, 290, 24, 14, PUR, INK, 1, 3), txt(552, 302, 'Plasmid (Vektor)', 'start', 13)]
save('klonierung', 860, 330, b)

# ---------------------------------------------------------------- Diagrams, added with the depth pass
# 76 The same growth on a linear and on a logarithmic axis (DT1)
b = []
pts = [(0, 10), (1, 100), (2, 1000), (3, 10000)]
# left: linear axis 0 to 10 000
lx = lambda t: 90 + t * 80; ly = lambda v: 290 - v / 10000 * 200
b += [axes(90, 290, 340, 80, 'Zeit in Stunden', 'Zellzahl', 64), txt(215, 40, 'lineare Achse', size=15, bold=True)]
for v in (0, 2500, 5000, 7500, 10000): b += [line(90, ly(v), 340, ly(v), GRY, 1, '3 4'), txt(82, ly(v) + 5, f'{v:,}'.replace(',', '.'), 'end', 12)]
for t in range(4): b += [txt(lx(t), 310, str(t), size=12)]
b += [curve([(lx(t / 10), ly(10 * 10 ** (t / 10))) for t in range(31)], PUR), dots([(lx(t), ly(v)) for t, v in pts], 5, PUR),
      txt(215, 372, 'Anfang kaum zu sehen, am Ende steil', size=13)]
# right: logarithmic axis 1 to 10 000
rx = lambda t: 520 + t * 80; ry = lambda v: 290 - math.log10(v) / 4 * 200
b += [axes(520, 290, 770, 80, 'Zeit in Stunden', 'Zellzahl (log)', 52), txt(645, 40, 'logarithmische Achse', size=15, bold=True)]
for e in range(5): b += [line(520, ry(10 ** e), 770, ry(10 ** e), GRY, 1, '3 4'), txt(512, ry(10 ** e) + 5, f'{10 ** e:,}'.replace(',', '.'), 'end', 12)]
for t in range(4): b += [txt(rx(t), 310, str(t), size=12)]
b += [curve([(rx(t), ry(v)) for t, v in pts], ORA), dots([(rx(t), ry(v)) for t, v in pts], 5, ORA),
      txt(645, 372, 'gerade: je Stunde derselbe Faktor (× 10)', size=13)]
save('logachse', 830, 395, b)

# 77 Share and count: a larger share can be a smaller number (DT4)
b = []
data = (('Klinik A', 400, 20, PUR), ('Klinik B', 1000, 12, ORA))
py = lambda p: 290 - p / 25 * 200
b += [axes(90, 290, 330, 80, 'Klinik', 'Anteil mit Komplikation', 60), txt(210, 40, 'Anteil in %', size=15, bold=True)]
for p in (0, 5, 10, 15, 20, 25): b += [line(90, py(p), 330, py(p), GRY, 1, '3 4'), txt(82, py(p) + 5, str(p), 'end', 12)]
cy = lambda n: 290 - n / 150 * 200
b += [axes(520, 290, 760, 80, 'Klinik', 'Zahl der Betroffenen', 60), txt(640, 40, 'Anzahl', size=15, bold=True)]
for n in (0, 50, 100, 150): b += [line(520, cy(n), 760, cy(n), GRY, 1, '3 4'), txt(512, cy(n) + 5, str(n), 'end', 12)]
for k, (name, total, p, col) in enumerate(data):
    x = 130 + k * 110; n = total * p // 100
    b += [rect(x, py(p), 60, 290 - py(p), col, INK, 1.5, 0), txt(x + 30, py(p) - 8, f'{p} %', size=13, bold=True), txt(x + 30, 310, name, size=12)]
    x2 = 560 + k * 110
    b += [rect(x2, cy(n), 60, 290 - cy(n), col, INK, 1.5, 0), txt(x2 + 30, cy(n) - 8, str(n), size=13, bold=True), txt(x2 + 30, 310, name, size=12)]
b += [txt(425, 372, 'A: 20 % von 400 = 80 · B: 12 % von 1000 = 120', size=13, bold=True)]
save('anteilanzahl', 830, 395, b)

# ---------------------------------------------------------------- Background knowledge, added with the depth pass
def badge(x, y, n): return ring(x, y, 12, INK, 2, '#ffd43b') + txt(x, y + 5, n, 'middle', 13, True)
# 78 Nephron, simplified: filtration, reabsorption, concentrating the urine (HG3)
b = [rect(20, 20, 760, 180, '#fff9db', INK, 0, 10), rect(20, 200, 760, 210, '#ffe8cc', INK, 0, 10),
     txt(34, 44, 'Rinde', 'start', 14, True), txt(34, 226, 'Mark: hohe Salzkonzentration', 'start', 14, True),
     line(20, 200, 780, 200, '#adb5bd', 1.5, '6 6')]
# capsule and glomerulus
b += [arrow(40, 120, 76, 120), txt(40, 108, 'Blut', 'start', 12),
      f'<path d="M150 90 a46 46 0 1 0 0 60" fill="none" stroke="{INK}" stroke-width="4"/>',
      ''.join(ring(x, y, 9, '#e03131', 3, '#ffc9c9') for x, y in [(104, 110), (120, 102), (118, 124), (134, 114), (102, 130)])]
# proximal tubule (wavy), Henle loop, distal tubule, collecting duct
b += [f'<path d="M150 92 q20 -24 40 0 t40 0 t40 0 q20 24 30 8 L300 360 q20 34 40 0 L340 150 q20 -24 40 0 t40 0 t40 0 L520 150" fill="none" stroke="{PUR}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
      line(520, 50, 520, 380, '#1971c2', 12), arrow(520, 380, 520, 404, 3), txt(540, 400, 'Harn', 'start', 14, True)]
# annotations
b += [txt(40, 180, 'Glomerulus: Filtration,', 'start', 13, True), txt(40, 195, 'etwa 180 l Primärharn am Tag', 'start', 12),
      arrow(230, 82, 230, 40, 2.2), txt(240, 52, 'proximaler Tubulus: Glucose, Aminosäuren,', 'start', 12), txt(240, 68, 'zwei Drittel von Wasser und Na⁺ zurück', 'start', 12),
      txt(296, 400, 'Henle-Schleife', 'middle', 13, True),
      arrow(346, 270, 390, 270, 2.2), txt(396, 266, 'NaCl hinaus,', 'start', 12), txt(396, 282, 'kein Wasser', 'start', 12),
      arrow(420, 140, 420, 112, 2.2), txt(360, 88, 'distaler Tubulus:', 'start', 12), txt(360, 104, 'Na⁺ zurück (Aldosteron)', 'start', 12),
      arrow(528, 300, 576, 300, 2.2), txt(582, 296, 'Wasser hinaus, nur mit', 'start', 12), txt(582, 312, 'ADH (Aquaporine)', 'start', 12),
      txt(540, 66, 'Sammelrohr', 'start', 13, True)]
save('nephron', 800, 420, b)

# 79 Chemical synapse in five steps (HG5)
b = [f'<path d="M150 20 L150 120 Q150 190 230 200 L410 200 Q490 190 490 120 L490 20" fill="#e5dbff" stroke="{INK}" stroke-width="3"/>',
     txt(320, 44, 'Endknöpfchen (Präsynapse)', 'middle', 14, True),
     rect(120, 270, 400, 60, '#d8f5a2', INK, 3, 12), txt(320, 318, 'Postsynapse', 'middle', 14, True)]
b += [''.join(ring(x, y, 17, INK, 2.2, '#fff3bf') + dots([(x - 6, y - 4), (x + 5, y - 5), (x, y + 6)], 2.6, ORA) for x, y in [(240, 110), (300, 90), (360, 115), (420, 95)]),
      ring(300, 178, 17, INK, 2.2, '#fff3bf'), dots([(286, 216), (300, 228), (316, 214), (330, 234), (276, 238)], 3.4, ORA)]
b += [rect(178, 150, 22, 40, '#74c0fc', INK, 2, 6), txt(197, 240, 'Ca²⁺', 'start', 12, True), arrow(189, 238, 189, 160, 2)]
b += [rect(250, 262, 26, 22, '#ffa94d', INK, 2, 5), rect(330, 262, 26, 22, '#ffa94d', INK, 2, 5), dots([(263, 258), (343, 258)], 3.4, ORA),
      txt(124, 222, 'Spalt', 'start', 12)]
b += [arrow(110, 44, 146, 62, 2.5)]
steps = ['1  Aktionspotenzial erreicht das Endknöpfchen', '2  Ca²⁺-Kanäle öffnen, Ca²⁺ strömt ein',
         '3  Vesikel verschmelzen: Transmitter in den Spalt', '4  Transmitter bindet am Rezeptor, Kanal öffnet',
         '5  Ende: Abbau durch ein Enzym oder Wiederaufnahme']
b += [txt(530, 70 + 52 * i, s, 'start', 13) for i, s in enumerate(steps)]
b += [rect(392, 186, 22, 18, '#63e6be', INK, 2, 5), arrow(403, 244, 403, 208, 2.2), txt(420, 252, 'Wiederaufnahme', 'start', 12)]
b += [badge(92, 40, '1'), badge(222, 172, '2'), badge(334, 180, '3'), badge(232, 290, '4'), badge(430, 222, '5')]
save('synapse', 900, 350, b)


# ---- Chemie (c-*): own figures of the chemistry lessons ----

# Chemie, atom
# ---------------------------------------------------------------- Chemistry figures, group atom (CA1–CA5)
c_RED, c_BLU, c_GRN, c_ORA, c_GRY, c_LGR = '#e03131', '#1c7ed6', '#0ca678', '#f76707', '#868e96', '#ced4da'
def c_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def c_spin(x, y, up, col=INK):
    """One electron as a small arrow up or down, centred at (x, y)."""
    return c_arr(x, y + 10, x, y - 11, col, 2.2, 7) if up else c_arr(x, y - 10, x, y + 11, col, 2.2, 7)

# c-orbitale: energy ladder of the orbitals up to 4s/3d, filled for phosphorus
b = [c_arr(50, 400, 50, 34, INK, 2.5), f'<text x="34" y="220" text-anchor="middle" font-size="15" font-weight="800" transform="rotate(-90 34 220)">Energie</text>']
c_rows = (('1s', 385, 1, c_BLU, [2]), ('2s', 318, 1, c_GRN, [2]), ('2p', 280, 3, c_GRN, [2, 2, 2]), ('3s', 213, 1, c_ORA, [2]),
        ('3p', 175, 3, c_ORA, [1, 1, 1]), ('4s', 112, 1, c_GRY, [0]), ('3d', 72, 5, c_GRY, [0] * 5))
for name, y, n, col, fill in c_rows:
    empty = col == c_GRY
    b.append(txt(118, y + 6, name, 'end', 16, True, col))
    for k in range(n):
        x = 132 + k * 42
        b.append(f'<rect x="{x}" y="{y - 15}" width="40" height="30" fill="{"#f8f9fa" if empty else "#fff"}" stroke="{col}" stroke-width="2.2"{" stroke-dasharray=\"5 4\"" if name == "3d" else ""}/>')
        if fill[k] >= 1: b.append(c_spin(x + (12 if fill[k] == 2 else 20), y, True))
        if fill[k] == 2: b.append(c_spin(x + 28, y, False))
b += [txt(232, 390, 'Schale 1: 2', 'start', 14, True, c_BLU), txt(270, 304, 'Schale 2: 8', 'start', 14, True, c_GRN),
      txt(270, 199, 'Schale 3: 5', 'start', 14, True, c_ORA), txt(190, 118, '4s: noch leer', 'start', 16, False, '#495057'),
      txt(352, 78, '3d: leer, liegt über 4s', 'start', 16, False, '#495057')]
b += [rect(430, 236, 190, 150, '#f8f9fa', c_LGR, 1.5, 10), txt(525, 264, 'Phosphor, Z = 15', 'middle', 15, True),
      txt(525, 288, 'Schalen: 2, 8, 5', 'middle', 14), c_spin(452, 318, True), c_spin(466, 318, False), txt(480, 323, 'Paar: Spin entgegen', 'start', 13),
      c_spin(452, 352, True), txt(480, 357, 'einzeln (3p, Hund)', 'start', 13)]
save('c-orbitale', 640, 420, b)

# c-isotope: the three carbon isotopes as clusters of protons and neutrons
def c_nucleus(cx, cy, p, n):
    """Cluster of p protons (red) and n neutrons (grey), packed on a sunflower spiral, mixed evenly."""
    tot = p + n; out = []
    kinds = []
    for k in range(tot):  # spread protons evenly through the list
        kinds.append('p' if (k * p) // tot != ((k + 1) * p) // tot else 'n')
    for k in range(tot):
        r = 10.2 * math.sqrt(k + 0.6); a = k * 2.39996
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        out.append(ring(round(x, 1), round(y, 1), 10.5, INK, 1.5, '#ff8787' if kinds[k] == 'p' else '#ced4da'))
    return ''.join(out)
b = [ring(200, 30, 9, INK, 1.5, '#ff8787'), txt(216, 35, 'Proton', 'start', 14), ring(340, 30, 9, INK, 1.5, '#ced4da'), txt(356, 35, 'Neutron', 'start', 14)]
for cx, a, nn, tag, tc in ((120, '¹²C', 6, 'stabil', c_GRN), (320, '¹³C', 7, 'stabil', c_GRN), (520, '¹⁴C', 8, 'radioaktiv', c_RED)):
    b += [c_nucleus(cx, 108, 6, nn), txt(cx, 186, a, 'middle', 22, True), txt(cx, 208, f'6 p, {nn} n', 'middle', 14),
          txt(cx, 228, tag, 'middle', 13, True, tc)]
b += [f'<path d="M60 242 v8 h520 v-8" fill="none" stroke="{INK}" stroke-width="2"/>', txt(320, 274, 'Ordnungszahl 6: Kohlenstoff', 'middle', 14, True)]
save('c-isotope', 640, 290, b)

# c-chlor-isotope: abundance of 35Cl and 37Cl with the weighted mean 35,5 u
X = lambda m: 110 + (m - 34) * 110; Y = lambda f: 310 - f * 2.3
b = [axes(110, 310, 560, 70, 'Masse in u', 'Anteil in %', 56)]
for m in range(34, 39): b += [line(X(m), 310, X(m), 316, INK, 2), txt(X(m), 334, str(m), size=13)]
for f in (25, 50, 75, 100): b += [line(110, Y(f), 560, Y(f), '#f1f3f5', 1), txt(102, Y(f) + 5, str(f), 'end', 13)]
b.append(txt(102, 315, '0', 'end', 13))
for m, f in ((35, 75), (37, 25)):
    b += [rect(X(m) - 26, Y(f), 52, 310 - Y(f), '#74c0fc', INK, 2, 2), txt(X(m), Y(f) - 10, f'{m == 35 and "³⁵" or "³⁷"}Cl: {f} %', 'middle', 14, True)]
b += [line(X(35.5), 310, X(35.5), 66, c_RED, 2.5, '7 5'), txt(X(35.5) - 6, 64, 'Mittel 35,5 u', 'end', 14, True, c_RED),
      line(X(36), 310, X(36), 96, c_GRY, 2, '2 4'), txt(X(36) + 6, 100, 'einfacher Mittelwert 36 (falsch)', 'start', 13, False, '#495057')]
save('c-chlor-isotope', 640, 360, b)

# c-polaritaet: Delta EN scale from nonpolar via polar to ionic
X = lambda v: 60 + v * 190
b = [rect(X(0), 60, X(.5) - X(0), 190, '#f1f3f5', 'none', 0, 0), rect(X(.5), 60, X(1.7) - X(.5), 190, '#d0ebff', 'none', 0, 0),
     rect(X(1.7), 60, X(3.0) - X(1.7), 190, '#ffe8cc', 'none', 0, 0),
     line(X(.5), 60, X(.5), 250, INK, 1.6, '6 5'), line(X(1.7), 60, X(1.7), 250, INK, 1.6, '6 5'),
     txt((X(0) + X(.5)) / 2, 84, 'unpolar', 'middle', 15, True), txt((X(.5) + X(1.7)) / 2, 84, 'polar', 'middle', 15, True, c_BLU),
     txt((X(1.7) + X(3)) / 2, 84, 'ionisch', 'middle', 15, True, c_ORA), c_arr(X(0), 250, X(3.0) + 30, 250, INK, 2.2), txt(674, 240, 'ΔEN', 'end', 15, True)]
for v, s in ((0, '0'), (.5, '0,5'), (1, '1,0'), (1.5, '1,5'), (1.7, '1,7'), (2, '2,0'), (2.5, '2,5'), (3, '3,0')):
    b += [line(X(v), 250, X(v), 257, INK, 2), txt(X(v), 274, s, 'middle', 13)]
def c_ball(x, y, r, sym, fill): return ring(x, y, r, INK, 2, fill) + txt(x, y + 5, sym, 'middle', 14, True)
def c_epair(x, y): return dots([(x, y - 6), (x, y + 6)], 4, c_PUR)
c_PUR = PUR
# Cl–Cl at the left
x0 = (X(0) + X(.5)) / 2
b += [c_ball(x0 - 25, 150, 18, 'Cl', '#d3f9d8'), c_ball(x0 + 25, 150, 18, 'Cl', '#d3f9d8'), c_epair(x0, 150),
      txt(x0, 200, 'Cl–Cl', 'middle', 14, True), txt(x0, 220, 'ΔEN = 0', 'middle', 13)]
# H–Cl at 0,8
x1 = X(.8)
b += [c_ball(x1 - 36, 150, 13, 'H', '#fff'), c_ball(x1 + 14, 150, 22, 'Cl', '#d3f9d8'), c_epair(x1 - 14, 150),
      txt(x1 - 36, 125, 'δ+', 'middle', 15, True, c_BLU), txt(x1 + 14, 119, 'δ−', 'middle', 15, True, c_RED),
      txt(x1, 200, 'H–Cl', 'middle', 14, True), txt(x1, 220, 'ΔEN = 0,8', 'middle', 13)]
# Na+ Cl- at 2,1
x2 = X(2.1)
b += [c_ball(x2 - 34, 150, 16, 'Na', '#fff3bf'), c_ball(x2 + 26, 150, 24, 'Cl', '#d3f9d8'), c_epair(x2 + 8, 150),
      txt(x2 - 34, 124, '+', 'middle', 18, True, c_BLU), txt(x2 + 26, 118, '−', 'middle', 18, True, c_RED),
      txt(x2, 200, 'Na⁺ Cl⁻', 'middle', 14, True), txt(x2, 220, 'ΔEN = 2,1', 'middle', 13)]
b += [c_arr(X(1.8), 290, X(1.8), 254, INK, 1.4, 8), txt(X(1.8) + 8, 306, 'H–F: polar trotz 1,8', 'start', 13)]
save('c-polaritaet', 680, 320, b)

# c-dipol: bond dipoles cancel in linear CO2 and add up in bent H2O
b = []
cx, cy = 160, 140
for s in (-1, 1):
    ox = cx + s * 84
    b += [line(cx + s * 22, cy - 6, ox - s * 22, cy - 6, INK, 4), line(cx + s * 22, cy + 6, ox - s * 22, cy + 6, INK, 4),
          atom(ox, cy, 'O'), txt(ox, cy + 48, 'δ−', 'middle', 16, True, c_RED),
          c_arr(cx + s * 12, cy - 44, ox + s * 8, cy - 44, PUR, 3.5, 12), line(cx + s * 12, cy - 52, cx + s * 12, cy - 36, PUR, 3)]
b += [atom(cx, cy, 'C'), txt(cx, cy + 48, 'δ+', 'middle', 16, True, c_BLU),
      txt(cx, 236, 'CO₂, linear: Dipole heben sich auf', 'middle', 14), txt(cx, 262, 'kein Dipol', 'middle', 16, True)]
ox, oy = 470, 92; L = 102; half = math.radians(52.25)
hs = [(ox - L * math.sin(half), oy + L * math.cos(half)), (ox + L * math.sin(half), oy + L * math.cos(half))]
mid = (hs[0][1] + hs[1][1]) / 2
b.append(c_arr(ox, mid + 30, ox, oy - 52, c_RED, 5, 15))
for hx, hy in hs:
    b.append(line(ox, oy, hx, hy, INK, 4))
    # bond dipole arrow parallel to the bond, outside the molecule, from H (δ+) to O (δ−)
    ux, uy = (ox - hx) / L, (oy - hy) / L; nx, ny = (uy, -ux) if hx < ox else (-uy, ux)
    off = 24
    b += [c_arr(hx + ux * 14 + nx * off, hy + uy * 14 + ny * off, hx + ux * 74 + nx * off, hy + uy * 74 + ny * off, PUR, 3.5, 12)]
b += [f'<path d="M{ox - 30 * math.sin(half):.1f} {oy + 30 * math.cos(half):.1f} A30 30 0 0 0 {ox + 30 * math.sin(half):.1f} {oy + 30 * math.cos(half):.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>']
for hx, hy in hs: b += [ring(hx, hy, 14, INK, 2.5, '#fff'), txt(hx, hy + 5, 'H', size=13, bold=True)]
b += [atom(ox, oy, 'O'), txt(ox - 34, oy - 12, 'δ−', 'middle', 16, True, c_RED), txt(hs[0][0] - 26, hs[0][1] + 6, 'δ+', 'middle', 16, True, c_BLU),
      txt(hs[1][0] + 26, hs[1][1] + 6, 'δ+', 'middle', 16, True, c_BLU), txt(ox + 8, oy + 64, '≈ 105°', 'start', 13, True),
      txt(ox + 12, oy - 46, 'Gesamtdipol', 'start', 14, True, c_RED),
      txt(ox, 236, 'H₂O, gewinkelt: Dipole addieren sich', 'middle', 14), txt(ox, 262, 'Dipol', 'middle', 16, True)]
b += [txt(320, 290, 'Pfeil zeigt von δ+ nach δ−', 'middle', 13, False, PUR)]
save('c-dipol', 640, 300, b)

# c-metalle-nichtmetalle: main groups coloured as metal, semimetal, nonmetal, with the stair line
grid = ['H . . . . . . He', 'Li Be B C N O F Ne', 'Na Mg Al Si P S Cl Ar', 'K Ca Ga Ge As Se Br Kr', 'Rb Sr In Sn Sb Te I Xe', 'Cs Ba Tl Pb Bi Po At Rn']
semi = {'B', 'Si', 'Ge', 'As', 'Sb', 'Te'}; nonm = {'H', 'C', 'N', 'O', 'P', 'S', 'Se', 'F', 'Cl', 'Br', 'I', 'He', 'Ne', 'Ar', 'Kr', 'Xe', 'Rn'}
CW, CH, Y0 = 56, 44, 52
def c_colx(k): return 30 + k * CW + (80 if k >= 2 else 0)
b = []
for k, g in enumerate(('1', '2', '13', '14', '15', '16', '17', '18')): b.append(txt(c_colx(k) + CW / 2, 40, g, 'middle', 14, True))
for r, row in enumerate(grid):
    b.append(txt(22, Y0 + r * CH + CH / 2 + 5, str(r + 1), 'end', 13, False, c_GRY))
    for k, s in enumerate(row.split()):
        if s == '.': continue
        fill = '#fff3bf' if s in semi else '#d3f9d8' if s in nonm else '#e9ecef' if s == 'At' else '#d0ebff'
        b += [rect(c_colx(k) + 2, Y0 + r * CH + 2, CW - 4, CH - 4, fill, '#868e96', 1.2, 5), txt(c_colx(k) + CW / 2, Y0 + r * CH + CH / 2 + 6, s, 'middle', 16, True)]
b += [txt(c_colx(2) - 40, 152, 'Neben-', 'middle', 13, False, '#495057'), txt(c_colx(2) - 40, 170, 'gruppen', 'middle', 13, False, '#495057'),
      txt(c_colx(2) - 40, 188, '3–12', 'middle', 13, False, '#495057')]
# stair line: B–Si–As–Te–At, down between Po and At at the end
c_first = [2, 3, 4, 5, 6]
pts = []
for i, k in enumerate(c_first):
    top, bot = Y0 + (i + 1) * CH, Y0 + (i + 2) * CH
    pts += [(c_colx(k), top), (c_colx(k), bot)]
b.append(curve(pts, INK, 5))
lx = 586
for i, (fill, name) in enumerate((('#d0ebff', 'Metall'), ('#fff3bf', 'Halbmetall'), ('#d3f9d8', 'Nichtmetall'), ('#e9ecef', 'Grenzfall'))):
    b += [rect(lx, 70 + i * 40, 26, 26, fill, '#868e96', 1.2, 5), txt(lx + 34, 89 + i * 40, name, 'start', 14)]
b += [line(lx, 250, lx + 26, 250, INK, 5), txt(lx + 34, 255, 'Treppe', 'start', 14), txt(lx + 34, 273, 'B bis At', 'start', 13, False, '#495057')]
save('c-metalle-nichtmetalle', 720, 330, b)

# c-ie-sprung: first four ionisation energies of magnesium
Y = lambda e: 310 - e / 12000 * 250
b = [axes(100, 310, 540, 60, 'Ionisierung', 'Energie in kJ/mol', 66)]
for e in range(0, 12001, 2000):
    b += [txt(92, Y(e) + 5, f'{e // 1000} 000' if e >= 10000 else (str(e) if e else '0'), 'end', 13)]
    if e: b.append(line(100, Y(e), 540, Y(e), '#f1f3f5', 1))
for k, (e, val) in enumerate(((740, '740'), (1450, '1450'), (7730, '7730'), (10500, '10 500'))):
    x = 160 + k * 105
    b += [rect(x - 30, Y(e), 60, 310 - Y(e), '#8ce99a' if k < 2 else '#ced4da', INK, 2, 2), txt(x, Y(e) - 8, val, 'middle', 14, True), txt(x, 334, f'{k + 1}.', 'middle', 14)]
b += [f'<path d="M265 {Y(1450) - 26} C 272 {Y(5200)}, 290 {Y(6600)}, 318 {Y(6700)}" fill="none" stroke="{c_RED}" stroke-width="3"/>',
      c_arr(310, Y(6690), 327, Y(6700), c_RED, 3, 12), txt(255, Y(5600), 'Sprung', 'end', 15, True, c_RED),
      rect(120, 70, 18, 18, '#8ce99a', INK, 1.5, 3), txt(146, 85, 'Valenzelektronen', 'start', 14),
      rect(120, 98, 18, 18, '#ced4da', INK, 1.5, 3), txt(146, 113, 'innere Schale', 'start', 14),
      txt(580, 34, 'Mg: 2, 8, 2', 'end', 15, True)]
save('c-ie-sprung', 600, 380, b)

# c-zerfallsarten: what alpha, beta-, beta+ and gamma do to Z and A
X = lambda dz: 400 + dz * 120; Y = lambda da: 110 - da * 50
b = []
for dz in (-2, -1, 0, 1):
    b += [line(X(dz), Y(0) - 30, X(dz), Y(-4) + 30, '#e9ecef', 1.5), txt(X(dz), 372, 'Z' if dz == 0 else f'Z {"+" if dz > 0 else "−"} {abs(dz)}', 'middle', 14)]
for da in range(0, -5, -1):
    b += [line(X(-2) - 40, Y(da), X(1) + 40, Y(da), '#e9ecef', 1.5), txt(X(-2) - 52, Y(da) + 5, 'A' if da == 0 else f'A − {-da}', 'end', 14)]
b += [txt(X(-0.5), 400, 'Ordnungszahl Z', 'middle', 14, True),
      f'<text x="36" y="{Y(-2)}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 36 {Y(-2)})">Massenzahl A</text>']
def c_cell(dz, da, col, fill): return rect(X(dz) - 22, Y(da) - 22, 44, 44, fill, col, 2.5, 6)
b += [c_cell(0, 0, INK, INK), c_cell(-2, -4, c_RED, '#ffe3e3'), c_cell(1, 0, c_BLU, '#d0ebff'), c_cell(-1, 0, c_GRN, '#c3fae8'),
      c_arr(X(0) - 18, Y(0) + 18, X(-2) + 22, Y(-4) - 22, c_RED, 3.5, 13), txt(X(-1) + 14, Y(-2) + 14, 'α', 'start', 20, True, c_RED),
      txt(X(-1) + 14, Y(-2) + 36, '2 p + 2 n weg', 'start', 14, False, c_RED),
      c_arr(X(0) + 24, Y(0), X(1) - 24, Y(0), c_BLU, 3.5, 13), txt(X(0.5), Y(0) - 26, 'β⁻: n → p', 'middle', 15, True, c_BLU),
      c_arr(X(0) - 24, Y(0), X(-1) + 24, Y(0), c_GRN, 3.5, 13), txt(X(-0.5), Y(0) - 26, 'β⁺: p → n', 'middle', 15, True, c_GRN),
      txt(X(0) + 22, Y(0) + 44, 'Ausgangskern', 'middle', 14, True)]
wave = ' '.join(f'{X(0) + 7 * math.sin(t / 3):.1f},{Y(0) - 24 - t * 1.6:.1f}' for t in range(0, 31))
b += [f'<polyline points="{wave}" fill="none" stroke="{c_ORA}" stroke-width="3"/>',
      f'<polygon points="{X(0)},{Y(0) - 82} {X(0) - 7},{Y(0) - 70} {X(0) + 7},{Y(0) - 70}" fill="{c_ORA}"/>',
      txt(X(0) + 14, Y(0) - 70, 'γ: A und Z gleich', 'start', 15, True, c_ORA)]
save('c-zerfallsarten', 640, 420, b)

# c-effektive-hwz: physical decay, excretion and both together (effective half-life)
X = lambda t: 100 + t * 20; Y = lambda f: 320 - f * 2.4
b = [axes(100, 320, 580, 80, 'Zeit in h', 'Aktivität im Körper in %', 60)]
for t in range(0, 25, 4): b.append(txt(X(t), 340, str(t), size=13, bold=t in (4, 12), fill=c_RED if t == 4 else '#495057' if t == 12 else INK))
b.append(txt(X(6), 340, '6', size=13, bold=True, fill=c_BLU))
for f in (0, 25, 50, 75, 100): b.append(txt(92, Y(f) + 5, str(f), 'end', 13))
b += [line(100, Y(50), X(12), Y(50), INK, 1.4, '2 4')] + [line(X(t), Y(50), X(t), 320, INK, 1.4, '2 4') for t in (4, 6, 12)]
for T, col, dash in ((12, c_GRY, '9 6'), (6, c_BLU, '9 6'), (4, c_RED, '')):
    b.append(curve([(X(t / 4), Y(100 * 0.5 ** (t / 4 / T))) for t in range(0, 97)], col, 4 if not dash else 3.5, dash))
b += [rect(352, 64, 236, 104, '#fff', c_LGR, 1.5, 8)]
for i, (col, dash, name) in enumerate(((c_GRY, '9 6', 'nur Ausscheidung: 12 h'), (c_BLU, '9 6', 'nur Zerfall: 6 h'), (c_RED, '', 'beides: effektiv 4 h'))):
    y = 88 + i * 28
    b += [line(364, y - 5, 404, y - 5, col, 4 if not dash else 3.5, dash), txt(412, y, name, 'start', 14, i == 2, c_RED if i == 2 else INK)]
save('c-effektive-hwz', 640, 380, b)

# Chemie, bond
# ---------------------------------------------------------------- Chemistry figures, group bond (CB1–CB4, CZ1)
c_RED, c_BLU, c_GRN, c_ORA, c_GRY, c_LGR = '#e03131', '#1c7ed6', '#0ca678', '#f76707', '#868e96', '#ced4da'
def c_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def c_darr(x1, y1, x2, y2, col=INK, w=2.5, head=9):
    """Double-headed arrow."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return c_arr(mx, my, x1, y1, col, w, head) + c_arr(mx, my, x2, y2, col, w, head)
def c_bez(p0, p1, p2, n=40):
    """Points of a quadratic Bezier curve."""
    return [((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0], (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]) for t in (k / n for k in range(n + 1))]
def c_cross(pts, y):
    """x where a polyline first crosses the height y."""
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if (ya - y) * (yb - y) <= 0 and ya != yb: return xa + (xb - xa) * (y - ya) / (yb - ya)

# c-ionengitter-sproede: ionic lattice before and after shifting a layer by one ion
def c_ion(x, y, plus):
    return (ring(x, y, 13, INK, 2, '#a5d8ff') + txt(x, y + 6, '+', 'middle', 17, True)) if plus else (ring(x, y, 20, INK, 2, '#b2f2bb') + txt(x, y + 6, '−', 'middle', 19, True))
b = [txt(142, 36, 'vorher', 'middle', 16, True), txt(505, 36, 'nach dem Verschieben', 'middle', 16, True)]
S = 46
for r in range(4):
    for c in range(5): b.append(c_ion(50 + c * S, 100 + r * S, (r + c) % 2 == 0))
ys = [100, 146, 222, 268]
b += [c_arr(400, 68, 470, 68, INK, 3, 12), txt(480, 73, 'Schlag', 'start', 14, True)]
for r in range(4):
    shift = S if r < 2 else 0
    for c in range(5): b.append(c_ion(390 + shift + c * S, ys[r], (r + c) % 2 == 0))
for c in (1, 2, 3):
    x = 390 + c * S
    b.append(c_darr(x, 168, x, 200, c_RED, 3, 9))
b += [txt(560, 190, 'Abstoßung', 'start', 14, True, c_RED)]
b += [c_ion(200, 318, True), txt(220, 323, 'Na⁺ (klein)', 'start', 14), c_ion(360, 318, False), txt(388, 323, 'Cl⁻ (groß)', 'start', 14)]
save('c-ionengitter-sproede', 680, 346, b)

# c-metallbindung: metal cations in an electron gas, before and after shifting a layer
def c_core(x, y): return ring(x, y, 16, INK, 2, '#ced4da') + txt(x, y + 6, '+', 'middle', 17, True)
c_seed = [0.13, 0.71, 0.42, 0.88, 0.27, 0.59, 0.05, 0.93, 0.36, 0.64, 0.18, 0.79, 0.51, 0.02, 0.69, 0.31, 0.85, 0.47, 0.22, 0.97, 0.56, 0.11]
def c_egas(x0, y0, cores):
    """Electron dots between the cores: on the gaps of the grid, jittered, never inside a core."""
    out = []
    k = 0
    for r in range(4):
        for c in range(6):
            x = x0 - 23 + c * 46 + (c_seed[k % 22] - .5) * 18; y = y0 - 23 + r * 46 + (c_seed[(k + 7) % 22] - .5) * 14
            k += 1
            if all(math.hypot(x - cx, y - cy) > 22 for cx, cy in cores): out.append((round(x, 1), round(y, 1)))
    return out
b = [txt(150, 36, 'Metallgitter', 'middle', 16, True), txt(482, 36, 'nach dem Verschieben', 'middle', 16, True)]
for x0, shift in ((58, 0), (380, 23)):
    cores = [(x0 + c * 46 + (shift if r == 0 else 0), 100 + r * 46) for r in range(3) for c in range(5)]
    b.append(rect(x0 - 38, 64, 260 + shift, 172, '#d0ebff', 'none', 0, 18))
    b += [dots(c_egas(x0, 100, cores) + [(x0 + 4 * 46 + 23 + shift, 77)] if shift else c_egas(x0, 100, cores), 3.6, INK)]
    b += [c_core(x, y) for x, y in cores]
b += [c_arr(420, 56, 500, 56, INK, 3, 12), txt(510, 61, 'Kraft', 'start', 14, True),
      txt(150, 262, 'Elektronen überall verteilt', 'middle', 14), txt(482, 262, 'hält weiter zusammen', 'middle', 14, True, c_GRN)]
b += [c_core(190, 296), txt(214, 301, 'Atomrumpf (+)', 'start', 14), dots([(380, 296)], 3.6, INK), txt(392, 301, 'freies Elektron (e⁻)', 'start', 14)]
save('c-metallbindung', 640, 320, b)

# c-ammonium-koordinativ: the lone pair of NH3 binds H+ to the ammonium ion
def c_lb(x, y, dx, dy, kind='plain', a=15, e=11):
    """Bond from the atom letter at (x, y) along (dx, dy), shortened at both ends (plain, wedge or dash)."""
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    x1, y1, x2, y2 = x + ux * a, y + uy * a, x + dx - ux * e, y + dy - uy * e
    if kind == 'wedge':
        nx, ny = -uy * 6, ux * 6
        return f'<polygon points="{x1:.1f},{y1:.1f} {x2 + nx:.1f},{y2 + ny:.1f} {x2 - nx:.1f},{y2 - ny:.1f}" fill="{INK}"/>'
    return line(x1, y1, x2, y2, INK, 3, '3 4' if kind == 'dash' else '')
def c_nh(x, y, dirs):
    out = [txt(x, y + 8, 'N', 'middle', 24, True)]
    for (dx, dy), kind in dirs: out += [c_lb(x, y, dx, dy, kind), txt(x + dx, y + dy + 7, 'H', 'middle', 20, True)]
    return ''.join(out)
tet = [((-58, 30), 'plain'), ((34, 50), 'wedge'), ((62, 10), 'dash')]
b = [c_nh(130, 130, tet), line(120, 106, 140, 106, c_ORA, 5), txt(112, 100, 'freies Paar', 'end', 13, True, c_ORA),
     txt(232, 140, '+', 'middle', 24, True),
     ring(290, 130, 20, c_GRY, 1.8, 'none', '4 4'), txt(290, 137, 'H⁺', 'middle', 20, True), txt(290, 174, 'Lücke', 'middle', 13, False, '#495057'),
     f'<path d="M136 98 C 160 30, 250 40, 277 100" fill="none" stroke="{c_ORA}" stroke-width="3"/>', c_arr(271, 88, 278, 104, c_ORA, 3, 11),
     c_arr(340, 130, 396, 130, INK, 3, 12)]
cx = 505
b += [c_nh(cx, 130, [((0, -62), 'plain')] + tet), ring(cx + 20, 110, 9, c_RED, 2, '#fff'), txt(cx + 20, 115, '+', 'middle', 15, True, c_RED),
      f'<path d="M{cx - 74} 58 h-8 v150 h8 M{cx + 76} 58 h8 v150 h-8" fill="none" stroke="{INK}" stroke-width="3"/>', txt(cx + 94, 66, '+', 'middle', 20, True)]
b += [txt(130, 236, 'NH₃: pyramidal, 107°', 'middle', 14, True), txt(130, 256, '3 Bindungen, 1 freies Paar', 'middle', 13),
      txt(cx, 236, 'NH₄⁺: tetraedrisch, 109,5°', 'middle', 14, True), txt(cx, 256, '4 gleiche Bindungen', 'middle', 13),
      txt(cx, 274, 'Formalladung am N: +1', 'middle', 13)]
save('c-ammonium-koordinativ', 640, 290, b)

# c-siedepunkte-wasserstoffverbindungen: boiling points of the hydrides of groups 14-17
X = lambda per: 150 + (per - 2) * 140; Y = lambda T: 350 - (T + 180) * 0.9
b = [axes(90, 350, 590, 70, 'Periode', 'Siedepunkt in °C', 62)]
for T in (-150, -100, -50, 0, 50, 100): b += [line(90, Y(T), 590, Y(T), INK if T == 0 else '#f1f3f5', 1.2 if T == 0 else 1), txt(82, Y(T) + 5, str(T).replace('-', '−'), 'end', 13)]
for per in (2, 3, 4, 5): b.append(txt(X(per), 372, str(per), 'middle', 14))
series = (('Gruppe 16', c_RED, (100, -60, -41, -2), 'H₂O'), ('Gruppe 17', c_GRN, (20, -85, -67, -35), 'HF'),
          ('Gruppe 15', c_BLU, (-33, -88, -62, -17), 'NH₃'), ('Gruppe 14', '#495057', (-162, -112, -88, -52), 'CH₄'))
for name, col, vals, first in series:
    pts = [(X(p), Y(v)) for p, v in zip((2, 3, 4, 5), vals)]
    b += [curve(pts, col, 3), dots(pts, 5.5, col), txt(X(2) - 12, Y(vals[0]) + 5, first, 'end', 14, True, col)]
b += [rect(440, 64, 150, 108, '#fff', c_LGR, 1.5, 8)]
for i, (name, col, _, _) in enumerate(series): b += [line(452, 84 + i * 24, 478, 84 + i * 24, col, 3), dots([(465, 84 + i * 24)], 5, col), txt(486, 89 + i * 24, name, 'start', 14)]
b += [txt(X(2) + 16, Y(100) + 2, 'Wasserstoffbrücken', 'start', 14, True, c_RED)]
save('c-siedepunkte-wasserstoffverbindungen', 640, 400, b)

# c-dna-bindungen: DNA ladder with phosphodiester, N-glycosidic bonds and hydrogen bonds
def c_sugar(x, y): return f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in on_ring(x, y, 22, 5))}" fill="#fff3bf" stroke="{INK}" stroke-width="2.2"/>'
def c_phos(x, y): return ring(x, y, 15, INK, 2.2, '#ffd8a8') + txt(x, y + 6, 'P', 'middle', 15, True) + txt(x + 21, y - 8, '−', 'middle', 16, True, c_RED)
LX, RX = 220, 560
b = []
for x in (LX, RX):
    b += [line(x, 54, x, 386, INK, 3)]
    for y in (50, 210, 370): b.append(c_phos(x, y))
    for y in (130, 290): b.append(c_sugar(x, y))
for y, (lb, rb, nh) in ((130, ('A', 'T', 2)), (290, ('G', 'C', 3))):
    b += [line(LX + 22, y, 262, y, INK, 3), line(RX - 22, y, 518, y, INK, 3),
          rect(262, y - 18, 110, 36, FARB[lb], INK, 2, 6), txt(317, y + 7, lb, 'middle', 18, True),
          rect(408, y - 18, 110, 36, FARB[rb], INK, 2, 6), txt(463, y + 7, rb, 'middle', 18, True)]
    for k in range(nh):
        yy = y + (k - (nh - 1) / 2) * 11
        b.append(line(374, yy, 406, yy, c_BLU, 2.5, '4 3'))
b += [txt(390, 92, 'Wasserstoffbrücken', 'middle', 14, True, c_BLU), line(390, 98, 390, 116, c_BLU, 1.4),
      txt(390, 338, 'A–T: zwei, G–C: drei', 'middle', 13, False, c_BLU),
      txt(LX - 30, 136, 'Desoxyribose', 'end', 13),
      f'<path d="M{LX - 36} 156 h-8 v110 h8" fill="none" stroke="{INK}" stroke-width="2"/>',
      txt(LX - 52, 200, 'Phosphodiester-', 'end', 13, True), txt(LX - 52, 218, 'bindung', 'end', 13, True), txt(LX - 52, 236, '(3′–5′)', 'end', 13, True),
      lab(244, 296, 262, 238, 'N-glykosidische', 'start'), txt(262, 255, 'Bindung', 'start', 15),
      txt(LX, 24, '5′', 'middle', 16, True, PUR), txt(LX, 410, '3′', 'middle', 16, True, PUR),
      txt(RX, 24, '3′', 'middle', 16, True, PUR), txt(RX, 410, '5′', 'middle', 16, True, PUR),
      c_arr(LX - 120, 300, LX - 120, 370, PUR, 2.5, 10), txt(LX - 128, 340, '5′→3′', 'end', 13, True, PUR),
      c_arr(RX + 44, 370, RX + 44, 300, PUR, 2.5, 10),
      line(30, 400, 60, 400, INK, 3), txt(66, 405, 'kovalent', 'start', 13)]
save('c-dna-bindungen', 640, 420, b)

# c-london-dipol: momentary dipole induces a dipole in the neighbour, both attract
def c_atomcloud(x, y, shift=0):
    return f'<circle cx="{x + shift}" cy="{y}" r="32" fill="#d0ebff" stroke="{c_BLU}" stroke-width="2" fill-opacity="0.9"/>' + dots([(x, y)], 5, '#495057')
b = []
for k, (title, s1, s2) in enumerate((('gleichmäßig', 0, 0), ('kurzzeitiger Dipol', 15, 0), ('induzierter Dipol', 15, 15))):
    cx = 112 + k * 226; y = 116
    b += [txt(cx, 36, title, 'middle', 15, True), c_atomcloud(cx - 52, y, s1), c_atomcloud(cx + 52, y, s2)]
    if s1: b += [txt(cx - 52 - 30, y - 42, 'δ+', 'middle', 14, True, c_BLU), txt(cx - 52 + 34, y - 42, 'δ−', 'middle', 14, True, c_RED)]
    if s2: b += [txt(cx + 52 - 18, y - 42, 'δ+', 'middle', 14, True, c_BLU), txt(cx + 52 + 46, y - 42, 'δ−', 'middle', 14, True, c_RED)]
    if k < 2: b.append(c_arr(cx + 98, y, cx + 124, y, c_GRY, 2.5, 9))
    if k == 2: b += [c_darr(cx - 4, y, cx + 32, y, c_RED, 2.5, 8), txt(cx + 14, y + 62, 'Anziehung', 'middle', 14, True, c_RED)]
b += [txt(112, 178, 'Elektronen gleich verteilt', 'middle', 13, False, '#495057'), txt(338, 178, 'Nachbar noch unverändert', 'middle', 13, False, '#495057'),
      dots([(220, 214)], 5, '#495057'), txt(230, 219, 'Kern', 'start', 13), ring(310, 214, 9, c_BLU, 2, '#d0ebff'), txt(326, 219, 'Elektronenwolke', 'start', 13)]
save('c-london-dipol', 680, 240, b)

# c-kontaktflaeche-isomere: contact area of n-pentane chains versus compact 2,2-dimethylpropane
def c_cball(x, y): return ring(x, y, 14, INK, 2, '#adb5bd') + txt(x, y + 5, 'C', 'middle', 13, True)
def c_chain(x0, y0):
    pts = [(x0 + k * 46, y0 + (10 if k % 2 else -10)) for k in range(5)]
    return ''.join(line(*pts[k], *pts[k + 1], INK, 3) for k in range(4)) + ''.join(c_cball(x, y) for x, y in pts)
def c_neo(x, y):
    arms = [(x - 30, y), (x + 30, y), (x, y - 30), (x, y + 30)]
    return ''.join(line(x, y, ax, ay, INK, 3) for ax, ay in arms) + ''.join(c_cball(ax, ay) for ax, ay in arms) + c_cball(x, y)
b = [txt(160, 36, 'n-Pentan', 'middle', 16, True), txt(160, 56, 'Siedepunkt 36 °C', 'middle', 14),
     txt(480, 36, '2,2-Dimethylpropan', 'middle', 16, True), txt(480, 56, 'Siedepunkt ≈ 10 °C', 'middle', 14),
     line(320, 30, 320, 260, c_LGR, 1.5),
     rect(58, 128, 204, 34, '#ffd8a8', 'none', 0, 10), c_chain(68, 112), c_chain(68, 176),
     txt(160, 228, 'große Kontaktfläche', 'middle', 14, True, c_ORA),
     ring(430, 145, 47, c_LGR, 1.5, '#f8f9fa'), ring(530, 145, 47, c_LGR, 1.5, '#f8f9fa'), c_neo(430, 145), c_neo(530, 145), f'<ellipse cx="480" cy="145" rx="6" ry="11" fill="#ff922b" stroke="{c_ORA}" stroke-width="1.5"/>',
     txt(480, 228, 'kleine Kontaktfläche', 'middle', 14, True, c_ORA),
     txt(160, 262, 'C₅H₁₂, gleiche Masse', 'middle', 14), txt(480, 262, 'C₅H₁₂, gleiche Masse', 'middle', 14)]
save('c-kontaktflaeche-isomere', 640, 285, b)

# c-phasendiagramm-wasser-co2: schematic phase diagrams of water and carbon dioxide
def c_phase(x0, title, tp, melt_top, cp, bar_y, sub_start, tp_text, bctrl=None):
    """One schematic phase diagram: axes from (x0, 300) to (x0 + 270, 70), triple point tp, critical point cp."""
    sub = c_bez(sub_start, (tp[0] - 40, tp[1] + 36), tp)
    boil = c_bez(tp, bctrl or (tp[0] + 70, tp[1] - 20), cp)
    out = [axes(x0, 300, x0 + 270, 80, 'Temperatur', 'Druck', 18), txt(x0 + 135, 40, title, 'middle', 17, True),
           curve(sub, INK, 3), curve(boil, INK, 3), curve([tp, melt_top], INK, 3),
           dots([tp], 6, c_RED), dots([cp], 6, PUR), txt(cp[0] - 4, cp[1] - 14, 'kritischer Punkt', 'middle', 13, False, PUR),
           line(x0, bar_y, x0 + 270, bar_y, c_BLU, 2, '7 5'), (txt(x0 + 6, bar_y - 6, '1 bar', 'start', 13, True, c_BLU) if bar_y < tp[1] else txt(x0 + 268, bar_y - 6, '1 bar', 'end', 13, True, c_BLU))]
    return out, sub, boil
b = []
# water: melting line leans left; 1 bar lies above the triple point
tp = (150, 250); mtop = (132, 86)
o, sub, boil = c_phase(50, 'Wasser', tp, mtop, (282, 120), 176, (62, 294), '')
b += o
xm = tp[0] + (mtop[0] - tp[0]) * (176 - tp[1]) / (mtop[1] - tp[1]); xb = c_cross(boil, 176)
b += [dots([(xm, 176), (xb, 176)], 4.5, c_BLU), txt(xm - 6, 194, '0 °C', 'end', 13, True, c_BLU), txt(xb + 6, 194, '100 °C', 'start', 13, True, c_BLU),
      txt(88, 120, 'fest', 'middle', 15, True), txt(208, 120, 'flüssig', 'middle', 15, True), txt(268, 236, 'gasförmig', 'middle', 15, True),
      txt(tp[0] + 12, tp[1] + 16, 'Tripelpunkt', 'start', 13, True, c_RED), txt(tp[0] + 12, tp[1] + 34, '0,01 °C; 6,1 hPa', 'start', 13, False, c_RED)]
# carbon dioxide: melting line leans right; 1 bar lies below the triple point
tp = (512, 176); mtop = (540, 80)
o, sub, boil = c_phase(410, 'CO₂', tp, mtop, (660, 132), 262, (422, 296), '', (592, 170))
b += o
xs = c_cross(sub, 262)
b += [dots([(xs, 262)], 4.5, c_BLU), txt(xs + 8, 280, '−78 °C', 'start', 13, True, c_BLU),
      txt(456, 110, 'fest', 'middle', 15, True), txt(588, 92, 'flüssig', 'middle', 15, True), txt(620, 240, 'gasförmig', 'middle', 15, True),
      txt(tp[0] + 14, tp[1] + 20, 'Tripelpunkt', 'start', 13, True, c_RED), txt(tp[0] + 14, tp[1] + 38, '−57 °C; 5,2 bar', 'start', 13, False, c_RED)]
save('c-phasendiagramm-wasser-co2', 720, 360, b)

# Chemie, conc
# ---------------------------------------------------------------- Chemistry figures, group conc (CC1–CC3, CZ2, CZ3)
c_RED, c_BLU, c_GRN, c_ORA, c_GRY, c_LGR = '#e03131', '#1c7ed6', '#0ca678', '#f76707', '#868e96', '#ced4da'
def c_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
c_JIT = [0.13, 0.71, 0.42, 0.88, 0.27, 0.59, 0.05, 0.93, 0.36, 0.64, 0.18, 0.79, 0.51, 0.02, 0.69, 0.31, 0.85, 0.47, 0.22, 0.97, 0.56, 0.11, 0.74, 0.39]
def c_scatter(x0, y0, w, h, n, seed=0):
    """n points spread over a box: a jittered grid, the same on every run."""
    cols = max(1, round(math.sqrt(n * w / h))); rows = math.ceil(n / cols); out = []
    for k in range(n):
        r, c = divmod(k, cols)
        jx, jy = c_JIT[(k + seed) % 24] - .5, c_JIT[(k + seed + 9) % 24] - .5
        out.append((round(x0 + (c + .5 + jx * .7) * w / cols, 1), round(y0 + (r + .5 + jy * .7) * h / rows, 1)))
    return out

# c-teilchengroesse: true solution, colloid (Tyndall effect) and suspension in a light beam
def c_beaker(cx, fill):
    return (f'<path d="M{cx - 58} 96 V226 Q{cx - 58} 236 {cx - 48} 236 H{cx + 48} Q{cx + 58} 236 {cx + 58} 226 V96" fill="none" stroke="{INK}" stroke-width="3"/>'
            + f'<path d="M{cx - 56.5} 114 V226 Q{cx - 56.5} 234.5 {cx - 48} 234.5 H{cx + 48} Q{cx + 56.5} 234.5 {cx + 56.5} 226 V114 Z" fill="{fill}"/>')
def c_laser(x, y): return rect(x - 30, y - 8, 22, 16, '#495057', INK, 1.5, 3)
b = []
for k, (name, size, filt, fill) in enumerate((('Lösung', '&lt; 1 nm', 'passiert den Filter', '#e7f5ff'), ('Kolloid', '1–1000 nm', 'passiert den Filter', '#e7f5ff'),
                                              ('Suspension', '&gt; 1 µm', 'bleibt im Filter', '#ced4da'))):
    cx = 120 + k * 210; y = 170
    b += [txt(cx, 40, name, 'middle', 16, True), c_beaker(cx, fill), c_laser(cx - 72, y), line(cx - 80, y, cx - 59, y, c_RED, 3.5)]
    if k == 0:
        b += [dots(c_scatter(cx - 52, 120, 104, 110, 40, 3), 1.4, '#495057'), line(cx + 59, y, cx + 82, y, c_RED, 3.5),
              txt(cx, 84, 'Strahl unsichtbar', 'middle', 13, False, '#495057')]
    elif k == 1:
        b += [f'<rect x="{cx - 56}" y="{y - 9}" width="112" height="18" fill="{c_RED}" opacity="0.25"/><rect x="{cx - 56}" y="{y - 4}" width="112" height="8" fill="{c_RED}" opacity="0.8"/>', dots(c_scatter(cx - 52, 120, 104, 110, 30, 5), 2.6, '#495057'),
              line(cx + 59, y, cx + 82, y, c_RED, 3.5), txt(cx, 84, 'Strahl sichtbar (Tyndall)', 'middle', 13, True, c_RED)]
    else:
        b += [f'<rect x="{cx - 56}" y="{y - 5}" width="34" height="10" fill="{c_RED}" opacity="0.4"/>',
              dots(c_scatter(cx - 50, 120, 100, 78, 12, 7), 5, '#495057'), dots([(cx - 46 + j * 11.5, 222 + (j % 2) * 6) for j in range(9)], 5.5, '#495057'),
              txt(cx, 84, 'trüb, setzt sich ab', 'middle', 13, True)]
    b += [txt(cx, 262, size, 'middle', 15, True), txt(cx, 284, filt, 'middle', 13, False, '#495057')]
save('c-teilchengroesse', 640, 300, b)

# c-zentrifuge-blut: centrifuged blood in a tube: red cells, buffy coat, plasma
TOP, BOT = 80, 370; H = BOT - TOP; yr = BOT - 0.45 * H
b = [txt(180, 26, 'nach dem Zentrifugieren', 'middle', 15, True),
     f'<path d="M150 {TOP} V{yr - 6} H200 V{TOP} Z" fill="#ffec99"/>',
     f'<path d="M150 {yr} V{BOT - 25} A25 25 0 0 0 200 {BOT - 25} V{yr} Z" fill="#c92a2a"/>',
     rect(150, yr - 6, 50, 6, '#f8f9fa', 'none', 0, 0),
     f'<path d="M150 44 V{BOT - 25} A25 25 0 0 0 200 {BOT - 25} V44" fill="none" stroke="{INK}" stroke-width="3"/>',
     f'<path d="M136 {yr} h-8 V{BOT} h8" fill="none" stroke="{INK}" stroke-width="2"/>',
     f'<path d="M108 {TOP} h-8 V{BOT} h8" fill="none" stroke="{INK}" stroke-width="2"/>',
     f'<text x="118" y="{(yr + BOT) / 2}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 118 {(yr + BOT) / 2})">45 %</text>',
     f'<text x="90" y="{(TOP + BOT) / 2}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 90 {(TOP + BOT) / 2})">100 %</text>',
     lab(200, 150, 216, 145, 'Plasma'), txt(216, 163, '(≈ 55 %)', 'start', 14),
     lab(200, yr - 2, 216, yr - 20, 'Leukozyten,'), txt(216, yr - 2, 'Thrombozyten', 'start', 15),
     lab(200, 310, 216, 305, 'Erythrozyten'), txt(216, 323, '(Hämatokrit', 'start', 14), txt(216, 341, '≈ 45 %)', 'start', 14)]
save('c-zentrifuge-blut', 360, 400, b)

# c-hydrathuelle: hydration shells around Na+ and Cl-
def c_water(ox, oy, hdir):
    """Small water molecule with O at (ox, oy); hdir = direction (degrees) of the bisector towards the H atoms."""
    out = []; hs = []
    for d in (-52, 52):
        a = math.radians(hdir + d); hs.append((ox + 29 * math.cos(a), oy + 29 * math.sin(a)))
    out += [line(ox, oy, hx, hy, INK, 2.5) for hx, hy in hs]
    out += [ring(hx, hy, 7.5, INK, 1.8, '#fff') for hx, hy in hs]
    out.append(ring(ox, oy, 13, INK, 2, '#ff8787'))
    return ''.join(out), hs
b = [txt(170, 32, 'um ein Kation', 'middle', 15, True), txt(470, 32, 'um ein Anion', 'middle', 15, True)]
cx, cy = 170, 164
for k in range(6):
    th = -90 + k * 60; a = math.radians(th)
    m, hs = c_water(cx + 64 * math.cos(a), cy + 64 * math.sin(a), th)
    b.append(m)
    if k == 1: b += [txt(cx + 64 * math.cos(a) - 6, cy + 64 * math.sin(a) - 18, 'δ−', 'end', 14, True, c_RED), txt(hs[1][0] + 12, hs[1][1] + 4, 'δ+', 'start', 14, True, c_BLU)]
b += [ring(cx, cy, 20, INK, 2.5, '#a5d8ff'), txt(cx, cy + 6, 'Na⁺', 'middle', 15, True), txt(cx, 284, 'O-Seite (δ−) zeigt zum Na⁺', 'middle', 14)]
cx = 470
for k in range(6):
    th = -90 + k * 60; a = math.radians(th)
    ox, oy = cx + 90 * math.cos(a), cy + 90 * math.sin(a)
    # one O-H bond points straight at the ion: bisector turned by 52 degrees from the inward direction
    m, hs = c_water(ox, oy, th + 180 + 52)
    b.append(m)
    if k == 0: b += [txt(ox + 16, oy - 8, 'δ−', 'start', 14, True, c_RED), txt(hs[0][0] - 12, hs[0][1] + 6, 'δ+', 'end', 14, True, c_BLU)]
b += [ring(cx, cy, 30, INK, 2.5, '#b2f2bb'), txt(cx, cy + 6, 'Cl⁻', 'middle', 16, True), txt(cx, 284, 'H-Seite (δ+) zeigt zum Cl⁻', 'middle', 14)]
b += [ring(250, 306, 8, INK, 1.5, '#ff8787'), txt(262, 311, 'O', 'start', 13), ring(310, 306, 6, INK, 1.5, '#fff'), txt(320, 311, 'H', 'start', 13)]
save('c-hydrathuelle', 640, 320, b)

# c-henry: doubling the partial pressure doubles the dissolved gas
b = []
for k, (name, ngas, nliq) in enumerate((('p', 6, 3), ('2 p', 12, 6))):
    x0 = 96 + k * 254; w = 150
    b += [rect(x0, 200, w, 70, '#a5d8ff', 'none', 0, 0),
          f'<path d="M{x0} 50 V270 H{x0 + w} V50" fill="none" stroke="{INK}" stroke-width="3"/>',
          rect(x0 + 3, 66, w - 6, 16, '#868e96', INK, 2, 3), line(x0 + w / 2, 30, x0 + w / 2, 66, INK, 5),
          dots(c_scatter(x0 + 8, 92, w - 16, 96, ngas, 2 + k), 5, c_ORA), dots(c_scatter(x0 + 10, 210, w - 20, 52, nliq, 11), 5, c_ORA),
          c_arr(x0 + 40, 214, x0 + 40, 186, c_BLU, 2, 8), c_arr(x0 + 110, 186, x0 + 110, 214, c_BLU, 2, 8),
          txt(x0 + w + 14, 145, name, 'start', 20, True), txt(x0 + w / 2, 294, f'{ngas} im Gas, {nliq} gelöst', 'middle', 14)]
b += [txt(86, 145, 'Gas', 'end', 13, False, '#495057'), txt(86, 240, 'Wasser', 'end', 13, False, '#495057'),
      ring(270, 320, 5, c_ORA, 0, c_ORA), txt(282, 325, 'Gasteilchen', 'start', 13)]
save('c-henry', 560, 336, b)

# c-mol-dreieck: mass, amount of substance and number of particles
NA = 'N<tspan dy="5" font-size="13">A</tspan>'
def c_box(x, y, w, h, main, sub, fill='#f3f0ff'):
    return rect(x, y, w, h, fill, INK, 2.2, 12) + txt(x + w / 2, y + h / 2 - 2, main, 'middle', 16, True) + txt(x + w / 2, y + h / 2 + 17, sub, 'middle', 13)
b = []
for x, main, sub in ((30, 'Masse m', 'in g'), (245, 'Stoffmenge n', 'in mol'), (460, 'Teilchenzahl N', 'ohne Einheit')):
    b.append(c_box(x, 50, 150, 60, main, sub))
for x1, top, bot in ((180, ': M', '· M'), (395, '· ' + NA, ': ' + NA)):
    b += [c_arr(x1 + 4, 66, x1 + 61, 66, INK, 2.5, 10), txt(x1 + 32, 54, top, 'middle', 16, True, c_BLU),
          c_arr(x1 + 61, 94, x1 + 4, 94, INK, 2.5, 10), txt(x1 + 32, 124, bot, 'middle', 16, True, c_ORA)]
b += [txt(320, 168, '18 g Wasser = 1 mol = 6 · 10²³ Moleküle', 'middle', 15, True),
      txt(320, 194, 'M(H₂O) = 18 g/mol;  ' + NA + '<tspan dy="-5" dx="5">= 6,022 · 10²³ /mol</tspan>', 'middle', 15)]
save('c-mol-dreieck', 640, 212, b)

# c-konzentrationsangaben: conversion chain between concentration units
b = []
xs = (20, 180, 340, 500); names = ('% (m/V)', 'g/l', 'mol/l', 'mmol/l'); c_ex = ('5 %', '50 g/l', '0,28 mol/l', '280 mmol/l')
for x, n, e in zip(xs, names, c_ex): b += [box(x, 40, 92, 50, n, '#f3f0ff', 15), txt(x + 46, 112, e, 'middle', 14, True, c_ORA)]
for x, lb in zip(xs[:3], ('· 10', ': M', '· 1000')): b += [c_arr(x + 96, 72, x + 156, 72, INK, 2.5, 10), txt(x + 126, 62, lb, 'middle', 14, True, c_BLU)]
b += [c_arr(226, 122, 226, 166, INK, 2.5, 10), txt(236, 150, '· 100', 'start', 15, True, c_BLU), box(180, 170, 92, 50, 'mg/dl', '#f3f0ff', 15),
      txt(284, 202, '5000 mg/dl', 'start', 14, True, c_ORA),
      txt(24, 256, 'Beispiel in orange: Glucose, M = 180 g/mol', 'start', 14, False, '#495057')]
save('c-konzentrationsangaben', 640, 276, b)

# c-erythrozyten-tonizitaet: red blood cells in hypotonic, isotonic and hypertonic solution
CELL, RIM = '#ff8787', '#c92a2a'
b = []
for k, (name, res, val) in enumerate((('hypoton', 'schwillt (Hämolyse)', 'außen &lt; 300 mosmol/l'), ('isoton', 'unverändert', 'außen ≈ 300 mosmol/l'), ('hyperton', 'schrumpft', 'außen &gt; 300 mosmol/l'))):
    cx, cy = 110 + k * 210, 120
    b.append(txt(cx, 34, name, 'middle', 16, True))
    if k == 0:
        b.append(ring(cx, cy, 44, RIM, 2.5, CELL))
        for a in (0, 90, 180, 270):
            ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
            b.append(c_arr(cx + ux * 74, cy + uy * 74, cx + ux * 50, cy + uy * 50, c_BLU, 3, 10))
    elif k == 1:
        b.append(f'<path d="M{cx - 54} {cy} C{cx - 54} {cy - 28} {cx - 28} {cy - 26} {cx} {cy - 16} C{cx + 28} {cy - 26} {cx + 54} {cy - 28} {cx + 54} {cy} '
                 f'C{cx + 54} {cy + 28} {cx + 28} {cy + 26} {cx} {cy + 16} C{cx - 28} {cy + 26} {cx - 54} {cy + 28} {cx - 54} {cy} Z" fill="{CELL}" stroke="{RIM}" stroke-width="2.5"/>')
        b += [c_arr(cx - 18, cy - 62, cx - 18, cy - 34, c_BLU, 3, 10), c_arr(cx + 18, cy - 34, cx + 18, cy - 62, c_BLU, 3, 10),
              c_arr(cx - 18, cy + 62, cx - 18, cy + 34, c_BLU, 3, 10), c_arr(cx + 18, cy + 34, cx + 18, cy + 62, c_BLU, 3, 10)]
    else:
        pts = []
        for j in range(28):
            a = math.radians(j * 360 / 28); r = 30 if j % 2 else 38
            pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
        b.append(f'<polygon points="{" ".join(pts)}" fill="{CELL}" stroke="{RIM}" stroke-width="2.2" stroke-linejoin="round"/>')
        for a in (0, 90, 180, 270):
            ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
            b.append(c_arr(cx + ux * 44, cy + uy * 44, cx + ux * 70, cy + uy * 70, c_BLU, 3, 10))
    b += [txt(cx, 214, res, 'middle', 14, True), txt(cx, 236, val, 'middle', 13, False, '#495057')]
b += [line(540, 256, 566, 256, c_BLU, 3), txt(574, 261, 'Wasser', 'start', 13)]
save('c-erythrozyten-tonizitaet', 640, 270, b)

# c-osmotischer-druck: U-tube with a semipermeable membrane
b = [f'<path d="M100 170 V310 H240 V260 H150 V170 Z" fill="#d0ebff"/>',
     f'<path d="M240 260 V310 H380 V110 H330 V260 Z" fill="#a5d8ff"/>',
     dots(c_scatter(334, 118, 42, 136, 10, 1) + c_scatter(246, 266, 128, 40, 8, 5), 4, PUR),
     f'<path d="M100 50 V310 H380 V50 M150 50 V260 H330 V50" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
     line(240, 258, 240, 312, INK, 3, '5 4'),
     c_arr(214, 285, 266, 285, c_BLU, 2.5, 9), txt(214, 279, 'H₂O', 'end', 14, True, c_BLU),
     txt(125, 40, 'Wasser', 'middle', 15, True), txt(355, 40, 'Lösung', 'middle', 15, True),
     line(150, 170, 420, 170, c_GRY, 1.5, '4 4'), line(380, 110, 420, 110, c_GRY, 1.5, '4 4'),
     c_arr(410, 140, 410, 112, INK, 2, 8), c_arr(410, 140, 410, 168, INK, 2, 8), txt(420, 145, 'Δh', 'start', 16, True),
     lab(240, 312, 260, 340, 'halbdurchlässige Membran')]
b += [ring(176, 120, 4, PUR, 0, PUR), txt(186, 125, 'gelöste Teilchen', 'start', 13)]
save('c-osmotischer-druck', 480, 360, b)

# c-mischungskreuz: mixing cross for 40 % and 5 % to 10 %
b = [line(150, 92, 370, 208, INK, 2.5), line(150, 208, 370, 92, INK, 2.5),
     rect(60, 64, 96, 44, '#ffe8cc', c_ORA, 2.2, 10), txt(108, 93, '40 %', 'middle', 18, True),
     rect(60, 192, 96, 44, '#d0ebff', c_BLU, 2.2, 10), txt(108, 221, '5 %', 'middle', 18, True),
     rect(214, 128, 92, 44, '#fff', INK, 2.2, 10), txt(260, 157, '10 %', 'middle', 18, True), txt(260, 192, 'Ziel', 'middle', 13, False, '#495057'),
     txt(380, 92, '5 Teile', 'start', 18, True, c_ORA), txt(380, 112, '10 − 5', 'start', 14, False, '#495057'),
     txt(380, 220, '30 Teile', 'start', 18, True, c_BLU), txt(380, 240, '40 − 10', 'start', 14, False, '#495057'),
     txt(260, 282, 'Verhältnis 40 % : 5 % = 5 : 30 = 1 : 6', 'middle', 15, True)]
save('c-mischungskreuz', 520, 300, b)

# Chemie, react
# ---------------------------------------------------------------- Chemistry figures, group react (CR1–CR5)
c_r_RED, c_r_BLU, c_r_GRN, c_r_ORA, c_r_GRY, c_r_LGR = '#e03131', '#1c7ed6', '#0ca678', '#f76707', '#868e96', '#ced4da'
def c_r_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w, dash)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def c_r_darr(x1, y1, x2, y2, col=INK, w=2.5, head=9):
    """Double-headed arrow."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return c_r_arr(mx, my, x1, y1, col, w, head) + c_r_arr(mx, my, x2, y2, col, w, head)
def c_r_sub(base, sub, rest='', fs=11):
    """Text with a lowered index, e.g. c_r_sub('E', 'A', ' = 40') for E with index A."""
    return f'{base}<tspan font-size="{fs}" dy="4">{sub}</tspan>' + (f'<tspan dy="-4"{" dx=\"5\"" if rest[0] == " " else ""}>{rest.strip().replace(" ", chr(160))}{chr(160) if rest[-1] == " " else ""}</tspan>' if rest else '')
def c_r_box(x, y, w, h, lines, fill='#f3f0ff', stroke=INK, sizes=(15, 14), step=20):
    """Rounded box with one or more centred text lines (first line bold)."""
    out = [rect(x, y, w, h, fill, stroke, 2.2, 12)]
    n = len(lines)
    y0 = y + h / 2 - (n - 1) * step / 2 + 5
    for k, s in enumerate(lines):
        out.append(txt(x + w / 2, y0 + k * step, s, 'middle', sizes[min(k, len(sizes) - 1)], k == 0))
    return ''.join(out)
def c_r_ball(x, y, el):
    """Ball model atom: O red, H white, N blue, Cl green."""
    r, f = {'O': (19, '#ff8787'), 'H': (12, '#f8f9fa'), 'N': (18, '#74c0fc'), 'Cl': (20, '#8ce99a')}[el]
    return ring(x, y, r, INK, 2, f) + txt(x, y + (6 if r > 15 else 5), el, 'middle', 15 if r > 15 else 13, True)
def c_r_water(cx, cy, rot=0):
    """Bent water molecule (104,5°), O at (cx, cy), H pointing down, turned by rot degrees."""
    out = []
    for s in (-1, 1):
        a = math.radians(90 + rot + s * 52.25)
        hx, hy = cx + 36 * math.cos(a), cy + 36 * math.sin(a)
        out.append(line(cx, cy, hx, hy, INK, 3)); out.append(c_r_ball(hx, hy, 'H'))
    return out[0] + out[2] + out[1] + out[3] + c_r_ball(cx, cy, 'O')
def c_r_di(cx, cy, el, rot=0):
    """Diatomic molecule H2 or O2 as two touching balls."""
    d = 11 if el == 'H' else 17
    a = math.radians(rot); dx, dy = d * math.cos(a), d * math.sin(a)
    return c_r_ball(cx - dx, cy - dy, el) + c_r_ball(cx + dx, cy + dy, el)

# c-koeffizient-index: 2 H2O (two water molecules) against H2O2 (one hydrogen peroxide molecule)
b = [line(320, 20, 320, 220, c_r_LGR, 2),
     f'<text x="160" y="56" text-anchor="middle" font-size="32" font-weight="800"><tspan fill="{c_r_BLU}">2</tspan> H₂O</text>',
     f'<text x="480" y="56" text-anchor="middle" font-size="32" font-weight="800">H₂O<tspan fill="{c_r_ORA}">₂</tspan></text>',
     c_r_water(105, 108), c_r_water(215, 108),
     txt(160, 196, '2 Moleküle Wasser', 'middle', 15, True), txt(160, 216, '4 H, 2 O', 'middle', 14)]
o1, o2 = (453, 118), (507, 118)
h1, h2 = (o1[0] - 24, o1[1] - 28), (o2[0] + 24, o2[1] + 28)
b += [line(*o1, *o2, INK, 3), line(*o1, *h1, INK, 3), line(*o2, *h2, INK, 3), c_r_ball(*h1, 'H'), c_r_ball(*h2, 'H'), c_r_ball(*o1, 'O'), c_r_ball(*o2, 'O'),
      txt(480, 196, '1 Molekül Wasserstoffperoxid', 'middle', 15, True), txt(480, 216, '2 H, 2 O', 'middle', 14),
      rect(40, 240, 16, 16, c_r_BLU, c_r_BLU, 1, 3), txt(66, 253, 'Koeffizient = Zahl der Teilchen (darf man ändern)', 'start', 14),
      rect(40, 268, 16, 16, c_r_ORA, c_r_ORA, 1, 3), txt(66, 281, 'Index = Teil der Formel (nie ändern)', 'start', 14)]
save('c-koeffizient-index', 640, 300, b)

# c-redox-schritte: flow chart of the five steps for balancing redox equations, split acid/alkaline at step 3
b = [c_r_box(60, 16, 520, 50, ['1. Oxidationszahlen: Wer gibt, wer nimmt Elektronen?']), c_r_arr(320, 66, 320, 96, INK, 2.5),
     c_r_box(60, 96, 520, 50, ['2. Elektronen über das kgV angleichen']),
     c_r_arr(250, 146, 175, 186, INK, 2.5), c_r_arr(390, 146, 465, 186, INK, 2.5),
     c_r_box(20, 186, 290, 92, ['3. sauer: Ladung mit H⁺', 'Beispiel, fertig:', 'H₂O₂ + 2 H⁺ + 2 e⁻ → 2 H₂O'], '#ffe3e3', c_r_RED, step=24),
     c_r_box(330, 186, 290, 92, ['3. alkalisch: Ladung mit OH⁻', 'Beispiel, fertig:', 'H₂O₂ + 2 e⁻ → 2 OH⁻'], '#d0ebff', c_r_BLU, step=24),
     c_r_arr(175, 278, 250, 318, INK, 2.5), c_r_arr(465, 278, 390, 318, INK, 2.5),
     c_r_box(60, 318, 520, 50, ['4. O und H mit H₂O ausgleichen']), c_r_arr(320, 368, 320, 398, INK, 2.5),
     c_r_box(60, 398, 520, 50, ['5. Probe: Atome und Ladung'], '#d3f9d8', c_r_GRN)]
save('c-redox-schritte', 640, 460, b)

# c-stoechiometrie-weg: mass -> amount -> ratio of coefficients -> amount -> mass or gas volume, never mass to mass directly
b = [c_r_box(20, 30, 170, 60, ['Masse m(A)', 'in g'], '#fff3bf'),
     c_r_box(20, 200, 170, 60, ['Stoffmenge n(A)', 'in mol']),
     c_r_arr(105, 90, 105, 198, INK, 2.8), txt(115, 150, ': M(A)', 'start', 15, True),
     c_r_box(470, 200, 190, 60, ['Stoffmenge n(B)', 'in mol']),
     c_r_arr(190, 230, 468, 230, INK, 4, 14),
     txt(330, 218, '· Koeffizient B : Koeffizient A', 'middle', 14, True), txt(330, 252, 'aus der Gleichung', 'middle', 14),
     c_r_box(400, 30, 120, 60, ['Masse m(B)', 'in g'], '#fff3bf'),
     c_r_box(540, 30, 130, 60, ['Gasvolumen', 'V(B) in l'], '#e7f5ff'),
     c_r_arr(480, 200, 470, 92, INK, 2.8), txt(466, 150, '· M(B)', 'end', 15, True),
     c_r_arr(620, 200, 610, 92, INK, 2.8), txt(545, 150, '· 22,4 l/mol', 'middle', 14, True),
     txt(545, 170, '(0 °C, 1013 hPa)', 'middle', 13),
     c_r_arr(192, 60, 396, 60, c_r_RED, 2.5, 10, '8 6'),
     line(282, 48, 306, 72, c_r_RED, 4), line(306, 48, 282, 72, c_r_RED, 4), txt(294, 38, 'nie direkt!', 'middle', 15, True, c_r_RED)]
save('c-stoechiometrie-weg', 680, 300, b)

# c-begrenzender-stoff: 6 H2 + 2 O2 -> 4 H2O + 2 H2 left over (O2 limits)
b = [rect(15, 40, 240, 210, '#f8f9fa', c_r_LGR, 2, 12), txt(135, 30, 'vorher', 'middle', 15, True),
     rect(410, 40, 255, 210, '#f8f9fa', c_r_LGR, 2, 12), txt(537, 30, 'nachher', 'middle', 15, True)]
for (x, y, r) in ((60, 80, 0), (130, 75, 30), (205, 85, -20), (55, 170, 60), (140, 215, 10), (215, 200, -40)):
    b.append(c_r_di(x, y, 'H', r))
for (x, y, r) in ((110, 140, 15), (200, 145, -30)):
    b.append(c_r_di(x, y, 'O', r))
for (x, y) in ((455, 88), (545, 80), (455, 175), (545, 170)):
    b.append(c_r_water(x, y))
b += [ring(627, 105, 27, c_r_ORA, 3, 'none', '6 4'), c_r_di(627, 105, 'H', 90), ring(627, 195, 27, c_r_ORA, 3, 'none', '6 4'), c_r_di(627, 195, 'H', 70),
      txt(620, 274, 'Überschuss', 'middle', 14, True, c_r_ORA), line(627, 222, 627, 258, c_r_ORA, 1.5),
      c_r_arr(266, 150, 398, 150, INK, 4, 14), txt(332, 132, '2 H₂ + O₂ → 2 H₂O', 'middle', 14, True),
      txt(135, 274, 'O₂: begrenzend', 'middle', 14, True, c_r_RED), txt(135, 294, '6 H₂, 2 O₂', 'middle', 13),
      txt(500, 294, '4 H₂O, 2 H₂', 'middle', 13)]
save('c-begrenzender-stoff', 680, 300, b)

# c-bindungsenthalpie: H2 + Cl2 -> 2 HCl, energy up to break the bonds (+679 kJ), down when forming (-864 kJ), dH = -185 kJ
E = lambda e: 300 - e * 0.33
b = [c_r_arr(50, 400, 50, 30, INK, 2.5), f'<text x="34" y="215" text-anchor="middle" font-size="15" font-weight="800" transform="rotate(-90 34 215)">Energie</text>',
     line(80, E(0), 210, E(0), INK, 4), txt(145, E(0) + 26, 'H₂ + Cl₂', 'middle', 16, True),
     line(190, E(679), 420, E(679), INK, 4), txt(305, E(679) - 12, '2 H + 2 Cl (Atome)', 'middle', 15, True),
     line(390, E(-185), 520, E(-185), INK, 4), txt(455, E(-185) + 26, '2 HCl', 'middle', 16, True),
     line(210, E(0), 560, E(0), c_r_GRY, 1.5, '6 5'),
     c_r_arr(200, E(0), 200, E(679) + 2, c_r_RED, 3.5, 14), txt(212, E(420), 'Bindungen lösen:', 'start', 14, True, c_r_RED),
     txt(212, E(420) + 20, '+436 + 243 = +679 kJ', 'start', 14, False, c_r_RED),
     c_r_arr(410, E(679), 410, E(-185) - 2, c_r_GRN, 3.5, 14), txt(400, E(220), 'Bindungen bilden:', 'end', 14, True, c_r_GRN),
     txt(400, E(220) + 20, '−2 · 432 = −864 kJ', 'end', 14, False, c_r_GRN),
     c_r_arr(540, E(0), 540, E(-185) - 2, c_r_BLU, 3.5, 12), txt(550, E(-92) - 4, 'ΔH =', 'start', 15, True, c_r_BLU),
     txt(550, E(-92) + 16, '−185 kJ', 'start', 15, True, c_r_BLU)]
save('c-bindungsenthalpie', 640, 420, b)

# c-hess-kreis: C + O2 -> CO2 directly (-394 kJ/mol) or via CO (-111, then -283 kJ/mol)
E = lambda e: 70 + -e * 0.66
b = [c_r_arr(50, 370, 50, 30, INK, 2.5), f'<text x="34" y="200" text-anchor="middle" font-size="15" font-weight="800" transform="rotate(-90 34 200)">Enthalpie</text>',
     line(90, E(0), 500, E(0), INK, 4), txt(100, E(0) - 12, 'C + O₂', 'start', 16, True),
     line(360, E(-111), 500, E(-111), INK, 4), txt(510, E(-111) + 6, 'CO + ½ O₂', 'start', 16, True),
     line(90, E(-394), 500, E(-394), INK, 4), txt(100, E(-394) + 26, 'CO₂', 'start', 16, True),
     c_r_arr(180, E(0), 180, E(-394) - 2, c_r_BLU, 4, 14), txt(194, E(-197) + 5, '−394 kJ/mol', 'start', 15, True, c_r_BLU),
     txt(194, E(-197) + 25, 'direkt', 'start', 14, False, c_r_BLU),
     c_r_arr(430, E(0), 430, E(-111) - 2, c_r_ORA, 4, 14), txt(418, E(-55) + 5, '−111 kJ/mol', 'end', 15, True, c_r_ORA),
     c_r_arr(430, E(-111), 430, E(-394) - 2, c_r_ORA, 4, 14), txt(418, E(-252) + 5, '−283 kJ/mol', 'end', 15, True, c_r_ORA),
     txt(320, 380, '−111 + (−283) = −394', 'middle', 15, True)]
save('c-hess-kreis', 640, 400, b)

# c-gibbs-vier-faelle: 2 x 2 grid of the signs of dH and dS and when a process is spontaneous
b = [txt(245, 40, 'ΔS &gt; 0', 'middle', 16, True), txt(475, 40, 'ΔS &lt; 0', 'middle', 16, True),
     txt(70, 125, 'ΔH &lt; 0', 'middle', 16, True), txt(70, 255, 'ΔH &gt; 0', 'middle', 16, True)]
cells = ((130, 60, '#d3f9d8', c_r_GRN, 'immer freiwillig', 'z. B. Verbrennung'),
         (360, 60, '#fff3bf', '#e67700', 'nur bei tiefer T', 'z. B. Wasser gefriert'),
         (130, 190, '#fff3bf', '#e67700', 'nur bei hoher T', 'z. B. Eis schmilzt'),
         (360, 190, '#ffe3e3', c_r_RED, 'nie freiwillig', 'z. B. Photosynthese'))
for x, y, f, s, t1, t2 in cells:
    b += [rect(x, y, 225, 125, f, s, 2.5, 12), txt(x + 112, y + 58, t1, 'middle', 17, True), txt(x + 112, y + 84, t2, 'middle', 14)]
b += [txt(472, y + 102, '(ohne Licht)', 'middle', 14),
      txt(300, 358, 'ΔG = ΔH − T · ΔS', 'middle', 17, True), txt(300, 390, 'Grenze: T = ΔH : ΔS', 'middle', 15)]
save('c-gibbs-vier-faelle', 600, 420, b)

# c-gleichgewicht-einstellung: forward rate falls, reverse rate rises until both are equal and constant
X = lambda t: 90 + t * 5.0; V = lambda v: 320 - v * 240
tG, v0, ve = 50, 1.0, 0.42
fw = [(X(t), V(ve + (v0 - ve) * (1 - t / tG) ** 2)) for t in range(0, tG + 1)]
rv = [(X(t), V(ve * (1 - (1 - t / tG) ** 2))) for t in range(0, tG + 1)]
b = [axes(90, 320, 600, 50, 'Zeit', 'Geschwindigkeit', 40),
     curve(fw + [(X(tG), V(ve) - 2.5), (X(100), V(ve) - 2.5)], c_r_BLU), curve(rv + [(X(tG), V(ve) + 2.5), (X(100), V(ve) + 2.5)], c_r_RED),
     line(X(tG), 66, X(tG), 320, c_r_GRY, 1.8, '6 5'), txt(X(tG), 54, 'Gleichgewicht: gleich schnell', 'middle', 14, True),
     txt(X(6), V(1.0) + 4, 'Hinreaktion', 'start', 15, True, c_r_BLU), txt(X(19), V(0.16), 'Rückreaktion', 'start', 15, True, c_r_RED),
     txt(X(25), 308, 'Einstellung', 'middle', 14), txt(X(76), 290, 'dynamisches', 'middle', 14), txt(X(76), 308, 'Gleichgewicht', 'middle', 14),
     txt(X(76), V(ve) - 16, 'beide gleich, nicht null', 'middle', 13)]
save('c-gleichgewicht-einstellung', 640, 380, b)

# c-le-chatelier: ammonia synthesis, what shifts the equilibrium to which side
b = [txt(330, 178, 'N₂ + 3 H₂ ⇌ 2 NH₃', 'middle', 24, True), txt(330, 246, 'ΔH &lt; 0 (exotherm)', 'middle', 15),
     f'<path d="M214 188 v6 h120 v-6 M372 188 v6 h76 v-6" fill="none" stroke="{INK}" stroke-width="1.8"/>',
     txt(274, 216, '4 Gasteilchen', 'middle', 15, True), txt(410, 216, '2 Gasteilchen', 'middle', 15, True)]
corners = ((20, 20, 'Druck ↑', 1, c_r_GRN, 'nach rechts'), (440, 20, 'NH₃ entfernen', 1, c_r_GRN, 'nach rechts'),
           (20, 264, 'Temperatur ↑', -1, c_r_RED, 'nach links, K sinkt'), (440, 264, 'Katalysator', 0, c_r_GRY, 'nur schneller'))
for x, y, t, d, col, note in corners:
    b += [rect(x, y, 200, 96, '#f8f9fa', col, 2.5, 12), txt(x + 100, y + 28, t, 'middle', 16, True)]
    if d: b.append(c_r_arr(x + 100 - 34 * d, y + 50, x + 100 + 34 * d, y + 50, col, 4, 13))
    else: b.append(txt(x + 100, y + 59, '=', 'middle', 26, True, col))
    b.append(txt(x + 100, y + 82, note, 'middle', 14, True, col))
save('c-le-chatelier', 660, 380, b)

def c_r_path(keys, X, Y, n=30):
    """Smooth energy profile through (x, E) key points: flat tangents at each key point (cosine steps)."""
    pts = []
    for (xa, ea), (xb, eb) in zip(keys, keys[1:]):
        for k in range(n + (1 if (xb, eb) == keys[-1] else 0)):
            t = k / n
            pts.append((X(xa + (xb - xa) * t), Y(ea + (eb - ea) * (1 - math.cos(math.pi * t)) / 2)))
    return pts

# c-energiediagramm-ablesen: reading E_A(forward) = 40, E_A(reverse) = 90 and dH = -50 off an energy diagram
X = lambda x: x; Y = lambda e: 360 - e * 2.1
b = [axes(100, 360, 600, 50, 'Reaktionsverlauf', 'Energie in kJ/mol', 54)]
for e in range(0, 141, 20): b += [line(96, Y(e), 104, Y(e), INK, 1.6), txt(90, Y(e) + 5, str(e), 'end', 13)]
prof = c_r_path([(110, 80), (220, 80), (330, 120), (440, 30), (600, 30)], X, Y)
b += [line(160, Y(120), 330, Y(120), c_r_GRY, 1.5, '6 5'), line(330, Y(120), 500, Y(120), c_r_GRY, 1.5, '6 5'),
      line(220, Y(80), 610, Y(80), c_r_GRY, 1.5, '6 5'),
      curve(prof, PUR),
      txt(150, Y(80) + 24, 'Edukte 80', 'middle', 14, True), txt(530, Y(30) + 24, 'Produkte 30', 'middle', 14, True),
      txt(338, Y(120) - 12, 'Übergangszustand 120', 'start', 14, True),
      c_r_darr(180, Y(80), 180, Y(120), c_r_BLU, 3), txt(180, Y(120) - 12, c_r_sub('E', 'A', '(hin) = 40'), 'middle', 15, True, c_r_BLU),
      c_r_darr(470, Y(30), 470, Y(120), c_r_ORA, 3), txt(480, Y(98), c_r_sub('E', 'A', '(rück) = 90'), 'start', 15, True, c_r_ORA),
      c_r_darr(590, Y(80), 590, Y(30), c_r_GRN, 3), txt(580, Y(55) + 5, 'ΔH = −50', 'end', 15, True, c_r_GRN)]
save('c-energiediagramm-ablesen', 640, 420, b)

# c-energieverteilung: Maxwell-Boltzmann energy distribution at T1 and T2 > T1, share above E_A shaded
f = lambda e, T: 2 * math.sqrt(e / math.pi) * T ** -1.5 * math.exp(-e / T)
X = lambda e: 90 + e * 72; Y = lambda v: 320 - v * 500
EA = 3.5
def c_r_tail(T, col, op):
    pts = [(X(EA + k * 0.05), Y(f(EA + k * 0.05, T))) for k in range(0, 61)]
    return f'<polygon points="{X(EA)},{Y(0)} {" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)} {X(EA + 3)},{Y(0)}" fill="{col}" fill-opacity="{op}"/>'
b = ['<defs><pattern id="c_r_hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     f'<line x1="0" y1="0" x2="0" y2="7" stroke="{c_r_BLU}" stroke-width="3"/></pattern></defs>',
     axes(90, 320, 610, 50, 'Energie der Teilchen', 'Anteil der Teilchen', 40),
     c_r_tail(1.3, c_r_RED, 0.45), c_r_tail(1.0, 'url(#c_r_hatch)', 1),
     curve([(X(k * 0.05), Y(f(k * 0.05, 1.0))) for k in range(0, 141)], c_r_BLU),
     curve([(X(k * 0.05), Y(f(k * 0.05, 1.3))) for k in range(0, 141)], c_r_RED),
     line(X(EA), 70, X(EA), 320, INK, 2, '7 5'), txt(X(EA), 60, c_r_sub('E', 'A', '', 12), 'middle', 17, True),
     txt(X(0.85), Y(0.5), c_r_sub('T', '1'), 'start', 17, True, c_r_BLU),
     txt(X(2.0), Y(0.3), c_r_sub('T', '2', ' &gt; T') + '<tspan font-size="11" dy="4">1</tspan>', 'start', 17, True, c_r_RED),
     txt(X(EA) + 14, 120, 'Anteil oberhalb von ' + c_r_sub('E', 'A', ':'), 'start', 14, True),
     rect(X(EA) + 14, 134, 16, 16, 'url(#c_r_hatch)', c_r_BLU, 1, 2), txt(X(EA) + 38, 147, c_r_sub('bei T', '1', ': klein'), 'start', 14),
     f'<rect x="{X(EA) + 14}" y="160" width="16" height="16" rx="2" fill="{c_r_RED}" fill-opacity="0.45" stroke="{c_r_RED}"/>',
     txt(X(EA) + 38, 173, c_r_sub('bei T', '2', ': etwa doppelt'), 'start', 14)]
save('c-energieverteilung', 640, 380, b)

# c-zwischenstufe: two-step reaction, intermediate in the valley, second (higher) peak rate-determining
X = lambda x: x; Y = lambda e: 350 - (e + 40) * 1.95
b = [axes(100, 350, 600, 50, 'Reaktionsverlauf', 'Energie in kJ/mol', 56)]
for e in range(-40, 101, 20): b += [line(96, Y(e), 104, Y(e), INK, 1.6), txt(90, Y(e) + 5, str(e).replace('-', '−'), 'end', 13)]
prof = c_r_path([(110, 0), (170, 0), (240, 60), (320, 20), (410, 100), (490, -30), (600, -30)], X, Y)
b += [line(140, Y(60), 240, Y(60), c_r_GRY, 1.5, '6 5'), line(320, Y(100), 410, Y(100), c_r_GRY, 1.5, '6 5'),
      line(170, Y(0), 610, Y(0), c_r_GRY, 1.5, '6 5'),
      curve(prof, PUR),
      txt(135, Y(0) + 24, 'Edukte', 'middle', 14, True), txt(545, Y(-30) - 8, 'Produkte', 'middle', 14, True),
      txt(240, Y(60) - 12, 'ÜZ 1', 'middle', 14, True), txt(410, Y(100) - 12, 'ÜZ 2', 'middle', 14, True),
      txt(320, Y(20) + 26, 'Zwischenstufe', 'middle', 14, True),
      c_r_darr(150, Y(0), 150, Y(60), '#495057', 3), txt(150, Y(60) - 12, c_r_sub('E', 'A', ' = 60'), 'middle', 14, True, '#495057'),
      c_r_darr(320, Y(20), 320, Y(100), c_r_RED, 3), txt(310, Y(100) - 12, c_r_sub('E', 'A', ' = 80'), 'end', 15, True, c_r_RED),
      txt(310, Y(100) + 8, 'geschwindigkeits-', 'end', 14, True, c_r_RED), txt(310, Y(100) + 26, 'bestimmend', 'end', 14, True, c_r_RED),
      c_r_darr(600, Y(0), 600, Y(-30), c_r_GRN, 3), txt(590, Y(-6) + 5, 'ΔH = −30', 'end', 15, True, c_r_GRN)]
save('c-zwischenstufe', 640, 400, b)

# c-rgt-regel: RGT rule with factor 2, rate doubles per 10 K (1, 2, 4, 8), not 6 by adding
X = lambda k: 170 + k * 110; Y = lambda v: 300 - v * 30
b = [axes(100, 300, 560, 50, 'Temperatur in °C', 'relative Geschwindigkeit', 50)]
for v in range(0, 9, 2): b += [line(96, Y(v), 104, Y(v), INK, 1.6), txt(90, Y(v) + 5, str(v), 'end', 13)]
b += [line(100, Y(6), 560, Y(6), c_r_GRY, 2, '7 5'), txt(110, Y(6) - 8, '6 (falsch: addiert)', 'start', 14, True, c_r_GRY)]
for k, (t, v) in enumerate(((20, 1), (30, 2), (40, 4), (50, 8))):
    b += [rect(X(k) - 28, Y(v), 56, 300 - Y(v), '#74c0fc', INK, 2, 2), txt(X(k), Y(v) - 10, str(v), 'middle', 16, True), txt(X(k), 322, str(t), 'middle', 14)]
    if k < 3:
        v2 = 2 * v; x1, y1, x2, y2 = X(k) + 16, Y(v) - 32, X(k + 1) - 34, Y(v2) - 10
        cx, cy = x1, y2
        mx, my = 0.25 * x1 + 0.5 * cx + 0.25 * x2, 0.25 * y1 + 0.5 * cy + 0.25 * y2
        b += [f'<path d="M{x1} {y1} Q{cx} {cy} {x2 - 8} {y2}" fill="none" stroke="{c_r_ORA}" stroke-width="2.5"/>',
              c_r_arr(x2 - 10, y2, x2, y2, c_r_ORA, 2.5, 10), txt((x1 + x2) / 2, y2 - 10, '· 2', 'middle', 15, True, c_r_ORA)]
save('c-rgt-regel', 600, 360, b)

# c-geschwindigkeitsgesetz: rate against concentration for order 0 (flat), 1 (line), 2 (parabola)
X = lambda c: 100 + c * 360; Y = lambda v: 320 - v * 250
b = [axes(100, 320, 490, 50, 'Konzentration c', 'Geschwindigkeit v', 50)]
for c, s_ in ((0, '0'), (0.5, '0,5'), (1, '1')): b += [line(X(c), 316, X(c), 324, INK, 1.6), txt(X(c), 342, s_, 'middle', 13)]
for v, s_ in ((0.25, '0,25'), (0.5, '0,5'), (1, '1')): b += [line(96, Y(v), 104, Y(v), INK, 1.6), txt(90, Y(v) + 5, s_, 'end', 13)]
b += [line(X(0.5), Y(0.25), X(0.5), 320, c_r_GRY, 1.3, '5 5'), line(100, Y(0.25), X(0.5), Y(0.25), c_r_GRY, 1.3, '5 5'),
      line(100, Y(1), X(1), Y(1), c_r_GRY, 1.3, '5 5'), line(X(1), Y(1), X(1), 320, c_r_GRY, 1.3, '5 5'),
      curve([(X(0), Y(0.5)), (X(1.05), Y(0.5))], '#495057'),
      curve([(X(0), Y(0)), (X(1.05), Y(1.05))], c_r_BLU),
      curve([(X(k / 50), Y((k / 50) ** 2)) for k in range(0, 53)], c_r_RED),
      dots([(X(0.5), Y(0.25)), (X(1), Y(1))], 6, c_r_RED),
      txt(X(1.07), Y(0.5) + 5, '0. Ordnung:', 'start', 14, True, '#495057'), txt(X(1.07), Y(0.5) + 23, 'v = k', 'start', 14, False, '#495057'),
      txt(X(0.42), Y(0.62), '1. Ordnung:', 'end', 14, True, c_r_BLU), txt(X(0.42), Y(0.62) + 18, 'v = k · c', 'end', 14, False, c_r_BLU),
      txt(X(1.07), Y(1.05) + 5, '2. Ordnung:', 'start', 14, True, c_r_RED), txt(X(1.07), Y(1.05) + 23, 'v = k · c²', 'start', 14, False, c_r_RED),
      txt(X(0.62), Y(0.13), 'c doppelt → v vierfach', 'start', 14, True, c_r_RED), txt(X(0.62), Y(0.13) + 18, '(0,25 → 1)', 'start', 14, False, c_r_RED)]
save('c-geschwindigkeitsgesetz', 600, 380, b)

# Chemie, redox
# ---------------------------------------------------------------- Chemistry figures, group redox (CO1–CO4)
# The c_r_ helpers are the same as in the react group (defined again so that this fragment runs on its own).
c_r_RED, c_r_BLU, c_r_GRN, c_r_ORA, c_r_GRY, c_r_LGR = '#e03131', '#1c7ed6', '#0ca678', '#f76707', '#868e96', '#ced4da'
def c_r_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w, dash)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def c_r_darr(x1, y1, x2, y2, col=INK, w=2.5, head=9):
    """Double-headed arrow."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return c_r_arr(mx, my, x1, y1, col, w, head) + c_r_arr(mx, my, x2, y2, col, w, head)
def c_r_box(x, y, w, h, lines, fill='#f3f0ff', stroke=INK, sizes=(15, 14), step=20):
    """Rounded box with one or more centred text lines (first line bold)."""
    out = [rect(x, y, w, h, fill, stroke, 2.2, 12)]
    n = len(lines)
    y0 = y + h / 2 - (n - 1) * step / 2 + 5
    for k, s in enumerate(lines):
        out.append(txt(x + w / 2, y0 + k * step, s, 'middle', sizes[min(k, len(sizes) - 1)], k == 0))
    return ''.join(out)
def c_r_qarr(x1, y1, cx, cy, x2, y2, col=INK, w=2.5):
    """Curved arrow (quadratic Bezier through control point (cx, cy)) with the head at (x2, y2)."""
    return (f'<path d="M{x1} {y1} Q{cx} {cy} {x2} {y2}" fill="none" stroke="{col}" stroke-width="{w}"/>'
            + c_r_arr(x2 - (x2 - cx) * 0.12, y2 - (y2 - cy) * 0.12, x2, y2, col, w, 11))

# c-redox-zink-kupfer: zinc strip in copper sulfate solution, zoom: Zn gives 2 e- to Cu2+
b = [f'<path d="M30 90 v200 a14 14 0 0 0 14 14 h192 a14 14 0 0 0 14 -14 v-200" fill="none" stroke="{INK}" stroke-width="3"/>',
     f'<path d="M32 140 h216 v150 a12 12 0 0 1 -12 12 h-192 a12 12 0 0 1 -12 -12z" fill="#a5d8ff"/>',
     rect(122, 50, 34, 220, '#adb5bd', INK, 2.5, 4), txt(139, 40, 'Zn', 'middle', 16, True)]
b += [dots([(158, y) for y in range(160, 266, 13)], 4.5, '#a0522d'), dots([(120, y) for y in range(166, 266, 15)], 4.5, '#a0522d'),
      txt(205, 230, 'Cu²⁺', 'middle', 15, True, c_r_BLU), txt(205, 250, '(blau)', 'middle', 13, False, c_r_BLU),
      txt(140, 330, 'Kupfer setzt sich ab', 'middle', 14)]
zx, zy, zr = 465, 140, 105
b += [line(158, 200, zx - zr * 0.8, zy - zr * 0.6, c_r_GRY, 1.5), line(158, 212, zx - zr * 0.8, zy + zr * 0.6, c_r_GRY, 1.5), ring(158, 206, 10, c_r_GRY, 1.5),
      '<defs><clipPath id="c_r_zoom"><circle cx="465" cy="140" r="105"/></clipPath></defs>',
      ring(zx, zy, zr, INK, 2.5, '#d0ebff'),
      f'<g clip-path="url(#c_r_zoom)"><rect x="300" y="0" width="112" height="300" fill="#dee2e6"/>']
for y in (50, 86, 122, 158, 194, 230): b.append(ring(392, y, 17, INK, 1.8, '#adb5bd'))
b += ['</g>', txt(392, 127, 'Zn', 'middle', 14, True),
      ring(430, 72, 17, INK, 1.8, '#d9480f'), txt(430, 77, 'Cu', 'middle', 13, True, '#fff'),
      ring(433, 140, 21, INK, 2, c_r_BLU), txt(433, 145, 'Cu²⁺', 'middle', 13, True, '#fff'),
      ring(480, 205, 17, INK, 1.8, '#e9ecef'), txt(480, 210, 'Zn²⁺', 'middle', 13, True),
      c_r_arr(410, 170, 460, 196, INK, 2.2, 9),
      c_r_qarr(404, 110, 440, 98, 446, 120, c_r_ORA, 2.8),
      txt(456, 108, '2 e⁻', 'start', 15, True, c_r_ORA), txt(500, 150, 'an der', 'middle', 13, False, INK), txt(500, 166, 'Oberfläche', 'middle', 13, False, INK),
      txt(300, 266, 'Zn: Reduktionsmittel', 'start', 14, True), txt(300, 286, 'Cu²⁺: Oxidationsmittel', 'start', 14, True),
      txt(300, 314, 'Oxidation: Zn → Zn²⁺ + 2 e⁻', 'start', 15, True, c_r_GRN),
      txt(300, 340, 'Reduktion: Cu²⁺ + 2 e⁻ → Cu', 'start', 15, True, c_r_RED)]
save('c-redox-zink-kupfer', 640, 360, b)

# c-redox-ausgleichen: Al gives 3 e-, Cu2+ takes 2 e-, multiply by 2 and 3 to 6 electrons each, sum equation
b = [txt(20, 30, 'Oxidation', 'start', 15, True, c_r_GRN), c_r_box(20, 40, 220, 50, ['Al → Al³⁺ + 3 e⁻'], '#d3f9d8', c_r_GRN, (16,)),
     c_r_arr(244, 65, 316, 65, INK, 2.8), txt(280, 55, '· 2', 'middle', 16, True),
     c_r_box(320, 40, 240, 50, ['2 Al → 2 Al³⁺ + 6 e⁻'], '#d3f9d8', c_r_GRN, (16,)),
     txt(280, 118, 'kgV(3, 2) = 6', 'middle', 15, True, PUR),
     txt(20, 138, 'Reduktion', 'start', 15, True, c_r_RED), c_r_box(20, 148, 220, 50, ['Cu²⁺ + 2 e⁻ → Cu'], '#ffe3e3', c_r_RED, (16,)),
     c_r_arr(244, 173, 316, 173, INK, 2.8), txt(280, 163, '· 3', 'middle', 16, True),
     c_r_box(320, 148, 240, 50, ['3 Cu²⁺ + 6 e⁻ → 3 Cu'], '#ffe3e3', c_r_RED, (16,)),
     f'<path d="M562 65 H590 V173 H562" fill="none" stroke="{INK}" stroke-width="2.5"/>',
     f'<path d="M590 119 H612 V240 H546" fill="none" stroke="{INK}" stroke-width="2.5"/>', c_r_arr(560, 240, 542, 240, INK, 2.5),
     c_r_box(120, 216, 420, 50, ['2 Al + 3 Cu²⁺ → 2 Al³⁺ + 3 Cu'], '#f8f9fa', INK, (17,)),
     txt(330, 296, '6 e⁻ kürzen sich  ·  Ladung: 3 · (+2) = 2 · (+3) = +6', 'middle', 14)]
save('c-redox-ausgleichen', 640, 320, b)

# c-oxzahl-buchfuehrung: bonding pairs assigned to the more electronegative atom: O -2 in water, -1 in peroxide
def c_r_pair(x1, y1, x2, y2):
    """Bonding electron pair as two dots across the middle of the bond."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    return dots([(mx - ux * 6, my - uy * 6), (mx + ux * 6, my + uy * 6)], 4.5, INK)
def c_r_oval(x1, y1, x2, y2, rx, ry):
    """Dashed red oval around the atom at (x1, y1) and the middle of its bond to (x2, y2)."""
    mx, my = x1 + (x2 - x1) * 0.185, y1 + (y2 - y1) * 0.185; ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{rx}" ry="{ry}" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})" fill="none" stroke="{c_r_RED}" stroke-width="2.2" stroke-dasharray="6 4"/>'
def c_r_at(x, y, el):
    return ring(x, y, 21 if el == 'O' else 14, INK, 2, '#ff8787' if el == 'O' else '#f8f9fa') + txt(x, y + 6 if el == 'O' else y + 5, el, 'middle', 16 if el == 'O' else 13, True)
O, H1, H2 = (160, 120), (95, 168), (225, 168)
b = [f'<ellipse cx="160" cy="138" rx="58" ry="38" fill="none" stroke="{c_r_RED}" stroke-width="2.2" stroke-dasharray="6 4"/>',
     c_r_pair(*O, *H1), c_r_pair(*O, *H2), c_r_at(*O, 'O'), c_r_at(*H1, 'H'), c_r_at(*H2, 'H'),
     txt(160, 82, '−2', 'middle', 17, True, c_r_RED), txt(H1[0], H1[1] + 40, '+1', 'middle', 17, True, c_r_BLU), txt(H2[0], H2[1] + 40, '+1', 'middle', 17, True, c_r_BLU),
     txt(160, 240, 'H₂O', 'middle', 17, True)]
O1, O2, Ha, Hb = (400, 135), (490, 135), (345, 180), (545, 180)
b += [c_r_oval(*O1, *Ha, 38, 28), c_r_oval(*O2, *Hb, 38, 28),
      c_r_pair(*O1, *Ha), c_r_pair(*O2, *Hb), dots([(437, 135), (453, 135)], 4.5, INK), line(445, 108, 445, 162, c_r_RED, 2, '4 4'),
      c_r_at(*O1, 'O'), c_r_at(*O2, 'O'), c_r_at(*Ha, 'H'), c_r_at(*Hb, 'H'),
      txt(O1[0], 90, '−1', 'middle', 17, True, c_r_RED), txt(O2[0], 90, '−1', 'middle', 17, True, c_r_RED),
      txt(Ha[0], Ha[1] + 40, '+1', 'middle', 17, True, c_r_BLU), txt(Hb[0], Hb[1] + 40, '+1', 'middle', 17, True, c_r_BLU),
      txt(445, 240, 'H₂O₂ (Peroxid)', 'middle', 17, True),
      f'<ellipse cx="38" cy="270" rx="16" ry="9" fill="none" stroke="{c_r_RED}" stroke-width="2.2" stroke-dasharray="5 3"/>',
      txt(62, 275, 'Paar geht an das elektronegativere Atom', 'start', 14), line(400, 262, 400, 280, c_r_RED, 2, '4 4'),
      txt(412, 275, 'gleiche Atome: teilen', 'start', 14)]
save('c-oxzahl-buchfuehrung', 640, 300, b)

# c-oxzahl-grenzen: oxidation number range of N (-3 … +5) and S (-2 … +6) with example species
Y = lambda n: 330 - (n + 3) * 30
def c_r_ozs(n): return ('+' if n > 0 else '−' if n < 0 else '') + str(abs(n))
b = [f'<text x="26" y="195" text-anchor="middle" font-size="15" font-weight="800" transform="rotate(-90 26 195)">Oxidationszahl</text>']
for ax, title, lo, hi, col, fill, species in (
        (120, 'Stickstoff (5. Hauptgruppe)', -3, 5, c_r_BLU, '#a5d8ff', {-3: 'NH₃, NH₄⁺', 0: 'N₂', 2: 'NO', 3: 'NO₂⁻', 4: 'NO₂', 5: 'NO₃⁻, HNO₃'}),
        (370, 'Schwefel (6. Hauptgruppe)', -2, 6, '#e67700', '#ffe066', {-2: 'H₂S', 0: 'S₈', 4: 'SO₂', 6: 'SO₄²⁻, H₂SO₄'})):
    b += [txt(ax + 50, 34, title, 'middle', 15, True), line(ax, Y(-3) + 8, ax, Y(6) - 8, INK, 2),
          rect(ax - 7, Y(hi), 14, Y(lo) - Y(hi), fill, col, 2, 4)]
    for n in range(-3, 7):
        end = n in (lo, hi)
        b += [line(ax - 12, Y(n), ax - 7, Y(n), INK, 1.6), txt(ax - 16, Y(n) + 5, c_r_ozs(n), 'end', 15 if end else 13, end, col if end else INK)]
    for n, s_ in species.items():
        b += [line(ax + 7, Y(n), ax + 20, Y(n), col, 2), txt(ax + 26, Y(n) + 5, s_, 'start', 15, True)]
b += [txt(320, 368, 'Obergrenze = Hauptgruppennummer, Untergrenze = Hauptgruppennummer − 8', 'middle', 14),
      c_r_arr(600, 260, 600, 90, c_r_GRN, 3.5, 13), txt(588, 120, 'oxidiert', 'end', 14, True, c_r_GRN),
      c_r_arr(620, 90, 620, 260, c_r_RED, 3.5, 13), txt(588, 240, 'reduziert', 'end', 14, True, c_r_RED)]
save('c-oxzahl-grenzen', 640, 380, b)

# c-elektrolyse: electrolysis of copper chloride solution, minus pole = cathode (Cu), plus pole = anode (Cl2)
b = [f'<path d="M140 140 v170 a14 14 0 0 0 14 14 h332 a14 14 0 0 0 14 -14 v-170" fill="none" stroke="{INK}" stroke-width="3"/>',
     f'<path d="M142 172 h356 v138 a12 12 0 0 1 -12 12 h-332 a12 12 0 0 1 -12 -12z" fill="#d0ebff"/>',
     rect(196, 96, 26, 200, '#495057', INK, 2, 3), rect(418, 96, 26, 200, '#495057', INK, 2, 3),
     rect(221, 180, 7, 116, '#c0592b', '#c0592b', 0, 2), txt(252, 296, 'Cu', 'middle', 14, True, '#a0522d'),
     f'<path d="M209 96 V50 H310 M330 50 H431 V96" fill="none" stroke="{INK}" stroke-width="2.5"/>',
     line(312, 38, 312, 62, INK, 6), line(328, 30, 328, 70, INK, 3),
     txt(300, 90, '−', 'middle', 22, True), txt(340, 90, '+', 'middle', 20, True),
     c_r_arr(280, 34, 230, 34, c_r_BLU, 2.5), txt(255, 26, 'e⁻', 'middle', 15, True, c_r_BLU),
     c_r_arr(410, 34, 360, 34, c_r_BLU, 2.5), txt(385, 26, 'e⁻', 'middle', 15, True, c_r_BLU),
     txt(188, 112, 'Minuspol', 'end', 14, True), txt(188, 130, '= Kathode', 'end', 14, True),
     txt(452, 112, 'Pluspol', 'start', 14, True), txt(452, 130, '= Anode', 'start', 14, True)]
for x, y in ((300, 215), (290, 275)):
    b += [c_r_arr(x - 22, y, x - 48, y, c_r_BLU, 2.2, 8), ring(x, y, 20, INK, 1.8, c_r_BLU), txt(x, y + 5, 'Cu²⁺', 'middle', 13, True, '#fff')]
for x, y in ((350, 200), (372, 245), (338, 270), (385, 292)):
    b += [c_r_arr(x + 18, y, x + 34, y, c_r_GRN, 2.2, 8), ring(x, y, 16, INK, 1.8, '#8ce99a'), txt(x, y + 5, 'Cl⁻', 'middle', 13, True)]
for x, y, r in ((410, 240, 5), (406, 214, 6), (411, 186, 5), (405, 160, 7)): b.append(ring(x, y, r, INK, 1.4, '#fff'))
b += [txt(400, 150, 'Cl₂', 'end', 14, True, c_r_GRN),
      txt(209, 352, 'Reduktion', 'middle', 14, True, c_r_RED), txt(209, 374, 'Cu²⁺ + 2 e⁻ → Cu', 'middle', 15, True, c_r_RED),
      txt(431, 352, 'Oxidation', 'middle', 14, True, c_r_GRN), txt(431, 374, '2 Cl⁻ → Cl₂ + 2 e⁻', 'middle', 15, True, c_r_GRN)]
save('c-elektrolyse', 640, 400, b)

# c-faraday-kette: chain I, t -> Q -> n(e-) -> n(Cu) -> m(Cu) with the numbers of CO3 Beispiel 4
xs = [14 + k * 138 for k in range(5)]
cont = (('I und t', '2 A, 1930 s'), ('Q', '3860 C'), ('n(e⁻)', '0,04 mol'), ('n(Cu)', '0,02 mol'), ('m(Cu)', '1,27 g'))
ops = (('Q = I · t', ''), (': F', '96 500 C/mol'), (': z', 'Cu²⁺: z = 2'), ('· M', '63,5 g/mol'))
b = []
for k, (a, v) in enumerate(cont):
    b.append(c_r_box(xs[k], 84, 100, 60, [a, v], '#d0ebff', c_r_BLU, (16, 14), 22))
for k, (o, v) in enumerate(ops):
    x1, x2 = xs[k] + 100, xs[k + 1]; mx = (x1 + x2) / 2
    b.append(c_r_arr(x1 + 2, 114, x2 - 2, 114, INK, 2.8))
    ya = (50 if v else 66) if k % 2 == 0 else 170
    b.append(txt(mx, ya, o, 'middle', 16, True))
    if v: b.append(txt(mx, ya + 20, v, 'middle', 15, False, INK))
b += [c_r_arr(640, 222, 40, 222, c_r_GRY, 2), txt(340, 214, 'rückwärts: Masse → Zeit', 'middle', 15, True, '#495057')]
save('c-faraday-kette', 680, 240, b)

# c-spannungsreihe: vertical scale of standard potentials, Cu2+ oxidises Zn, U = 1,10 V
Y = lambda e: 60 + (2 - e) * 85
b = [rect(150, Y(2), 440, Y(0) - Y(2), '#e7f5ff', '#e7f5ff', 0, 0), rect(150, Y(0), 440, Y(-3) - Y(0), '#fff4e6', '#fff4e6', 0, 0),
     txt(580, Y(1.75), 'edel', 'end', 16, True, c_r_BLU), txt(580, Y(-2.8), 'unedel', 'end', 16, True, '#e8590c'),
     c_r_arr(150, Y(-3) + 10, 150, Y(2) - 30, INK, 2.5), txt(150, 22, 'E° in V', 'middle', 16, True)]
for k in range(-6, 5):
    e = k / 2
    b.append(line(142 if k % 2 == 0 else 145, Y(e), 150, Y(e), INK, 1.6))
    if k % 2 == 0: b.append(txt(136, Y(e) + 5, ('+' if e > 0 else '−' if e < 0 else '') + str(abs(int(e))), 'end', 14))
b += [line(150, Y(0), 172, Y(0), INK, 2), line(360, Y(0), 590, Y(0), INK, 2, '7 5')]
for name, e in (('Mg²⁺/Mg', -2.37), ('Al³⁺/Al', -1.66), ('Zn²⁺/Zn', -0.76), ('Fe²⁺/Fe', -0.44), ('H⁺/H₂', 0.0), ('Cu²⁺/Cu', 0.34), ('Ag⁺/Ag', 0.80), ('Cl₂/Cl⁻', 1.36)):
    v = f'{e:+.2f}'.replace('.', ',').replace('-', '−') if e else '0 (Bezug)'
    b += [line(150, Y(e), 172, Y(e), INK, 3), txt(180, Y(e) + 5, name, 'start', 15, True), txt(350, Y(e) + 5, v, 'end', 15)]
b += [c_r_qarr(356, Y(0.34) + 2, 430, (Y(0.34) + Y(-0.76)) / 2, 358, Y(-0.76) - 4, c_r_RED, 2.5),
      txt(404, (Y(0.34) + Y(-0.76)) / 2 + 5, 'reagiert', 'start', 14, True, c_r_RED),
      line(470, Y(0.34), 500, Y(0.34), PUR, 1.5, '4 3'), line(470, Y(-0.76), 500, Y(-0.76), PUR, 1.5, '4 3'),
      c_r_darr(490, Y(0.34), 490, Y(-0.76), PUR, 2.5), txt(500, Y(-0.1) + 5, 'U =', 'start', 15, True, PUR), txt(500, Y(-0.1) + 25, '1,10 V', 'start', 15, True, PUR),
      f'<text x="32" y="{Y(-0.5)}" text-anchor="middle" font-size="15" font-weight="800" fill="{c_r_BLU}" transform="rotate(-90 32 {Y(-0.5)})">stärkeres Oxidationsmittel (links im Paar)</text>',
      c_r_arr(44, Y(-3) - 10, 44, Y(2) + 10, c_r_BLU, 2.5, 11),
      f'<text x="78" y="{Y(-0.5)}" text-anchor="middle" font-size="15" font-weight="800" fill="#e8590c" transform="rotate(-90 78 {Y(-0.5)})">stärkeres Reduktionsmittel (rechts im Paar)</text>',
      c_r_arr(90, Y(2) + 10, 90, Y(-3) - 10, '#e8590c', 2.5, 11)]
save('c-spannungsreihe', 600, 520, b)

# c-korrosion-kratzer: scratch down to the iron: zinc coating is the anode and protects, tin coating makes iron the anode
def c_r_sheet(cx, coat, coat_name):
    """Cross-section: iron base, coating with a V scratch at cx, water drop over the scratch."""
    return (f'<path d="M{cx - 150} 190 H{cx - 22} L{cx} 204 L{cx + 22} 190 H{cx + 150} V246 H{cx - 150}Z" fill="#adb5bd" stroke="{INK}" stroke-width="2"/>'
            + f'<path d="M{cx - 150} 172 H{cx - 34} L{cx - 22} 190 H{cx - 150}Z M{cx + 150} 172 H{cx + 34} L{cx + 22} 190 H{cx + 150}Z" fill="{coat}" stroke="{INK}" stroke-width="2"/>'
            + f'<path d="M{cx - 78} 172 Q{cx - 70} 104 {cx} 100 Q{cx + 70} 104 {cx + 78} 172 L{cx + 34} 172 L{cx + 22} 190 L{cx} 204 L{cx - 22} 190 L{cx - 34} 172Z" fill="#a5d8ff" fill-opacity="0.75" stroke="{c_r_BLU}" stroke-width="1.5"/>'
            + txt(cx - 92, 187, coat_name, 'middle', 15, True) + txt(cx + 92, 187, coat_name, 'middle', 15, True) + txt(cx - 100, 228, 'Eisen', 'middle', 14, True))
L, R = 170, 510
b = [txt(L, 28, 'verzinkt (Zn −0,76 V)', 'middle', 16, True), txt(R, 28, 'verzinnt (Sn −0,14 V)', 'middle', 16, True),
     txt(340, 62, 'Fe −0,44 V', 'middle', 16, True), line(340, 72, 340, 300, c_r_LGR, 1.5),
     c_r_sheet(L, '#c5d6e8', 'Zink'), c_r_sheet(R, '#e9ecef', 'Zinn'),
     # left: zinc dissolves at the scratch edge, electrons through the metal to the iron, O2 reduced there
     c_r_arr(L - 36, 168, L - 52, 128, c_r_GRN, 2.5, 9), txt(L - 58, 122, 'Zn²⁺', 'end', 14, True, c_r_GRN),
     c_r_arr(L - 60, 222, L - 8, 214, c_r_BLU, 2.5, 9), txt(L - 30, 240, 'e⁻', 'middle', 14, True, c_r_BLU),
     c_r_arr(L + 30, 130, L + 6, 194, c_r_RED, 2.2, 8), txt(L + 32, 126, 'O₂', 'start', 14, True, c_r_RED),
     txt(L, 270, 'Zn → Zn²⁺ + 2 e⁻ (Anode)', 'middle', 14, True, c_r_GRN), txt(L, 290, 'O₂ wird am Eisen reduziert', 'middle', 14, False, c_r_RED),
     txt(L, 314, '✓ Eisen geschützt', 'middle', 15, True, c_r_GRN),
     # right: iron dissolves in the scratch (rust), electrons to the tin, O2 reduced at the tin
     f'<ellipse cx="{R}" cy="197" rx="13" ry="6" fill="#a0522d"/>',
     c_r_arr(R - 4, 192, R - 22, 130, c_r_GRN, 2.5, 9), txt(R - 26, 124, 'Fe²⁺', 'end', 14, True, c_r_GRN),
     c_r_arr(R + 8, 214, R + 60, 200, c_r_BLU, 2.5, 9), txt(R + 34, 240, 'e⁻', 'middle', 14, True, c_r_BLU),
     c_r_arr(R + 66, 130, R + 52, 170, c_r_RED, 2.2, 8), txt(R + 68, 124, 'O₂', 'start', 14, True, c_r_RED),
     txt(R, 270, 'Fe → Fe²⁺ + 2 e⁻ (Anode)', 'middle', 14, True, c_r_GRN), txt(R, 290, 'O₂ wird am Zinn reduziert', 'middle', 14, False, c_r_RED),
     txt(R, 314, '✗ Eisen rostet', 'middle', 15, True, c_r_RED)]
save('c-korrosion-kratzer', 680, 320, b)

# c-konzentrationszelle: two Ag half-cells 0,001 and 0,1 mol/l, the dilute side is the anode, U = 0,118 V
b = [f'<path d="M122 100 V50 H296 M344 50 H518 V100" fill="none" stroke="{INK}" stroke-width="2.5"/>',
     ring(320, 50, 22, INK, 2.5, '#ffd43b'), txt(320, 56, 'V', 'middle', 16, True), txt(320, 92, '0,118 V', 'middle', 15, True),
     c_r_arr(180, 36, 260, 36, c_r_BLU, 2.5), txt(220, 28, 'e⁻', 'middle', 15, True, c_r_BLU),
     c_r_arr(380, 36, 460, 36, c_r_BLU, 2.5), txt(420, 28, 'e⁻', 'middle', 15, True, c_r_BLU)]
seed = [7]
def c_r_rnd():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] / 2147483648
for x0, sol, n, lab_, eq, note, ncol in ((80, '#f8f9fa', 6, '0,001 mol/l', 'Ag → Ag⁺ + e⁻', 'Konzentration steigt', c_r_GRN),
                                         (360, '#dee2e6', 40, '0,1 mol/l', 'Ag⁺ + e⁻ → Ag', 'Konzentration sinkt', c_r_RED)):
    b += [f'<path d="M{x0} 130 v120 a12 12 0 0 0 12 12 h176 a12 12 0 0 0 12 -12 v-120" fill="none" stroke="{INK}" stroke-width="3"/>',
          f'<path d="M{x0 + 2} 156 h196 v94 a10 10 0 0 1 -10 10 h-176 a10 10 0 0 1 -10 -10z" fill="{sol}"/>',
          dots([(x0 + 12 + c_r_rnd() * 176, 166 + c_r_rnd() * 86) for k in range(n)], 3.2, '#495057'),
          txt(x0 + 100, 286, 'Ag⁺: ' + lab_, 'middle', 14, True),
          txt(x0 + 100, 308, eq, 'middle', 15, True, ncol), txt(x0 + 100, 328, ('↑ ' if ncol == c_r_GRN else '↓ ') + note, 'middle', 14, False, ncol)]
b += [f'<path d="M250 215 V140 H390 V215" fill="none" stroke="#868e96" stroke-width="14" stroke-linejoin="round"/>', txt(320, 124, 'Salzbrücke', 'middle', 13),
      rect(110, 100, 24, 140, '#dee2e6', INK, 2, 3), rect(506, 100, 24, 140, '#dee2e6', INK, 2, 3),
      txt(142, 118, 'Anode (−)', 'start', 14, True), txt(498, 118, 'Kathode (+)', 'end', 14, True),
      txt(320, 354, 'Verhältnis 100 = 10² → U = 2 · 0,059 V', 'middle', 14, True)]
save('c-konzentrationszelle', 640, 370, b)

# Chemie, acid1
# ---------------------------------------------------------------- Chemistry figures, group acid1 (CS1–CS5)
c_s_RED, c_s_BLU, c_s_GRN, c_s_ORA, c_s_GRY, c_s_DGR = '#e03131', '#1c7ed6', '#0ca678', '#f76707', '#adb5bd', '#495057'
c_s_PKS = 'p<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="75%">s</tspan>'
def c_s_head(x2, y2, ang, col, head=10):
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def c_s_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Straight arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    return line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w) + c_s_head(x2, y2, ang, col, head)
def c_s_carc(x1, y1, x2, y2, bend, col=c_s_RED, w=2.5, head=10):
    """Curved arrow: quadratic curve bent sideways by `bend` (positive = to the left of the direction of travel)."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; L = math.hypot(x2 - x1, y2 - y1)
    cx, cy = mx + (y2 - y1) / L * bend, my - (x2 - x1) / L * bend
    ang = math.atan2(y2 - cy, x2 - cx)
    ex, ey = x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang)
    return (f'<path d="M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            + c_s_head(x2, y2, ang, col, head))
def c_s_eq(x1, x2, y, col=INK, w1=2.2, w2=2.2):
    """Equilibrium arrow (two harpoons): upper one to the right (width w1), lower one to the left (width w2)."""
    return (line(x1, y - 4, x2, y - 4, col, w1) + f'<path d="M{x2} {y - 4} l-11 -8" stroke="{col}" stroke-width="{w1}" stroke-linecap="round"/>'
            + line(x1, y + 4, x2, y + 4, col, w2) + f'<path d="M{x1} {y + 4} l11 8" stroke="{col}" stroke-width="{w2}" stroke-linecap="round"/>')
def c_s_lp(x, y, deg, d=31):
    """Lone pair: two dots at distance d from an atom centre, in direction deg."""
    a = math.radians(deg); cx, cy = x + d*math.cos(a), y + d*math.sin(a); s = 5
    return dots([(cx - s*math.sin(a), cy + s*math.cos(a)), (cx + s*math.sin(a), cy - s*math.cos(a))], 2.8, INK)
def c_s_vtxt(x, y, text, size=14, bold=True, fill=INK, rot=-90):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{fill}"{" font-weight=\"800\"" if bold else ""}'
            f' transform="rotate({rot} {x} {y})">{text}</text>')

# c-starke-schwache-saeure: 0,1 mol/l hydrochloric acid fully protolysed, acetic acid only about 1 %
def c_s_beaker(cx, top=80, bot=240, hw=80):
    return (f'<path d="M{cx - hw + 1.5} {top + 22} V{bot - 10} Q{cx - hw + 1.5} {bot - 1.5} {cx - hw + 10} {bot - 1.5} H{cx + hw - 10} Q{cx + hw - 1.5} {bot - 1.5} {cx + hw - 1.5} {bot - 10} V{top + 22} Z" fill="#e7f5ff"/>'
            + f'<path d="M{cx - hw} {top} V{bot - 10} Q{cx - hw} {bot} {cx - hw + 10} {bot} H{cx + hw - 10} Q{cx + hw} {bot} {cx + hw} {bot - 10} V{top}" fill="none" stroke="{INK}" stroke-width="3"/>')
def c_s_h3o(x, y): return ring(x, y, 8, INK, 1.6, c_s_RED)
def c_s_ion(x, y, col): return ring(x, y, 10, INK, 1.6, col)
def c_s_ha(x, y): return ring(x + 7, y, 10, INK, 1.6, '#ced4da') + ring(x - 8, y - 4, 6, INK, 1.6, '#868e96')
c_s_P = [(-52, 125), (-10, 118), (36, 128), (58, 160), (-40, 160), (4, 154), (-58, 200), (-16, 194), (28, 204), (60, 222), (-34, 226), (6, 228)]
b = []
for cx, tag, name, ph in ((120, 'stark: vollständig', 'Salzsäure 0,1 mol/l', 'pH 1'), (350, 'schwach: etwa 1 %', 'Essigsäure 0,1 mol/l', 'pH 2,9')):
    b += [c_s_beaker(cx), txt(cx, 50, tag, 'middle', 15, True), txt(cx, 266, name, 'middle', 15, True), txt(cx, 290, ph, 'middle', 15, True, c_s_RED)]
for k, (dx, dy) in enumerate(c_s_P[:10]):
    b.append(c_s_h3o(120 + dx, dy) if k % 2 == 0 else c_s_ion(120 + dx, dy, c_s_GRN))
for k, (dx, dy) in enumerate(c_s_P):
    if k == 4: b.append(c_s_h3o(350 + dx, dy))
    elif k == 8: b.append(c_s_ion(350 + dx, dy, c_s_ORA))
    elif k < 12: b.append(c_s_ha(350 + dx, dy))
for k, (col, name) in enumerate(((c_s_RED, 'H₃O⁺'), (c_s_GRN, 'Cl⁻'), (c_s_ORA, 'A⁻ (Acetat)'), (None, 'HA (Essigsäure)'))):
    y = 110 + k * 36
    b += [c_s_ha(484, y) if col is None else (c_s_h3o(484, y) if k == 0 else c_s_ion(484, y, col)), txt(502, y + 5, name, 'start', 14)]
b.append(txt(470, 80, 'Teilchen', 'start', 14, True))
save('c-starke-schwache-saeure', 640, 320, b)

# c-puffer-wirkung: a buffer turns added H3O+ into HA and added OH- into A-; only the ratio HA : A- changes
def c_s_bars(cx, ha, a, base=210):
    """Two bars HA (blue) and A- (orange) with heights in units of 50 px."""
    return (rect(cx - 44, base - ha * 50, 36, ha * 50, '#74c0fc', INK, 2, 3) + rect(cx + 8, base - a * 50, 36, a * 50, '#ffa94d', INK, 2, 3)
            + line(cx - 60, base, cx + 60, base, INK, 2) + txt(cx - 26, base + 20, 'HA', 'middle', 14, True, c_s_BLU) + txt(cx + 26, base + 20, 'A⁻', 'middle', 14, True, c_s_ORA))
b = [rect(250, 50, 180, 220, '#f3f0ff'), txt(340, 76, 'Puffer', 'middle', 16, True), c_s_bars(340, 1, 1), txt(340, 254, '1 : 1, pH = ' + c_s_PKS, 'middle', 14, True),
     rect(16, 50, 180, 220, '#fff5f5'), txt(106, 76, 'nach Säurezugabe', 'middle', 15, True), c_s_bars(106, 1.5, 0.5), txt(106, 254, 'pH sinkt wenig', 'middle', 14, True, c_s_RED),
     rect(484, 50, 180, 220, '#e7f5ff'), txt(574, 76, 'nach Basenzugabe', 'middle', 15, True), c_s_bars(574, 0.5, 1.5), txt(574, 254, 'pH steigt wenig', 'middle', 14, True, c_s_BLU),
     c_s_arr(246, 160, 200, 160, c_s_RED, 3.5, 13), txt(223, 146, '+ H₃O⁺', 'middle', 13, True, c_s_RED),
     c_s_arr(434, 160, 480, 160, c_s_BLU, 3.5, 13), txt(457, 146, '+ OH⁻', 'middle', 13, True, c_s_BLU),
     txt(106, 300, 'A⁻ + H₃O⁺ → HA + H₂O', 'middle', 14), txt(574, 300, 'HA + OH⁻ → A⁻ + H₂O', 'middle', 14),
     txt(340, 300, 'HA ⇌ H⁺ + A⁻', 'middle', 14, False, c_s_DGR), txt(340, 340, 'Nur das Verhältnis HA : A⁻ verschiebt sich.', 'middle', 14, True)]
save('c-puffer-wirkung', 680, 360, b)

# c-bicarbonat-puffer: CO2/HCO3- blood buffer, lung (fast) and kidney (slow), Henderson-Hasselbalch with pCO2
def c_s_lung(cx, cy):
    """Two lobes and a trachea, outline only."""
    return (f'<path d="M{cx - 6} {cy - 22} C{cx - 30} {cy - 30} {cx - 46} {cy + 6} {cx - 40} {cy + 30} C{cx - 30} {cy + 40} {cx - 10} {cy + 34} {cx - 6} {cy + 20} Z" fill="#ffe3e3" stroke="{INK}" stroke-width="2.4"/>'
            + f'<path d="M{cx + 6} {cy - 22} C{cx + 30} {cy - 30} {cx + 46} {cy + 6} {cx + 40} {cy + 30} C{cx + 30} {cy + 40} {cx + 10} {cy + 34} {cx + 6} {cy + 20} Z" fill="#ffe3e3" stroke="{INK}" stroke-width="2.4"/>'
            + f'<path d="M{cx} {cy - 44} V{cy - 14} M{cx} {cy - 18} l-8 8 M{cx} {cy - 18} l8 8" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
def c_s_kidney(cx, cy):
    return (f'<path d="M{cx - 4} {cy - 32} C{cx - 40} {cy - 38} {cx - 44} {cy + 34} {cx - 4} {cy + 32} C{cx + 10} {cy + 30} {cx + 12} {cy + 14} {cx + 4} {cy + 6}'
            f' C{cx - 2} {cy + 2} {cx - 2} {cy - 2} {cx + 4} {cy - 6} C{cx + 12} {cy - 14} {cx + 10} {cy - 30} {cx - 4} {cy - 32} Z" fill="#e599a8" stroke="{INK}" stroke-width="2.4"/>')
b = [txt(110, 156, 'CO₂ + H₂O', 'middle', 18, True), c_s_eq(180, 236, 150), txt(290, 156, 'H₂CO₃', 'middle', 18, True), c_s_eq(340, 396, 150),
     txt(475, 156, 'HCO₃⁻ + H⁺', 'middle', 18, True),
     c_s_lung(110, 80), c_s_arr(110, 128, 110, 10, c_s_RED, 3, 12), txt(166, 62, 'Lunge: CO₂ abatmen', 'start', 14, True), txt(166, 82, '(Minuten)', 'start', 14),
     c_s_kidney(440, 232), line(452, 172, 452, 200, INK, 2.5), c_s_head(452, 166, -math.pi / 2, INK), c_s_head(452, 206, math.pi / 2, INK),
     txt(480, 226, 'Niere: HCO₃⁻ regeln', 'start', 14, True), txt(480, 246, '(Stunden bis Tage)', 'start', 14),
     rect(20, 214, 360, 112, '#f8f9fa'), txt(46, 263, 'pH = 6,1 + lg', 'start', 16, True),
     txt(240, 250, '[HCO₃⁻]', 'middle', 15), line(170, 258, 310, 258, INK, 1.8), txt(240, 278, '0,03 · <tspan font-style="italic">p</tspan>CO₂', 'middle', 15),
     txt(200, 312, 'normal: 24 : 1,2 = 20 : 1 → pH 7,4', 'middle', 14)]
save('c-bicarbonat-puffer', 680, 340, b)

# c-protonenuebergang: H2O + NH3 <=> OH- + NH4+ with the two conjugate pairs and the moving proton
b = []
for x, name, tag, col in ((85, 'H₂O', 'Säure 1', c_s_BLU), (245, 'NH₃', 'Base 2', c_s_ORA), (435, 'OH⁻', 'Base 1', c_s_BLU), (595, 'NH₄⁺', 'Säure 2', c_s_ORA)):
    b += [rect(x - 46, 124, 92, 52, '#ffffff', col, 2.5, 10), txt(x, 159, name, 'middle', 22, True), txt(x, 198, tag, 'middle', 15, True, col)]
b += [txt(165, 159, '+', 'middle', 22, True), c_s_eq(312, 368, 150, INK, 2.5, 2.5), txt(515, 159, '+', 'middle', 22, True),
      f'<path d="M85 212 V232 H435 V212" fill="none" stroke="{c_s_BLU}" stroke-width="3"/>', txt(260, 254, 'Paar 1: H₂O / OH⁻', 'middle', 15, True, c_s_BLU),
      f'<path d="M265 118 V88 H595 V118" fill="none" stroke="{c_s_ORA}" stroke-width="3"/>', txt(430, 78, 'Paar 2: NH₄⁺ / NH₃', 'middle', 15, True, c_s_ORA),
      c_s_carc(100, 120, 232, 120, 60, c_s_RED, 3, 12), ring(166, 74, 13, c_s_RED, 2, '#ffe3e3'), txt(166, 79, 'H⁺', 'middle', 13, True, c_s_RED),
      txt(340, 290, 'Die Partner eines Paares unterscheiden sich um genau ein H⁺.', 'middle', 14)]
save('c-protonenuebergang', 680, 310, b)

# c-gleichgewichtslage: pKs axis; proton goes from acetic acid (4,75) to ammonia (base of NH4+, 9,25); K = 10^4,5
Y = lambda p: 66 + p * 19
b = [line(110, Y(0), 110, Y(14), INK, 2.5), txt(110, 40, c_s_PKS, 'middle', 16, True)]
for p in range(0, 15, 2): b += [line(104, Y(p), 116, Y(p), INK, 2), txt(98, Y(p) + 5, str(p), 'end', 13)]
b += [c_s_arr(40, Y(11), 40, Y(3), c_s_RED, 3.5, 13), c_s_vtxt(28, Y(7), 'stärkere Säure', 14, True, c_s_RED),
      c_s_arr(610, Y(3), 610, Y(11), c_s_BLU, 3.5, 13), c_s_vtxt(626, Y(7), 'stärkere Base', 14, True, c_s_BLU, 90),
      txt(260, 40, 'Säure', 'middle', 15, True), txt(470, 40, 'Base', 'middle', 15, True)]
for p, ac, ba, lab_ in ((4.75, 'CH₃COOH', 'CH₃COO⁻', '4,75'), (9.25, 'NH₄⁺', 'NH₃', '9,25')):
    b += [line(116, Y(p), 186, Y(p), c_s_GRY, 1.5, '5 4'), dots([(110, Y(p))], 5, INK), txt(124, Y(p) - 8, lab_, 'start', 13, True),
          rect(195, Y(p) - 22, 130, 40, '#fff5f5', c_s_RED, 2), txt(260, Y(p) + 5, ac, 'middle', 16, True),
          line(325, Y(p), 405, Y(p), c_s_GRY, 1.5), rect(405, Y(p) - 22, 130, 40, '#e7f5ff', c_s_BLU, 2), txt(470, Y(p) + 5, ba, 'middle', 16, True)]
b += [c_s_carc(325, Y(4.75) + 8, 420, Y(9.25) - 24, -30, c_s_RED, 3, 12), txt(392, Y(7) - 6, 'H⁺', 'middle', 15, True, c_s_RED),
      rect(60, 346, 520, 60, '#f8f9fa'), txt(320, 370, 'CH₃COOH + NH₃ ⇌ CH₃COO⁻ + NH₄⁺: liegt rechts', 'middle', 14, True),
      txt(320, 394, 'K = 10<tspan baseline-shift="super" font-size="75%">9,25 − 4,75</tspan> ≈ 3 · 10⁴ (Seite der schwächeren Säure)', 'middle', 14)]
save('c-gleichgewichtslage', 640, 420, b)

# c-autoprotolyse: 2 H2O <=> H3O+ + OH- with lone pairs, proton transfer, equilibrium far left
def c_s_mol(ox, oy, hs, lps, fill='#ffc9c9', hcol=INK):
    """O atom with H atoms at the given angles (degrees) and lone pairs at the given angles."""
    out = []
    for a in hs:
        r = math.radians(a); hx, hy = ox + 40*math.cos(r), oy + 40*math.sin(r)
        out += [line(ox, oy, hx, hy, INK, 3.5), atom(hx, hy, 'H', 13, '#ffffff')]
    out += [c_s_lp(ox, oy, a) for a in lps]
    return ''.join(out) + atom(ox, oy, 'O', 20, fill)
b = [c_s_mol(70, 120, (128, 0), (-60, -130)), ring(110, 120, 13, c_s_RED, 3), c_s_mol(220, 120, (-38, 66), (180, 120)),
     c_s_carc(112, 104, 186, 112, 40, c_s_RED, 3, 11), txt(150, 66, 'H⁺', 'middle', 15, True, c_s_RED),
     txt(80, 200, 'Säure', 'middle', 15, True), txt(220, 200, 'Base', 'middle', 15, True),
     line(290, 116, 350, 116, INK, 1.4), f'<path d="M350 116 l-10 -7" stroke="{INK}" stroke-width="1.4"/>',
     line(290, 126, 350, 126, INK, 4.5), f'<path d="M290 126 l11 8" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>',
     txt(320, 160, 'liegt weit', 'middle', 13), txt(320, 177, 'links', 'middle', 13),
     c_s_mol(440, 122, (-90, 30, 150), (90,)), txt(476, 92, '+', 'middle', 22, True),
     c_s_mol(570, 122, (0,), (-120, 120, 180)), txt(600, 98, '−', 'middle', 22, True),
     txt(440, 200, 'H₃O⁺', 'middle', 15, True), txt(575, 200, 'OH⁻', 'middle', 15, True),
     txt(320, 244, 'bei 25 °C: je 10⁻⁷ mol/l H₃O⁺ und OH⁻', 'middle', 14, True)]
save('c-autoprotolyse', 640, 260, b)

# c-h-oh-gegenlaeufig: lg[H3O+] = -pH and lg[OH-] = pH - 14 (25 °C), computed lines crossing at pH 7
X = lambda ph: 110 + ph * 34; Y = lambda e: 60 + e * 18   # e = minus the decadic exponent of the concentration
b = [f'<rect x="{X(0)}" y="{Y(0)}" width="{X(7) - X(0)}" height="{Y(14) - Y(0)}" fill="#fff5f5"/>',
     f'<rect x="{X(7)}" y="{Y(0)}" width="{X(14) - X(7)}" height="{Y(14) - Y(0)}" fill="#e7f5ff"/>',
     axes(110, Y(14), X(14), Y(0) - 6, 'pH', 'Konzentration in mol/l', 64)]
for ph in range(0, 15, 2): b += [line(X(ph), Y(14), X(ph), Y(14) + 6, INK, 2), txt(X(ph), Y(14) + 24, str(ph), 'middle', 13)]
for e in range(0, 15, 2):
    sup = '⁰' if e == 0 else '⁻' + ''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(d)] for d in str(e))
    b += [line(104, Y(e), 110, Y(e), INK, 2), txt(100, Y(e) + 5, '10' + sup, 'end', 13)]
b += [curve([(X(p / 2), Y(p / 2)) for p in range(29)], c_s_RED), curve([(X(p / 2), Y(14 - p / 2)) for p in range(29)], c_s_BLU),
      dots([(X(7), Y(7))], 7, INK), txt(X(7), Y(7) + 62, 'neutral (25 °C)', 'middle', 14, True),
      txt(X(2.2) + 10, Y(2.2) - 6, '[H₃O⁺]', 'start', 15, True, c_s_RED), txt(X(11.8) - 10, Y(2.2) - 6, '[OH⁻]', 'end', 15, True, c_s_BLU),
      txt(X(3.5), Y(7) + 5, 'sauer', 'middle', 15, True, c_s_RED), txt(X(10.5), Y(7) + 5, 'basisch', 'middle', 15, True, c_s_BLU),
      txt(X(7), 34, 'Produkt immer 10⁻¹⁴ mol²/l²', 'middle', 14, True)]
save('c-h-oh-gegenlaeufig', 640, 400, b)

# c-pks-leiter: acids ordered by pKs (rank order, not to scale), with their conjugate bases
c_s_rows = (('−6', 'HCl', 'Cl⁻'), ('3,9', 'Milchsäure', 'Lactat'), ('4,75', 'Essigsäure', 'Acetat'), ('6,4', 'H₂CO₃ (scheinbar)', 'HCO₃⁻'),
            ('7,2', 'H₂PO₄⁻', 'HPO₄²⁻'), ('9,25', 'NH₄⁺', 'NH₃'), ('10', 'Phenol', 'Phenolat'), ('16', 'Ethanol', 'Ethanolat'))
c_s_ys = [92] + [148 + k * 42 for k in range(7)]
b = [line(300, 66, 300, c_s_ys[-1] + 18, INK, 3), txt(300, 40, c_s_PKS, 'middle', 17, True),
     txt(175, 40, 'Säure', 'middle', 16, True, c_s_RED), txt(425, 40, 'konjugierte Base', 'middle', 16, True, c_s_BLU),
     line(80, 119, 520, 119, c_s_DGR, 1.5, '6 5'), txt(510, 114, 'starke Säuren: ' + c_s_PKS + ' &lt; 0', 'end', 13, False, c_s_DGR),
     c_s_arr(44, c_s_ys[-1], 44, c_s_ys[0] - 10, c_s_RED, 4, 14), c_s_vtxt(30, 268, 'Säurestärke nimmt zu', 15, True, c_s_RED),
     c_s_arr(556, c_s_ys[0] - 10, 556, c_s_ys[-1], c_s_BLU, 4, 14), c_s_vtxt(572, 268, 'Basenstärke nimmt zu', 15, True, c_s_BLU, 90)]
for y, (v, ac, ba) in zip(c_s_ys, c_s_rows):
    b += [line(250, y, 350, y, c_s_GRY, 1.5), rect(276, y - 13, 48, 26, '#ffffff', INK, 1.8, 8), txt(300, y + 5, v, 'middle', 13, True),
          txt(240, y + 5, ac, 'end', 15, True), txt(360, y + 5, ba, 'start', 15, True)]
b.append(txt(300, 450, 'je Paar: ' + c_s_PKS + ' + p<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="75%">b</tspan> = 14', 'middle', 14))
save('c-pks-leiter', 600, 470, b)

# c-carboxylat-mesomerie: acetate spreads the negative charge over two O (two resonance structures), ethanolate keeps it on one O
def c_s_at(x, y, s, size=18): return txt(x, y + 6, s, 'middle', size, True)
def c_s_bd(x1, y1, x2, y2, kind='single'):
    """Bond between two atom labels, shortened at both ends; kind single, double or partial (solid + dashed)."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy * 4, ux * 4
    a, b_, c, d = x1 + ux * 13, y1 + uy * 13, x2 - ux * 13, y2 - uy * 13
    if kind == 'single': return line(a, b_, c, d, INK, 2.5)
    return line(a + nx, b_ + ny, c + nx, d + ny, INK, 2.5) + line(a - nx, b_ - ny, c - nx, d - ny, INK, 2.5, '' if kind == 'double' else '4 4')
def c_s_cloud(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffa8a8" opacity="0.55"/>'
def c_s_acetate(cx, cy, up):
    """CH3-C with O above right and O below right; `up` = which O carries the charge ('top', 'bottom' or 'half')."""
    ox, ot, ob = cx + 34, cy - 40, cy + 40
    out = [c_s_at(cx - 66, cy, 'H₃C'), c_s_bd(cx - 48, cy, cx, cy)]
    if up == 'half':
        out += [c_s_cloud(ox, ot, 16), c_s_cloud(ox, ob, 16), c_s_bd(cx, cy, ox, ot, 'partial'), c_s_bd(cx, cy, ox, ob, 'partial'),
                txt(ox + 16, ot - 4, '½−', 'start', 15, True, c_s_RED), txt(ox + 16, ob + 16, '½−', 'start', 15, True, c_s_RED)]
    else:
        qo = ot if up == 'top' else ob
        out += [c_s_cloud(ox, qo, 22), c_s_bd(cx, cy, ox, ot, 'single' if up == 'top' else 'double'), c_s_bd(cx, cy, ox, ob, 'single' if up == 'bottom' else 'double'),
                txt(ox + 17, qo - 6 if up == 'top' else qo + 16, '−', 'start', 20, True, c_s_RED)]
    return ''.join(out) + c_s_at(cx, cy, 'C') + c_s_at(ox, ot, 'O') + c_s_at(ox, ob, 'O')
b = [c_s_acetate(102, 84, 'top'), txt(200, 92, '↔', 'middle', 28, True), c_s_acetate(308, 84, 'bottom'),
     txt(200, 166, 'in Wirklichkeit:', 'middle', 13, False, c_s_DGR),
     c_s_acetate(200, 226, 'half'),
     txt(195, 306, 'Acetat: Ladung auf 2 O verteilt', 'middle', 15, True), txt(195, 328, c_s_PKS + ' 4,75', 'middle', 14, True, c_s_RED),
     line(400, 30, 400, 330, c_s_GRY, 1.5, '6 5'),
     c_s_at(450, 160, 'H₃C'), c_s_bd(468, 160, 522, 160), c_s_at(540, 160, 'CH₂'), c_s_bd(560, 160, 612, 160), c_s_cloud(626, 160, 24), c_s_at(626, 160, 'O'),
     txt(644, 148, '−', 'start', 22, True, c_s_RED),
     txt(550, 306, 'Ethanolat: Ladung auf 1 O', 'middle', 15, True), txt(550, 328, c_s_PKS + ' ≈ 16', 'middle', 14, True, c_s_RED)]
save('c-carboxylat-mesomerie', 700, 345, b)

# Chemie, acid2
# ---------------------------------------------------------------- Chemistry figures, group acid2 (CS6, CS6T, CS7, CS7H)
# The c_s_ helpers are the same as in group acid1 (repeated so this block also runs alone).
c_s_RED, c_s_BLU, c_s_GRN, c_s_ORA, c_s_GRY, c_s_DGR = '#e03131', '#1c7ed6', '#0ca678', '#f76707', '#adb5bd', '#495057'
c_s_PKS = 'p<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="75%">s</tspan>'
def c_s_head(x2, y2, ang, col, head=10):
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def c_s_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Straight arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    return line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w) + c_s_head(x2, y2, ang, col, head)
def c_s_carc(x1, y1, x2, y2, bend, col=c_s_RED, w=2.5, head=10):
    """Curved arrow: quadratic curve bent sideways by `bend` (positive = to the left of the direction of travel)."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; L = math.hypot(x2 - x1, y2 - y1)
    cx, cy = mx + (y2 - y1) / L * bend, my - (x2 - x1) / L * bend
    ang = math.atan2(y2 - cy, x2 - cx)
    ex, ey = x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang)
    return (f'<path d="M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            + c_s_head(x2, y2, ang, col, head))
def c_s_eq(x1, x2, y, col=INK, w1=2.2, w2=2.2):
    """Equilibrium arrow (two harpoons): upper one to the right (width w1), lower one to the left (width w2)."""
    return (line(x1, y - 4, x2, y - 4, col, w1) + f'<path d="M{x2} {y - 4} l-11 -8" stroke="{col}" stroke-width="{w1}" stroke-linecap="round"/>'
            + line(x1, y + 4, x2, y + 4, col, w2) + f'<path d="M{x1} {y + 4} l11 8" stroke="{col}" stroke-width="{w2}" stroke-linecap="round"/>')
def c_s_lp(x, y, deg, d=31):
    """Lone pair: two dots at distance d from an atom centre, in direction deg."""
    a = math.radians(deg); cx, cy = x + d*math.cos(a), y + d*math.sin(a); s = 5
    return dots([(cx - s*math.sin(a), cy + s*math.cos(a)), (cx + s*math.sin(a), cy - s*math.cos(a))], 2.8, INK)
def c_s_vtxt(x, y, text, size=14, bold=True, fill=INK, rot=-90):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{fill}"{" font-weight=\"800\"" if bold else ""}'
            f' transform="rotate({rot} {x} {y})">{text}</text>')


# c-phosphat-stufen: H3PO4 -> H2PO4- -> HPO4 2- -> PO4 3-, one P=O and three P-O in every step, pKs 2,1 / 7,2 / 12,3
def c_s_patom(x, y, sym, r, fill):
    """Atom circle with a 16 px letter (14 px for H), readable at phone size."""
    return ring(x, y, r, INK, 2.5, fill) + txt(x, y + (5 if sym == 'H' else 6), sym, 'middle', 14 if sym == 'H' else 16, True)
def c_s_phos(cx, cy, nh):
    """Phosphate with P=O on top and three single-bonded O (left, bottom, right); the first nh of them (left, right, bottom) carry H, the rest a minus."""
    o = [(cx - 40, cy + 6, -1), (cx + 40, cy + 6, 1), (cx, cy + 44, 0)]
    out = [line(cx - 4, cy, cx - 4, cy - 40, INK, 3), line(cx + 4, cy, cx + 4, cy - 40, INK, 3)]
    for k, (x, y, s) in enumerate(o):
        out.append(line(cx, cy, x, y, INK, 3))
        if k < nh:
            hx, hy = (x + s * 14, y + 28) if s else (x + 28, y + 8)
            out += [line(x, y, hx, hy, INK, 3), c_s_patom(hx, hy, 'H', 12, '#ffffff')]
    out += [c_s_patom(cx, cy - 42, 'O', 15, '#ffc9c9'), c_s_patom(cx, cy, 'P', 17, '#ffa94d')]
    for k, (x, y, s) in enumerate(o):
        out.append(c_s_patom(x, y, 'O', 15, '#ffc9c9'))
        if k >= nh: out.append(txt(x + (19 if s >= 0 else -19), y - 11, '−', 'middle', 20, True, c_s_RED))
    return ''.join(out)
b = []
for k, (name, sub, q) in enumerate((('H₃PO₄', 'Phosphorsäure', '0'), ('H₂PO₄⁻', 'Dihydrogen-', '−1'), ('HPO₄²⁻', 'Hydrogen-', '−2'), ('PO₄³⁻', 'Phosphat', '−3'))):
    x = 32 + k * 186; cx = x + 68
    b += [rect(x, 20, 136, 262, '#f8f9fa'), c_s_phos(cx, 96, 3 - k), txt(cx, 196, name, 'middle', 18, True),
          txt(cx, 220, sub, 'middle', 15), txt(cx, 239, 'phosphat' if k in (1, 2) else '', 'middle', 15),
          txt(cx, 268, 'Ladung ' + q, 'middle', 15, True, c_s_RED if k else INK)]
    if k < 3:
        b += [c_s_arr(x + 142, 120, x + 180, 120, INK, 3, 11), txt(x + 161, 104, '−H⁺', 'middle', 15, True, c_s_RED),
              txt(x + 161, 146, c_s_PKS, 'middle', 15, True), txt(x + 161, 165, ('2,1', '7,2', '12,3')[k], 'middle', 15, True)]
save('c-phosphat-stufen', 760, 300, b)

# c-salzloesungen: NH4Cl acidic (NH4+ gives H+ to water), NaCl neutral, sodium acetate basic (acetate takes H+ from water)
b = []
for k, (title, bg, col) in enumerate((('sauer', '#fff5f5', c_s_RED), ('neutral', '#f1f3f5', c_s_DGR), ('basisch', '#e7f5ff', c_s_BLU))):
    x = 10 + k * 236
    b += [rect(x, 14, 228, 312, bg, col, 2), txt(x + 114, 44, title, 'middle', 18, True, col)]
# acidic: NH4+ + H2O <=> NH3 + H3O+
b += [txt(66, 134, 'NH₄⁺', 'middle', 17, True), txt(112, 134, '+', 'middle', 17), txt(158, 134, 'H₂O', 'middle', 17, True),
      c_s_carc(74, 112, 150, 112, 34, c_s_RED, 2.5, 10), txt(112, 82, 'H⁺', 'middle', 14, True, c_s_RED),
      c_s_eq(40, 76, 174), txt(106, 180, 'NH₃', 'middle', 17, True), txt(138, 180, '+', 'middle', 17), txt(178, 180, 'H₃O⁺', 'middle', 17, True, c_s_RED),
      txt(124, 250, 'Salz: NH₄Cl', 'middle', 15), txt(124, 298, 'pH &lt; 7', 'middle', 20, True, c_s_RED)]
# neutral: Na+ and Cl- next to water, no reaction
b += [ring(300, 130, 16, INK, 2, '#d0bfff'), txt(300, 135, 'Na⁺', 'middle', 13, True), ring(350, 130, 19, INK, 2, '#8ce99a'), txt(350, 135, 'Cl⁻', 'middle', 13, True),
      txt(418, 136, 'H₂O', 'middle', 17, True), txt(360, 186, 'keine Reaktion', 'middle', 15, True, c_s_DGR),
      txt(360, 250, 'Salz: NaCl', 'middle', 15), txt(360, 298, 'pH = 7', 'middle', 20, True, c_s_DGR)]
# basic: CH3COO- + H2O <=> CH3COOH + OH-
b += [txt(542, 134, 'CH₃COO⁻', 'middle', 16, True), txt(596, 134, '+', 'middle', 16), txt(634, 134, 'H₂O', 'middle', 16, True),
      c_s_carc(626, 112, 556, 112, -34, c_s_RED, 2.5, 10), txt(591, 82, 'H⁺', 'middle', 14, True, c_s_RED),
      c_s_eq(494, 528, 174), txt(578, 180, 'CH₃COOH', 'middle', 16, True), txt(632, 180, '+', 'middle', 16), txt(668, 180, 'OH⁻', 'middle', 16, True, c_s_BLU),
      txt(596, 250, 'Salz: CH₃COONa', 'middle', 15), txt(596, 298, 'pH &gt; 7', 'middle', 20, True, c_s_BLU)]
save('c-salzloesungen', 720, 340, b)

# c-titration-aufbau: stand, burette (0 ml on top, reading 18 ml), stopcock, drop, Erlenmeyer flask with sample and indicator
YB = lambda v: 50 + v * 6      # burette scale: 0 ml at y 50, 50 ml at y 350
b = [rect(40, 494, 320, 14, '#ced4da', INK, 2, 3), line(80, 30, 80, 494, '#868e96', 6),
     line(80, 200, 226, 200, '#868e96', 5), rect(222, 192, 36, 16, '#868e96', INK, 1.5, 3),
     f'<path d="M229 {YB(18) + 4} V362 H251 V{YB(18) + 4} Q240 {YB(18) - 2} 229 {YB(18) + 4} Z" fill="#a5d8ff"/>',
     f'<path d="M234 362 V384 L238 404 H242 L246 384 V362 Z" fill="#a5d8ff"/>',
     f'<path d="M228 24 V362 L234 370 V384 L238 404 H242 L246 384 V370 L252 362 V24" fill="none" stroke="{INK}" stroke-width="2.5"/>',
     rect(222, 370, 36, 10, '#495057', INK, 1.5, 2), line(258, 375, 272, 375, INK, 4),
     f'<ellipse cx="240" cy="418" rx="3.5" ry="5" fill="#74c0fc"/>',
     f'<path d="M194 462 H286 L320 492 H160 Z" fill="#ffdeeb"/>',
     f'<ellipse cx="244" cy="466" rx="18" ry="4" fill="#f783ac" opacity="0.7"/>',
     f'<path d="M224 410 V432 L160 492 H320 L256 432 V410" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>']
for v in range(0, 51, 2):
    big = v % 10 == 0
    b.append(line(228, YB(v), 228 + (11 if big else 6), YB(v), INK, 1.6 if big else 1))
    if big: b.append(txt(220, YB(v) + 5, str(v), 'end', 13, True))
b += [txt(214, 22, 'ml', 'end', 13, True),
      lab(252, 100, 290, 82, 'Bürette:', 'start', True), txt(290, 100, 'Maßlösung (NaOH,', 'start', 14), txt(290, 118, 'c bekannt)', 'start', 14),
      lab(252, YB(18), 290, YB(18) + 22, 'Ablesen:', 'start', True), txt(290, YB(18) + 40, 'verbrauchtes V', 'start', 14), txt(290, YB(18) + 58, '(hier 18 ml)', 'start', 14),
      lab(272, 375, 290, 380, 'Hahn', 'start', True),
      lab(296, 474, 330, 428, 'Kolben: Probe', 'start', True), txt(330, 446, '(Säure, V bekannt)', 'start', 14), txt(330, 464, '+ Indikator', 'start', 14)]
save('c-titration-aufbau', 480, 520, b)

# c-titrationskurven: 20 ml HCl and 20 ml acetic acid (0,1 mol/l each) with NaOH 0,1 mol/l, pH from the full charge balance
def c_s_ph(v, ka=None, va=20, ca=0.1, cb=0.1, kw=1e-14):
    """pH after v ml base; ka None = strong acid. Bisection on lg[H3O+] of h + Na+ = OH- + anion."""
    vt = va + v; ct, na = ca * va / vt, cb * v / vt
    lo, hi = -14.5, 0.5
    for _ in range(80):
        m = (lo + hi) / 2; h = 10 ** m
        an = ct if ka is None else ct * ka / (ka + h)
        if h + na - kw / h - an > 0: hi = m
        else: lo = m
    return -(lo + hi) / 2
X = lambda v: 90 + v * 13; Y = lambda ph: 370 - ph * 22
c_s_vs = [k / 10 for k in range(0, 190)] + [18 + k / 50 for k in range(0, 200)] + [22 + k / 10 for k in range(0, 181)]
b = [rect(X(4), Y(14), X(16) - X(4), Y(0) - Y(14), '#e7f5ff', 'none', 0, 0), txt(X(10), Y(13.3), 'Pufferbereich', 'middle', 14, True, c_s_BLU),
     axes(90, 370, X(40), Y(14) - 6, 'V(NaOH) in ml', 'pH', 46)]
for v in range(0, 41, 5): b += [line(X(v), 370, X(v), 376, INK, 2), txt(X(v), 394, str(v), 'middle', 13)]
for ph in range(0, 15, 2): b += [line(84, Y(ph), 90, Y(ph), INK, 2), txt(80, Y(ph) + 5, str(ph), 'end', 13)]
b += [line(X(20), Y(14), X(20), 370, c_s_DGR, 1.5, '6 5'), txt(X(20) + 8, Y(1.2), 'Äquivalenzvolumen 20 ml', 'start', 13, False, c_s_DGR),
      curve([(X(v), Y(c_s_ph(v, 10 ** -4.75))) for v in c_s_vs], c_s_BLU, 4), curve([(X(v), Y(c_s_ph(v))) for v in c_s_vs if v <= 20.2], c_s_RED),
      curve([(X(v), Y(c_s_ph(v))) for v in c_s_vs if v >= 20.2], c_s_RED, 4, '10 10'),
      line(90, Y(4.75), X(10), Y(4.75), c_s_BLU, 1.5, '5 4'), line(X(10), Y(4.75), X(10), 370, c_s_BLU, 1.5, '5 4'),
      ring(X(10), Y(4.75), 7, c_s_BLU, 3, '#ffffff'), txt(X(10), Y(9.4), '½ V(ÄP) = 10 ml:', 'middle', 14, True, c_s_BLU), txt(X(10), Y(9.4) + 19, 'pH = ' + c_s_PKS + ' = 4,75', 'middle', 14, True, c_s_BLU),
      line(X(10), Y(9.4) + 26, X(10), Y(4.75) - 8, c_s_BLU, 1.5),
      dots([(X(20), Y(7))], 7, c_s_RED), txt(X(20) + 12, Y(7) + 5, 'ÄP pH 7', 'start', 14, True, c_s_RED),
      dots([(X(20), Y(8.72))], 7, c_s_BLU), txt(X(20) + 12, Y(8.72) + 5, 'ÄP pH 8,7', 'start', 14, True, c_s_BLU),
      txt(X(5), Y(1.2) - 10, 'Salzsäure', 'middle', 15, True, c_s_RED), txt(X(11), Y(6.7), 'Essigsäure', 'start', 15, True, c_s_BLU),
      txt(X(31), Y(12.6) - 14, 'nach dem ÄP: gleich', 'middle', 14, False, c_s_DGR)]
save('c-titrationskurven', 680, 440, b)

# c-indikatoren: transition ranges of four indicators on the pH axis, equivalence points of three titrations
X = lambda ph: 160 + ph * 33
c_s_ind = (('Methylorange', 3.1, 4.4, '#e03131', '#fab005', '3,1–4,4'), ('Methylrot', 4.4, 6.2, '#e03131', '#ffd43b', '4,4–6,2'),
           ('Bromthymolblau', 6.0, 7.6, '#ffd43b', '#1c7ed6', '6,0–7,6'), ('Phenolphthalein', 8.2, 10.0, '#f8f9fa', '#e64980', '8,2–10,0'))
b = ['<defs>' + ''.join(f'<linearGradient id="c-s-g{k}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
                        for k, (_, _, _, a, c, _) in enumerate(c_s_ind)) + '</defs>']
for ph, name in ((5.3, 'NH₃ + HCl'), (7, 'HCl + NaOH'), (8.7, 'Essigsäure + NaOH')):
    b.append(line(X(ph), 54, X(ph), 270, c_s_DGR, 1.4, '4 4'))
for k, (name, a, e, ca, cb, rng) in enumerate(c_s_ind):
    y = 70 + k * 52; edge = '#adb5bd' if ca == '#f8f9fa' else INK
    b += [txt(150, y + 5, name, 'end', 15, True),
          line(X(0), y, X(a), y, '#dee2e6' if ca == '#f8f9fa' else ca, 3), line(X(e), y, X(14), y, cb, 3),
          f'<rect x="{X(a)}" y="{y - 11}" width="{X(e) - X(a)}" height="22" rx="5" fill="url(#c-s-g{k})" stroke="{edge}" stroke-width="1.5"/>',
          txt((X(a) + X(e)) / 2, y - 16, rng, 'middle', 13).replace('<text ', '<text stroke="#ffffff" stroke-width="5" paint-order="stroke" ')]
b.append(arrow(X(0), 276, X(14) + 16, 276, 2.2))
for ph in range(15): b += [line(X(ph), 270, X(ph), 282, INK, 1.6), txt(X(ph), 300, str(ph), 'middle', 13)]
b.append(txt(X(14) + 24, 281, 'pH', 'start', 15, True))
for ph, name, anc, dy in ((5.3, 'NH₃ + HCl', 'end', 0), (7, 'HCl + NaOH', 'middle', 22), (8.7, 'Essigsäure + NaOH', 'start', 0)):
    b += [f'<polygon points="{X(ph)},{308} {X(ph) - 7},{320} {X(ph) + 7},{320}" fill="{INK}"/>',
          txt(X(ph) + {'end': -10, 'middle': 0, 'start': 10}[anc], 336 + dy, name, anc, 13, True)]
b.append(txt(150, 330, 'Äquivalenzpunkte:', 'end', 13, False, c_s_DGR))
save('c-indikatoren', 680, 370, b)

# c-loesungsgleichgewicht: saturated AgCl solution, dissolving and depositing equally fast, K_L = [Ag+] · [Cl-]
def c_s_ag(x, y): return ring(x, y, 8, INK, 1.6, '#adb5bd')
def c_s_cl(x, y): return ring(x, y, 12, INK, 1.6, '#8ce99a')
b = [f'<path d="M42 92 V318 Q42 336 60 336 H280 Q298 336 298 318 V92 Z" fill="#e7f5ff"/>',
     f'<path d="M40 60 V318 Q40 338 60 338 H280 Q300 338 300 318 V60" fill="none" stroke="{INK}" stroke-width="3"/>',
     line(42, 92, 298, 92, c_s_BLU, 2)]
for r in range(3):
    for c in range(7):
        x, y = 122 + c * 16, 326 - r * 16
        b.append(c_s_ag(x, y) if (r + c) % 2 == 0 else ring(x, y, 9.5, INK, 1.6, '#8ce99a'))
for x, y in ((80, 140), (210, 128), (140, 200), (260, 220)): b.append(c_s_ag(x, y))
for x, y in ((150, 132), (250, 160), (78, 230), (196, 250)): b.append(c_s_cl(x, y))
b += [c_s_carc(108, 300, 82, 262, -18, c_s_ORA, 3, 11), txt(48, 298, 'lösen', 'start', 13, True, c_s_ORA),
      c_s_carc(254, 262, 228, 300, -18, c_s_GRN, 3, 11), txt(292, 252, 'anlagern', 'end', 13, True, c_s_GRN),
      txt(170, 364, 'AgCl(s), Bodenkörper', 'middle', 15, True),
      txt(458, 110, 'AgCl(s) ⇌ Ag⁺ + Cl⁻', 'middle', 18, True),
      txt(458, 156, '<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="75%">L</tspan> = [Ag⁺] · [Cl⁻]', 'middle', 18, True),
      txt(458, 194, 'Lösen und Anlagern', 'middle', 14), txt(458, 212, 'gleich schnell', 'middle', 14),
      c_s_ag(400, 258), txt(418, 263, 'Ag⁺', 'start', 15, True), c_s_cl(480, 258), txt(500, 263, 'Cl⁻', 'start', 15, True)]
save('c-loesungsgleichgewicht', 600, 390, b)

# c-ionenprodukt: Q below K_L dissolves, above K_L precipitates, at K_L saturated
c_s_KL = '<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="75%">L</tspan>'
def c_s_cup(cx, top, fill='#e7f5ff'):
    return (f'<path d="M{cx - 30} {top + 10} V{top + 56} Q{cx - 30} {top + 62} {cx - 24} {top + 62} H{cx + 24} Q{cx + 30} {top + 62} {cx + 30} {top + 56} V{top + 10} Z" fill="{fill}"/>'
            + f'<path d="M{cx - 30} {top} V{top + 56} Q{cx - 30} {top + 62} {cx - 24} {top + 62} H{cx + 24} Q{cx + 30} {top + 62} {cx + 30} {top + 56} V{top}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
b = [rect(30, 30, 310, 180, '#ebfbee', 'none', 0, 0), rect(340, 30, 310, 180, '#fff4e6', 'none', 0, 0),
     c_s_arr(30, 210, 664, 210, INK, 3, 13), txt(650, 236, 'Ionenprodukt <tspan font-style="italic">Q</tspan>', 'end', 15, True),
     line(340, 30, 340, 222, INK, 3), txt(340, 254, 'gesättigt', 'middle', 15, True), txt(340, 274, '<tspan font-style="italic">Q</tspan> = ' + c_s_KL, 'middle', 15, True),
     txt(185, 56, '<tspan font-style="italic">Q</tspan> &lt; ' + c_s_KL + ': ungesättigt', 'middle', 15, True, c_s_GRN),
     txt(495, 56, '<tspan font-style="italic">Q</tspan> &gt; ' + c_s_KL + ': übersättigt', 'middle', 15, True, c_s_ORA),
     c_s_cup(120, 82), rect(110, 128, 20, 14, '#ced4da', INK, 1.5, 2), c_s_arr(106, 128, 98, 112, c_s_GRN, 2, 7), c_s_arr(120, 126, 120, 106, c_s_GRN, 2, 7), c_s_arr(134, 128, 142, 112, c_s_GRN, 2, 7),
     txt(166, 124, 'Salz löst sich', 'start', 14, True),
     c_s_cup(430, 82), dots([(418, 106), (436, 100), (446, 118), (424, 124)], 2.6, '#495057'), dots([(412 + k * 6, 139 - (k % 2) * 3) for k in range(7)], 3.2, '#495057'),
     txt(476, 124, 'Fällung', 'start', 14, True),
     c_s_arr(80, 186, 326, 186, c_s_GRN, 3, 12), c_s_arr(600, 186, 354, 186, c_s_ORA, 3, 12),
     txt(185, 178, '<tspan font-style="italic">Q</tspan> nähert sich ' + c_s_KL, 'middle', 13), txt(495, 178, '<tspan font-style="italic">Q</tspan> nähert sich ' + c_s_KL, 'middle', 13)]
save('c-ionenprodukt', 680, 290, b)

# c-kalk-kohlensaeure: CaCO3 + CO2 + H2O <=> Ca2+ + 2 HCO3-; CO2-rich water dissolves lime, heating drives CO2 out and lime precipitates
b = [txt(180, 186, 'CaCO₃ + CO₂ + H₂O', 'middle', 21, True), c_s_eq(314, 376, 180, INK, 2.6, 2.6), txt(500, 186, 'Ca²⁺ + 2 HCO₃⁻', 'middle', 21, True),
     txt(100, 212, 'schwer löslich', 'middle', 14, False, c_s_DGR), txt(500, 212, 'gelöst (Carbonathärte)', 'middle', 14, False, c_s_DGR),
     c_s_arr(250, 120, 470, 120, c_s_BLU, 3.5, 13), txt(360, 104, 'CO₂-haltiges Wasser löst Kalk', 'middle', 15, True, c_s_BLU),
     f'<path d="M60 112 L84 80 L150 76 L176 98 L170 132 L76 136 Z" fill="#ced4da" stroke="{INK}" stroke-width="2.2"/>', txt(118, 154, 'Kalkstein', 'middle', 13, False, c_s_DGR),
     dots([(96, 104), (126, 96), (148, 116), (110, 122)], 2.2, '#868e96'),
     c_s_arr(470, 246, 250, 246, c_s_RED, 3.5, 13), txt(360, 274, 'Erhitzen: CO₂ entweicht,', 'middle', 15, True, c_s_RED), txt(360, 294, 'Kalk fällt aus', 'middle', 15, True, c_s_RED)]
# beaker over a flame, CO2 bubbles, white deposit
b += ['<g transform="translate(0 18)">', f'<path d="M562 262 V316 Q562 324 570 324 H646 Q654 324 654 316 V262 Z" fill="#e7f5ff"/>',
      f'<path d="M562 324 H654 V316 Q654 312 650 312 H566 Q562 312 562 316 Z" fill="#f8f9fa"/>', dots([(570 + k * 8, 316) for k in range(11)], 2.6, '#ced4da'),
      f'<path d="M560 244 V316 Q560 326 570 326 H646 Q656 326 656 316 V244" fill="none" stroke="{INK}" stroke-width="2.6"/>',
      ring(586, 290, 4, INK, 1.4, '#ffffff'), ring(610, 276, 5, INK, 1.4, '#ffffff'), ring(632, 296, 4, INK, 1.4, '#ffffff'), ring(604, 300, 3.5, INK, 1.4, '#ffffff'),
      c_s_arr(598, 254, 592, 226, '#868e96', 2, 8), c_s_arr(620, 254, 626, 226, '#868e96', 2, 8), txt(609, 218, 'CO₂', 'middle', 14, True),
      f'<path d="M596 352 Q588 340 600 330 Q602 340 608 336 Q606 326 614 330 Q626 340 618 352 Z" fill="#ff922b" stroke="{c_s_RED}" stroke-width="1.6"/>',
      lab(568, 318, 548, 322, 'Kesselstein', 'end'), '</g>']
save('c-kalk-kohlensaeure', 720, 390, b)

# c-haertearten: total hardness 2,8 mmol/l = 1,8 carbonate hardness + 1,0 permanent hardness; after boiling 1,0 remains
Y = lambda v: 340 - v * 90
c_s_PERM, c_s_CARB = '#a5b4c8', '#ffa94d'
b = [axes(100, 340, 520, Y(3), '', 'Härte in mmol/l (Ca²⁺ + Mg²⁺)', 56)]
for k in range(7):
    v = k / 2; b += [line(94, Y(v), 100, Y(v), INK, 2), txt(88, Y(v) + 5, f'{v:.1f}'.replace('.', ','), 'end', 13)]
b += [rect(150, Y(1), 90, Y(0) - Y(1), c_s_PERM, INK, 2, 0), rect(150, Y(2.8), 90, Y(1) - Y(2.8), c_s_CARB, INK, 2, 0),
      txt(195, Y(0.5) + 6, '1,0', 'middle', 16, True), txt(195, Y(1.9) + 6, '1,8', 'middle', 16, True),
      f'<path d="M250 {Y(2.8)} q10 0 10 10 V{(Y(2.8) + Y(0)) / 2 - 10} q0 10 10 10 q-10 0 -10 10 V{Y(0) - 10} q0 10 -10 10" fill="none" stroke="{INK}" stroke-width="2.2"/>',
      txt(278, (Y(2.8) + Y(0)) / 2 - 4, 'Gesamthärte', 'start', 14, True), txt(278, (Y(2.8) + Y(0)) / 2 + 14, '2,8', 'start', 14, True),
      rect(390, Y(1), 90, Y(0) - Y(1), c_s_PERM, INK, 2, 0), txt(435, Y(0.5) + 6, '1,0', 'middle', 16, True),
      f'<rect x="390" y="{Y(2.8)}" width="90" height="{Y(1) - Y(2.8)}" fill="none" stroke="{c_s_ORA}" stroke-width="2.2" stroke-dasharray="7 5"/>',
      txt(490, Y(2.05), 'als CaCO₃', 'start', 14, True, c_s_ORA), txt(490, Y(2.05) + 18, 'ausgefallen', 'start', 14, True, c_s_ORA),
      txt(195, 362, 'vor dem Kochen', 'middle', 14, True), txt(435, 362, 'nach dem Kochen', 'middle', 14, True),
      rect(120, 392, 18, 18, c_s_CARB, INK, 1.5, 3), txt(146, 406, 'Carbonathärte (HCO₃⁻)', 'start', 14),
      rect(360, 392, 18, 18, c_s_PERM, INK, 1.5, 3), txt(386, 406, 'bleibende Härte (SO₄²⁻, Cl⁻)', 'start', 14)]
save('c-haertearten', 620, 430, b)

# Chemie, org1
# ---------------------------------------------------------------- Chemistry figures, group org1 (CG1, CG2, CG2N, CG3, CG4)
c_o1_RED, c_o1_BLU, c_o1_GRN, c_o1_ORA, c_o1_GRY, c_o1_LGR, c_o1_BRN = '#e03131', '#1c7ed6', '#2f9e44', '#f76707', '#868e96', '#ced4da', '#a0522d'
c_o1_YEL = '#ffe066'
def c_o1_width(c_o1_s, fs):
    """Rough rendered width of a label (tags stripped; sub/superscripts narrower)."""
    plain = ''
    depth = 0
    for ch in c_o1_s:
        if ch == '<': depth += 1
        elif ch == '>': depth -= 1
        elif not depth: plain += ch
    c_o1_w = 0
    for ch in plain:
        if ch in '₀₁₂₃₄₅₆₇₈₉⁺⁻′\'': c_o1_w += 0.42
        elif ch in 'il': c_o1_w += 0.32
        elif ch.isupper(): c_o1_w += 0.74
        else: c_o1_w += 0.6
    return c_o1_w * fs
def c_o1_trim(c_o1_lbl, ux, uy, fs):
    """Distance from an atom centre to the edge of its label box along (ux, uy)."""
    if not c_o1_lbl: return 0
    hw, hh = c_o1_width(c_o1_lbl, fs) / 2 + 3, fs * 0.5 + 3
    return min(hw / abs(ux) if abs(ux) > 1e-6 else 1e9, hh / abs(uy) if abs(uy) > 1e-6 else 1e9)
def c_o1_mol(c_o1_A, c_o1_B, fs=17, c_o1_w=2.4):
    """Structural formula. A: dict key -> (x, y, label, colour); label '' is a bare skeleton vertex.
    B: list of (key1, key2[, order[, colour[, kind]]]); order 1, 2, 3; kind 'wedge', 'dash' (hashed wedge
    from key1 to key2) or 'part' (solid line plus dashed second line, partial double bond)."""
    out = []
    for bd in c_o1_B:
        k1, k2 = bd[0], bd[1]
        order = bd[2] if len(bd) > 2 else 1
        c_o1_col = bd[3] if len(bd) > 3 else INK
        c_o1_kind = bd[4] if len(bd) > 4 else ''
        c_o1_x1, c_o1_y1, l1 = c_o1_A[k1][:3]; x2, y2, l2 = c_o1_A[k2][:3]
        L = math.hypot(x2 - c_o1_x1, y2 - c_o1_y1); ux, uy = (x2 - c_o1_x1) / L, (y2 - c_o1_y1) / L
        c_o1_t1, c_o1_t2 = c_o1_trim(l1, ux, uy, fs), c_o1_trim(l2, ux, uy, fs)
        ax, ay, bx, by = c_o1_x1 + ux * c_o1_t1, c_o1_y1 + uy * c_o1_t1, x2 - ux * c_o1_t2, y2 - uy * c_o1_t2
        nx, ny = -uy, ux
        if c_o1_kind == 'wedge':
            out.append(f'<polygon points="{ax:.1f},{ay:.1f} {bx + nx*6:.1f},{by + ny*6:.1f} {bx - nx*6:.1f},{by - ny*6:.1f}" fill="{c_o1_col}"/>')
            continue
        if c_o1_kind == 'dash':
            c_o1_n = 6
            for c_o1_k in range(1, c_o1_n + 1):
                c_o1_f = c_o1_k / c_o1_n; px, py = ax + (bx - ax) * c_o1_f, ay + (by - ay) * c_o1_f; h = 1 + 5.5 * c_o1_f
                out.append(line(round(px - nx*h, 1), round(py - ny*h, 1), round(px + nx*h, 1), round(py + ny*h, 1), c_o1_col, 2))
            continue
        offs = {1: [0], 2: [-3.6, 3.6], 3: [-5.5, 0, 5.5]}[order]
        for c_o1_k, o in enumerate(offs):
            dash = '5 4' if (c_o1_kind == 'part' and c_o1_k == 1) else ''
            out.append(line(round(ax + nx*o, 1), round(ay + ny*o, 1), round(bx + nx*o, 1), round(by + ny*o, 1), c_o1_col, c_o1_w, dash))
    for c_o1_x, c_o1_y, c_o1_lbl, c_o1_col in c_o1_A.values():
        if c_o1_lbl: out.append(txt(c_o1_x, c_o1_y + fs * 0.36, c_o1_lbl, 'middle', fs, True, c_o1_col))
    return ''.join(out)
def c_o1_panel(c_o1_x, c_o1_y, c_o1_w, h, c_o1_title, c_o1_fill='#ffffff', stroke=c_o1_LGR):
    return rect(c_o1_x, c_o1_y, c_o1_w, h, c_o1_fill, stroke, 1.6, 10) + (txt(c_o1_x + c_o1_w / 2, c_o1_y + 24, c_o1_title, 'middle', 15, True) if c_o1_title else '')
def c_o1_zig(c_o1_x0, c_o1_y0, c_o1_n, c_o1_dx=38, c_o1_dy=22, down=True):
    """Points of a zigzag with n segments starting at (x0, y0)."""
    pts = [(c_o1_x0, c_o1_y0)]
    for c_o1_k in range(c_o1_n):
        c_o1_s = (1 if c_o1_k % 2 == 0 else -1) * (1 if down else -1)
        pts.append((pts[-1][0] + c_o1_dx, pts[-1][1] + c_o1_s * c_o1_dy))
    return pts
def c_o1_carr(c_o1_x1, c_o1_y1, x2, y2, c_o1_col=INK, c_o1_w=2.5, head=10, dash=''):
    """Arrow in any colour."""
    ang = math.atan2(y2 - c_o1_y1, x2 - c_o1_x1)
    c_o1_p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(round(c_o1_x1, 1), round(c_o1_y1, 1), round(x2 - 0.6*head*math.cos(ang), 1), round(y2 - 0.6*head*math.sin(ang), 1), c_o1_col, c_o1_w, dash)
            + f'<polygon points="{" ".join(f"{c_o1_x:.1f},{c_o1_y:.1f}" for c_o1_x, c_o1_y in c_o1_p)}" fill="{c_o1_col}"/>')
def c_o1_eq(c_o1_x1, x2, c_o1_y, c_o1_col=INK, c_o1_w=2.2):
    """Equilibrium arrows (⇌) from x1 to x2 at height y."""
    return (line(c_o1_x1, c_o1_y - 4, x2 - 2, c_o1_y - 4, c_o1_col, c_o1_w) + f'<polygon points="{x2},{c_o1_y - 4} {x2 - 10},{c_o1_y - 10} {x2 - 10},{c_o1_y - 4}" fill="{c_o1_col}"/>'
            + line(c_o1_x1 + 2, c_o1_y + 4, x2, c_o1_y + 4, c_o1_col, c_o1_w) + f'<polygon points="{c_o1_x1},{c_o1_y + 4} {c_o1_x1 + 10},{c_o1_y + 10} {c_o1_x1 + 10},{c_o1_y + 4}" fill="{c_o1_col}"/>')

# c-formelarten: Butan-1-ol as molecular, structural, condensed and skeletal formula
c_o1_b = [c_o1_panel(14, 14, 300, 196, 'Summenformel'), c_o1_panel(326, 14, 300, 196, 'Strukturformel'),
     c_o1_panel(14, 220, 300, 186, 'Halbstrukturformel'), c_o1_panel(326, 220, 300, 186, 'Skelettformel'),
     txt(164, 134, 'C₄H₁₀O', 'middle', 38, True)]
c_o1_A = {'h0': (350, 118, 'H', INK)}
c_o1_B = [('h0', 'c0')]
for c_o1_k in range(4):
    c_o1_x = 392 + c_o1_k * 42
    c_o1_A[f'c{c_o1_k}'] = (c_o1_x, 118, 'C', INK); c_o1_A[f'u{c_o1_k}'] = (c_o1_x, 74, 'H', INK); c_o1_A[f'd{c_o1_k}'] = (c_o1_x, 162, 'H', INK)
    c_o1_B += [(f'c{c_o1_k}', f'u{c_o1_k}'), (f'c{c_o1_k}', f'd{c_o1_k}')]
    if c_o1_k: c_o1_B.append((f'c{c_o1_k-1}', f'c{c_o1_k}'))
c_o1_A['o'] = (560, 118, 'O', c_o1_RED); c_o1_A['ho'] = (602, 118, 'H', c_o1_RED)
c_o1_B += [('c3', 'o'), ('o', 'ho', 1, c_o1_RED)]
c_o1_b += [c_o1_mol(c_o1_A, c_o1_B), txt(476, 196, 'jedes C mit vier Strichen', 'middle', 13, False, c_o1_GRY)]
c_o1_b.append(f'<text x="164" y="322" text-anchor="middle" font-size="19" font-weight="800">CH₃–CH₂–CH₂–CH₂–<tspan fill="{c_o1_RED}">OH</tspan></text>')
c_o1_p = c_o1_zig(372, 312, 4, 46, 27, False)
c_o1_A = {c_o1_k: (c_o1_x, c_o1_y, '', INK) for c_o1_k, (c_o1_x, c_o1_y) in enumerate(c_o1_p[:4])}
c_o1_A[4] = (c_o1_p[4][0] + 8, c_o1_p[4][1], 'OH', c_o1_RED)
c_o1_b.append(c_o1_mol(c_o1_A, [(0, 1), (1, 2), (2, 3), (3, 4)], 18, 3))
for c_o1_k in range(4):
    c_o1_x, c_o1_y = c_o1_p[c_o1_k]
    c_o1_b += [dots([(c_o1_x, c_o1_y)], 4.5, c_o1_GRY), txt(c_o1_x, c_o1_y + (24 if c_o1_k % 2 == 0 else -12), str(4 - c_o1_k), 'middle', 13, True, c_o1_GRY)]
c_o1_b += [txt(476, 384, 'Ecke = C, H an C weggelassen', 'middle', 13, False, c_o1_GRY)]
save('c-formelarten', 640, 420, c_o1_b)

# c-skelettformel-lesen: skeleton of Pentan-2-ol, then each corner filled up with H atoms
c_o1_p = c_o1_zig(42, 120, 4, 46, 28)
c_o1_A = {c_o1_k: (c_o1_x, c_o1_y, '', INK) for c_o1_k, (c_o1_x, c_o1_y) in enumerate(c_o1_p)}
c_o1_A['o'] = (c_o1_p[1][0], c_o1_p[1][1] + 56, 'OH', c_o1_RED)
c_o1_b = [txt(134, 50, 'Skelettformel', 'middle', 15, True), c_o1_mol(c_o1_A, [(0, 1), (1, 2), (2, 3), (3, 4), (1, 'o')], 18, 3),
     txt(134, 240, 'Pentan-2-ol', 'middle', 15, True), c_o1_carr(244, 140, 304, 140, INK, 2.5), txt(274, 126, 'H ergänzen', 'middle', 13, True)]
c_o1_q = c_o1_zig(360, 112, 4, 58, 36)
c_o1_grp = ['CH₃', 'CH', 'CH₂', 'CH₂', 'CH₃']
c_o1_A = {c_o1_k: (c_o1_x, c_o1_y, c_o1_grp[c_o1_k], INK) for c_o1_k, (c_o1_x, c_o1_y) in enumerate(c_o1_q)}
c_o1_A['o'] = (c_o1_q[1][0], c_o1_q[1][1] + 58, 'OH', c_o1_RED)
c_o1_b += [txt(476, 50, 'mit allen H-Atomen', 'middle', 15, True), c_o1_mol(c_o1_A, [(0, 1, 1, c_o1_GRY), (1, 2, 1, c_o1_GRY), (2, 3, 1, c_o1_GRY), (3, 4, 1, c_o1_GRY), (1, 'o', 1, c_o1_GRY)], 17, 3)]
for c_o1_k, (c_o1_x, c_o1_y) in enumerate(c_o1_q):
    c_o1_b.append(txt(c_o1_x, 254, f'{[3, 1, 2, 2, 3][c_o1_k]} H', 'middle', 15, True, c_o1_BLU))
c_o1_b += [line(30, 278, 610, 278, c_o1_LGR, 1.5), txt(320, 304, 'H an einer Ecke = 4 − Zahl der Striche', 'middle', 15, True),
      f'<text x="320" y="334" text-anchor="middle" font-size="15"><tspan fill="{c_o1_BLU}" font-weight="800">3 + 1 + 2 + 2 + 3 = 11 H</tspan> an C, <tspan fill="{c_o1_RED}" font-weight="800">+ 1 H</tspan> am O → <tspan font-weight="800">C₅H₁₂O</tspan></text>']
save('c-skelettformel-lesen', 640, 360, c_o1_b)

# c-carbonyl-familie: what sits on the carbonyl C decides the class (six cards), ether without C=O below
c_o1_b = [txt(340, 30, 'Was hängt am C=O?', 'middle', 16, True)]
c_o1_cards = [('Aldehyd', ('R', INK), ('H', INK), None), ('Keton', ('R', INK), ('R', INK), None), ('Carbonsäure', ('R', INK), ('OH', INK), None),
         ('Ester', ('R', INK), ('O', INK), ('R', INK)), ('Amid', ('R', INK), ('NH₂', c_o1_BLU), None), ('Harnstoff (Diamid)', ('H₂N', c_o1_BLU), ('NH₂', c_o1_BLU), None)]
for c_o1_k, (c_o1_name, c_o1_left, c_o1_right, c_o1_far) in enumerate(c_o1_cards):
    c_o1_x0, c_o1_y0 = 18 + (c_o1_k % 3) * 220, 46 + (c_o1_k // 3) * 154
    c_o1_cx = c_o1_x0 + 104 - (18 if c_o1_far else 0)
    c_o1_A = {'c': (c_o1_cx, c_o1_y0 + 74, 'C', c_o1_RED), 'o': (c_o1_cx, c_o1_y0 + 26, 'O', c_o1_RED),
         'l': (c_o1_cx - 46, c_o1_y0 + 101, c_o1_left[0], c_o1_left[1]), 'r': (c_o1_cx + 46, c_o1_y0 + 101, c_o1_right[0], c_o1_right[1])}
    c_o1_B = [('c', 'o', 2, c_o1_RED), ('c', 'l'), ('c', 'r')]
    if c_o1_far: c_o1_A['f'] = (c_o1_cx + 92, c_o1_y0 + 74, c_o1_far[0], c_o1_far[1]); c_o1_B.append(('r', 'f'))
    c_o1_b += [rect(c_o1_x0, c_o1_y0, 208, 146, '#f8f9fa', c_o1_LGR, 1.6, 12), c_o1_mol(c_o1_A, c_o1_B, 18), txt(c_o1_x0 + 104, c_o1_y0 + 136, c_o1_name, 'middle', 15, True)]
c_o1_A = {'l': (244, 398, 'R', c_o1_GRY), 'o': (290, 374, 'O', c_o1_GRY), 'r': (336, 398, 'R', c_o1_GRY)}
c_o1_b += [line(18, 356, 662, 356, c_o1_LGR, 1.5), rect(200, 362, 290, 52, '#f1f3f5', c_o1_LGR, 1.6, 12), c_o1_mol(c_o1_A, [('l', 'o', 1, c_o1_GRY), ('o', 'r', 1, c_o1_GRY)], 18),
      txt(362, 393, 'Ether: kein C=O', 'start', 15, True, '#495057')]
save('c-carbonyl-familie', 680, 420, c_o1_b)

# c-kohlenwasserstoffe-bau: ethane (tetrahedral), ethene (planar), ethyne (linear) as ball models with angles
def c_o1_arc(c_o1_cx, c_o1_cy, r, a1, a2, c_o1_col=PUR, c_o1_w=2.2):
    """Circular arc around (cx, cy) from angle a1 to a2 (degrees, SVG orientation: positive is clockwise)."""
    c_o1_x1, c_o1_y1 = c_o1_cx + r * math.cos(math.radians(a1)), c_o1_cy + r * math.sin(math.radians(a1))
    x2, y2 = c_o1_cx + r * math.cos(math.radians(a2)), c_o1_cy + r * math.sin(math.radians(a2))
    large = 1 if abs(a2 - a1) > 180 else 0; sweep = 1 if a2 > a1 else 0
    return f'<path d="M{c_o1_x1:.1f} {c_o1_y1:.1f} A{r} {r} 0 {large} {sweep} {x2:.1f} {y2:.1f}" fill="none" stroke="{c_o1_col}" stroke-width="{c_o1_w}"/>'
def c_o1_dir(c_o1_a, L): return L * math.cos(math.radians(c_o1_a)), L * math.sin(math.radians(c_o1_a))
c_o1_C, c_o1_H = '#adb5bd', '#ffffff'
c_o1_b = []
for c_o1_k, (c_o1_title, c_o1_cxs) in enumerate((('Ethan C₂H₆', 120), ('Ethen C₂H₄', 360), ('Ethin C₂H₂', 600))):
    c_o1_b.append(txt(c_o1_cxs, 40, c_o1_title, 'middle', 17, True))
    if c_o1_k < 2: c_o1_b.append(line(c_o1_cxs + 120, 60, c_o1_cxs + 120, 310, c_o1_LGR, 1.5))
c_o1_cy = 160
# ethane: C-C in the plane, per C one H in the plane, one wedge, one hashed
c_o1_c1, c_o1_c2 = (78, c_o1_cy), (162, c_o1_cy)
c_o1_hs = []
for (c_o1_x, c_o1_y), c_o1_s in ((c_o1_c1, 1), (c_o1_c2, -1)):
    for c_o1_a, c_o1_kind in ((-109.5, 'plain'), (145, 'wedge'), (105, 'dash')):
        c_o1_dx, c_o1_dy = c_o1_dir(c_o1_a, 58)
        c_o1_dx *= c_o1_s
        c_o1_hs.append((c_o1_x + c_o1_dx, c_o1_y + c_o1_dy)); c_o1_b.append(bond(c_o1_x, c_o1_y, round(c_o1_dx, 1), round(c_o1_dy, 1), c_o1_kind))
c_o1_b.append(line(*c_o1_c1, *c_o1_c2, INK, 4))
c_o1_b += [atom(hx, hy, 'H', 13, c_o1_H) for hx, hy in c_o1_hs] + [atom(*c_o1_c1, 'C', 20, c_o1_C), atom(*c_o1_c2, 'C', 20, c_o1_C)]
c_o1_b += [c_o1_arc(*c_o1_c1, 32, -109.5, 0), txt(120, 104, '109,5°', 'middle', 15, True, PUR)]
# ethene: planar, 120°
c_o1_c1, c_o1_c2 = (326, c_o1_cy), (394, c_o1_cy)
c_o1_b += [line(c_o1_c1[0], c_o1_cy - 6, c_o1_c2[0], c_o1_cy - 6, INK, 4), line(c_o1_c1[0], c_o1_cy + 6, c_o1_c2[0], c_o1_cy + 6, INK, 4)]
c_o1_hs = []
for (c_o1_x, c_o1_y), c_o1_s in ((c_o1_c1, -1), (c_o1_c2, 1)):
    for c_o1_a in (-60, 60):
        c_o1_dx, c_o1_dy = c_o1_dir(c_o1_a, 58); c_o1_dx *= c_o1_s
        c_o1_hs.append((c_o1_x + c_o1_dx, c_o1_y + c_o1_dy)); c_o1_b.append(line(c_o1_x, c_o1_y, round(c_o1_x + c_o1_dx, 1), round(c_o1_y + c_o1_dy, 1), INK, 4))
c_o1_b += [atom(hx, hy, 'H', 13, c_o1_H) for hx, hy in c_o1_hs] + [atom(*c_o1_c1, 'C', 20, c_o1_C), atom(*c_o1_c2, 'C', 20, c_o1_C)]
c_o1_b += [c_o1_arc(*c_o1_c1, 32, -120, 0), txt(c_o1_c1[0] + 34, c_o1_c1[1] - 42, '120°', 'start', 15, True, PUR)]
# ethyne: linear, 180°
c_o1_c1, c_o1_c2 = (570, c_o1_cy), (630, c_o1_cy)
c_o1_b += [line(c_o1_c1[0], c_o1_cy + o, c_o1_c2[0], c_o1_cy + o, INK, 3.5) for o in (-8, 0, 8)]
c_o1_b += [line(512, c_o1_cy, c_o1_c1[0], c_o1_cy, INK, 4), line(c_o1_c2[0], c_o1_cy, 688, c_o1_cy, INK, 4), atom(512, c_o1_cy, 'H', 13, c_o1_H), atom(688, c_o1_cy, 'H', 13, c_o1_H),
      atom(*c_o1_c1, 'C', 20, c_o1_C), atom(*c_o1_c2, 'C', 20, c_o1_C), c_o1_arc(*c_o1_c1, 30, -180, 0), txt(c_o1_c1[0], c_o1_c1[1] - 40, '180°', 'middle', 15, True, PUR)]
for c_o1_cxs, c_o1_kind, c_o1_form in ((120, 'Einfachbindung, tetraedrisch', 'CₙH₂ₙ₊₂'), (360, 'Doppelbindung, eben', 'CₙH₂ₙ'), (600, 'Dreifachbindung, linear', 'CₙH₂ₙ₋₂')):
    c_o1_b += [txt(c_o1_cxs, 262, c_o1_kind, 'middle', 14), txt(c_o1_cxs, 300, c_o1_form, 'middle', 19, True)]
c_o1_b.append(txt(16, 330, 'Keil: Bindung nach vorn, gestrichelt: nach hinten', 'start', 13, False, c_o1_GRY))
save('c-kohlenwasserstoffe-bau', 720, 340, c_o1_b)

# c-reaktionstypen: substitution (CH4 + Cl2), addition (ethene + Br2), elimination (ethanol -> ethene + water)
c_o1_b = []
for c_o1_k, (c_o1_name, c_o1_fill, c_o1_col) in enumerate((('Substitution', '#d3f9d8', c_o1_GRN), ('Addition', '#ffe8cc', c_o1_BRN), ('Eliminierung', '#d0ebff', c_o1_BLU))):
    c_o1_y = (76, 212, 340)[c_o1_k]
    c_o1_b += [rect(12, c_o1_y - 20, 120, 40, c_o1_fill, c_o1_col, 2, 10), txt(72, c_o1_y + 5, c_o1_name, 'middle', 14, True)]
    if c_o1_k: c_o1_b.append(line(12, (144, 272)[c_o1_k - 1], 708, (144, 272)[c_o1_k - 1], c_o1_LGR, 1.5))
def c_o1_ethene(c_o1_x, c_o1_y, d=48, c_o1_col=INK):
    """H2C=CH2 with the left C at (x, y)."""
    c_o1_A = {'a': (c_o1_x, c_o1_y, 'C', c_o1_col), 'b': (c_o1_x + d, c_o1_y, 'C', c_o1_col)}
    c_o1_B = [('a', 'b', 2, c_o1_col)]
    for c_o1_k, (c_o1_cx, c_o1_s) in enumerate(((c_o1_x, -1), (c_o1_x + d, 1))):
        for j, c_o1_a in enumerate((-60, 60)):
            c_o1_dx, c_o1_dy = c_o1_dir(c_o1_a, 40)
            c_o1_A[f'h{c_o1_k}{j}'] = (c_o1_cx + c_o1_s * c_o1_dx, c_o1_y + c_o1_dy, 'H', c_o1_col); c_o1_B.append(('a' if c_o1_k == 0 else 'b', f'h{c_o1_k}{j}'))
    return c_o1_mol(c_o1_A, c_o1_B, 16)
# row 1
c_o1_y = 76; c_o1_hl = c_o1_ORA
c_o1_A = {'c': (190, c_o1_y, 'C', INK), 'u': (190, c_o1_y - 38, 'H', INK), 'd': (190, c_o1_y + 38, 'H', INK), 'l': (152, c_o1_y, 'H', INK), 'r': (228, c_o1_y, 'H', c_o1_hl)}
c_o1_b += [ring(228, c_o1_y, 13, c_o1_hl, 2, '#fff4e6'), c_o1_mol(c_o1_A, [('c', 'u'), ('c', 'd'), ('c', 'l'), ('c', 'r')], 16), txt(258, c_o1_y + 6, '+', 'middle', 18, True),
      c_o1_mol({'a': (288, c_o1_y, 'Cl', c_o1_GRN), 'b': (338, c_o1_y, 'Cl', c_o1_GRN)}, [('a', 'b', 1, c_o1_GRN)], 16),
      c_o1_carr(366, c_o1_y, 424, c_o1_y), txt(395, c_o1_y - 10, 'Licht', 'middle', 13, True)]
c_o1_A = {'c': (486, c_o1_y, 'C', INK), 'u': (486, c_o1_y - 38, 'H', INK), 'd': (486, c_o1_y + 38, 'H', INK), 'l': (448, c_o1_y, 'H', INK), 'r': (526, c_o1_y, 'Cl', c_o1_GRN)}
c_o1_b += [ring(526, c_o1_y, 15, c_o1_GRN, 2, '#ebfbee'), c_o1_mol(c_o1_A, [('c', 'u'), ('c', 'd'), ('c', 'l'), ('c', 'r')], 16), txt(558, c_o1_y + 6, '+', 'middle', 18, True),
      ring(586, c_o1_y, 13, c_o1_hl, 2, '#fff4e6'), c_o1_mol({'a': (586, c_o1_y, 'H', c_o1_hl), 'b': (632, c_o1_y, 'Cl', c_o1_GRN)}, [('a', 'b')], 16)]
# row 2
c_o1_y = 212
c_o1_b += [c_o1_ethene(190, c_o1_y), txt(276, c_o1_y + 6, '+', 'middle', 18, True),
      c_o1_mol({'a': (306, c_o1_y, 'Br', c_o1_BRN), 'b': (358, c_o1_y, 'Br', c_o1_BRN)}, [('a', 'b', 1, c_o1_BRN)], 16),
      c_o1_carr(384, c_o1_y, 450, c_o1_y), txt(417, c_o1_y + 26, '2 → 1 Molekül', 'middle', 13, False, c_o1_GRY)]
c_o1_A = {'l': (478, c_o1_y, 'Br', c_o1_BRN), 'a': (522, c_o1_y, 'C', INK), 'b': (568, c_o1_y, 'C', INK), 'r': (612, c_o1_y, 'Br', c_o1_BRN),
     'au': (522, c_o1_y - 38, 'H', INK), 'ad': (522, c_o1_y + 38, 'H', INK), 'bu': (568, c_o1_y - 38, 'H', INK), 'bd': (568, c_o1_y + 38, 'H', INK)}
c_o1_b.append(c_o1_mol(c_o1_A, [('l', 'a', 1, c_o1_BRN), ('a', 'b'), ('b', 'r', 1, c_o1_BRN), ('a', 'au'), ('a', 'ad'), ('b', 'bu'), ('b', 'bd')], 16))
# row 3: ethanol with OH (C1) and one H (C2) in a dashed box
c_o1_y = 340
c_o1_A = {'c2': (190, c_o1_y - 14, 'C', INK), 'c1': (238, c_o1_y - 14, 'C', INK), 'h2l': (152, c_o1_y - 14, 'H', INK), 'h2u': (190, c_o1_y - 52, 'H', INK), 'h2d': (190, c_o1_y + 26, 'H', c_o1_BLU),
     'h1u': (238, c_o1_y - 52, 'H', INK), 'h1r': (276, c_o1_y - 14, 'H', INK), 'o': (238, c_o1_y + 26, 'O', c_o1_BLU), 'ho': (276, c_o1_y + 26, 'H', c_o1_BLU)}
c_o1_b += [rect(176, c_o1_y + 11, 114, 30, 'none', c_o1_BLU, 2, 8).replace('/>', ' stroke-dasharray="6 4"/>'),
      c_o1_mol(c_o1_A, [('c2', 'c1'), ('c2', 'h2l'), ('c2', 'h2u'), ('c2', 'h2d', 1, c_o1_BLU), ('c1', 'h1u'), ('c1', 'h1r'), ('c1', 'o', 1, c_o1_BLU), ('o', 'ho', 1, c_o1_BLU)], 16),
      c_o1_carr(310, c_o1_y, 430, c_o1_y), txt(370, c_o1_y - 10, 'H₂SO₄, Hitze', 'middle', 13, True), txt(370, c_o1_y + 26, '1 → 2 Moleküle', 'middle', 13, False, c_o1_GRY),
      c_o1_ethene(476, c_o1_y), txt(570, c_o1_y + 6, '+', 'middle', 18, True), txt(612, c_o1_y + 7, 'H₂O', 'middle', 18, True, c_o1_BLU)]
save('c-reaktionstypen', 720, 420, c_o1_b)

# c-siedepunkte-alkane: boiling points of the unbranched alkanes C1 to C8, gases up to butane
def c_o1_smooth(pts, c_o1_col, c_o1_w=3):
    """Smooth path through the points (Catmull-Rom as cubic Bezier)."""
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(len(pts) - 1):
        p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c_o1_c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c_o1_c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c_o1_c1[0]:.1f} {c_o1_c1[1]:.1f} {c_o1_c2[0]:.1f} {c_o1_c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return f'<path d="{d}" fill="none" stroke="{c_o1_col}" stroke-width="{c_o1_w}" stroke-linecap="round"/>'
c_o1_X = lambda c_o1_n: 100 + (c_o1_n - 0.5) * 62
c_o1_Y = lambda c_o1_v: 286 - (c_o1_v + 200) / 350 * 250
c_o1_bp = [-162, -89, -42, -0.5, 36, 69, 98, 126]
c_o1_b = [arrow(100, 286, 616, 286, 2.2), arrow(100, 286, 100, 22, 2.2),
     f'<text x="36" y="160" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 36 160)">Siedepunkt in °C</text>',
     txt(358, 372, 'Zahl der C-Atome', 'middle', 14, True)]
for c_o1_v in range(-200, 151, 50):
    c_o1_b += [line(94, c_o1_Y(c_o1_v), 100, c_o1_Y(c_o1_v), INK, 2), txt(88, c_o1_Y(c_o1_v) + 5, str(c_o1_v).replace('-', '−'), 'end', 13)]
    if c_o1_v: c_o1_b.append(line(101, c_o1_Y(c_o1_v), 600, c_o1_Y(c_o1_v), '#f1f3f5', 1))
c_o1_names = ['Methan', 'Ethan', 'Propan', 'Butan', 'Pentan', 'Hexan', 'Heptan', 'Octan']
for c_o1_n in range(1, 9):
    c_o1_x = c_o1_X(c_o1_n)
    c_o1_b += [line(c_o1_x, 286, c_o1_x, 292, INK, 2), txt(c_o1_x, 306, str(c_o1_n), 'middle', 13, True),
          f'<text x="{c_o1_x + 4:.1f}" y="320" text-anchor="end" font-size="13" transform="rotate(-30 {c_o1_x + 4:.1f} 320)">{c_o1_names[c_o1_n - 1]}</text>']
c_o1_b += [line(101, c_o1_Y(20), 600, c_o1_Y(20), c_o1_GRY, 1.8, '7 5'), txt(598, c_o1_Y(20) - 8, 'Raumtemperatur (20 °C)', 'end', 13, False, '#495057'),
      c_o1_smooth([(c_o1_X(c_o1_n + 1), c_o1_Y(c_o1_v)) for c_o1_n, c_o1_v in enumerate(c_o1_bp)], c_o1_GRY, 2.5)]
for c_o1_n, c_o1_v in enumerate(c_o1_bp, 1):
    c_o1_col = c_o1_BLU if c_o1_n <= 4 else c_o1_ORA
    c_o1_vs = f'{c_o1_v:g}'.replace('-', '−').replace('.', ',')
    c_o1_lx, c_o1_ly, c_o1_anc = (c_o1_X(c_o1_n) + 11, c_o1_Y(c_o1_v) + 5, 'start') if c_o1_n == 1 else (c_o1_X(c_o1_n) + 9, c_o1_Y(c_o1_v) + 20, 'start') if c_o1_n == 4 else (c_o1_X(c_o1_n) - 9, c_o1_Y(c_o1_v) - 9, 'end')
    c_o1_b += [ring(c_o1_X(c_o1_n), c_o1_Y(c_o1_v), 6, '#ffffff', 2, c_o1_col), txt(c_o1_lx, c_o1_ly, c_o1_vs, c_o1_anc, 13, True, c_o1_col)]
c_o1_b += [txt(c_o1_X(3.4), c_o1_Y(-150), 'gasförmig bei 20 °C', 'middle', 15, True, c_o1_BLU), txt(c_o1_X(3.6), c_o1_Y(80), 'flüssig bei 20 °C', 'middle', 15, True, c_o1_ORA)]
save('c-siedepunkte-alkane', 640, 380, c_o1_b)

# c-name-bauplan: 3-Methylbutan-2-ol split into prefix, parent name and ending, each pointing to its part of the molecule
c_o1_parts = (('3-Methyl', c_o1_ORA, '#fff4e6', 130, 'Vorsilbe', 'Rest + Nummer', 110),
         ('butan', c_o1_BLU, '#e7f5ff', 96, 'Stammname', '4 C, -an = gesättigt', 320),
         ('-2-ol', c_o1_GRN, '#ebfbee', 76, 'Endung', 'OH an C2', 530))
c_o1_b = []; c_o1_x = 320 - (130 + 96 + 76 + 8) / 2
for c_o1_name, c_o1_col, c_o1_fill, c_o1_w, c_o1_t1, c_o1_t2, c_o1_lx in c_o1_parts:
    c_o1_b += [rect(c_o1_x, 18, c_o1_w, 44, c_o1_fill, c_o1_col, 2.2, 8), txt(c_o1_x + c_o1_w / 2, 48, c_o1_name, 'middle', 22, True, c_o1_col),
          line(c_o1_x + c_o1_w / 2, 62, c_o1_lx, 84, c_o1_col, 1.8), rect(c_o1_lx - 95, 84, 190, 48, c_o1_fill, c_o1_col, 1.8, 10),
          txt(c_o1_lx, 104, c_o1_t1, 'middle', 14, True, c_o1_col), txt(c_o1_lx, 123, c_o1_t2, 'middle', 13, False, INK)]
    c_o1_x += c_o1_w + 4
c_o1_cy = 296
c_o1_A = {4: (200, c_o1_cy, 'CH₃', c_o1_BLU), 3: (290, c_o1_cy, 'CH', c_o1_BLU), 2: (380, c_o1_cy, 'CH', c_o1_BLU), 1: (470, c_o1_cy, 'CH₃', c_o1_BLU),
     'm': (290, c_o1_cy - 72, 'CH₃', c_o1_ORA), 'o': (380, c_o1_cy - 72, 'OH', c_o1_GRN)}
c_o1_b += [c_o1_mol(c_o1_A, [(4, 3, 1, c_o1_BLU), (3, 2, 1, c_o1_BLU), (2, 1, 1, c_o1_BLU), (3, 'm', 1, c_o1_ORA), (2, 'o', 1, c_o1_GRN)], 19)]
c_o1_b += [txt(c_o1_A[c_o1_n][0], c_o1_cy + 32, str(c_o1_n), 'middle', 14, True, c_o1_BLU) for c_o1_n in (1, 2, 3, 4)]
c_o1_b += [c_o1_carr(110, 134, 266, 212, c_o1_ORA, 2), c_o1_carr(335, 134, 335, 280, c_o1_BLU, 2), c_o1_carr(530, 134, 404, 212, c_o1_GRN, 2),
      txt(560, 302, 'C₅H₁₂O', 'start', 15, True, c_o1_GRY)]
save('c-name-bauplan', 640, 360, c_o1_b)

# c-hauptkette: 2,4-Dimethylhexan; the longest chain (6 C, red) turns the corner through the ethyl branch
c_o1_y = 204
c_o1_A = {'a': (150, c_o1_y, 'CH₃', '#495057'), 'b': (250, c_o1_y, 'CH', c_o1_RED), 'c': (350, c_o1_y, 'CH₂', c_o1_RED), 'd': (450, c_o1_y, 'CH', c_o1_RED), 'e': (550, c_o1_y, 'CH₃', c_o1_RED),
     'f': (250, c_o1_y - 76, 'CH₂', c_o1_RED), 'g': (250, c_o1_y - 152, 'CH₃', c_o1_RED), 'h': (450, c_o1_y + 80, 'CH₃', '#495057')}
c_o1_b = [rect(106, 172, 488, 66, 'none', c_o1_GRY, 1.6, 14).replace('/>', ' stroke-dasharray="7 5"/>'), txt(594, 162, 'geradeaus nur 5 C', 'end', 13, False, c_o1_GRY),
     c_o1_mol(c_o1_A, [('a', 'b', 1, '#495057'), ('b', 'c', 1, c_o1_RED), ('c', 'd', 1, c_o1_RED), ('d', 'e', 1, c_o1_RED), ('b', 'f', 1, c_o1_RED), ('f', 'g', 1, c_o1_RED), ('d', 'h', 1, '#495057')], 19).replace(f'stroke="{c_o1_RED}" stroke-width="2.4"', f'stroke="{c_o1_RED}" stroke-width="4.5"')]
for c_o1_k, c_o1_n in zip('edcb', (1, 2, 3, 4)): c_o1_b.append(txt(c_o1_A[c_o1_k][0] + 20, c_o1_y + 28, str(c_o1_n), 'middle', 13, True, c_o1_RED))
for c_o1_k, c_o1_n in zip('fg', (5, 6)): c_o1_b.append(txt(c_o1_A[c_o1_k][0] + 38, c_o1_A[c_o1_k][1] + 6, str(c_o1_n), 'middle', 13, True, c_o1_RED))
c_o1_b += [txt(150, 162, 'Methyl', 'middle', 13, True, '#495057'), txt(480, c_o1_y + 86, 'Methyl', 'start', 13, True, '#495057'),
      txt(320, 340, 'Hauptkette: 6 C → Hexan; Methyl an C2 und C4 → 2,4-Dimethylhexan', 'middle', 14, True)]
save('c-hauptkette', 640, 360, c_o1_b)

# c-rangfolge-gruppen: rank order of the functional groups with ending and prefix
c_o1_rows = [('Carbonsäure', '–COOH', '-säure', 'Carboxy-'), ('Ester', '–COO–R', '-oat', '–'), ('Amid', '–CO–NH₂', '-amid', '–'),
        ('Aldehyd', '–CHO', '-al', 'Oxo-'), ('Keton', '&gt;C=O', '-on', 'Oxo-'), ('Alkohol', '–OH', '-ol', 'Hydroxy-'), ('Amin', '–NH₂', '-amin', 'Amino-')]
c_o1_cols = ((64, 'Gruppe', INK), (218, 'Formel', INK), (356, 'Endung', c_o1_GRN), (466, 'Vorsilbe', c_o1_ORA))
c_o1_b = [txt(c_o1_x, 36, h, 'start', 14, True, c_o1_c) for c_o1_x, h, c_o1_c in c_o1_cols] + [line(56, 48, 584, 48, INK, 2)]
for c_o1_k, c_o1_row in enumerate(c_o1_rows):
    c_o1_y = 80 + c_o1_k * 38
    if c_o1_k % 2 == 0: c_o1_b.append(rect(56, c_o1_y - 24, 528, 36, '#f8f9fa', '#f8f9fa', 0, 6))
    for (c_o1_x, c_o1__, c_o1_c), c_o1_v in zip(c_o1_cols, c_o1_row):
        c_o1_b.append(txt(c_o1_x, c_o1_y, c_o1_v, 'start', 15, c_o1_x != 64, c_o1_c if c_o1_x > 300 and c_o1_v != '–' else INK))
c_o1_b += [c_o1_carr(34, 318, 34, 62, INK, 2.5), f'<text x="22" y="190" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 22 190)">Rang</text>',
      line(56, 336, 584, 336, c_o1_LGR, 1.5),
      txt(300, 366, 'Nur Vorsilben: Halogene (Chlor-, Brom-), Alkylreste (Methyl-)', 'middle', 14),
      f'<text x="300" y="404" text-anchor="middle" font-size="15" font-weight="800">HO–CH(CH₃)–COOH → 2-<tspan fill="{c_o1_ORA}">Hydroxy</tspan>propan<tspan fill="{c_o1_GRN}">säure</tspan></text>']
save('c-rangfolge-gruppen', 600, 440, c_o1_b)

# c-alkohol-einteilung: primary, secondary, tertiary alcohol by the C neighbours of the OH-bearing C
c_o1_b = []
c_o1_spec = (('primär', 'Propan-1-ol', 150, {'l': 'CH₂', 'u': 'H', 'r': 'H'}, '1 C-Nachbar, 2 H', 'C₃H₈O'),
        ('sekundär', 'Propan-2-ol', 380, {'l': 'CH₃', 'u': 'H', 'r': 'CH₃'}, '2 C-Nachbarn, 1 H', 'C₃H₈O'),
        ('tertiär', '2-Methylpropan-2-ol', 610, {'l': 'CH₃', 'u': 'CH₃', 'r': 'CH₃'}, '3 C-Nachbarn, 0 H', 'C₄H₁₀O'))
for c_o1_k, (c_o1_t, c_o1_name, c_o1_cx, c_o1_nb, c_o1_cnt, c_o1_f) in enumerate(c_o1_spec):
    c_o1_cy = 150
    c_o1_pos = {'l': (c_o1_cx - 58, c_o1_cy), 'u': (c_o1_cx, c_o1_cy - 56), 'r': (c_o1_cx + 58, c_o1_cy)}
    c_o1_A = {'c': (c_o1_cx, c_o1_cy, 'C', INK), 'o': (c_o1_cx, c_o1_cy + 62, 'OH', c_o1_RED)}
    c_o1_B = [('c', 'o', 1, c_o1_RED)]
    for c_o1_key, c_o1_lbl in c_o1_nb.items():
        c_o1_A[c_o1_key] = (*c_o1_pos[c_o1_key], c_o1_lbl, INK if c_o1_lbl == 'H' else c_o1_BLU); c_o1_B.append(('c', c_o1_key))
    if c_o1_k == 0: c_o1_A['x'] = (c_o1_cx - 114, c_o1_cy, 'CH₃', INK); c_o1_B.append(('l', 'x'))
    c_o1_b += [txt(c_o1_cx, 34, c_o1_t, 'middle', 17, True), txt(c_o1_cx, 56, c_o1_name, 'middle', 13), ring(c_o1_cx, c_o1_cy, 17, '#f59f00', 2, c_o1_YEL), c_o1_mol(c_o1_A, c_o1_B, 18),
          txt(c_o1_cx, 266, c_o1_cnt, 'middle', 15, True), txt(c_o1_cx, 290, c_o1_f, 'middle', 14, False, c_o1_GRY)]
    if c_o1_k: c_o1_b.append(line((268, 496)[c_o1_k - 1], 30, (268, 496)[c_o1_k - 1], 296, c_o1_LGR, 1.5))
save('c-alkohol-einteilung', 720, 320, c_o1_b)

# c-oxidationsreihe: primary alcohol -> aldehyde -> acid, secondary -> ketone, tertiary not oxidised; oxidation numbers of the functional C
def c_o1_form(c_o1_x, c_o1_y, pre, fun, c_o1_name, oz, fs=18):
    """Condensed formula pre + fun starting at x, name above, oxidation-number badge under the first C of fun."""
    bx = c_o1_x + c_o1_width(pre, fs) + 0.37 * fs
    return (txt(c_o1_x, c_o1_y, pre + fun, 'start', fs, True) + txt(c_o1_x, c_o1_y - 30, c_o1_name, 'start', 13, False, '#495057')
            + line(bx, c_o1_y + 6, bx, c_o1_y + 14, c_o1_GRY, 1.5) + ring(bx, c_o1_y + 30, 15, PUR, 2, '#e5dbff') + txt(bx, c_o1_y + 35, oz, 'middle', 13, True))
def c_o1_stop(c_o1_x, c_o1_y, note):
    return (c_o1_carr(c_o1_x, c_o1_y, c_o1_x + 48, c_o1_y) + line(c_o1_x + 58, c_o1_y - 9, c_o1_x + 76, c_o1_y + 9, c_o1_RED, 4) + line(c_o1_x + 58, c_o1_y + 9, c_o1_x + 76, c_o1_y - 9, c_o1_RED, 4)
            + txt(c_o1_x + 86, c_o1_y + 5, note, 'start', 14, True, c_o1_RED))
c_o1_b = []
for c_o1_k, (c_o1_lbl, c_o1_fill) in enumerate((('primär', '#d3f9d8'), ('sekundär', '#fff3bf'), ('tertiär', '#ffe3e3'))):
    c_o1_y = 84 + c_o1_k * 116
    c_o1_b += [rect(12, c_o1_y - 22, 92, 36, c_o1_fill, INK, 1.6, 10), txt(58, c_o1_y + 2, c_o1_lbl, 'middle', 14, True)]
    if c_o1_k: c_o1_b.append(line(12, c_o1_y - 62, 708, c_o1_y - 62, c_o1_LGR, 1.5))
c_o1_y = 84
c_o1_b += [c_o1_form(122, c_o1_y, 'CH₃–', 'CH₂–OH', 'Ethanol', '−1'), c_o1_carr(250, c_o1_y - 6, 312, c_o1_y - 6), txt(281, c_o1_y - 16, 'Oxidation', 'middle', 13, True),
      c_o1_form(322, c_o1_y, 'CH₃–', 'CHO', 'Ethanal', '+1'), c_o1_carr(420, c_o1_y - 6, 482, c_o1_y - 6), txt(451, c_o1_y - 16, 'Oxidation', 'middle', 13, True),
      c_o1_form(492, c_o1_y, 'CH₃–', 'COOH', 'Essigsäure', '+3')]
c_o1_y = 200
c_o1_b += [c_o1_form(122, c_o1_y, 'CH₃–', 'CH(OH)–CH₃', 'Propan-2-ol', '0'), c_o1_carr(300, c_o1_y - 6, 362, c_o1_y - 6), txt(331, c_o1_y - 16, 'Oxidation', 'middle', 13, True),
      c_o1_form(372, c_o1_y, 'CH₃–', 'CO–CH₃', 'Propanon', '+2'), c_o1_stop(500, c_o1_y - 6, 'kein H am C')]
c_o1_y = 316
c_o1_b += [c_o1_form(122, c_o1_y, '(CH₃)₃', 'C–OH', '2-Methylpropan-2-ol', '+1'), c_o1_stop(250, c_o1_y - 6, 'keine Oxidation')]
c_o1_b.append(txt(360, 390, 'Kreis: Oxidationszahl des C-Atoms mit der funktionellen Gruppe; jeder Schritt +2', 'middle', 13, False, '#495057'))
save('c-oxidationsreihe', 720, 400, c_o1_b)

# c-halbacetal: aldehyde + alcohol -> hemiacetal; 5-hydroxypentanal closes a six-membered ring the same way
c_o1_y = 112
c_o1_A = {'c': (84, c_o1_y, 'C', INK), 'o': (84, c_o1_y - 50, 'O', c_o1_RED), 'r': (42, c_o1_y + 26, 'R', INK), 'h': (126, c_o1_y + 26, 'H', INK)}
c_o1_b = [txt(340, 30, 'Aldehyd + Alkohol ⇌ Halbacetal', 'middle', 15, True), c_o1_mol(c_o1_A, [('c', 'o', 2, c_o1_RED), ('c', 'r'), ('c', 'h')], 18),
     txt(166, c_o1_y + 6, '+', 'middle', 20, True),
     c_o1_mol({'h': (200, c_o1_y, 'H', INK), 'o': (242, c_o1_y, 'O', c_o1_BLU), 'r': (286, c_o1_y, 'R′', INK)}, [('h', 'o'), ('o', 'r')], 18),
     c_o1_eq(320, 384, c_o1_y), txt(352, c_o1_y + 30, 'Addition,', 'middle', 13, False, '#495057'), txt(352, c_o1_y + 47, 'kein Wasser frei', 'middle', 13, False, '#495057')]
c_o1_A = {'c': (466, c_o1_y, 'C', INK), 'r': (420, c_o1_y, 'R', INK), 'h': (466, c_o1_y - 50, 'H', INK), 'o': (466, c_o1_y + 52, 'O', c_o1_RED), 'oh': (508, c_o1_y + 52, 'H', INK),
     'ob': (512, c_o1_y, 'O', c_o1_BLU), 'rb': (556, c_o1_y, 'R′', INK)}
c_o1_b += [ring(466, c_o1_y, 17, '#f59f00', 2, c_o1_YEL), c_o1_mol(c_o1_A, [('c', 'r'), ('c', 'h'), ('c', 'o', 1, c_o1_RED), ('o', 'oh'), ('c', 'ob'), ('ob', 'rb')], 18),
      lab(480, c_o1_y + 12, 548, c_o1_y + 58, 'Halbacetal-C', 'start', True)]
c_o1_b.append(line(20, 206, 660, 206, c_o1_LGR, 1.5))
def c_o1_hexpos(c_o1_cx, c_o1_cy, r): return [(c_o1_cx + r * math.cos(math.radians(c_o1_a)), c_o1_cy + r * math.sin(math.radians(c_o1_a))) for c_o1_a in (-30, -90, -150, 150, 90, 30)]
# open chain, bent: C1 upper right, C2..C5, the C5 hydroxyl O where the ring O will be
c_o1_P = c_o1_hexpos(150, 318, 66)
c_o1_A = {1: (*c_o1_P[0], 'C', c_o1_RED), 2: (*c_o1_P[1], 'CH₂', INK), 3: (*c_o1_P[2], 'CH₂', INK), 4: (*c_o1_P[3], 'CH₂', INK), 5: (*c_o1_P[4], 'CH₂', INK), 'o5': (*c_o1_P[5], 'O', c_o1_BLU),
     'h5': (c_o1_P[5][0] + 42, c_o1_P[5][1], 'H', INK), 'o1': (c_o1_P[0][0] + 46, c_o1_P[0][1], 'O', c_o1_RED), 'h1': (c_o1_P[0][0], c_o1_P[0][1] - 44, 'H', INK)}
c_o1_b += [c_o1_mol(c_o1_A, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 'o5'), ('o5', 'h5'), (1, 'o1', 2, c_o1_RED), (1, 'h1')], 17),
      f'<path d="M{c_o1_P[5][0] + 8:.1f} {c_o1_P[5][1] - 14:.1f} Q{c_o1_P[5][0] + 30:.1f} {(c_o1_P[0][1] + c_o1_P[5][1]) / 2:.1f} {c_o1_P[0][0] + 10:.1f} {c_o1_P[0][1] + 16:.1f}" fill="none" stroke="{c_o1_BLU}" stroke-width="2.2"/>',
      f'<polygon points="{c_o1_P[0][0] + 10:.1f},{c_o1_P[0][1] + 15:.1f} {c_o1_P[0][0] + 9:.1f},{c_o1_P[0][1] + 28:.1f} {c_o1_P[0][0] + 19:.1f},{c_o1_P[0][1] + 23:.1f}" fill="{c_o1_BLU}"/>']
c_o1_b += [txt(150 + (px - 150) * 0.56, 318 + (py - 318) * 0.56 + 5, str(c_o1_n), 'middle', 13, True, c_o1_GRY) for c_o1_n, (px, py) in zip((1, 2, 3, 4, 5), c_o1_P[:5])]
c_o1_b += [
      txt(150, 412, '5-Hydroxypentanal', 'middle', 14, True), c_o1_carr(300, 318, 376, 318), txt(338, 306, 'Ringschluss', 'middle', 13, True)]
# ring
c_o1_Q = c_o1_hexpos(520, 318, 66)
c_o1_A = {1: (*c_o1_Q[0], 'C', INK), 2: (*c_o1_Q[1], 'CH₂', INK), 3: (*c_o1_Q[2], 'CH₂', INK), 4: (*c_o1_Q[3], 'CH₂', INK), 5: (*c_o1_Q[4], 'CH₂', INK), 'o': (*c_o1_Q[5], 'O', c_o1_BLU),
     'oh': (c_o1_Q[0][0] + 54, c_o1_Q[0][1], 'OH', c_o1_RED), 'h': (c_o1_Q[0][0], c_o1_Q[0][1] - 44, 'H', INK)}
c_o1_b += [ring(*c_o1_Q[0], 17, '#f59f00', 2, c_o1_YEL), c_o1_mol(c_o1_A, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 'o'), ('o', 1, 1, c_o1_BLU), (1, 'oh', 1, c_o1_RED), (1, 'h')], 17),
      txt(520, 412, 'Sechsring: 5 C + 1 O', 'middle', 14, True)]
c_o1_b += [txt(520 + (px - 520) * 0.56, 318 + (py - 318) * 0.56 + 5, str(c_o1_n), 'middle', 13, True, c_o1_GRY) for c_o1_n, (px, py) in zip((1, 2, 3, 4, 5), c_o1_Q[:5])]
save('c-halbacetal', 680, 420, c_o1_b)

# c-veresterung: acetic acid + ethanol <=> ethyl ethanoate + water; water from acid OH + alcohol H; cut at C(=O)-O
c_o1_y = 96
c_o1_A = {'m': (28, c_o1_y, 'CH₃', INK), 'c': (70, c_o1_y, 'C', INK), 'od': (70, c_o1_y - 46, 'O', INK), 'o': (118, c_o1_y, 'O', c_o1_BLU), 'h': (152, c_o1_y, 'H', c_o1_BLU),
     'ha': (198, c_o1_y, 'H', c_o1_BLU), 'oa': (232, c_o1_y, 'O', c_o1_GRN), 'c1': (272, c_o1_y, 'CH₂', INK), 'c2': (318, c_o1_y, 'CH₃', INK)}
c_o1_b = [rect(104, c_o1_y - 17, 108, 34, 'none', c_o1_BLU, 2, 8).replace('/>', ' stroke-dasharray="6 4"/>'),
     c_o1_mol(c_o1_A, [('m', 'c'), ('c', 'od', 2), ('c', 'o'), ('o', 'h', 1, c_o1_BLU), ('ha', 'oa'), ('oa', 'c1'), ('c1', 'c2')], 16),
     txt(175, c_o1_y + 6, '+', 'middle', 18, True), c_o1_eq(342, 414, c_o1_y), txt(377, c_o1_y - 26, 'Kondensation (H⁺)', 'middle', 13, True), txt(377, c_o1_y + 32, 'Hydrolyse', 'middle', 13, True)]
c_o1_A = {'m': (444, c_o1_y, 'CH₃', INK), 'c': (486, c_o1_y, 'C', INK), 'od': (486, c_o1_y - 46, 'O', INK), 'o': (526, c_o1_y, 'O', c_o1_GRN), 'c1': (566, c_o1_y, 'CH₂', INK), 'c2': (612, c_o1_y, 'CH₃', INK)}
c_o1_b += [c_o1_mol(c_o1_A, [('m', 'c'), ('c', 'od', 2), ('c', 'o'), ('o', 'c1'), ('c1', 'c2')], 16), txt(640, c_o1_y + 6, '+', 'middle', 18, True), txt(680, c_o1_y + 6, 'H₂O', 'middle', 16, True, c_o1_BLU),
      f'<path d="M158 {c_o1_y + 17} V{c_o1_y + 56} H680 V{c_o1_y + 24}" fill="none" stroke="{c_o1_BLU}" stroke-width="1.6" stroke-dasharray="5 4"/>',
      f'<polygon points="680,{c_o1_y + 16} 675,{c_o1_y + 26} 685,{c_o1_y + 26}" fill="{c_o1_BLU}"/>',
      txt(24, 34, 'Essigsäure', 'start', 13, False, '#495057'), txt(194, 34, 'Ethanol', 'start', 13, False, '#495057'),
      line(20, 178, 700, 178, c_o1_LGR, 1.5), txt(360, 206, 'Ester zerlegen: Schnitt zwischen Carbonyl-C und Brücken-O', 'middle', 14, True)]
c_o1_y = 266
c_o1_A = {'m': (190, c_o1_y, 'CH₃', INK), 'c': (244, c_o1_y, 'C', INK), 'od': (244, c_o1_y - 50, 'O', INK), 'o': (304, c_o1_y, 'O', c_o1_GRN), 'c1': (356, c_o1_y, 'CH₂', INK), 'c2': (412, c_o1_y, 'CH₃', INK)}
c_o1_b += [c_o1_mol(c_o1_A, [('m', 'c'), ('c', 'od', 2), ('c', 'o'), ('o', 'c1'), ('c1', 'c2')], 19), line(274, c_o1_y - 34, 274, c_o1_y + 30, c_o1_RED, 3, '7 5'),
      txt(262, c_o1_y + 52, '+ OH → Säure (Teil mit C=O)', 'end', 14, True, '#495057'), txt(288, c_o1_y + 52, '+ H → Alkohol', 'start', 14, True, '#495057'),
      txt(590, c_o1_y - 6, 'Ethylethanoat', 'middle', 15, True), txt(590, c_o1_y + 16, '(Essigsäureethylester)', 'middle', 13, False, '#495057')]
save('c-veresterung', 720, 360, c_o1_b)

# c-amidbildung: acetic acid + methylamine -> N-methylacetamide + water; planar amide group with partial C-N double bond
c_o1_y = 96
c_o1_A = {'m': (28, c_o1_y, 'CH₃', INK), 'c': (70, c_o1_y, 'C', INK), 'od': (70, c_o1_y - 46, 'O', INK), 'o': (118, c_o1_y, 'O', c_o1_BLU), 'h': (152, c_o1_y, 'H', c_o1_BLU),
     'ha': (198, c_o1_y, 'H', c_o1_BLU), 'n': (234, c_o1_y, 'N', c_o1_BLU), 'hn': (234, c_o1_y + 40, 'H', INK), 'c1': (278, c_o1_y, 'CH₃', INK)}
c_o1_b = [rect(104, c_o1_y - 17, 108, 34, 'none', c_o1_BLU, 2, 8).replace('/>', ' stroke-dasharray="6 4"/>'),
     c_o1_mol(c_o1_A, [('m', 'c'), ('c', 'od', 2), ('c', 'o'), ('o', 'h', 1, c_o1_BLU), ('ha', 'n'), ('n', 'hn'), ('n', 'c1')], 16),
     txt(175, c_o1_y + 6, '+', 'middle', 18, True), c_o1_carr(312, c_o1_y, 376, c_o1_y),
     txt(24, 34, 'Essigsäure', 'start', 13, False, '#495057'), txt(194, 34, 'Methylamin', 'start', 13, False, '#495057'), txt(398, 34, 'N-Methylacetamid', 'start', 13, False, '#495057')]
c_o1_A = {'m': (404, c_o1_y, 'CH₃', INK), 'c': (446, c_o1_y, 'C', INK), 'od': (446, c_o1_y - 46, 'O', INK), 'n': (488, c_o1_y, 'N', c_o1_BLU), 'hn': (488, c_o1_y + 40, 'H', INK), 'c1': (532, c_o1_y, 'CH₃', INK)}
c_o1_b += [c_o1_mol(c_o1_A, [('m', 'c'), ('c', 'od', 2), ('c', 'n'), ('n', 'hn'), ('n', 'c1')], 16), txt(570, c_o1_y + 6, '+', 'middle', 18, True), txt(612, c_o1_y + 6, 'H₂O', 'middle', 16, True, c_o1_BLU),
      f'<path d="M158 {c_o1_y + 17} V{c_o1_y + 64} H612 V{c_o1_y + 24}" fill="none" stroke="{c_o1_BLU}" stroke-width="1.6" stroke-dasharray="5 4"/>',
      f'<polygon points="612,{c_o1_y + 16} 607,{c_o1_y + 26} 617,{c_o1_y + 26}" fill="{c_o1_BLU}"/>', line(20, 186, 700, 186, c_o1_LGR, 1.5)]
# enlarged amide group in its plane
c_o1_cx, c_o1_cy = 230, 274
c_o1_b.append('<polygon points="150,204 400,204 370,370 120,370" fill="#f1f3f5" stroke="#ced4da" stroke-width="1.6"/>')
c_o1_A = {'c': (c_o1_cx, c_o1_cy, 'C', INK), 'o': (c_o1_cx, c_o1_cy - 54, 'O', INK), 'ca': (c_o1_cx - 56, c_o1_cy + 32, 'CH₃', INK), 'n': (c_o1_cx + 58, c_o1_cy + 32, 'N', c_o1_BLU),
     'hn': (c_o1_cx + 58, c_o1_cy + 84, 'H', INK), 'cb': (c_o1_cx + 114, c_o1_cy, 'CH₃', INK)}
c_o1_b += [c_o1_mol(c_o1_A, [('c', 'o', 2), ('c', 'ca'), ('c', 'n', 2, INK, 'part'), ('n', 'hn'), ('n', 'cb')], 19),
      dots([(c_o1_cx + 36, c_o1_cy + 58), (c_o1_cx + 44, c_o1_cy + 64)], 3.2, c_o1_BLU),
      f'<path d="M{c_o1_cx + 30} {c_o1_cy + 66} Q{c_o1_cx + 4} {c_o1_cy + 50} {c_o1_cx + 22} {c_o1_cy + 26}" fill="none" stroke="{c_o1_RED}" stroke-width="2"/>',
      f'<polygon points="{c_o1_cx + 25},{c_o1_cy + 20} {c_o1_cx + 16},{c_o1_cy + 27} {c_o1_cx + 26},{c_o1_cy + 31}" fill="{c_o1_RED}"/>',
      txt(388, 226, 'eben', 'end', 14, True, c_o1_GRY),
      txt(440, 248, 'C–N: Teil-Doppelbindung', 'start', 15, True), txt(440, 284, 'C–N nicht frei drehbar', 'start', 15, True),
      txt(440, 320, 'N nicht basisch', 'start', 15, True, c_o1_BLU), txt(440, 350, 'Elektronenpaar am N wird geteilt', 'start', 13, False, '#495057')]
save('c-amidbildung', 720, 380, c_o1_b)

# c-phosphodiester: a phosphate links C3' of one deoxyribose to C5' of the next, one negative charge
def c_o1_sugar(c_o1_c3x, c_o1_c3y, r=46):
    """Deoxyribose pentagon (ring O on top) placed so that C3' sits at (c3x, c3y); returns the vertex dict."""
    c_o1_cx, c_o1_cy = c_o1_c3x - r * math.cos(math.radians(126)), c_o1_c3y - r * math.sin(math.radians(126))
    c_o1_v = {c_o1_n: (c_o1_cx + r * math.cos(math.radians(c_o1_a)), c_o1_cy + r * math.sin(math.radians(c_o1_a))) for c_o1_n, c_o1_a in (('O', -90), ('1', -18), ('2', 54), ('3', 126), ('4', 198))}
    return c_o1_v
c_o1_POR = '#e8590c'
c_o1_b = []
for c_o1_top, (c_o1_c3x, c_o1_c3y) in ((True, (300, 150)), (False, (358, 432))):
    c_o1_v = c_o1_sugar(c_o1_c3x, c_o1_c3y)
    c_o1_A = {'O': (*c_o1_v['O'], 'O', INK), **{c_o1_k: (*c_o1_v[c_o1_k], '', INK) for c_o1_k in '1234'}}
    c_o1_c5 = (c_o1_v['4'][0] - 40, c_o1_v['4'][1] - 34) if c_o1_top else None
    c_o1_b.append(c_o1_mol(c_o1_A, [('O', '1'), ('1', '2'), ('2', '3'), ('3', '4'), ('4', 'O')], 17, 3))
    c_o1_x1, c_o1_y1 = c_o1_v['1']
    c_o1_b += [line(c_o1_x1, c_o1_y1, c_o1_x1 + 24, c_o1_y1, INK, 3), rect(c_o1_x1 + 24, c_o1_y1 - 16, 62, 32, '#e7f5ff', c_o1_BLU, 2, 8), txt(c_o1_x1 + 55, c_o1_y1 + 5, 'Base', 'middle', 14, True)]
    for c_o1_k, (c_o1_dx, c_o1_dy, c_o1_anc) in {'1': (0, -14, 'middle'), '2': (8, 22, 'start'), '3': (-10, 20, 'end'), '4': (-10, 22, 'end')}.items():
        c_o1_b.append(txt(c_o1_v[c_o1_k][0] + c_o1_dx, c_o1_v[c_o1_k][1] + c_o1_dy, f'C{c_o1_k}′', c_o1_anc, 13, True, '#495057'))
    if c_o1_top:
        c_o1_A = {'4': (*c_o1_v['4'], '', INK), 'c5': (240, 62, 'CH₂', INK)}
        c_o1_b += [c_o1_mol(c_o1_A, [('4', 'c5')], 17, 3), txt(240, 40, 'C5′', 'middle', 13, True, '#495057')]
        c_o1_b.append(line(214, 62, 186, 62, c_o1_GRY, 2.5, '4 4'))
    else:
        c_o1_b.append(line(c_o1_c3x, c_o1_c3y, c_o1_c3x, 476, c_o1_GRY, 2.5, '4 4'))
        c_o1_lower4 = c_o1_v['4']
c_o1_A = {'c3': (300, 150, '', INK), 'o3': (300, 202, 'O', c_o1_POR), 'p': (300, 256, '', INK), 'od': (240, 256, 'O', INK), 'om': (360, 256, f'O<tspan fill="{c_o1_RED}">⁻</tspan>', INK),
     'o5': (300, 310, 'O', c_o1_POR), 'c5': (300, 360, 'CH₂', INK), 'c4': (*c_o1_lower4, '', INK)}
c_o1_b += [c_o1_mol(c_o1_A, [('c3', 'o3', 1, c_o1_POR), ('o3', 'p', 1, c_o1_POR), ('p', 'od', 2), ('p', 'om'), ('p', 'o5', 1, c_o1_POR), ('o5', 'c5', 1, c_o1_POR), ('c5', 'c4')], 18, 3.5),
      ring(300, 256, 16, c_o1_POR, 2.5, '#ffe8cc'), txt(300, 262, 'P', 'middle', 18, True),
      txt(268, 384, 'C5′', 'end', 13, True, '#495057'),
      txt(318, 207, 'Ester an C3′', 'start', 13, True, c_o1_POR), txt(318, 315, 'Ester an C5′', 'start', 13, True, c_o1_POR),
      f'<path d="M222 190 h-8 v130 h8" fill="none" stroke="{c_o1_POR}" stroke-width="2.5"/>',
      txt(204, 244, 'Phosphodiester:', 'end', 14, True, c_o1_POR), txt(204, 264, 'zwei', 'end', 14, True, c_o1_POR), txt(204, 284, 'Esterbindungen', 'end', 14, True, c_o1_POR),
      txt(384, 261, '(bei pH 7)', 'start', 13, False, c_o1_RED)]
save('c-phosphodiester', 560, 480, c_o1_b)

# Chemie, org2
# ---------------------------------------------------------------- Chemistry figures, group org2 (CG5, CG6, CG7, CG8, CG9, CG9S)
c_o2_RED, c_o2_BLU, c_o2_GRN, c_o2_ORA, c_o2_GRY, c_o2_LGR, c_o2_DGR = '#e03131', '#1c7ed6', '#2f9e44', '#f76707', '#868e96', '#ced4da', '#495057'
def c_o2_width(c_o2_s, fs):
    """Rough rendered width of a label (tags stripped; sub/superscripts narrower)."""
    plain, depth = '', 0
    for ch in c_o2_s:
        if ch == '<': depth += 1
        elif ch == '>': depth -= 1
        elif not depth: plain += ch
    c_o2_w = 0
    for ch in plain:
        if ch in '₀₁₂₃₄₅₆₇₈₉⁺⁻′\'': c_o2_w += 0.42
        elif ch in 'il': c_o2_w += 0.32
        elif ch.isupper(): c_o2_w += 0.74
        else: c_o2_w += 0.6
    return c_o2_w * fs
def c_o2_trim(c_o2_lbl, ux, uy, fs):
    """Distance from an atom centre to the edge of its label box along (ux, uy)."""
    if not c_o2_lbl: return 0
    hw, hh = c_o2_width(c_o2_lbl, fs) / 2 + 3, fs * 0.5 + 3
    return min(hw / abs(ux) if abs(ux) > 1e-6 else 1e9, hh / abs(uy) if abs(uy) > 1e-6 else 1e9)
def c_o2_mol(c_o2_A, c_o2_B, fs=17, c_o2_w=2.4):
    """Structural formula. A: dict key -> (x, y, label, colour); label '' is a bare skeleton vertex.
    B: list of (key1, key2[, order[, colour[, kind]]]); order 1, 2, 3; kind 'in' puts the second line of a
    double bond on the left side of key1 -> key2 only (skeleton style), 'part' draws it dashed."""
    out = []
    for bd in c_o2_B:
        k1, k2 = bd[0], bd[1]
        order = bd[2] if len(bd) > 2 else 1
        c_o2_col = bd[3] if len(bd) > 3 else INK
        c_o2_kind = bd[4] if len(bd) > 4 else ''
        x1, y1, l1 = c_o2_A[k1][:3]; x2, y2, l2 = c_o2_A[k2][:3]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        t1, t2 = c_o2_trim(l1, ux, uy, fs), c_o2_trim(l2, ux, uy, fs)
        ax, ay, bx, by = x1 + ux * t1, y1 + uy * t1, x2 - ux * t2, y2 - uy * t2
        nx, ny = -uy, ux
        if c_o2_kind == 'in':
            out.append(line(round(ax, 1), round(ay, 1), round(bx, 1), round(by, 1), c_o2_col, c_o2_w))
            sh = 0.16 * L
            out.append(line(round(ax + ux * sh + nx * 7, 1), round(ay + uy * sh + ny * 7, 1), round(bx - ux * sh + nx * 7, 1), round(by - uy * sh + ny * 7, 1), c_o2_col, c_o2_w))
            continue
        offs = {1: [0], 2: [-3.6, 3.6], 3: [-5.5, 0, 5.5]}[order]
        for c_o2_k, o in enumerate(offs):
            dash = '5 4' if (c_o2_kind == 'part' and c_o2_k == 1) else ''
            out.append(line(round(ax + nx*o, 1), round(ay + ny*o, 1), round(bx + nx*o, 1), round(by + ny*o, 1), c_o2_col, c_o2_w, dash))
    for x, y, c_o2_lbl, c_o2_col in c_o2_A.values():
        if c_o2_lbl: out.append(txt(x, y + fs * 0.36, c_o2_lbl, 'middle', fs, True, c_o2_col))
    return ''.join(out)
def c_o2_head(x, y, ang, c_o2_col, head=10):
    return f'<polygon points="{x:.1f},{y:.1f} {x - head*math.cos(ang - .45):.1f},{y - head*math.sin(ang - .45):.1f} {x - head*math.cos(ang + .45):.1f},{y - head*math.sin(ang + .45):.1f}" fill="{c_o2_col}"/>'
def c_o2_carr(x1, y1, x2, y2, c_o2_col=INK, c_o2_w=2.5, head=10, dash='', both=False):
    """Straight arrow in any colour; both=True gives a double-headed arrow."""
    ang = math.atan2(y2 - y1, x2 - x1); s = 0.6 * head if both else 0
    return (line(round(x1 + s*math.cos(ang), 1), round(y1 + s*math.sin(ang), 1), round(x2 - 0.6*head*math.cos(ang), 1), round(y2 - 0.6*head*math.sin(ang), 1), c_o2_col, c_o2_w, dash)
            + c_o2_head(x2, y2, ang, c_o2_col, head) + (c_o2_head(x1, y1, ang + math.pi, c_o2_col, head) if both else ''))
def c_o2_qarr(x0, y0, cx, cy, x2, y2, c_o2_col=c_o2_RED, c_o2_w=2.2, head=9):
    """Curved arrow (quadratic Bézier from (x0, y0) over (cx, cy) to (x2, y2)), head at the end."""
    return (f'<path d="M{x0:.1f} {y0:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{c_o2_col}" stroke-width="{c_o2_w}"/>'
            + c_o2_head(x2, y2, math.atan2(y2 - cy, x2 - cx), c_o2_col, head))
def c_o2_arc(cx, cy, r, a1, a2, c_o2_col=INK, c_o2_w=2.5, head=11):
    """Circular arc arrow from angle a1 to a2 (degrees, screen sense: a2 > a1 runs clockwise), head at a2."""
    p1 = (cx + r*math.cos(math.radians(a1)), cy + r*math.sin(math.radians(a1)))
    p2 = (cx + r*math.cos(math.radians(a2)), cy + r*math.sin(math.radians(a2)))
    big = 1 if abs(a2 - a1) > 180 else 0; sweep = 1 if a2 > a1 else 0
    tang = math.radians(a2) + (math.pi / 2 if a2 > a1 else -math.pi / 2)
    return (f'<path d="M{p1[0]:.1f} {p1[1]:.1f} A{r} {r} 0 {big} {sweep} {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{c_o2_col}" stroke-width="{c_o2_w}"/>'
            + c_o2_head(p2[0] + 3*math.cos(tang), p2[1] + 3*math.sin(tang), tang, c_o2_col, head))
def c_o2_eq(x1, x2, y, c_o2_col=INK, c_o2_w=2.2):
    """Equilibrium arrows (⇌) from x1 to x2 at height y."""
    return (line(x1, y - 4, x2 - 2, y - 4, c_o2_col, c_o2_w) + f'<polygon points="{x2},{y - 4} {x2 - 10},{y - 10} {x2 - 10},{y - 4}" fill="{c_o2_col}"/>'
            + line(x1 + 2, y + 4, x2, y + 4, c_o2_col, c_o2_w) + f'<polygon points="{x1},{y + 4} {x1 + 10},{y + 10} {x1 + 10},{y + 4}" fill="{c_o2_col}"/>')
def c_o2_veq(x, y1, y2, c_o2_col=INK, c_o2_w=2.2):
    """Vertical equilibrium arrows from y1 down to y2 and back."""
    return (line(x + 4, y1, x + 4, y2 - 2, c_o2_col, c_o2_w) + f'<polygon points="{x + 4},{y2} {x + 10},{y2 - 10} {x + 4},{y2 - 10}" fill="{c_o2_col}"/>'
            + line(x - 4, y1 + 2, x - 4, y2, c_o2_col, c_o2_w) + f'<polygon points="{x - 4},{y1} {x - 10},{y1 + 10} {x - 4},{y1 + 10}" fill="{c_o2_col}"/>')
def c_o2_lp(x, y, ang, d=17, c_o2_col=INK):
    """Free electron pair as two dots at distance d from (x, y) in direction ang (degrees)."""
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return dots([(x + ux*d - uy*4.5, y + uy*d + ux*4.5), (x + ux*d + uy*4.5, y + uy*d - ux*4.5)], 2.6, c_o2_col)
def c_o2_charge(x, y, sign, c_o2_col=INK):
    return ring(x, y, 8, c_o2_col, 1.6, '#ffffff') + txt(x, y + 5, '+' if sign > 0 else '−', 'middle', 15, True, c_o2_col)
def c_o2_bg(x, y, w, h, fill='#ffffff'): return rect(x, y, w, h, fill, 'none', 0, 4)
def c_o2_box(x, y, w, h, text, fill='#ffffff', stroke=INK, sub=None, size=15):
    """Rounded box with a bold line and an optional smaller second line."""
    out = rect(x, y, w, h, fill, stroke, 2, 10)
    if sub: return out + txt(x + w/2, y + h/2 - 3, text, 'middle', size, True) + txt(x + w/2, y + h/2 + 15, sub, 'middle', 13)
    return out + txt(x + w/2, y + h/2 + 5, text, 'middle', size, True)
def c_o2_rot(x, y, text, size=15, bold=True, c_o2_col=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{c_o2_col}"{" font-weight=\"800\"" if bold else ""} transform="rotate(-90 {x} {y})">{text}</text>'
def c_o2_haworth(cx, cy, subs, sx=70, sy=34, L=28, Li=14, fs=15, fill='#f3f0ff'):
    """Haworth formula of a pyranose: ring O at the back right, C1 right, C2 and C3 in front (thick edge), C4 left,
    C5 at the back left. subs: dict 1..5 -> (label up, label down, colour up, colour down); every ring C gets one
    substituent above and one below the ring plane. Bonds that point into the ring (C2, C3 up; C5 down) are short (Li)."""
    P = {'O': (cx + 0.4*sx, cy - sy), 1: (cx + sx, cy), 2: (cx + 0.52*sx, cy + sy), 3: (cx - 0.52*sx, cy + sy), 4: (cx - sx, cy), 5: (cx - 0.4*sx, cy - sy)}
    pts = ' '.join(f'{P[k][0]:.1f},{P[k][1]:.1f}' for k in (5, 'O', 1, 2, 3, 4))
    out = [f'<polygon points="{pts}" fill="{fill}" stroke="none"/>']
    for k1, k2, w in ((5, 'O', 2.4), ('O', 1, 2.4), (1, 2, 4.5), (2, 3, 7.5), (3, 4, 4.5), (4, 5, 2.4)):
        (x1, y1), (x2, y2) = P[k1], P[k2]
        if k1 == 'O': x1, y1 = x1 + (x2 - x1) * 0.22, y1 + (y2 - y1) * 0.22
        if k2 == 'O': x2, y2 = x2 - (x2 - x1) * 0.22, y2 - (y2 - y1) * 0.22
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>')
    out.append(txt(P['O'][0], P['O'][1] + fs * 0.36, 'O', 'middle', fs + 1, True, c_o2_RED))
    for k, (up, dn, cu, cd) in subs.items():
        x, y = P[k]
        lu, ld = (Li if k in (2, 3) else L), (Li if k == 5 else L)
        out += [line(x, y - 2, x, y - lu, INK, 2.2), line(x, y + 2, x, y + ld, INK, 2.2),
                txt(x, y - lu - (3 if lu == Li else 4), up, 'middle', fs, True, cu), txt(x, y + ld + fs * 0.82 + 1, dn, 'middle', fs, True, cd)]
    return ''.join(out)

# c-benzol-hydrierwaerme: hydrogenation enthalpies to cyclohexane; benzene lies about 150 kJ/mol below the imagined cyclohexatriene
c_o2_Y = lambda e: 330 - e * 0.68
c_o2_b = [arrow(72, 342, 72, 40, 2.5), c_o2_rot(50, 190, 'Energie')]
for c_o2_e, c_o2_col, c_o2_dash, c_o2_dbl, c_o2_circ, c_o2_name, c_o2_sub in (
        (360, c_o2_GRY, '9 6', (0, 2, 4), False, 'Cyclohexatrien', '(gedacht: 3 feste C=C)'),
        (208, c_o2_BLU, '', (), True, 'Benzol', ''), (0, INK, '', (), False, 'Cyclohexan', '')):
    c_o2_y = c_o2_Y(c_o2_e)
    c_o2_b += [line(92, c_o2_y, 410, c_o2_y, c_o2_col, 3.5, c_o2_dash), hexagon(448, c_o2_y, 24, c_o2_dbl, c_o2_circ),
               txt(484, c_o2_y + (0 if c_o2_sub else 6), c_o2_name, 'start', 16, True, c_o2_col if c_o2_col != c_o2_GRY else c_o2_DGR)]
    if c_o2_sub: c_o2_b.append(txt(484, c_o2_y + 20, c_o2_sub, 'start', 13, False, c_o2_DGR))
c_o2_b += [c_o2_carr(120, c_o2_Y(360) + 4, 120, c_o2_Y(0) - 3, c_o2_GRY, 2.6, 12, '8 5'),
           txt(130, 268, 'erwartet', 'start', 15, True, c_o2_DGR), txt(130, 288, '3 · 120 = 360 kJ/mol', 'start', 14, False, c_o2_DGR),
           c_o2_carr(320, c_o2_Y(208) + 4, 320, c_o2_Y(0) - 3, c_o2_BLU, 3, 12),
           txt(330, 268, 'gemessen', 'start', 15, True, c_o2_BLU), txt(330, 288, '≈ 208 kJ/mol', 'start', 14, False, c_o2_BLU),
           c_o2_carr(212, c_o2_Y(360) + 4, 212, c_o2_Y(208) - 4, c_o2_RED, 2.6, 10, '', True),
           txt(224, 132, 'Mesomerieenergie', 'start', 15, True, c_o2_RED), txt(224, 152, '≈ 150 kJ/mol', 'start', 14, False, c_o2_RED),
           rect(92, 360, 356, 48, '#f8f9fa', c_o2_LGR, 1.5, 8), hexagon(124, 384, 16, (0,)), c_o2_carr(148, 384, 184, 384, INK, 2, 8), hexagon(208, 384, 16),
           txt(236, 389, 'eine C=C: 120 kJ/mol', 'start', 14, True)]
save('c-benzol-hydrierwaerme', 640, 420, c_o2_b)

# c-amid-mesomerie: the two resonance structures of the peptide group, both in one plane; C-N 133 pm
c_o2_b = [c_o2_carr(306, 186, 376, 186, INK, 2.6, 11, '', True)]
for c_o2_k in (0, 1):
    c_o2_dx = 370 * c_o2_k
    c_o2_c = (142 + c_o2_dx, 150)
    c_o2_A = {'c': (*c_o2_c, 'C', INK), 'o': (c_o2_c[0], c_o2_c[1] - 70, 'O', c_o2_RED), 'ca': (c_o2_c[0] - 60.6, c_o2_c[1] + 35, 'Cα', INK),
              'n': (c_o2_c[0] + 60.6, c_o2_c[1] + 35, 'N', c_o2_BLU), 'h': (c_o2_c[0] + 60.6, c_o2_c[1] + 100, 'H', INK), 'cb': (c_o2_c[0] + 121.2, c_o2_c[1], 'Cα', INK)}
    c_o2_ox, c_o2_oy = c_o2_A['o'][:2]; c_o2_nx, c_o2_ny = c_o2_A['n'][:2]
    c_o2_b.append(f'<polygon points="{c_o2_dx + 58},{62} {c_o2_dx + 298},{62} {c_o2_dx + 270},{280} {c_o2_dx + 30},{280}" fill="#e7f5ff" stroke="#a5d8ff" stroke-width="1.6"/>')
    c_o2_b.append(txt(c_o2_dx + 262, 272, 'eine Ebene', 'end', 13, True, c_o2_BLU))
    if c_o2_k == 0:
        c_o2_b += [c_o2_mol(c_o2_A, [('c', 'o', 2), ('c', 'ca'), ('c', 'n'), ('n', 'h'), ('n', 'cb')], 18),
                   c_o2_lp(c_o2_ox, c_o2_oy, 210), c_o2_lp(c_o2_ox, c_o2_oy, 330), c_o2_lp(c_o2_nx, c_o2_ny, 270, 18, c_o2_BLU),
                   c_o2_qarr(c_o2_nx + 3, c_o2_ny - 27, c_o2_nx - 6, c_o2_ny - 62, c_o2_nx - 31, c_o2_ny - 27),
                   c_o2_qarr(c_o2_ox - 10, c_o2_oy + 36, c_o2_ox - 40, c_o2_oy + 30, c_o2_ox - 14, c_o2_oy + 12),
                   txt(c_o2_dx + 165, 40, 'Grenzformel 1', 'middle', 15, True)]
    else:
        c_o2_b += [c_o2_mol(c_o2_A, [('c', 'o'), ('c', 'ca'), ('c', 'n', 2), ('n', 'h'), ('n', 'cb')], 18),
                   c_o2_lp(c_o2_ox, c_o2_oy, 180), c_o2_lp(c_o2_ox, c_o2_oy, 270), c_o2_lp(c_o2_ox, c_o2_oy, 0),
                   c_o2_charge(c_o2_ox + 22, c_o2_oy - 20, -1, c_o2_RED), c_o2_charge(c_o2_nx + 2, c_o2_ny - 26, 1, c_o2_BLU),
                   txt(c_o2_dx + 165, 40, 'Grenzformel 2', 'middle', 15, True)]
c_o2_b += [txt(340, 312, 'C–N: 133 pm (Einfachbindung 147 pm): teils Doppelbindung, nicht drehbar', 'middle', 14, True)]
save('c-amid-mesomerie', 680, 330, c_o2_b)

# c-aromaten-namen: six simple aromatics, substituent at the top vertex, name and formula below
c_o2_b = []
for c_o2_k, (c_o2_name, c_o2_sub, c_o2_grp, c_o2_col) in enumerate((
        ('Benzol', 'C₆H₆', '', INK), ('Toluol', 'Methylbenzol, C₇H₈', 'CH₃', c_o2_GRY), ('Phenol', 'C₆H₅OH', 'OH', c_o2_RED),
        ('Anilin', 'Aminobenzol, C₆H₅NH₂', 'NH₂', c_o2_BLU), ('Benzoesäure', 'C₆H₅COOH', 'COOH', c_o2_ORA), ('Salicylsäure', '2-Hydroxybenzoesäure', 'COOH', c_o2_ORA))):
    c_o2_cx, c_o2_cy = 120 + 240 * (c_o2_k % 3), 128 + 210 * (c_o2_k // 3)
    c_o2_b.append(hexagon(c_o2_cx, c_o2_cy, 38, (), True))
    if c_o2_grp:
        c_o2_b.append(c_o2_mol({'v': (c_o2_cx, c_o2_cy - 38, '', INK), 's': (c_o2_cx, c_o2_cy - 74, c_o2_grp, c_o2_col)}, [('v', 's', 1, INK)], 17, 3))
    if c_o2_k == 5:
        c_o2_vx, c_o2_vy = c_o2_cx + 38 * math.cos(math.radians(-30)), c_o2_cy - 19
        c_o2_b += [c_o2_mol({'v': (c_o2_vx, c_o2_vy, '', INK), 's': (c_o2_vx + 36, c_o2_vy - 21, 'OH', c_o2_RED)}, [('v', 's', 1, INK)], 17, 3),
                   txt(c_o2_cx - 13, c_o2_cy - 44, '1', 'middle', 13, True, c_o2_GRY), txt(c_o2_vx + 4, c_o2_vy + 22, '2', 'start', 13, True, c_o2_GRY)]
    c_o2_b += [txt(c_o2_cx, c_o2_cy + 68, c_o2_name, 'middle', 17, True), txt(c_o2_cx, c_o2_cy + 90, c_o2_sub, 'middle', 14, False, c_o2_DGR)]
c_o2_b.append(line(30, 236, 690, 236, c_o2_LGR, 1.5))
save('c-aromaten-namen', 720, 440, c_o2_b)

# c-glucose-haworth: D-glucose in the Fischer projection closes to the alpha and beta ring (Haworth formulas)
c_o2_b = [rect(98, 34, 54, 26, 'none', c_o2_GRN, 2.2, 6), rect(169, 220, 40, 26, 'none', c_o2_GRN, 2.2, 6),
          fischer(125, '', 96, [('H', 'OH'), ('HO', 'H'), ('H', 'OH'), ('H', '')], 'CH₂OH', 46),
          txt(125, 52, 'CHO', 'middle', 15, True, c_o2_GRN), txt(175, 239, 'OH', 'start', 15, True, c_o2_GRN)]
for c_o2_k, c_o2_y in enumerate((52, 96, 142, 188, 234, 282)):
    c_o2_b.append(txt(26, c_o2_y + 5, f'C{c_o2_k + 1}', 'middle', 13, True, c_o2_GRY))
c_o2_b += [c_o2_carr(226, 196, 312, 196, INK, 2.8, 12), txt(268, 182, 'Ringschluss', 'middle', 14, True),
           txt(268, 218, 'C5–OH greift', 'middle', 13, False, c_o2_DGR), txt(268, 235, 'C1 an', 'middle', 13, False, c_o2_DGR),
           rect(16, 330, 290, 62, '#ffffff', c_o2_GRY, 1.6, 8).replace('/>', ' stroke-dasharray="6 4"/>'),
           txt(161, 355, 'Fischer → Haworth (C2 bis C4):', 'middle', 14, True), txt(161, 377, 'rechts → unten, links → oben', 'middle', 14, False)]
for c_o2_cy, c_o2_up, c_o2_dn, c_o2_name, c_o2_frac in ((104, 'H', 'OH', 'α-D-Glucose', '≈ 1/3'), (312, 'OH', 'H', 'β-D-Glucose', '≈ 2/3')):
    c_o2_b += [c_o2_haworth(430, c_o2_cy, {1: (c_o2_up, c_o2_dn, c_o2_GRN if c_o2_up == 'OH' else INK, c_o2_GRN if c_o2_dn == 'OH' else INK),
                                          2: ('H', 'OH', INK, INK), 3: ('OH', 'H', INK, INK), 4: ('H', 'OH', INK, INK), 5: ('CH₂OH', 'H', INK, INK)}),
               txt(540, c_o2_cy - 4, c_o2_name, 'start', 16, True), txt(540, c_o2_cy + 18, c_o2_frac, 'start', 15, True, c_o2_GRN)]
c_o2_b += [c_o2_veq(456, 194, 232), txt(472, 210, 'über die', 'start', 13, False, c_o2_DGR), txt(472, 226, 'offene Kette', 'start', 13, False, c_o2_DGR),
           txt(540, 50, 'OH am C1 unten', 'start', 13, False, c_o2_DGR), txt(540, 258, 'OH am C1 oben', 'start', 13, False, c_o2_DGR)]
save('c-glucose-haworth', 720, 420, c_o2_b)

# c-disaccharide: maltose, lactose, sucrose as ring symbols with their glycosidic bond; free anomeric C1 in green
def c_o2_sug(cx, cy, c_o2_lbl, fill, five=False, nums=()):
    """Ring symbol: pyranose hexagon (ring O back right, C1 right, C4 left) or furanose pentagon (ring O top, C2 left)."""
    if five: P = {'O': (0, -26), 2: (-40, -4), 3: (-25, 26), 4: (25, 26), 5: (40, -4)}; order = ('O', 5, 4, 3, 2)
    else: P = {'O': (22, -24), 1: (48, 0), 2: (22, 24), 3: (-22, 24), 4: (-48, 0), 5: (-22, -24)}; order = ('O', 1, 2, 3, 4, 5)
    pts = ' '.join(f'{cx + P[k][0]},{cy + P[k][1]}' for k in order)
    out = [f'<polygon points="{pts}" fill="{fill}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>', ring(cx + P['O'][0], cy + P['O'][1], 9, 'none', 0, '#ffffff'),
           txt(cx + P['O'][0], cy + P['O'][1] + 5.5, 'O', 'middle', 15, True, c_o2_RED), txt(cx, cy + 6 + (4 if five else 0), c_o2_lbl, 'middle', 15, True)]
    for c_o2_n, dx, dy in nums: out.append(txt(cx + P[c_o2_n][0] + dx, cy + P[c_o2_n][1] + dy, str(c_o2_n), 'middle', 13, True, c_o2_GRY))
    return ''.join(out)
c_o2_b = []
for c_o2_k, (c_o2_name, c_o2_parts, c_o2_l, c_o2_r, c_o2_bond, c_o2_down, c_o2_red) in enumerate((
        ('Maltose', 'Glucose + Glucose', ('Glc', '#d0ebff'), ('Glc', '#d0ebff'), 'α-1,4', True, True),
        ('Lactose', 'Galactose + Glucose', ('Gal', '#fff3bf'), ('Glc', '#d0ebff'), 'β-1,4', False, True),
        ('Saccharose', 'Glucose + Fructose', ('Glc', '#d0ebff'), ('Fru', '#ffe8cc'), 'α-1,β-2', True, False))):
    c_o2_cy = 92 + 140 * c_o2_k
    c_o2_five = c_o2_r[0] == 'Fru'
    c_o2_x2 = 438 if c_o2_five else 430
    c_o2_end = (c_o2_x2 - 40, c_o2_cy - 4) if c_o2_five else (c_o2_x2 - 48, c_o2_cy)
    c_o2_oy = c_o2_cy + (26 if c_o2_down else -26)
    c_o2_ox = (288 + c_o2_end[0]) / 2
    c_o2_b += [txt(24, c_o2_cy, c_o2_name, 'start', 17, True), txt(24, c_o2_cy + 22, c_o2_parts, 'start', 13, False, c_o2_DGR),
               c_o2_sug(240, c_o2_cy, c_o2_l[0], c_o2_l[1], False, ((1, 4, -14),)),
               c_o2_sug(c_o2_x2, c_o2_cy, c_o2_r[0], c_o2_r[1], c_o2_five, ((2, -4, -14),) if c_o2_five else ((4, -4, -14), (1, 4, -14))),
               c_o2_mol({'a': (288, c_o2_cy, '', INK), 'o': (c_o2_ox, c_o2_oy, 'O', INK), 'e': (*c_o2_end, '', INK)}, [('a', 'o'), ('o', 'e')], 16, 2.6),
               txt(c_o2_ox, c_o2_cy + (-22 if c_o2_down else 30), c_o2_bond, 'middle', 15, True, PUR)]
    if c_o2_red:
        c_o2_b += [ring(c_o2_x2 + 48, c_o2_cy, 8, c_o2_GRN, 2, c_o2_GRN), txt(c_o2_x2 + 62, c_o2_cy + 5, 'frei', 'start', 14, True, c_o2_GRN),
                   txt(560, c_o2_cy + 6, 'reduzierend', 'start', 16, True, c_o2_GRN)]
    else:
        c_o2_b.append(txt(548, c_o2_cy + 6, 'nicht reduzierend', 'start', 16, True, c_o2_RED))
    if c_o2_k: c_o2_b.append(line(20, c_o2_cy - 70, 700, c_o2_cy - 70, c_o2_LGR, 1.5))
c_o2_b.append(txt(360, 466, 'alle drei: C₁₂H₂₂O₁₁; Saccharose: beide anomeren C-Atome gebunden', 'middle', 14, False, c_o2_DGR))
save('c-disaccharide', 720, 480, c_o2_b)

# c-polysaccharide: amylose helix with iodine, branched glycogen, cellulose chains linked by hydrogen bonds
def c_o2_hx(cx, cy, r, fill='#e9ecef', stroke=INK, w=1.6):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in on_ring(cx, cy, r, 6, 0))}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
c_o2_b = [line(240, 30, 240, 330, c_o2_LGR, 1.5), line(480, 30, 480, 330, c_o2_LGR, 1.5)]
# amylose: six glucose units per turn
c_o2_P = [(120 + 42 * math.sin(c_o2_t / 6 * 2 * math.pi), 62 + c_o2_t * 15, math.cos(c_o2_t / 6 * 2 * math.pi)) for c_o2_t in range(14)]
c_o2_S = [(120 + 42 * math.sin(c_o2_t / 60 * 2 * math.pi), 62 + c_o2_t * 1.5, math.cos(c_o2_t / 60 * 2 * math.pi)) for c_o2_t in range(131)]
for c_o2_front in (False, True):
    c_o2_part = []
    for c_o2_x, c_o2_y, c_o2_z in c_o2_S + [(0, 0, -9 if c_o2_front else 9)]:
        if (c_o2_z > 0) == c_o2_front: c_o2_part.append((c_o2_x, c_o2_y))
        elif c_o2_part:
            c_o2_b.append(curve(c_o2_part, '#868e96' if c_o2_front else '#dee2e6', 4)); c_o2_part = []
    c_o2_b += [c_o2_hx(c_o2_x, c_o2_y, 9, '#e9ecef' if c_o2_front else '#f8f9fa', INK if c_o2_front else '#adb5bd') for c_o2_x, c_o2_y, c_o2_z in c_o2_P if (c_o2_z > 0) == c_o2_front]
    if not c_o2_front: c_o2_b.append(dots([(120, 80 + 36 * c_o2_k) for c_o2_k in range(6)], 6.5, PUR))
c_o2_b += [lab(124, 116, 192, 100, 'Iod', 'start', True), txt(28, 70, 'α-1,4', 'start', 15, True),
           txt(120, 300, 'Amylose', 'middle', 16, True), txt(120, 320, 'Schraube, unverzweigt', 'middle', 13, False, c_o2_DGR)]
# glycogen: chains of units, a new branch (alpha-1,6) every few units
c_o2_G = []
def c_o2_seg(x, y, ang, n):
    pts = [(x + 15 * c_o2_i * math.cos(math.radians(ang)), y + 15 * c_o2_i * math.sin(math.radians(ang))) for c_o2_i in range(1, n + 1)]
    c_o2_G.append(((x, y), pts)); return pts
c_o2_trunk = c_o2_seg(360, 265, -90, 10)
for c_o2_i, c_o2_ang, c_o2_n, c_o2_subs in ((0, -150, 6, ((3, -90, 3),)), (1, -30, 6, ((3, -90, 3),)), (3, -150, 3, ((1, -90, 2),)), (4, -30, 3, ((1, -90, 2),)), (9, -150, 2, ()), (9, -30, 2, ())):
    c_o2_br = c_o2_seg(*c_o2_trunk[c_o2_i], c_o2_ang, c_o2_n)
    for c_o2_j, c_o2_a2, c_o2_m in c_o2_subs: c_o2_seg(*c_o2_br[c_o2_j], c_o2_a2, c_o2_m)
for (c_o2_x0, c_o2_y0), c_o2_pts in c_o2_G:
    c_o2_b.append(curve([(c_o2_x0, c_o2_y0)] + c_o2_pts, '#868e96', 2.2))
c_o2_b += [''.join(ring(c_o2_x, c_o2_y, 6.5, INK, 1.4, '#ced4da') for c_o2_x, c_o2_y in [c_o2_q for _, c_o2_ps in c_o2_G for c_o2_q in c_o2_ps] + [(360, 265)])]
c_o2_ends = [c_o2_ps[-1] for _, c_o2_ps in c_o2_G]
c_o2_b += [ring(c_o2_x, c_o2_y, 6.5, INK, 1.4, '#495057') for c_o2_x, c_o2_y in c_o2_ends]
c_o2_bp = c_o2_trunk[3]
c_o2_b += [ring(c_o2_bp[0], c_o2_bp[1], 13, c_o2_RED, 2.4), lab(c_o2_bp[0] + 13, c_o2_bp[1] + 2, 418, 254, 'α-1,6', 'start', True),
           lab(360, 250, 300, 262, 'α-1,4', 'end', True), lab(*max((c_o2_q for c_o2_q in c_o2_ends if c_o2_q[0] > 360), key=lambda c_o2_q: -c_o2_q[1]), 414, 66, 'Enden', 'start', True)]
c_o2_b += [txt(360, 300, 'Glykogen', 'middle', 16, True), txt(360, 320, 'stark verzweigt, viele Enden', 'middle', 13, False, c_o2_DGR)]
# cellulose: straight chains, every second unit flipped, H-bridges between the chains
for c_o2_j, c_o2_y in enumerate((100, 170, 240)):
    c_o2_b.append(line(500, c_o2_y, 700, c_o2_y, INK, 2))
    for c_o2_i in range(8):
        c_o2_x = 509 + c_o2_i * 26
        c_o2_s = -1 if c_o2_i % 2 == 0 else 1
        c_o2_b += [line(c_o2_x, c_o2_y, c_o2_x, c_o2_y + c_o2_s * 18, INK, 2), c_o2_hx(c_o2_x, c_o2_y, 10, '#e9ecef')]
    if c_o2_j < 2:
        for c_o2_i in range(1, 8, 2):
            c_o2_x = 509 + c_o2_i * 26
            c_o2_b.append(line(c_o2_x, c_o2_y + 20, c_o2_x, c_o2_y + 52, c_o2_BLU, 2.2, '4 4'))
c_o2_b += [txt(600, 64, 'β-1,4', 'middle', 15, True), txt(600, 290, 'Cellulose', 'middle', 16, True), txt(600, 310, 'gestreckt, H-Brücken (blau)', 'middle', 13, False, c_o2_DGR),
           txt(600, 328, 'jede 2. Einheit gedreht', 'middle', 13, False, c_o2_DGR)]
save('c-polysaccharide', 720, 350, c_o2_b)

# c-aminosaeure-ladung: glycine below pKs 2.3 cation, between zwitterion, above 9.6 anion; IEP about 6
c_o2_X = lambda ph: 60 + ph * 42
c_o2_b = ['<defs><linearGradient id="c-o2-ga"><stop offset="0" stop-color="#ffe3e3"/><stop offset="1" stop-color="#f1f3f5"/></linearGradient>'
          '<linearGradient id="c-o2-gb"><stop offset="0" stop-color="#f1f3f5"/><stop offset="1" stop-color="#e7f5ff"/></linearGradient></defs>',
          rect(c_o2_X(0), 62, c_o2_X(2.3) - c_o2_X(0), 186, '#ffe3e3', 'none', 0, 0), rect(c_o2_X(2.3), 62, c_o2_X(9.6) - c_o2_X(2.3), 186, '#f1f3f5', 'none', 0, 0),
          rect(c_o2_X(9.6), 62, c_o2_X(14) - c_o2_X(9.6), 186, '#e7f5ff', 'none', 0, 0),
          rect(c_o2_X(1.8), 62, c_o2_X(1) - c_o2_X(0), 186, 'url(#c-o2-ga)', 'none', 0, 0), rect(c_o2_X(9.1), 62, c_o2_X(1) - c_o2_X(0), 186, 'url(#c-o2-gb)', 'none', 0, 0),
          c_o2_carr(c_o2_X(0), 250, c_o2_X(14) + 22, 250, INK, 2.2), txt(c_o2_X(14) + 30, 256, 'pH', 'start', 16, True)]
for c_o2_ph in range(0, 15, 2):
    c_o2_b += [line(c_o2_X(c_o2_ph), 250, c_o2_X(c_o2_ph), 257, INK, 2), txt(c_o2_X(c_o2_ph), 274, str(c_o2_ph), 'middle', 14)]
for c_o2_ph, c_o2_l in ((2.3, '2,3'), (9.6, '9,6')):
    c_o2_b += [line(c_o2_X(c_o2_ph), 44, c_o2_X(c_o2_ph), 250, INK, 2, '6 4'),
               f'<text x="{c_o2_X(c_o2_ph)}" y="36" text-anchor="middle" font-size="15" font-weight="800">pK<tspan font-size="11" dy="4">s</tspan><tspan dy="-4" dx="4">= {c_o2_l}</tspan></text>']
for c_o2_cx, c_o2_top, c_o2_bot, c_o2_ch, c_o2_tc, c_o2_bc in ((c_o2_X(1.15), 'COOH', 'H₃N⁺', '+1', INK, c_o2_BLU), (c_o2_X(5.95), 'COO⁻', 'H₃N⁺', '0  (Zwitterion)', c_o2_RED, c_o2_BLU),
                                                        (c_o2_X(11.8), 'COO⁻', 'H₂N', '−1', c_o2_RED, INK)):
    c_o2_b += [c_o2_mol({'t': (c_o2_cx, 92, c_o2_top, c_o2_tc), 'm': (c_o2_cx, 136, 'CH₂', INK), 'u': (c_o2_cx, 180, c_o2_bot, c_o2_bc)}, [('t', 'm'), ('m', 'u')], 16),
               txt(c_o2_cx, 230, c_o2_ch, 'middle', 18, True, {'+1': c_o2_BLU, '−1': c_o2_RED}.get(c_o2_ch, INK))]
c_o2_b += [f'<polygon points="{c_o2_X(6)},{280} {c_o2_X(6) - 7},{292} {c_o2_X(6) + 7},{292}" fill="{PUR}"/>', txt(c_o2_X(6), 310, 'IEP ≈ 6', 'middle', 14, True, PUR)]
save('c-aminosaeure-ladung', 720, 320, c_o2_b)

# c-denaturierung-hydrolyse: native folded chain of 20 units, unfolded chain (still whole), hydrolysed fragments (still 20 units)
def c_o2_beads(pts, c_o2_join=True):
    out = [line(round(pts[c_o2_i][0], 1), round(pts[c_o2_i][1], 1), round(pts[c_o2_i + 1][0], 1), round(pts[c_o2_i + 1][1], 1), INK, 2.4) for c_o2_i in range(len(pts) - 1)] if c_o2_join else []
    return ''.join(out) + ''.join(ring(round(c_o2_x, 1), round(c_o2_y, 1), 8, INK, 1.8, '#b2f2bb') for c_o2_x, c_o2_y in pts)
c_o2_N = [(60, 90), (78, 102), (60, 114), (78, 126), (60, 138), (78, 150), (60, 162), (72, 184), (94, 192), (116, 182), (124, 160), (108, 144), (100, 122),
          (108, 100), (128, 88), (146, 104), (148, 126), (140, 148), (148, 170), (134, 190)]
c_o2_N = [(102 + (c_o2_x - 104) * 1.25, 146 + (c_o2_y - 140) * 1.25) for c_o2_x, c_o2_y in c_o2_N]
c_o2_b = [''.join(line(c_o2_N[c_o2_i][0], c_o2_N[c_o2_i][1], c_o2_N[c_o2_j][0], c_o2_N[c_o2_j][1], c_o2_BLU, 2, '3 3') for c_o2_i, c_o2_j in ((0, 3), (2, 5), (3, 12), (10, 17), (9, 19))),
          c_o2_beads(c_o2_N)]
c_o2_F = [(280 + 160 * c_o2_t / 400, 150 + 62 * math.sin(c_o2_t / 400 * 3 * math.pi) * (0.6 + 0.4 * math.cos(c_o2_t / 400 * 5))) for c_o2_t in range(401)]
c_o2_cum = [0]
for c_o2_i in range(1, 401): c_o2_cum.append(c_o2_cum[-1] + math.dist(c_o2_F[c_o2_i - 1], c_o2_F[c_o2_i]))
c_o2_D = []
for c_o2_k in range(20):
    c_o2_s = c_o2_cum[-1] * c_o2_k / 19
    c_o2_D.append(c_o2_F[min(range(401), key=lambda c_o2_i: abs(c_o2_cum[c_o2_i] - c_o2_s))])
c_o2_b.append(c_o2_beads(c_o2_D))
for c_o2_x0, c_o2_y0, c_o2_a, c_o2_n in ((572, 80, 10, 3), (652, 86, -10, 2), (566, 130, -8, 4), (672, 132, 0, 1),
                                        (574, 180, 12, 3), (652, 184, -12, 2), (580, 228, 0, 1), (622, 232, -10, 4)):
    c_o2_b.append(c_o2_beads([(c_o2_x0 + 19 * c_o2_i * math.cos(math.radians(c_o2_a)), c_o2_y0 + 19 * c_o2_i * math.sin(math.radians(c_o2_a))) for c_o2_i in range(c_o2_n)]))
c_o2_b += [c_o2_carr(176, 150, 266, 150, c_o2_ORA, 3, 12), txt(221, 120, 'Hitze, Säure,', 'middle', 13, True, c_o2_ORA), txt(221, 136, 'Alkohol', 'middle', 13, True, c_o2_ORA),
           c_o2_carr(456, 150, 552, 150, c_o2_BLU, 3, 12), txt(504, 120, 'Proteasen,', 'middle', 13, True, c_o2_BLU), txt(504, 136, 'Wasser', 'middle', 13, True, c_o2_BLU),
           txt(102, 34, 'natives Protein', 'middle', 16, True), txt(360, 34, 'denaturiert', 'middle', 16, True), txt(636, 34, 'hydrolysiert', 'middle', 16, True),
           txt(102, 262, 'gefaltet, H-Brücken', 'middle', 13, False, c_o2_DGR), txt(102, 280, '(blau gestrichelt)', 'middle', 13, False, c_o2_DGR),
           txt(360, 262, 'entfaltet, Kette ganz', 'middle', 14, True), txt(360, 280, '20 Bausteine verbunden', 'middle', 13, False, c_o2_DGR),
           txt(636, 262, 'Peptidbindungen', 'middle', 14, True), txt(636, 280, 'gespalten', 'middle', 14, True)]
save('c-denaturierung-hydrolyse', 720, 300, c_o2_b)

# c-fettsaeure-notation: oleic acid as a skeleton, cis double bond C9=C10, counted from the carboxy C and from the omega end
c_o2_L = 38
c_o2_dirs = [(0 if c_o2_i % 2 == 0 else -60) for c_o2_i in range(8)] + [0] + [(60 if (c_o2_i - 9) % 2 == 0 else 0) for c_o2_i in range(9, 17)]
c_o2_C = [(118, 252)]
for c_o2_a in c_o2_dirs:
    c_o2_C.append((c_o2_C[-1][0] + c_o2_L * math.cos(math.radians(c_o2_a)), c_o2_C[-1][1] + c_o2_L * math.sin(math.radians(c_o2_a))))
c_o2_A = {c_o2_i + 1: (*c_o2_C[c_o2_i], '', INK) for c_o2_i in range(18)}
c_o2_A[18] = (*c_o2_C[17], 'CH₃', INK)
c_o2_A['o'] = (c_o2_C[0][0] - 19, c_o2_C[0][1] - 33, 'O', c_o2_RED); c_o2_A['oh'] = (c_o2_C[0][0] - 24, c_o2_C[0][1] + 35, 'HO', c_o2_RED)
c_o2_B = [(c_o2_i, c_o2_i + 1) for c_o2_i in range(1, 18) if c_o2_i != 9] + [(9, 10, 2, c_o2_RED, 'in'), (1, 'o', 2, c_o2_RED), (1, 'oh', 1, c_o2_RED)]
c_o2_b = [c_o2_mol(c_o2_A, c_o2_B, 16, 2.8)]
c_o2_b += [txt(c_o2_C[0][0] + 6, c_o2_C[0][1] + 24, '1', 'middle', 14, True, c_o2_ORA),
           txt(c_o2_C[8][0] - 2, c_o2_C[8][1] - 14, '9', 'middle', 14, True, c_o2_ORA), txt(c_o2_C[9][0] + 2, c_o2_C[9][1] - 14, '10', 'middle', 14, True, c_o2_ORA),
           txt(c_o2_C[17][0] + 24, c_o2_C[17][1] + 6, '18', 'start', 14, True, c_o2_ORA),
           txt(c_o2_C[17][0], c_o2_C[17][1] + 30, 'ω1', 'middle', 14, True, c_o2_BLU), txt(c_o2_C[9][0], c_o2_C[9][1] + 34, 'ω9', 'middle', 14, True, c_o2_BLU)]
# counting arrows parallel to both arms, offset outwards
c_o2_n1, c_o2_d1 = (-0.5, -0.866), (0.866, -0.5)
c_o2_n2, c_o2_d2 = (0.5, -0.866), (0.866, 0.5)
c_o2_b += [c_o2_carr(c_o2_C[0][0] + 26 * c_o2_d1[0] + 36 * c_o2_n1[0], c_o2_C[0][1] + 26 * c_o2_d1[1] + 36 * c_o2_n1[1],
                     c_o2_C[8][0] - 6 * c_o2_d1[0] + 36 * c_o2_n1[0], c_o2_C[8][1] - 6 * c_o2_d1[1] + 36 * c_o2_n1[1], c_o2_ORA, 2.6, 11),
           c_o2_carr(c_o2_C[17][0] + 44 * c_o2_n2[0], c_o2_C[17][1] + 44 * c_o2_n2[1],
                     c_o2_C[9][0] + 6 * c_o2_d2[0] + 36 * c_o2_n2[0], c_o2_C[9][1] + 6 * c_o2_d2[1] + 36 * c_o2_n2[1], c_o2_BLU, 2.6, 11),
           txt(40, 74, 'vom Carboxy-C gezählt:', 'start', 14, True, c_o2_ORA), txt(40, 94, 'Doppelbindung bei C9', 'start', 14, False, c_o2_ORA),
           txt(680, 74, 'vom ω-Ende (CH₃) gezählt:', 'end', 14, True, c_o2_BLU), txt(680, 94, 'C10 ist das 9. C-Atom → ω-9', 'end', 14, False, c_o2_BLU),
           txt(366, 222, '18:1', 'middle', 26, True), txt(366, 246, '18 C, 1 Doppelbindung', 'middle', 13, False, c_o2_DGR),
           txt(366, 264, 'cis → Knick', 'middle', 13, True, c_o2_RED)]
save('c-fettsaeure-notation', 720, 320, c_o2_b)

# c-energiespeicher: the same 390 000 kJ stored as 10 kg fat or as 23 kg glycogen plus 69 kg bound water
c_o2_Y = lambda m: 300 - m * 2.3
c_o2_b = [line(110, 300, 560, 300, INK, 2.4), arrow(110, 300, 110, 50, 2.4), c_o2_rot(62, 180, 'Masse in kg')]
for c_o2_m in range(0, 101, 20):
    c_o2_b += [line(104, c_o2_Y(c_o2_m), 110, c_o2_Y(c_o2_m), INK, 2), txt(98, c_o2_Y(c_o2_m) + 5, str(c_o2_m), 'end', 14)]
    if c_o2_m: c_o2_b.append(line(112, c_o2_Y(c_o2_m), 556, c_o2_Y(c_o2_m), '#e9ecef', 1.2))
c_o2_b += [rect(170, c_o2_Y(10), 100, c_o2_Y(0) - c_o2_Y(10), '#ffe066', INK, 2, 0), txt(220, c_o2_Y(10) - 10, '10 kg', 'middle', 16, True),
           rect(340, c_o2_Y(23), 100, c_o2_Y(0) - c_o2_Y(23), '#d8b48a', INK, 2, 0), rect(340, c_o2_Y(92), 100, c_o2_Y(23) - c_o2_Y(92), '#a5d8ff', INK, 2, 0),
           txt(390, c_o2_Y(92) - 10, '92 kg', 'middle', 16, True),
           txt(452, (c_o2_Y(23) + c_o2_Y(92)) / 2 - 4, '69 kg', 'start', 15, True, c_o2_BLU), txt(452, (c_o2_Y(23) + c_o2_Y(92)) / 2 + 15, 'Wasser', 'start', 14, False, c_o2_BLU),
           txt(452, (c_o2_Y(0) + c_o2_Y(23)) / 2 - 4, '23 kg', 'start', 15, True, '#8a5a2b'), txt(452, (c_o2_Y(0) + c_o2_Y(23)) / 2 + 15, 'Glykogen', 'start', 14, False, '#8a5a2b'),
           txt(220, 322, 'Fett', 'middle', 16, True), txt(390, 322, 'Glykogen', 'middle', 16, True),
           txt(330, 30, 'je 390 000 kJ', 'middle', 17, True),
           txt(330, 350, 'Fett 39 kJ/g; Glykogen 17 kJ/g, dazu 3 g Wasser je g', 'middle', 13, False, c_o2_DGR)]
save('c-energiespeicher', 640, 360, c_o2_b)

# c-isomerie-stammbaum: decision tree from "same molecular formula?" to constitutional isomers and stereoisomers
c_o2_b = []
c_o2_rows = (('Gleiche Summenformel?', None, 'nein', 'keine Isomere', None, '#e9ecef'),
             ('Nur Elektronen verschoben?', 'alle Atome am gleichen Platz', 'ja', 'Grenzformeln: ein Stoff', None, '#e9ecef'),
             ('Atome gleich verknüpft?', None, 'nein', 'Konstitutionsisomere', 'Gerüst, Stellung, Stoffklasse', '#ffe8cc'),
             ('Durch Drehen gleich?', 'nur um Einfachbindungen', 'ja', 'Konformationen: ein Stoff', None, '#e9ecef'))
for c_o2_k, (c_o2_q, c_o2_qs, c_o2_side, c_o2_res, c_o2_rs, c_o2_fill) in enumerate(c_o2_rows):
    c_o2_y = 22 + 80 * c_o2_k
    c_o2_b += [c_o2_box(40, c_o2_y, 330, 50, c_o2_q, '#ffffff', INK, c_o2_qs), c_o2_carr(370, c_o2_y + 25, 444, c_o2_y + 25, INK, 2.4),
               txt(407, c_o2_y + 17, c_o2_side, 'middle', 14, True, c_o2_DGR),
               c_o2_box(446, c_o2_y, 250, 50, c_o2_res, c_o2_fill, c_o2_ORA if c_o2_fill == '#ffe8cc' else c_o2_GRY, c_o2_rs),
               c_o2_carr(205, c_o2_y + 50, 205, c_o2_y + 80, INK, 2.4), txt(216, c_o2_y + 70, 'nein' if c_o2_side == 'ja' else 'ja', 'start', 14, True, c_o2_DGR)]
c_o2_b += [c_o2_box(90, 342, 230, 44, 'Stereoisomere', '#d0ebff', c_o2_BLU, None, 16),
           c_o2_carr(170, 386, 140, 412, INK, 2.2), c_o2_carr(240, 386, 450, 412, INK, 2.2),
           c_o2_box(20, 412, 260, 52, 'cis-trans-Isomere', '#d0ebff', c_o2_BLU, 'Doppelbindung, Ring'),
           c_o2_box(330, 412, 366, 52, 'Enantiomere, Diastereomere', '#d0ebff', c_o2_BLU, 'Chiralitätszentren')]
save('c-isomerie-stammbaum', 720, 480, c_o2_b)

# c-konstitutionsisomere: butane and 2-methylpropane (skeleton), ethanol (H-bridge) and dimethyl ether (function), with boiling points
c_o2_b = [line(360, 20, 360, 340, c_o2_LGR, 1.5), txt(180, 34, 'C₄H₁₀: Gerüstisomere', 'middle', 16, True), txt(540, 34, 'C₂H₆O: Funktionsisomere', 'middle', 16, True)]
c_o2_A = {0: (40, 112, 'CH₃', INK), 1: (92, 84, 'CH₂', INK), 2: (144, 112, 'CH₂', INK), 3: (196, 84, 'CH₃', INK)}
c_o2_b += [c_o2_mol(c_o2_A, [(0, 1), (1, 2), (2, 3)], 16), txt(236, 92, 'Butan', 'start', 16, True), txt(236, 114, 'Sdp. −1 °C', 'start', 15, True, c_o2_RED)]
c_o2_A = {'c': (110, 210, 'CH', INK), 'a': (52, 210, 'CH₃', INK), 'b': (168, 210, 'CH₃', INK), 'd': (110, 260, 'CH₃', INK)}
c_o2_b += [c_o2_mol(c_o2_A, [('c', 'a'), ('c', 'b'), ('c', 'd')], 16), txt(212, 206, '2-Methyl-', 'start', 16, True), txt(212, 226, 'propan', 'start', 16, True),
           txt(212, 250, 'Sdp. −12 °C', 'start', 15, True, c_o2_BLU),
           txt(180, 312, 'verzweigt: kugeliger,', 'middle', 14, False, c_o2_DGR), txt(180, 330, 'weniger Kontaktfläche', 'middle', 14, False, c_o2_DGR)]
c_o2_A = {'m1': (400, 84, 'CH₃', INK), 'e1': (456, 84, 'CH₂', INK), 'o1': (508, 84, 'O', c_o2_RED), 'h1': (508, 126, 'H', c_o2_RED),
          'm2': (400, 190, 'CH₃', INK), 'e2': (456, 190, 'CH₂', INK), 'o2': (508, 190, 'O', c_o2_RED), 'h2': (550, 190, 'H', c_o2_RED)}
c_o2_b += [c_o2_mol(c_o2_A, [('m1', 'e1'), ('e1', 'o1'), ('o1', 'h1', 1, c_o2_RED), ('m2', 'e2'), ('e2', 'o2'), ('o2', 'h2', 1, c_o2_RED)], 16),
           line(508, 138, 508, 176, c_o2_BLU, 2.6, '4 4'), txt(518, 162, 'H-Brücke', 'start', 13, True, c_o2_BLU),
           txt(596, 120, 'Ethanol', 'start', 16, True), txt(596, 142, 'Sdp. 78 °C', 'start', 15, True, c_o2_RED)]
c_o2_A = {'m1': (430, 264, 'CH₃', INK), 'o': (484, 264, 'O', c_o2_RED), 'm2': (538, 264, 'CH₃', INK)}
c_o2_b += [c_o2_mol(c_o2_A, [('m1', 'o'), ('o', 'm2')], 16), txt(596, 260, 'Dimethyl-', 'start', 16, True), txt(596, 280, 'ether', 'start', 16, True),
           txt(596, 304, 'Sdp. −24 °C', 'start', 15, True, c_o2_BLU), txt(484, 312, 'kein H am O:', 'middle', 14, False, c_o2_DGR), txt(484, 330, 'keine H-Brücken', 'middle', 14, False, c_o2_DGR)]
save('c-konstitutionsisomere', 720, 350, c_o2_b)

# c-cis-trans: cis- and trans-1,2-dichloroethene with bond dipoles; but-1-ene has two H on C1 and no cis/trans
def c_o2_ene(cx, cy, subs, fs=18):
    """Planar C=C at (cx, cy); subs = (upper left, lower left, upper right, lower right) as (label, colour); returns (svg, positions)."""
    c_o2_P = {'c1': (cx - 30, cy, 'C', INK), 'c2': (cx + 30, cy, 'C', INK)}
    for c_o2_key, (c_o2_dx, c_o2_dy), (c_o2_l, c_o2_c) in zip(('ul', 'll', 'ur', 'lr'), ((-26, -45), (-26, 45), (26, -45), (26, 45)), subs):
        c_o2_P[c_o2_key] = (cx + (30 if c_o2_dx > 0 else -30) + c_o2_dx, cy + c_o2_dy, c_o2_l, c_o2_c)
    return c_o2_mol(c_o2_P, [('c1', 'c2', 2), ('c1', 'ul'), ('c1', 'll'), ('c2', 'ur'), ('c2', 'lr')], fs), c_o2_P
def c_o2_dip(c_o2_P, c_o2_from, c_o2_to, side):
    """Small grey bond-dipole arrow beside the bond, pointing to the more electronegative atom."""
    x1, y1 = c_o2_P[c_o2_from][:2]; x2, y2 = c_o2_P[c_o2_to][:2]
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy * side * 15, ux * side * 15
    return c_o2_carr(x1 + ux * 6 + nx, y1 + uy * 6 + ny, x2 - ux * 20 + nx, y2 - uy * 20 + ny, c_o2_DGR, 2.2, 8)
c_o2_Cl, c_o2_H = ('Cl', c_o2_GRN), ('H', INK)
c_o2_s1, c_o2_P1 = c_o2_ene(120, 160, (c_o2_Cl, c_o2_H, c_o2_Cl, c_o2_H))
c_o2_s2, c_o2_P2 = c_o2_ene(360, 160, (c_o2_Cl, c_o2_H, c_o2_H, c_o2_Cl))
c_o2_s3, c_o2_P3 = c_o2_ene(570, 160, (('H', c_o2_ORA), ('H', c_o2_ORA), c_o2_H, ('CH₂', INK)))
c_o2_b = [txt(240, 28, 'keine Drehung um C=C', 'middle', 15, True), line(480, 20, 480, 320, c_o2_LGR, 1.5),
          c_o2_s1, c_o2_dip(c_o2_P1, 'c1', 'ul', 1), c_o2_dip(c_o2_P1, 'c2', 'ur', -1), c_o2_carr(120, 140, 120, 84, c_o2_RED, 4, 13),
          c_o2_s2, c_o2_dip(c_o2_P2, 'c1', 'ul', 1), c_o2_dip(c_o2_P2, 'c2', 'lr', 1),
          txt(120, 62, 'cis-1,2-Dichlorethen', 'middle', 15, True), txt(360, 62, 'trans-1,2-Dichlorethen', 'middle', 15, True),
          txt(120, 252, 'Dipole addieren sich:', 'middle', 14, False, c_o2_DGR), txt(120, 272, 'polar, Sdp. 60 °C', 'middle', 15, True, c_o2_RED),
          txt(360, 252, 'Dipole heben sich auf:', 'middle', 14, False, c_o2_DGR), txt(360, 272, 'unpolar, Sdp. 48 °C', 'middle', 15, True, c_o2_BLU),
          txt(240, 310, 'grauer Pfeil: zum Cl (δ−); roter Pfeil: Summe', 'middle', 13, False, c_o2_DGR),
          c_o2_s3, ring(c_o2_P3['ul'][0], c_o2_P3['ul'][1], 15, c_o2_ORA, 2.2), ring(c_o2_P3['ll'][0], c_o2_P3['ll'][1], 15, c_o2_ORA, 2.2),
          c_o2_mol({'a': c_o2_P3['lr'], 'b': (c_o2_P3['lr'][0] + 58, c_o2_P3['lr'][1], 'CH₃', INK)}, [('a', 'b')], 18),
          txt(600, 62, 'But-1-en', 'middle', 15, True), txt(600, 252, 'C1 trägt zwei H:', 'middle', 14, False, c_o2_DGR),
          txt(600, 272, 'kein cis/trans', 'middle', 15, True, c_o2_ORA)]
save('c-cis-trans', 720, 330, c_o2_b)

# c-zwei-zentren: the four aldotetroses in the Fischer projection; enantiomers across the mirror, C2 and C3 epimers (all diastereomers)
c_o2_b = [line(320, 44, 320, 500, c_o2_GRY, 2, '3 6'), txt(320, 34, 'Spiegel', 'middle', 14, True, c_o2_DGR)]
for c_o2_cx, c_o2_y0, c_o2_rows, c_o2_name in ((170, 100, [('H', 'OH'), ('H', 'OH')], 'D-Erythrose'), (470, 100, [('HO', 'H'), ('HO', 'H')], 'L-Erythrose'),
                                              (170, 336, [('HO', 'H'), ('H', 'OH')], 'D-Threose'), (470, 336, [('H', 'OH'), ('HO', 'H')], 'L-Threose')):
    c_o2_b += [fischer(c_o2_cx, 'CHO', c_o2_y0, c_o2_rows, 'CH₂OH', 56, 1), txt(c_o2_cx, c_o2_y0 + 138, c_o2_name, 'middle', 16, True)]
    if c_o2_cx < 320: c_o2_b += [txt(c_o2_cx - 104, c_o2_y0 + 5, 'C2', 'middle', 13, True, c_o2_GRY), txt(c_o2_cx - 104, c_o2_y0 + 61, 'C3', 'middle', 13, True, c_o2_GRY)]
for c_o2_y in (128, 364):
    c_o2_b += [c_o2_carr(252, c_o2_y, 388, c_o2_y, c_o2_RED, 2.6, 11, '', True), c_o2_bg(266, c_o2_y - 30, 108, 22), txt(320, c_o2_y - 13, 'Enantiomere', 'middle', 14, True, c_o2_RED)]
for c_o2_x, c_o2_tx in ((44, 26), (596, 618)):
    c_o2_b += [c_o2_carr(c_o2_x, 170, c_o2_x, 330, c_o2_BLU, 2.6, 11, '', True), c_o2_rot(c_o2_tx, 250, 'Epimere (C2)', 14, True, c_o2_BLU)]
c_o2_b += [line(244, 226, 396, 300, c_o2_BLU, 1.8, '6 5'), line(396, 226, 244, 300, c_o2_BLU, 1.8, '6 5'),
           c_o2_bg(262, 251, 116, 24), txt(320, 268, 'Epimere (C3)', 'middle', 14, True, c_o2_BLU),
           txt(320, 512, 'Alle Epimere sind Diastereomere. Gelb: C3 entscheidet über D und L', 'middle', 13, False, c_o2_DGR)]
save('c-zwei-zentren', 640, 520, c_o2_b)

# c-stereo-beziehungen: D-glucose and its relatives (enantiomer, C2 and C4 epimers, ketose isomer, alpha/beta anomers)
c_o2_b = []
c_o2_glc = [('H', 'OH'), ('HO', 'H'), ('H', 'OH'), ('H', 'OH')]
c_o2_b += [rect(300, 92, 160, 238, '#f8f9fa', c_o2_LGR, 1.5, 12), fischer(380, 'CHO', 140, c_o2_glc, 'CH₂OH', 36), txt(380, 324, 'D-Glucose', 'middle', 17, True)]
for c_o2_cx, c_o2_y0, c_o2_rows, c_o2_name, c_o2_circ in ((100, 84, [('HO', 'H'), ('H', 'OH'), ('HO', 'H'), ('HO', 'H')], 'L-Glucose', None),
                                                          (660, 84, [('HO', 'H'), ('HO', 'H'), ('H', 'OH'), ('H', 'OH')], 'D-Mannose', 0),
                                                          (100, 346, [('H', 'OH'), ('HO', 'H'), ('HO', 'H'), ('H', 'OH')], 'D-Galactose', 2)):
    c_o2_b += [fischer(c_o2_cx, 'CHO', c_o2_y0, c_o2_rows, 'CH₂OH', 36), txt(c_o2_cx, c_o2_y0 + 186, c_o2_name, 'middle', 16, True)]
    if c_o2_circ is not None: c_o2_b.append(ring(c_o2_cx - 62, c_o2_y0 + 36 * c_o2_circ, 17, c_o2_BLU, 2.4))
c_o2_b += [fischer(660, '', 374, [('HO', 'H'), ('H', 'OH'), ('H', 'OH')], 'CH₂OH', 36), line(660, 306, 660, 338, INK, 2.5),
           txt(660, 302, 'CH₂OH', 'middle', 15, True), line(660, 334, 700, 334, c_o2_ORA, 2.5), line(660, 341, 700, 341, c_o2_ORA, 2.5),
           txt(712, 343, 'O', 'middle', 16, True, c_o2_ORA), txt(660, 548, 'D-Fructose', 'middle', 16, True)]
c_o2_b += [line(182, 208, 300, 208, c_o2_RED, 2.4), txt(241, 178, 'Enantiomer', 'middle', 14, True, c_o2_RED), txt(241, 196, '(alle 4 Zentren)', 'middle', 13, False, c_o2_RED),
           line(460, 208, 578, 208, c_o2_BLU, 2.4), txt(519, 196, 'Epimer (C2)', 'middle', 14, True, c_o2_BLU),
           line(300, 300, 182, 352, c_o2_BLU, 2.4), c_o2_bg(178, 300, 100, 22), txt(228, 316, 'Epimer (C4)', 'middle', 14, True, c_o2_BLU),
           line(460, 300, 600, 334, c_o2_ORA, 2.4), c_o2_bg(468, 278, 120, 40), txt(530, 294, 'Konstitutions-', 'middle', 14, True, c_o2_ORA),
           txt(530, 312, 'isomer (Ketose)', 'middle', 13, False, c_o2_ORA),
           c_o2_carr(380, 336, 380, 384, INK, 2.4, 10), txt(392, 366, 'Ringschluss', 'start', 13, False, c_o2_DGR)]
for c_o2_cx, c_o2_up, c_o2_dn, c_o2_name in ((250, 'H', 'OH', 'α-D-Glucose'), (490, 'OH', 'H', 'β-D-Glucose')):
    c_o2_b += [c_o2_haworth(c_o2_cx, 452, {1: (c_o2_up, c_o2_dn, c_o2_GRN if c_o2_up == 'OH' else INK, c_o2_GRN if c_o2_dn == 'OH' else INK),
                                          2: ('H', 'OH', INK, INK), 3: ('OH', 'H', INK, INK), 4: ('H', 'OH', INK, INK), 5: ('CH₂OH', 'H', INK, INK)},
                            62, 28, 22, 12, 14), txt(c_o2_cx, 546, c_o2_name, 'middle', 15, True)]
c_o2_b += [c_o2_eq(340, 400, 452, c_o2_GRN), txt(370, 486, 'Anomere', 'middle', 14, True, c_o2_GRN), txt(370, 502, '(nur C1)', 'middle', 13, False, c_o2_GRN)]
save('c-stereo-beziehungen', 760, 560, c_o2_b)

# c-r-s-bestimmen: L-alanine: assign ranks, read 1 -> 2 -> 3 (clockwise), reverse because H points to the viewer: S
def c_o2_rank(x, y, n, c_o2_col):
    return ring(x, y, 11, c_o2_col, 2, c_o2_col) + txt(x, y + 5, str(n), 'middle', 14, True, '#ffffff')
c_o2_rk = ((1, c_o2_RED), (2, c_o2_ORA), (3, c_o2_GRN), (4, c_o2_GRY))
c_o2_b = [line(240, 20, 240, 300, c_o2_LGR, 1.5), line(480, 20, 480, 300, c_o2_LGR, 1.5)]
for c_o2_k, c_o2_title in enumerate(('Ränge vergeben', 'Richtung ablesen', 'umkehren')):
    c_o2_b += [badge(120 + 240 * c_o2_k - 70, 32, str(c_o2_k + 1)), txt(120 + 240 * c_o2_k - 52, 37, c_o2_title, 'start', 15, True)]
for c_o2_cx in (120, 360):
    c_o2_b += [fischer(c_o2_cx, 'COOH', 160, [('H₂N', 'H')], 'CH₃'),
               c_o2_rank(c_o2_cx - 96, 155, *c_o2_rk[0]), c_o2_rank(c_o2_cx + 46, 111, *c_o2_rk[1]), c_o2_rank(c_o2_cx + 36, 207, *c_o2_rk[2]), c_o2_rank(c_o2_cx + 78, 155, *c_o2_rk[3])]
c_o2_b += [txt(120, 258, 'N (7) vor C (6);', 'middle', 13, False, c_o2_DGR), txt(120, 276, 'COOH: C(O,O,O) vor', 'middle', 13, False, c_o2_DGR),
           txt(120, 294, 'CH₃: C(H,H,H)', 'middle', 13, False, c_o2_DGR),
           c_o2_arc(360, 160, 100, 192, 432, INK, 2.6, 12), txt(360, 284, 'im Uhrzeigersinn', 'middle', 14, True)]
c_o2_b += [f'<path d="M560 82 Q580 66 600 82 Q580 98 560 82 Z" fill="#ffffff" stroke="{INK}" stroke-width="2"/>', ring(580, 82, 5, INK, 1, INK),
           txt(612, 80, 'H (Rang 4)', 'start', 13, True, c_o2_DGR), txt(600, 112, 'waagerecht = zeigt nach vorn', 'middle', 13, False, c_o2_DGR),
           c_o2_arc(600, 190, 50, -30, -300, c_o2_RED, 3, 13), txt(600, 210, 'S', 'middle', 54, True, c_o2_RED),
           txt(600, 270, 'gegen den Uhrzeigersinn', 'middle', 14, True, c_o2_RED), txt(600, 290, 'L-Alanin = (S)-Alanin', 'middle', 13, False, c_o2_DGR)]
save('c-r-s-bestimmen', 720, 310, c_o2_b)
# ---- end Chemie ----

print('OK ->', len(list(OUT.glob('*.svg'))), 'figures')
