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
      txt(660, 140, 'Sprint 100 m:', 'start', 13, True), txt(660, 158, 'Kreatinphosphat', 'start', 13), txt(660, 200, '400 m:', 'start', 13, True), txt(660, 218, 'Glykolyse, Lactat', 'start', 13), txt(660, 260, 'ab etwa 2 min:', 'start', 13, True), txt(660, 278, 'überwiegend aerob', 'start', 13),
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
     person(470, 184, True, 'krank'), txt(500, 190, 'betroffen', 'start', 14), person(470, 236, False, 'traeger'), txt(500, 242, 'gesunder Träger (heterozygot)', 'start', 14),
     txt(30, 300, 'Hinweis auf rezessiv: gesunde Eltern haben ein betroffenes Kind. Beide Eltern müssen dann Träger sein.', 'start', 13)]
(OUT/'stammbaum.svg').write_text(svg(800, 322, b), encoding='utf8')

# 17 DNA ladder
FARB = {'A': '#ff8787', 'T': '#74c0fc', 'G': '#8ce99a', 'C': '#ffd43b'}
b = [f'<rect x="120" y="70" width="18" height="290" rx="9" fill="#868e96"/><rect x="442" y="70" width="18" height="290" rx="9" fill="#868e96"/>',
     txt(129, 56, '5′', 'middle', 15, True), txt(129, 384, '3′', 'middle', 15, True), txt(451, 56, '3′', 'middle', 15, True), txt(451, 384, '5′', 'middle', 15, True)]
for i, (l, r) in enumerate(['AT', 'GC', 'TA', 'CG', 'AT', 'GC']):
    y = 92 + i * 46; n = 2 if l in 'AT' else 3
    b += [f'<rect x="138" y="{y-14}" width="128" height="28" rx="6" fill="{FARB[l]}" stroke="{INK}" stroke-width="2"/>' + txt(202, y + 5, {'A': 'Adenin', 'T': 'Thymin', 'G': 'Guanin', 'C': 'Cytosin'}[l], 'middle', 13, True),
          f'<rect x="314" y="{y-14}" width="128" height="28" rx="6" fill="{FARB[r]}" stroke="{INK}" stroke-width="2"/>' + txt(378, y + 5, {'A': 'Adenin', 'T': 'Thymin', 'G': 'Guanin', 'C': 'Cytosin'}[r], 'middle', 13, True)]
    for j in range(n): b.append(f'<line x1="270" y1="{y - 7 * (n - 1) / 2 + j * 7 - 0}" x2="310" y2="{y - 7 * (n - 1) / 2 + j * 7}" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
b += [lab(129, 200, 96, 200, 'Rückgrat', 'end'), txt(96, 218, '(Zucker +', 'end', 13), txt(96, 236, 'Phosphat)', 'end', 13),
      txt(500, 110, 'A paart mit T: 2 Wasserstoffbrücken', 'start', 14, True), txt(500, 150, 'G paart mit C: 3 Wasserstoffbrücken', 'start', 14, True),
      txt(500, 210, 'Die Stränge laufen gegenläufig', 'start', 14), txt(500, 230, '(antiparallel): 5′→3′ und 3′→5′.', 'start', 14),
      txt(500, 290, 'In der Zelle ist die Leiter zur', 'start', 14), txt(500, 310, 'Doppelhelix verdreht.', 'start', 14)]
(OUT/'dna.svg').write_text(svg(810, 402, b), encoding='utf8')

# 18 Protein biosynthesis
b = [f'<ellipse cx="170" cy="150" rx="150" ry="112" fill="#e5dbff" stroke="{INK}" stroke-width="3" stroke-dasharray="9 4"/>', txt(170, 66, 'Zellkern', 'middle', 15, True),
     txt(60, 112, 'DNA (Matrize)', 'start', 13), box(60, 120, 220, 36, '3′- TAC GGA -5′', '#d0ebff', 16), arrow(170, 158, 170, 190), txt(182, 180, 'Transkription', 'start', 13, True),
     txt(60, 208, 'mRNA', 'start', 13), box(60, 214, 220, 36, '5′- AUG CCU -3′', '#ffe8cc', 16),
     arrow(284, 232, 408, 232), txt(346, 222, 'durch die Kernpore', 'middle', 12),
     txt(560, 66, 'Zytoplasma: Ribosom', 'middle', 15, True), f'<ellipse cx="560" cy="250" rx="150" ry="46" fill="#ffd8a8" stroke="{INK}" stroke-width="2.5"/><ellipse cx="560" cy="196" rx="110" ry="34" fill="#ffe8cc" stroke="{INK}" stroke-width="2.5"/>',
     box(450, 232, 220, 36, '5′- AUG CCU -3′', '#fff', 16), txt(505, 204, '3′-UAC-5′', 'middle', 14, True), txt(615, 204, '3′-GGA-5′', 'middle', 14, True), txt(560, 186, 'Anticodons der tRNA', 'middle', 12),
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
def energy_diagram(name, ylab, edukte, produkte, step, without, with_):
    """The energy diagram with and without catalyst; chemistry labels it with ΔH, biology (an enzyme,
    the equilibrium) with the free enthalpy G and ΔG."""
    b = [axes(120, 370, 600, 50, 'Reaktionsverlauf', ylab, 40), curve(hill(80), PUR), curve(hill(150), GRN, 4, '9 6'),
         txt(168, e0 - 12, edukte, size=13, bold=True), txt(550, e1 - 12, produkte, size=13, bold=True),
         line(212, e0, 330, e0, GRY, 1.3, '5 5'), arrow(350, e0, 350, 84, 2), arrow(350, 84, 350, e0, 2), txt(132, 112, 'Aktivierungsenergie', 'start', 13, True), line(262, 116, 346, 150, INK, 1.4),
         line(488, e0, 640, e0, GRY, 1.3, '5 5'), arrow(620, e0, 620, e1, 2), txt(632, 280, step, 'start', 13, True),
         line(650, 96, 680, 96, PUR, 4), txt(688, 101, without, 'start', 13), line(650, 126, 680, 126, GRN, 4, '9 6'), txt(688, 131, with_, 'start', 13)]
    save(name, 830, 420, b)
energy_diagram('energiediagramm', 'Energie', 'Edukte', 'Produkte', 'ΔH &lt; 0', 'ohne Katalysator', 'mit Katalysator')
energy_diagram('b-energiediagramm-enzym', 'freie Enthalpie G', 'Substrat', 'Produkt', 'ΔG &lt; 0', 'ohne Enzym', 'mit Enzym')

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
     txt(46, 116, '3′', 'end', 14, True), txt(46, 296, '5′', 'end', 14, True), txt(784, 196, '5′', 'start', 14, True), txt(784, 216, '3′', 'start', 14, True),
     f'<line x1="70" y1="134" x2="412" y2="134" stroke="{BLU}" stroke-width="6"/>', f'<polygon points="424,134 410,126 410,142" fill="{BLU}"/>',
     txt(64, 140, '5′', 'end', 13, True), txt(240, 158, 'Leitstrang: durchgehend, in Richtung der Gabel', 'middle', 13, True, BLU)]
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

# ---------------------------------------------------------------- Physics and MG5: a figure for every concept (#96)

# ---------------------------------------------------------------- Physics basics, mechanics and MG5: one figure per central idea
def g1_arr(x1, y1, x2, y2, col=INK, w=2.5):
    """Arrow like arrow(), in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1); L = 11
    p = [(x2, y2), (x2 - L*math.cos(ang - .45), y2 - L*math.sin(ang - .45)), (x2 - L*math.cos(ang + .45), y2 - L*math.sin(ang + .45))]
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 6*math.cos(ang):.1f}" y2="{y2 - 6*math.sin(ang):.1f}" stroke="{col}" stroke-width="{w}"/>'
            f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def g1_sub(base, idx): return f'{base}<tspan baseline-shift="sub" font-size="11">{idx}</tspan>'
def g1_rtxt(x, y, text, ang, size=14, bold=False, fill=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="{size}" fill="{fill}"{" font-weight=\"800\"" if bold else ""} transform="rotate({ang} {x:.1f} {y:.1f})">{text}</text>'
def g1_arc(cx, cy, r, a1, a2, col=INK, w=2):
    """Arc around (cx, cy) from angle a1 to a2 (degrees, counter-clockwise as seen, 0 = right)."""
    p1 = (cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2)))
    return f'<path d="M{p1[0]:.1f} {p1[1]:.1f} A{r} {r} 0 0 0 {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def g1_poly(pts, fill, stroke='none', w=0):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def g1_box(x, y, w, h, top, bottom, fill='#fff3bf', size=15):
    return rect(x, y, w, h, fill, INK, 2.2, 12) + txt(x + w/2, y + h/2 - 3, top, 'middle', size, True) + txt(x + w/2, y + h/2 + 18, bottom, 'middle', 13)
G1B, G1G, G1P, G1R = '#1c7ed6', '#0ca678', '#7048e8', '#e03131'

# PE1 Base units and how derived units are built from them
b = [txt(20, 32, 'Sieben Basiseinheiten', 'start', 15, True)]
for i, (u, q) in enumerate([('m', 'Länge'), ('kg', 'Masse'), ('s', 'Zeit'), ('A', 'Stromstärke'), ('K', 'Temperatur'), ('mol', 'Stoffmenge'), ('cd', 'Lichtstärke')]):
    b += [rect(20 + i * 104, 46, 92, 64, '#e5dbff', INK, 2.2, 12), txt(66 + i * 104, 74, u, 'middle', 19, True), txt(66 + i * 104, 98, q, 'middle', 13)]
b += [g1_arr(66, 112, 200, 158, GRY, 2), g1_arr(170, 112, 240, 158, GRY, 2), g1_arr(274, 112, 290, 158, GRY, 2),
      g1_arr(274, 112, 520, 158, GRY, 2), g1_arr(378, 112, 560, 158, GRY, 2),
      g1_box(150, 160, 240, 62, 'Newton: N = kg · m/s²', 'aus F = m · a'), g1_box(470, 160, 240, 62, 'Coulomb: C = A · s', 'aus Q = I · t'),
      g1_arr(220, 224, 150, 268, GRY, 2), g1_arr(320, 224, 600, 268, GRY, 2), g1_arr(242, 301, 270, 301, GRY, 2),
      g1_box(20, 270, 220, 62, 'Joule: J = N · m', 'aus W = F · s', '#d3f9d8'), g1_box(270, 270, 220, 62, 'Watt: W = J/s', 'aus P = W/t', '#d3f9d8'),
      g1_box(520, 270, 220, 62, 'Pascal: Pa = N/m²', 'aus p = F/A', '#d3f9d8'),
      txt(380, 362, 'Die Definitionsgleichung verrät die Zerlegung: die Einheiten der rechten Seite einsetzen.', 'middle', 13)]
save('p-si-einheiten', 760, 380, b)

# PE2 Radian: an arc as long as the radius belongs to 1 rad
cx, cy, r = 170, 180, 130
a1 = math.degrees(1)
px, py = cx + r * math.cos(1), cy - r * math.sin(1)
b = [ring(cx, cy, r, GRY, 2, '#f8f9fa'), line(cx, cy, cx + r, cy, INK, 3), line(cx, cy, px, py, INK, 3),
     g1_arc(cx, cy, r, 0, a1, ORA, 7), g1_arc(cx, cy, 40, 0, a1, INK, 2), dots([(cx, cy)], 4, INK),
     txt(cx + 65, cy + 20, 'r', 'middle', 16, True), txt(cx + 22, cy - 62, 'r', 'end', 16, True),
     txt(cx + 50, cy - 28, '1 rad', 'start', 14, True), txt(cx + 50, cy - 10, '≈ 57°', 'start', 14),
     txt(cx + 136, cy - 80, 's = r', 'start', 16, True, ORA),
     txt(360, 66, 'Bogenmaß: φ = s / r', 'start', 16, True),
     txt(360, 94, '1 rad: der Bogen ist so lang wie der Radius', 'start', 14),
     txt(360, 134, 'Vollkreis: Umfang 2π · r', 'start', 14),
     txt(360, 156, '→ 360° = 2π rad, 180° = π rad', 'start', 14),
     txt(360, 196, 'Bogenlänge: s = r · φ (φ in rad)', 'start', 14),
     txt(360, 236, 'kleine Winkel: sin φ ≈ φ', 'start', 14)]
save('p-bogenmass', 720, 340, b)

# PE2 Sine, cosine and tangent in the right triangle (alpha = 30 degrees)
A, B = (40, 290), (330, 290)
C = (330, 290 - 290 * math.tan(math.radians(30)))
b = [g1_poly([A, B, C], '#fff3bf', INK, 3), f'<path d="M312 290 V272 H330" fill="none" stroke="{INK}" stroke-width="2"/>',
     g1_arc(40, 290, 60, 0, 30, INK, 2), txt(112, 281, 'α', 'middle', 17, True),
     txt(185, 318, 'Ankathete', 'middle', 15, True, G1B), txt(342, 215, 'Gegenkathete', 'start', 15, True, G1G),
     g1_rtxt(177, 194, 'Hypotenuse', -30, 15, True, G1P),
     txt(490, 80, 'sin α = Gegenkathete / Hypotenuse', 'start', 14, True),
     txt(490, 108, 'cos α = Ankathete / Hypotenuse', 'start', 14, True),
     txt(490, 136, 'tan α = Gegenkathete / Ankathete', 'start', 14, True),
     txt(490, 186, 'Hier ist α = 30°:', 'start', 14, True),
     txt(490, 210, 'Gegenkathete = ½ · Hypotenuse', 'start', 14),
     txt(490, 234, 'sin 30° = 0,5; cos 30° ≈ 0,87', 'start', 14),
     txt(490, 274, 'immer: sin² α + cos² α = 1', 'start', 14)]
save('p-trig-dreieck', 790, 340, b)

# PE3 Prefixes as a ladder of powers of ten
pre = [('Giga', 'G = 10⁹', 'WLAN', '2,4 GHz'), ('Mega', 'M = 10⁶', 'UKW-Radio', '100 MHz'), ('Kilo', 'k = 10³', 'Marathon', '42 km'),
       ('Einheit', '10⁰ = 1', 'Mensch', '≈ 1,8 m'), ('Milli', 'm = 10⁻³', 'Ameise', '≈ 5 mm'), ('Mikro', 'µ = 10⁻⁶', 'Erythrozyt', '≈ 7,5 µm'),
       ('Nano', 'n = 10⁻⁹', 'Membran', '≈ 7 nm'), ('Piko', 'p = 10⁻¹²', '', '')]
b = [txt(380, 32, 'Präfixe sind abgekürzte Zehnerpotenzen', 'middle', 15, True)]
for i, (n, v, e1, e2) in enumerate(pre):
    x = 14 + i * 92
    b += [rect(x, 50, 80, 64, '#e5dbff' if i != 3 else '#fff3bf', INK, 2.2, 12), txt(x + 40, 76, n, 'middle', 14, True), txt(x + 40, 100, v, 'middle', 13)]
    if e1: b += [txt(x + 40, 228, e1, 'middle', 13, True), txt(x + 40, 246, e2, 'middle', 13)]
b += [g1_arr(30, 140, 730, 140, PUR, 3),
      txt(380, 166, 'nach rechts: Einheit je Stufe 1000-mal kleiner, die Zahl 1000-mal größer', 'middle', 13, True),
      txt(380, 186, '(0,02 mm = 20 µm; 3 µm = 3 · 10⁻⁶ m)', 'middle', 13),
      txt(20, 210, 'Beispiele:', 'start', 13), txt(380, 284, 'dazwischen, ohne Faktor 1000: Zenti c = 10⁻², Dezi d = 10⁻¹', 'middle', 13)]
save('p-praefixe', 760, 300, b)

# PE3 Area and volume: the prefix is squared or cubed
b = [g1_poly([(60, 100), (130, 50), (330, 50), (260, 100)], '#d0ebff', INK, 2.5), g1_poly([(260, 100), (330, 50), (330, 250), (260, 300)], '#a5d8ff', INK, 2.5),
     rect(60, 100, 200, 200, '#e7f5ff', INK, 2.5, 0)]
b += [line(60 + 20 * k, 100, 60 + 20 * k, 300, '#74c0fc', 1) + line(60, 100 + 20 * k, 260, 100 + 20 * k, '#74c0fc', 1) for k in range(1, 10)]
b += [g1_poly([(60, 280), (80, 280), (80, 300), (60, 300)], ORA, INK, 1.5), g1_poly([(60, 280), (67, 275), (87, 275), (80, 280)], '#ffc078', INK, 1.5),
      g1_poly([(80, 280), (87, 275), (87, 295), (80, 300)], '#e8590c', INK, 1.5),
      txt(160, 322, '10 cm', 'middle', 14, True), txt(50, 205, '10 cm', 'end', 14, True), txt(300, 296, '10 cm', 'start', 14, True),
      lab(72, 292, 110, 348, '1 cm³ = 1 ml', 'start', True),
      txt(400, 66, 'Würfel mit 1 dm = 10 cm Kante:', 'start', 14, True),
      txt(400, 90, '10 · 10 · 10 = 1000 Würfel zu 1 cm³', 'start', 14),
      txt(400, 116, '1 dm³ = 1000 cm³ = 1 l', 'start', 15, True)]
b += [rect(420, 160, 100, 100, '#fff3bf', INK, 2.5, 0)] + [line(420 + 10 * k, 160, 420 + 10 * k, 260, '#ffa94d', 1) + line(420, 160 + 10 * k, 520, 160 + 10 * k, '#ffa94d', 1) for k in range(1, 10)]
b += [rect(420, 160, 100, 100, 'none', INK, 2.5, 0), txt(470, 280, '1 cm', 'middle', 13, True),
      txt(540, 196, 'Fläche: 1 cm² =', 'start', 14, True), txt(540, 218, '10 · 10 mm² = 100 mm²', 'start', 14),
      txt(400, 322, 'Länge: Faktor 10 · Fläche: 10² = 100', 'start', 14), txt(400, 344, 'Volumen: 10³ = 1000', 'start', 14)]
save('p-volumen-wuerfel', 760, 365, b)

# PE4 Decomposing a force of 40 N at 30 degrees (example 1), 8 px per N
O = (70, 290); T = (70 + 320 * math.cos(math.radians(30)), 290 - 160)
b = [line(70, 290, 70, 130, GRY, 1.5, '6 5'), line(70, 130, T[0], 130, GRY, 1.5, '6 5'),
     g1_arr(70, 290, T[0], 290, G1B, 4), g1_arr(T[0], 290, T[0], 130, G1G, 4), g1_arr(70, 290, T[0], T[1], G1P, 4.5),
     f'<path d="M{T[0]-18:.1f} 290 V272 H{T[0]:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
     g1_arc(70, 290, 70, 0, 30, INK, 2), txt(150, 280, 'α = 30°', 'start', 14, True),
     txt(196, 190, 'F = 40 N', 'end', 15, True, G1P),
     txt(208, 318, f'{g1_sub("F", "x")} = F · cos α ≈ 35 N', 'middle', 15, True, G1B),
     txt(362, 215, f'{g1_sub("F", "y")} = F · sin α = 20 N', 'start', 15, True, G1G),
     txt(320, 352, 'Probe mit Pythagoras: 35² + 20² ≈ 40²', 'middle', 13)]
save('p-vektor-zerlegen', 640, 280, [f'<g transform="translate(0 -90)">'] + b + ['</g>'])

# PE4 Adding vectors: perpendicular (3-4-5) and at 60 degrees (parallelogram, example 4)
C2 = (400 + 80 + 80, 300 - 160 * math.sin(math.radians(60)))
B2 = (400 + 80, 300 - 160 * math.sin(math.radians(60)))
b = [txt(150, 34, 'senkrecht: Pythagoras', 'middle', 15, True),
     g1_arr(60, 310, 210, 310, G1B, 4), g1_arr(210, 310, 210, 110, G1G, 4), g1_arr(60, 310, 210, 110, G1P, 4.5),
     f'<path d="M192 310 V292 H210" fill="none" stroke="{INK}" stroke-width="1.6"/>',
     g1_arc(60, 310, 50, 0, 53.13, INK, 2), txt(118, 297, '≈ 53°', 'start', 13, True),
     txt(135, 336, '30 N', 'middle', 15, True, G1B), txt(222, 215, '40 N', 'start', 15, True, G1G),
     txt(122, 196, '50 N', 'end', 16, True, G1P), txt(122, 214, 'nicht 70 N', 'end', 13),
     txt(150, 364, 'F = √(30² + 40²) N = 50 N', 'middle', 13),
     line(370, 60, 370, 370, GRY, 1.2, '4 6'),
     txt(590, 34, 'beliebiger Winkel: Parallelogramm', 'middle', 15, True),
     line(480, 300, C2[0], C2[1], GRY, 1.8, '6 5'), line(B2[0], B2[1], C2[0], C2[1], GRY, 1.8, '6 5'),
     g1_arr(400, 300, 480, 300, G1B, 4), g1_arr(400, 300, B2[0], B2[1], G1G, 4), g1_arr(400, 300, C2[0], C2[1], G1P, 4.5),
     g1_arc(400, 300, 40, 0, 60, INK, 2), txt(447, 291, '60°', 'start', 13, True),
     txt(440, 326, '10 N', 'middle', 15, True, G1B), txt(428, 222, '20 N', 'end', 15, True, G1G),
     txt(C2[0] + 10, C2[1] - 2, '≈ 26,5 N', 'start', 16, True, G1P),
     txt(590, 352, 'Komponenten addieren: x = 20 N, y ≈ 17,4 N', 'middle', 13)]
save('p-vektor-addieren', 780, 380, b)

# PE4 Crossing a river (example 5): 30 m wide, 1.5 m/s across, current 2 m/s
b = [rect(0, 58, 480, 22, '#d3f9d8', 'none', 0, 0), rect(0, 260, 480, 22, '#d3f9d8', 'none', 0, 0), rect(0, 80, 480, 180, '#d0ebff', 'none', 0, 0),
     line(0, 80, 480, 80, INK, 2.5), line(0, 260, 480, 260, INK, 2.5),
     g1_arr(390, 130, 450, 130, '#4dabf7', 3), g1_arr(390, 210, 450, 210, '#4dabf7', 3), txt(420, 178, 'Strömung', 'middle', 13, True, G1B),
     line(100, 260, 100, 80, GRY, 1.8, '6 5'), line(100, 260, 340, 80, G1P, 3, '9 5'), ring(100, 260, 8, INK, 2, ORA), ring(340, 80, 8, INK, 2, ORA),
     txt(90, 175, 'Breite 30 m', 'end', 13, True), g1_rtxt(232, 186, 'Weg über Grund 50 m', -36.87, 13, True, G1P),
     g1_arr(100, 40, 340, 40, INK, 2), g1_arr(340, 40, 100, 40, INK, 2), txt(220, 30, 'Abdrift 40 m', 'middle', 13, True),
     txt(640, 120, 'Geschwindigkeiten:', 'middle', 14, True),
     g1_arr(560, 300, 560, 210, G1G, 4), g1_arr(560, 210, 680, 210, G1B, 4), g1_arr(560, 300, 680, 210, G1P, 4.5),
     f'<path d="M560 228 H578 V210" fill="none" stroke="{INK}" stroke-width="1.6"/>',
     txt(548, 262, '1,5 m/s', 'end', 14, True, G1G), txt(548, 280, 'quer', 'end', 13, False, G1G),
     txt(620, 198, '2 m/s Strömung', 'middle', 14, True, G1B), txt(632, 272, '2,5 m/s', 'start', 14, True, G1P),
     txt(625, 334, 't = 30 m : 1,5 m/s = 20 s', 'middle', 13), txt(625, 354, 'Abdrift = 2 m/s · 20 s = 40 m', 'middle', 13)]
save('p-flussueberquerung', 760, 370, b)

# PM1 Position-time diagram: the slope is the velocity
X1 = lambda t: 90 + 45 * t; Y1 = lambda s: 310 - 4 * s
b = [axes(90, 310, 640, 50, 'Zeit t in s', 'Ort s in m', 44),
     curve([(X1(0), Y1(0)), (X1(4), Y1(40)), (X1(6), Y1(40)), (X1(10), Y1(60)), (X1(12), Y1(30))], G1P),
     line(X1(1), Y1(10), X1(3), Y1(10), ORA, 2.2), line(X1(3), Y1(10), X1(3), Y1(30), ORA, 2.2),
     txt(X1(2), Y1(10) + 18, 'Δt', 'middle', 14, True, ORA), txt(X1(3) + 7, Y1(20) + 5, 'Δs', 'start', 14, True, ORA),
     txt(240, 280, 'schnell: steil', 'start', 13, True), txt(X1(5), Y1(40) - 12, 'Stillstand', 'middle', 13, True),
     txt(450, 145, 'langsam: flacher', 'start', 13, True), txt(X1(12), Y1(30) + 26, 'zurück: v &lt; 0', 'end', 13, True),
     txt(110, 70, 'Steigung = Geschwindigkeit: v = Δs / Δt', 'start', 14, True)]
for t in (2, 4, 6, 8, 10, 12): b += [line(X1(t), 306, X1(t), 314, INK, 1.6), txt(X1(t), 332, str(t), 'middle', 13)]
for s in (20, 40, 60): b += [line(86, Y1(s), 94, Y1(s), INK, 1.6), txt(80, Y1(s) + 5, str(s), 'end', 13)]
save('p-ort-zeit', 700, 380, b)

# PM1 v-t diagram of the lift (example 5): the area under the curve is the distance
X2 = lambda t: 90 + 40 * t; Y2 = lambda v: 300 - 60 * v
b = [g1_poly([(X2(0), Y2(0)), (X2(2), Y2(3)), (X2(2), Y2(0))], '#ffe8cc'), g1_poly([(X2(2), Y2(3)), (X2(10), Y2(3)), (X2(10), Y2(0)), (X2(2), Y2(0))], '#d3f9d8'),
     g1_poly([(X2(10), Y2(3)), (X2(13), Y2(0)), (X2(10), Y2(0))], '#d0ebff'),
     line(X2(2), Y2(3), X2(2), 300, GRY, 1.3, '5 5'), line(X2(10), Y2(3), X2(10), 300, GRY, 1.3, '5 5'),
     axes(90, 300, 640, 60, 'Zeit t in s', 'v in m/s', 40),
     curve([(X2(0), Y2(0)), (X2(2), Y2(3)), (X2(10), Y2(3)), (X2(13), Y2(0))], G1P),
     txt(143, 278, '3 m', 'middle', 13, True), txt(X2(6), 215, '8 s · 3 m/s = 24 m', 'middle', 14, True), txt(X2(10.9), 278, '4,5 m', 'middle', 13, True),
     txt(365, 92, 'Weg = Fläche = 3 m + 24 m + 4,5 m = 31,5 m', 'middle', 14, True)]
for t in (2, 10, 13): b += [line(X2(t), 296, X2(t), 304, INK, 1.6), txt(X2(t), 322, str(t), 'middle', 13)]
b += [txt(90, 322, '0', 'middle', 13), line(86, Y2(3), 94, Y2(3), INK, 1.6), txt(80, Y2(3) + 5, '3', 'end', 13)]
save('p-vt-flaeche', 700, 375, b)

# PM1A Stopping distance at 72 and 144 km/h (example 2): reaction distance doubles, braking distance quadruples
S = 3.4
b = [txt(30, 46, '72 km/h = 20 m/s: Anhalteweg 60 m', 'start', 14, True),
     rect(30, 56, 20 * S, 40, '#a5d8ff', INK, 2, 4), rect(30 + 20 * S, 56, 40 * S, 40, '#ffc078', INK, 2, 4),
     txt(30 + 10 * S, 81, '20 m', 'middle', 13, True), txt(30 + 40 * S, 81, '40 m', 'middle', 13, True),
     txt(30, 136, '144 km/h = 40 m/s: Anhalteweg 200 m', 'start', 14, True),
     rect(30, 146, 40 * S, 40, '#a5d8ff', INK, 2, 4), rect(30 + 40 * S, 146, 160 * S, 40, '#ffc078', INK, 2, 4),
     txt(30 + 20 * S, 171, '40 m', 'middle', 13, True), txt(30 + 120 * S, 171, '160 m', 'middle', 13, True),
     rect(30, 214, 18, 18, '#a5d8ff', INK, 1.5, 3), txt(56, 228, 'Reaktionsweg (1 s ungebremst): doppelt so lang', 'start', 13),
     rect(400, 214, 18, 18, '#ffc078', INK, 1.5, 3), txt(426, 228, 'Bremsweg (5 m/s²): viermal so lang', 'start', 13)]
save('p-anhalteweg', 740, 250, b)

# PM1A Free fall in steps of one second: 5, 15, 25, 35 m (1 : 3 : 5 : 7), v grows by 10 m/s per second
b = []
ys = [50 + 20 * t * t for t in range(5)]
for t, y in enumerate(ys):
    b.append(ring(200, y, 10, INK, 2, ORA))
    if t: b += [g1_arr(228, y, 228, y + 1.2 * 10 * t, G1B, 3)]
    b.append(txt(260, y + 5, 't = 0: Start aus der Ruhe' if t == 0 else f't = {t} s · gefallen {5 * t * t} m · v = {10 * t} m/s', 'start', 13, t == 0))
for t in range(4):
    y0, y1 = ys[t], ys[t + 1]
    b += [line(162, y0, 162, y1, GRY, 2), line(156, y0, 168, y0, GRY, 2), line(156, y1, 168, y1, GRY, 2), txt(150, (y0 + y1) / 2 + 5, f'{5 * (2 * t + 1)} m', 'end', 13, True)]
b += [line(156, ys[4], 168, ys[4], GRY, 2), txt(320, 450, 'Wege in den aufeinanderfolgenden Sekunden: 1 : 3 : 5 : 7', 'middle', 14, True),
      txt(236, 412, 'v', 'start', 14, True, G1B)]
save('p-freier-fall', 640, 470, b)

# PM1A Horizontal throw from 20 m at 15 m/s (example 4), 12 px per m; the grey ball is dropped at the same moment
b = [rect(0, 328, 720, 122, '#fff4e6', 'none', 0, 0), line(0, 328, 720, 328, INK, 2.5), rect(20, 72, 100, 256, '#e9ecef', INK, 2.5, 0),
     curve([(120 + 180 * t / 20, 80 + 60 * (t / 20) ** 2) for t in range(0, 41)], G1P, 2.5, '7 5')]
for k in range(5):
    t = k / 2; x, y = 120 + 180 * t, 80 + 60 * t * t
    yy = y
    if k: b += [line(136, yy, x - 10, yy, GRY, 1.2, '3 4'), ring(128, yy, 8, INK, 1.8, '#ced4da'), txt(112, yy + 5, f't = {str(t).replace(".", ",").replace(",0", "")} s', 'end', 13, True)]
    b.append(ring(x, y, 8, INK, 2, ORA))
b += [txt(110, 70, 't = 0', 'end', 13, True), txt(70, 262, 'h = 20 m', 'middle', 13, True),
      g1_arr(300, 356, 480, 356, INK, 2), g1_arr(300, 356, 120, 356, INK, 2), txt(300, 348, 'Weite 30 m', 'middle', 13, True),
      g1_arr(480, 320, 555, 320, G1B, 3.5), g1_arr(555, 320, 555, 420, G1G, 3.5), g1_arr(480, 320, 555, 420, G1P, 4),
      txt(560, 312, f'{g1_sub("v", "x")} = 15 m/s', 'start', 14, True, G1B), txt(565, 378, f'{g1_sub("v", "y")} = 20 m/s', 'start', 14, True, G1G),
      txt(530, 418, 'v = 25 m/s', 'end', 14, True, G1P),
      txt(300, 46, 'waagerecht: gleichförmig mit 15 m/s', 'start', 13), txt(300, 66, 'senkrecht: freier Fall wie der graue Ball', 'start', 13),
      txt(300, 86, 'Flugzeit = Fallzeit = 2 s', 'start', 13, True)]
save('p-waagerechter-wurf', 720, 450, b)

# PM1I Same impulse, different contact time (example 2): 6000 N for 0.05 s or 600 N for 0.5 s
X3 = lambda t: 90 + 1000 * t; Y3 = lambda f: 310 - 0.04 * f
b = [rect(X3(0), Y3(600), 500, 24, '#a5d8ff', INK, 2, 0), f'<rect x="{X3(0)}" y="{Y3(6000)}" width="50" height="240" fill="#ffc9c9" fill-opacity=".85" stroke="{INK}" stroke-width="2"/>',
     axes(90, 310, 640, 50, 'Zeit t in s', 'mittlere resultierende Kraft in N', 52),
     txt(152, 96, 'steife Beine: 6000 N · 0,05 s', 'start', 14, True, G1R), txt(360, 274, 'in die Knie gefedert: 600 N · 0,5 s', 'middle', 14, True, G1B),
     txt(380, 170, 'gleiche Fläche = Kraftstoß = Δp = 300 N·s', 'middle', 14, True),
     line(X3(.05), 306, X3(.05), 314, INK, 1.6), txt(X3(.05), 332, '0,05', 'middle', 13), line(X3(.5), 306, X3(.5), 314, INK, 1.6), txt(X3(.5), 332, '0,5', 'middle', 13),
     txt(90, 332, '0', 'middle', 13), txt(82, Y3(600) + 5, '600', 'end', 13), txt(82, Y3(6000) + 5, '6000', 'end', 13)]
save('p-kraftstoss', 700, 380, b)

# PM1I Collisions: completely inelastic (example 3) and elastic with equal masses (example 5); 30 px per m/s
b = [txt(195, 30, 'vorher', 'middle', 15, True), txt(585, 30, 'nachher', 'middle', 15, True), line(390, 74, 390, 226, GRY, 1.2, '4 6'), line(390, 262, 390, 380, GRY, 1.2, '4 6'), line(390, 14, 390, 40, GRY, 1.2, '4 6'),
     txt(390, 62, 'vollständig unelastisch: Die Körper bleiben zusammen', 'middle', 14, True),
     rect(40, 80, 90, 60, '#d0bfff', INK, 2.2, 8), txt(85, 116, '80 kg', 'middle', 14, True), g1_arr(134, 110, 224, 110, G1B, 3.5), txt(179, 100, '3 m/s', 'middle', 13, True, G1B),
     rect(270, 90, 60, 50, '#ffd8a8', INK, 2.2, 8), txt(300, 121, '40 kg', 'middle', 13, True), txt(300, 158, 'ruht', 'middle', 13),
     rect(430, 80, 90, 60, '#d0bfff', INK, 2.2, 8), txt(475, 116, '80 kg', 'middle', 14, True), rect(520, 90, 60, 50, '#ffd8a8', INK, 2.2, 8), txt(550, 121, '40 kg', 'middle', 13, True),
     g1_arr(584, 110, 644, 110, G1B, 3.5), txt(614, 100, '2 m/s', 'middle', 13, True, G1B),
     txt(195, 186, 'p = 80 kg · 3 m/s = 240 kg·m/s', 'middle', 13), txt(195, 206, 'Bewegungsenergie 360 J', 'middle', 13),
     txt(585, 186, 'p = 120 kg · 2 m/s = 240 kg·m/s', 'middle', 13), txt(585, 206, '240 J; 120 J für Verformung und Wärme', 'middle', 13),
     txt(390, 250, 'elastisch, gleiche Massen: Die Geschwindigkeiten werden getauscht', 'middle', 14, True),
     rect(40, 270, 70, 50, '#d0bfff', INK, 2.2, 8), txt(75, 301, 'm', 'middle', 15, True), g1_arr(114, 295, 174, 295, G1B, 3.5), txt(144, 285, '2 m/s', 'middle', 13, True, G1B),
     rect(260, 270, 70, 50, '#ffd8a8', INK, 2.2, 8), txt(295, 301, 'm', 'middle', 15, True), txt(295, 338, 'ruht', 'middle', 13),
     rect(430, 270, 70, 50, '#d0bfff', INK, 2.2, 8), txt(465, 301, 'm', 'middle', 15, True), txt(465, 338, 'ruht', 'middle', 13),
     rect(560, 270, 70, 50, '#ffd8a8', INK, 2.2, 8), txt(595, 301, 'm', 'middle', 15, True), g1_arr(634, 295, 694, 295, G1B, 3.5), txt(664, 285, '2 m/s', 'middle', 13, True, G1B),
     txt(195, 368, 'p = m · 2 m/s', 'middle', 13), txt(585, 368, 'Impuls und Bewegungsenergie wie vorher', 'middle', 13)]
save('p-stoesse', 780, 390, b)

# PM2 Circular motion: v along the tangent, the net force towards the centre; on a disc v = omega * r
b = [ring(190, 200, 130, GRY, 2, 'none', '6 5'), line(190, 200, 190, 70, INK, 2), dots([(190, 200)], 4, INK),
     g1_arr(190, 70, 290, 70, G1B, 4), line(290, 70, 384, 70, G1B, 1.8, '6 5'), ring(394, 70, 10, GRY, 2, '#e9ecef'),
     g1_arr(190, 70, 190, 140, G1R, 4), ring(190, 70, 11, INK, 2, ORA),
     txt(240, 60, 'v', 'middle', 16, True, G1B), txt(200, 115, 'F', 'start', 16, True, G1R), txt(200, 176, 'r', 'start', 16, True),
     g1_arr(320, 200, 320, 300, G1B, 4), g1_arr(320, 200, 250, 200, G1R, 4), ring(320, 200, 11, INK, 2, ORA),
     txt(330, 262, 'v', 'start', 16, True, G1B), txt(282, 190, 'F', 'middle', 16, True, G1R),
     txt(240, 30, 'reißt das Seil: tangential weiter', 'start', 13, True),
     txt(190, 358, 'F = m · v² / r, zum Mittelpunkt', 'middle', 14, True, G1R),
     line(450, 40, 450, 370, GRY, 1.2, '4 6'),
     ring(615, 200, 120, INK, 2.5, '#f3f0ff'), line(615, 200, 615, 100, INK, 2), dots([(615, 200)], 4, INK), ring(615, 150, 7, INK, 2, ORA), ring(615, 100, 7, INK, 2, ORA),
     g1_arr(615, 150, 650, 150, G1B, 3.5), g1_arr(615, 100, 685, 100, G1B, 3.5), txt(656, 155, 'v', 'start', 15, True, G1B), txt(691, 105, '2v', 'start', 15, True, G1B),
     txt(605, 155, 'r', 'end', 15, True), txt(605, 105, '2r', 'end', 15, True),
     f'<path d="M645 200 A30 30 0 0 1 585 200" fill="none" stroke="{INK}" stroke-width="2"/>', g1_poly([(585, 190), (579, 202), (591, 202)], INK),
     txt(615, 252, 'ω', 'middle', 16, True),
     txt(615, 344, 'gleiches ω für alle Punkte:', 'middle', 14, True), txt(615, 364, 'v = ω · r wächst mit dem Abstand', 'middle', 14)]
save('p-kreisbahn', 780, 380, b)

# MG5 Slope: slope triangle on a line (example 1) and tangent versus secant on a curve
X4 = lambda t: 80 + 25 * t; Y4 = lambda T: 300 - 4 * T
cx_ = lambda x: 450 + 28 * x; cy_ = lambda x: 300 - 2.2 * x * x
b = [axes(80, 300, 340, 60, 'Zeit t in min', 'Temperatur in °C', 44), curve([(X4(0), Y4(10)), (X4(10), Y4(60))], G1P),
     line(X4(2), Y4(20), X4(8), Y4(20), ORA, 2.5), line(X4(8), Y4(20), X4(8), Y4(50), ORA, 2.5), dots([(X4(2), Y4(20)), (X4(8), Y4(50))], 5, INK),
     txt(X4(5), Y4(20) + 20, 'Δt = 6 min', 'middle', 13, True, ORA), txt(X4(8) + 8, Y4(35) + 5, 'ΔT = 30 °C', 'start', 13, True, ORA),
     txt(80, 34, 'Steigung m = 30 °C : 6 min = 5 °C/min', 'start', 14, True)]
for t in (2, 8): b += [line(X4(t), 296, X4(t), 304, INK, 1.6), txt(X4(t), 322, str(t), 'middle', 13)]
for T in (20, 50): b += [line(76, Y4(T), 84, Y4(T), INK, 1.6), txt(72, Y4(T) + 5, str(T), 'end', 13)]
k = 4.4 * 5 / 28
b += [axes(450, 300, 740, 60, 'x', 'y', 26), curve([(cx_(x / 10), cy_(x / 10)) for x in range(0, 101)], G1P),
      line(cx_(2.5), cy_(5) + k * (cx_(5) - cx_(2.5)), cx_(8.5), cy_(5) - k * (cx_(8.5) - cx_(5)), ORA, 2.8),
      line(cx_(2), cy_(3) + (cy_(8) - cy_(3)) / (cx_(8) - cx_(3)) * (cx_(3) - cx_(2)) * -1, cx_(9), cy_(3) + (cy_(8) - cy_(3)) / (cx_(8) - cx_(3)) * (cx_(9) - cx_(3)), G1B, 2.2, '8 5'),
      dots([(cx_(5), cy_(5))], 5, ORA), dots([(cx_(3), cy_(3)), (cx_(8), cy_(8))], 5, G1B),
      txt(470, 34, 'Sekante: mittlere Steigung', 'start', 14, True, G1B), txt(470, 54, 'Tangente: Steigung an einer Stelle', 'start', 14, True, ORA)]
save('m-steigung', 780, 370, b)

# MG5 Area under a rate curve: infusion in two steps (example 2) and the trapezoid (example 4)
X5 = lambda t: 80 + 50 * t; Y5 = lambda r: 300 - 2 * r
X6 = lambda t: 460 + 50 * t; Y6 = lambda v: 300 - 20 * v
b = [rect(X5(0), Y5(100), 100, 200, '#d0bfff', INK, 2, 0), rect(X5(2), Y5(60), 150, 120, '#a5d8ff', INK, 2, 0),
     txt(X5(1), 210, '200 ml', 'middle', 14, True), txt(X5(3.5), 250, '180 ml', 'middle', 14, True),
     line(X5(0), Y5(76), X5(5), Y5(76), ORA, 2.5, '8 5'), txt(X5(3.5), Y5(76) - 8, 'Mittel 76 ml/h', 'middle', 13, True, ORA),
     axes(80, 300, 340, 70, 'Zeit in h', 'Rate in ml/h', 44), txt(80, 40, 'Menge = Rate · Zeit = Fläche', 'start', 14, True)]
for t in (2, 5): b += [line(X5(t), 296, X5(t), 304, INK, 1.6), txt(X5(t), 322, str(t), 'middle', 13)]
for r in (60, 100): b += [line(76, Y5(r), 84, Y5(r), INK, 1.6), txt(72, Y5(r) + 5, str(r), 'end', 13)]
b += [g1_poly([(X6(0), Y6(4)), (X6(5), Y6(4)), (X6(5), Y6(0)), (X6(0), Y6(0))], '#d3f9d8'), g1_poly([(X6(0), Y6(4)), (X6(5), Y6(10)), (X6(5), Y6(4))], '#ffe8cc'),
      line(X6(0), Y6(4), X6(5), Y6(4), GRY, 1.4, '5 5'), line(X6(5), Y6(10), X6(5), 300, INK, 2),
      axes(460, 300, 720, 70, 'Zeit t in s', 'v in m/s', 36), curve([(X6(0), Y6(4)), (X6(5), Y6(10))], G1P),
      txt(X6(2.5), 268, '4 m/s · 5 s = 20 m', 'middle', 13, True), txt(X6(3.3), 206, '½ · 5 s · 6 m/s = 15 m', 'middle', 13, True),
      txt(470, 40, 'Trapez = Rechteck + Dreieck = 35 m', 'start', 14, True),
      line(X6(5), 296, X6(5), 304, INK, 1.6), txt(X6(5), 322, '5', 'middle', 13)]
for v in (4, 10): b += [line(456, Y6(v), 464, Y6(v), INK, 1.6), txt(452, Y6(v) + 5, str(v), 'end', 13)]
save('m-flaeche', 780, 370, b)


# ---------------------------------------------------------------- Physics figures, notation and figures pass (group g2)
def g2_draw():
    """Group g2 (forces, energy, pressure, flow, heat): kept in a function so its names do not leak into later figures."""
    G2R, G2B, G2G, G2O, G2P, G2GR, G2W = '#e03131', '#1c7ed6', '#2f9e44', '#f76707', '#7048e8', '#868e96', '#d0ebff'
    def g2_sub(s): return f'<tspan baseline-shift="sub" font-size="11">{s}</tspan>'
    def g2_sup(s): return f'<tspan baseline-shift="super" font-size="11">{s}</tspan>'
    def g2_arr(x1, y1, x2, y2, col=INK, w=3.5, head=13):
        """Arrow in a colour (force arrows)."""
        ang = math.atan2(y2 - y1, x2 - x1)
        p = [(x2, y2), (x2 - head*math.cos(ang - .42), y2 - head*math.sin(ang - .42)), (x2 - head*math.cos(ang + .42), y2 - head*math.sin(ang + .42))]
        return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - head*.7*math.cos(ang):.1f}" y2="{y2 - head*.7*math.sin(ang):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
                f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
    def g2_t(x, y, text, anchor='start', size=14, bold=True, col=INK): return txt(x, y, text, anchor, size, bold, col)
    def g2_ylabel(x, y, text, size=14): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="800" transform="rotate(-90 {x} {y})">{text}</text>'
    def g2_ground(x1, x2, y):
        return line(x1, y, x2, y, INK, 3) + ''.join(line(x, y, x - 12, y + 12, GRY, 1.5) for x in range(x1 + 14, x2 + 1, 22))
    FN, FG, FR, FH, FZ = 'F' + g2_sub('Normal'), 'F' + g2_sub('G'), 'F' + g2_sub('Reib'), 'F' + g2_sub('Hang'), 'F' + g2_sub('Zug')

    # PM3K Free-body diagram: all forces on one box, resultant force
    b = [g2_ground(60, 520, 240), rect(230, 170, 120, 70, '#fff3bf', INK, 3, 6), txt(258, 212, 'Kiste', size=14, bold=True),
         g2_arr(290, 205, 290, 320, G2R), g2_t(302, 316, FG + ' = m·g', col=G2R),
         g2_arr(290, 205, 290, 90, G2B), g2_t(302, 100, FN, col=G2B),
         g2_arr(350, 205, 490, 205, G2G), g2_t(420, 192, FZ + ' = 140 N', 'middle', col=G2G),
         g2_arr(228, 226, 138, 226, G2O), g2_t(132, 216, FR + ' = 90 N', 'start', col=G2O),
         line(560, 40, 560, 330, GRY, 1.5, '5 5'),
         g2_t(580, 64, 'senkrecht:', size=14), g2_t(580, 84, FN + ' und ' + FG, size=13, bold=False), g2_t(580, 102, 'heben sich auf', size=13, bold=False),
         g2_t(580, 150, 'waagerecht:', size=14), g2_t(580, 170, '140 N − 90 N = 50 N', size=13, bold=False),
         g2_arr(590, 200, 640, 200, G2P, 4), g2_t(580, 230, 'resultierende Kraft', size=13, col=G2P), g2_t(580, 248, 'a = 50 N : m', size=13, bold=False, col=G2P)]
    save('p-freikoerperbild', 760, 345, b)

    # PM3K Static and sliding friction against the pushing force
    X0, Y0 = 110, 300
    b = [axes(X0, Y0, 640, 50, 'schiebende Kraft', 'Reibungskraft', 40),
         curve([(X0, Y0), (360, 100)], G2O, 4), line(360, 100, 360, 160, G2O, 3, '6 5'), curve([(360, 160), (630, 160)], G2O, 4),
         line(X0, 100, 360, 100, GRY, 1.4, '4 4'), line(X0, 160, 360, 160, GRY, 1.4, '4 4'),
         g2_t(372, 92, 'höchste Haftreibung: µ' + g2_sub('Haft') + '·' + FN, size=13),
         g2_t(372, 186, 'Gleitreibung: µ' + g2_sub('Gleit') + '·' + FN, size=13),
         g2_t(372, 206, '(konstant, etwas kleiner)', size=13, bold=False),
         g2_t(250, 236, 'Haften:', size=14), g2_t(250, 254, 'Reibung = Schubkraft,', size=13, bold=False), g2_t(250, 272, 'der Körper ruht', size=13, bold=False),
         g2_t(520, 250, 'Gleiten', 'middle', 14), g2_arr(470, 268, 580, 268, INK, 2), g2_t(370, 134, 'Losreißen', 'start', 13, False)]
    save('p-reibung', 700, 380, b)

    # PM3K Inclined plane: weight split into downhill force and normal component
    al = math.radians(30)
    A, Bx, By = (90, 330), 530, 330
    Cy = By - (Bx - A[0]) * math.tan(al)
    u = (math.cos(al), -math.sin(al)); n = (-math.sin(al), -math.cos(al))
    P = (A[0] + 0.55 * (Bx - A[0]), A[1] - 0.55 * (Bx - A[0]) * math.tan(al))
    c = (P[0] + 30 * n[0], P[1] + 30 * n[1])
    L = 140; Fh, Fn = L * math.sin(al), L * math.cos(al)
    down = (c[0], c[1] + L)
    hang = (c[0] - u[0] * Fh, c[1] - u[1] * Fh)
    into = (c[0] - n[0] * Fn, c[1] - n[1] * Fn)
    norm = (c[0] + n[0] * Fn, c[1] + n[1] * Fn)
    blk = (f'<rect x="{c[0] - 40:.1f}" y="{c[1] - 30:.1f}" width="80" height="60" rx="6" fill="#fff3bf" stroke="{INK}" stroke-width="3" '
           f'transform="rotate({-math.degrees(al):.1f} {c[0]:.1f} {c[1]:.1f})"/>')
    b = [f'<polygon points="{A[0]},{A[1]} {Bx},{By} {Bx},{Cy:.1f}" fill="#e9ecef" stroke="{INK}" stroke-width="3"/>', blk,
         f'<path d="M{A[0] + 70} {A[1]} A70 70 0 0 0 {A[0] + 70 * math.cos(al):.1f} {A[1] - 70 * math.sin(al):.1f}" fill="none" stroke="{INK}" stroke-width="2"/>',
         g2_t(A[0] + 82, A[1] - 12, 'α', size=17),
         line(down[0], down[1], hang[0], hang[1], GRY, 1.6, '5 4'), line(down[0], down[1], into[0], into[1], GRY, 1.6, '5 4'),
         g2_arr(c[0], c[1], down[0], down[1], G2R), g2_arr(c[0], c[1], hang[0], hang[1], G2O), g2_arr(c[0], c[1], into[0], into[1], G2P),
         g2_arr(c[0], c[1], norm[0], norm[1], G2B),
         f'<path d="M{c[0]} {c[1] + 46} A46 46 0 0 0 {c[0] - n[0] * 46:.1f} {c[1] - n[1] * 46:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>',
         g2_t(c[0] + 8, c[1] + 64, 'α', size=15),
         g2_t(down[0] - 10, down[1] + 22, 'm·g', 'middle', col=G2R),
         g2_t(hang[0] - 8, hang[1] + 4, FH, 'end', col=G2O), g2_t(hang[0] - 8, hang[1] + 22, '= m·g·sin α', 'end', 13, col=G2O),
         g2_t(into[0] + 10, into[1] - 4, 'm·g·cos α', col=G2P), g2_t(into[0] + 10, into[1] + 14, '(in die Rampe)', size=13, bold=False, col=G2P),
         g2_t(norm[0] - 6, norm[1] - 10, FN + ' (Rampe drückt zurück)', 'middle', 13, col=G2B),
         g2_t(Bx + 12, (By + Cy) / 2, 'Höhe', size=13, bold=False), g2_t((A[0] + Bx) / 2, By + 24, 'waagerechte Länge', 'middle', 13, False),
         g2_t(560, 290, 'sin α = Höhe : Rampenlänge', size=13, bold=False), g2_t(560, 310, 'cos α = waagerecht : Rampenlänge', size=13, bold=False)]
    save('p-schiefe-ebene', 820, 380, b)

    # PM3 Work with an inclined pulling force: only the component along the path counts
    al = math.radians(60); L = 150
    o = (300, 250)
    tip = (o[0] + L * math.cos(al), o[1] - L * math.sin(al))
    b = [g2_ground(40, 700, 280), rect(170, 230, 130, 50, '#ffe8cc', INK, 3, 10), txt(235, 261, 'Schlitten', size=14, bold=True),
         line(o[0], o[1], tip[0] + 30 * math.cos(al), tip[1] - 30 * math.sin(al), '#868e96', 3),
         line(tip[0], tip[1], tip[0], o[1], GRY, 1.6, '5 4'),
         g2_arr(o[0], o[1], tip[0], tip[1], G2G), g2_arr(o[0], o[1], tip[0], o[1], G2O), g2_arr(tip[0], o[1], tip[0], tip[1], G2P, 2.5),
         f'<path d="M{o[0] + 50} {o[1]} A50 50 0 0 0 {o[0] + 50 * math.cos(al):.1f} {o[1] - 50 * math.sin(al):.1f}" fill="none" stroke="{INK}" stroke-width="2"/>',
         g2_t(o[0] + 56, o[1] - 22, 'α', size=16),
         g2_t(tip[0] - 14, tip[1] - 6, 'Zugkraft F', 'end', col=G2G),
         g2_t(tip[0] + 10, o[1] - 52, 'F·sin α', col=G2P), g2_t(tip[0] + 10, o[1] - 34, '(verrichtet keine Arbeit)', size=13, bold=False, col=G2P),
         g2_arr(170, 318, 470, 318, INK, 2.2), g2_t(320, 342, 'Weg s', 'middle', 14),
         g2_t(500, 120, 'Nur der Anteil in Wegrichtung', size=14), g2_t(500, 140, 'zählt: W = F·cos α · s', size=14),
         g2_t(500, 172, 'Beispiel: 50 N, α = 60°, s = 20 m', size=13, bold=False), g2_t(500, 190, 'W = 50 N · 0,5 · 20 m = 500 J', size=13, bold=False)]
    b.append(g2_t((o[0] + tip[0]) / 2 + 6, o[1] + 24, 'F·cos α', 'middle', 14, col=G2O))
    save('p-arbeit-schraeg', 820, 360, b)

    # PM3 Energy conservation in free fall: potential energy becomes kinetic energy
    def g2_bars(x, y, pot, kin, H=150, W=34):
        """Two energy bars (Epot blue, Ekin orange) with the same total height H, bottom at y."""
        return (rect(x, y - H * pot, W, H * pot, G2B, INK, 2, 3) if pot else '') + (rect(x + W + 8, y - H * kin, W, H * kin, G2O, INK, 2, 3) if kin else '') + \
               line(x - 6, y, x + 2 * W + 14, y, INK, 2)
    b = [line(110, 60, 110, 330, GRY, 1.5, '5 5'), g2_ground(60, 170, 330),
         ring(110, 60, 16, INK, 2.5, '#ffc9c9'), ring(110, 187, 16, INK, 2.5, '#ffc9c9'), ring(110, 314, 16, INK, 2.5, '#ffc9c9'),
         g2_arr(80, 314, 80, 60, INK, 2), g2_t(70, 190, 'h', 'end', 16),
         g2_t(134, 66, 'v = 0', 'start', 13, False), g2_t(134, 193, 'v', 'start', 13, False), g2_t(134, 304, 'v = √(2·g·h)', 'start', 13, False)]
    for i, (yb, pot, kin, t1, t2) in enumerate([(130, 1, 0, 'oben, in Ruhe:', 'nur E' + g2_sub('pot') + ' = m·g·h'),
                                                 (245, .5, .5, 'halbe Höhe:', 'je die Hälfte'),
                                                 (360, 0, 1, 'unten:', 'nur E' + g2_sub('kin') + ' = ½·m·v²')]):
        x = 270 + i * 165
        b += [g2_bars(x, 280, pot, kin), g2_t(x + 38, 306, t1, 'middle', 13), g2_t(x + 38, 324, t2, 'middle', 13, False)]
    b += [g2_t(270, 60, 'Summe E' + g2_sub('pot') + ' + E' + g2_sub('kin') + ' bleibt gleich (ohne Reibung)', size=14),
          rect(270, 84, 16, 16, G2B, INK, 1.5, 3), g2_t(292, 98, 'E' + g2_sub('pot'), size=13), rect(350, 84, 16, 16, G2O, INK, 1.5, 3), g2_t(372, 98, 'E' + g2_sub('kin'), size=13)]
    save('p-energie-fall', 740, 350, b)

    # PM3L Air drag: force grows with v², power with v³
    X0, Y0, SX, SY = 110, 320, 250, 32
    def g2_pt(v, f): return (X0 + v * SX, Y0 - f * SY)
    b = [axes(X0, Y0, 640, 50, 'Geschwindigkeit (Vielfaches)', 'Faktor', 46),
         curve([g2_pt(v / 50, (v / 50) ** 2) for v in range(0, 101)], G2B, 4), curve([g2_pt(v / 50, (v / 50) ** 3) for v in range(0, 101)], G2R, 4)]
    for f in (1, 2, 4, 8): b += [line(X0 - 5, Y0 - f * SY, X0, Y0 - f * SY, INK, 1.6), txt(X0 - 10, Y0 - f * SY + 5, str(f), 'end', 13)]
    for v in (1, 2): b += [line(X0 + v * SX, Y0, X0 + v * SX, Y0 + 5, INK, 1.6), txt(X0 + v * SX, Y0 + 22, f'{v}-fach', 'middle', 13)]
    b += [line(*g2_pt(1, 0), *g2_pt(1, 1), GRY, 1.3, '4 4'), line(*g2_pt(2, 0), *g2_pt(2, 8), GRY, 1.3, '4 4'),
          dots([g2_pt(1, 1), g2_pt(2, 4), g2_pt(2, 8)], 5, INK),
          g2_t(g2_pt(2, 8)[0] - 12, g2_pt(2, 8)[1] + 4, 'Leistung · 8', 'end', 14, col=G2R),
          g2_t(g2_pt(2, 4)[0] + 12, g2_pt(2, 4)[1] + 5, 'Kraft · 4', 'start', 14, col=G2B),
          g2_t(X0 + 30, 70, 'Luftwiderstandskraft F ∝ v²', size=14, col=G2B), g2_t(X0 + 30, 92, 'Leistung P = F·v ∝ v³', size=14, col=G2R)]
    save('p-luftwiderstand', 720, 380, b)

    # PM3L Efficiencies in a chain multiply
    def g2_flow(x1, x2, y, h, col): return f'<rect x="{x1}" y="{y - h / 2:.1f}" width="{x2 - x1}" height="{h:.1f}" fill="{col}" stroke="{INK}" stroke-width="1.5"/>'
    H = 120; yc = 130
    b = [g2_flow(40, 160, yc, H, '#ffe066'), box(160, yc - 75, 120, 150, 'Motor', '#e5dbff', 14, True, 'η = 0,8'),
         g2_flow(280, 420, yc - 0.1 * H, 0.8 * H, '#ffe066'), box(420, yc - 75, 120, 150, 'Getriebe', '#e5dbff', 14, True, 'η = 0,5'),
         g2_flow(540, 640, yc - 0.3 * H, 0.4 * H, '#ffe066'), g2_arr(640, yc - 0.3 * H, 690, yc - 0.3 * H, INK, 3),
         f'<path d="M220 {yc + 75} v40" stroke="#ff8787" stroke-width="{0.2 * H:.0f}"/>', g2_arr(220, yc + 100, 220, yc + 140, G2R, 3),
         f'<path d="M480 {yc + 75} v40" stroke="#ff8787" stroke-width="{0.4 * H:.0f}"/>', g2_arr(480, yc + 100, 480, yc + 140, G2R, 3),
         g2_t(100, yc + 5, '100 %', 'middle', 15), g2_t(350, yc - 7, '80 %', 'middle', 15), g2_t(590, yc - 31, '40 %', 'middle', 15),
         g2_t(240, yc + 136, '20 % Wärme', 'start', 13, col=G2R), g2_t(510, yc + 136, '40 % Wärme', 'start', 13, col=G2R),
         g2_t(100, yc - 80, 'Aufwand', 'middle', 14), g2_t(630, yc - 80, 'Nutzen', 'middle', 14),
         g2_t(360, 320, 'gesamt: η = 0,8 · 0,5 = 0,4', 'middle', 15)]
    save('p-wirkungsgrad-kette', 720, 340, b)

    # PM4 Hydraulic press: same pressure, force grows with the area (pistons at the same height)
    b = [f'<rect x="80" y="110" width="50" height="190" fill="{G2W}"/><rect x="130" y="250" width="230" height="50" fill="{G2W}"/><rect x="360" y="110" width="160" height="190" fill="{G2W}"/>',
         f'<path d="M80 40 V300 H520 V40 M130 40 V250 H360 V40" fill="none" stroke="{INK}" stroke-width="3"/>',
         rect(82, 98, 46, 12, '#495057', INK, 2, 2), rect(362, 98, 156, 12, '#495057', INK, 2, 2),
         rect(380, 44, 120, 54, '#ffc9c9', INK, 2.5, 8), txt(440, 77, 'Last', size=14, bold=True),
         g2_arr(105, 14, 105, 94, G2G, 3), g2_t(116, 30, 'F₁ klein', col=G2G),
         g2_arr(545, 150, 545, 60, G2B, 5), g2_t(558, 100, 'F₂ groß', col=G2B),
         g2_t(105, 330, 'A₁', 'middle', 15), g2_t(440, 330, 'A₂', 'middle', 15),
         g2_t(245, 282, 'an beiden Kolben derselbe Druck p', 'middle', 13),
         g2_t(580, 210, 'p = F₁/A₁ = F₂/A₂', size=14), g2_t(580, 232, 'F₂ = F₁ · A₂/A₁', size=14),
         g2_t(580, 268, 'kleiner Kolben: langer Weg,', size=13, bold=False), g2_t(580, 286, 'großer Kolben: kurzer Weg', size=13, bold=False),
         g2_t(580, 304, '(A₁·s₁ = A₂·s₂)', size=13, bold=False)]
    save('p-hydraulik', 800, 350, b)

    # PM4A Buoyancy as the difference of the pressure forces on a block
    b = [rect(40, 60, 520, 290, G2W, INK, 3, 4), line(40, 60, 560, 60, G2B, 3), g2_t(50, 82, 'Wasseroberfläche', size=13, bold=False),
         rect(190, 140, 140, 110, '#ffd8a8', INK, 3, 4)]
    for x in (215, 260, 305): b += [g2_arr(x, 105, x, 138, G2P, 3, 10), g2_arr(x, 310, x, 252, G2P, 3, 10)]
    for y, L in ((170, 30), (220, 46)): b += [g2_arr(188 - L, y, 188, y, GRY, 2.5, 10), g2_arr(332 + L, y, 332, y, GRY, 2.5, 10)]
    b += [g2_t(260, 98, 'oben: kleinerer Druck', 'middle', 13, col=G2P), g2_t(260, 332, 'unten: größerer Druck', 'middle', 13, col=G2P),
          g2_t(56, 250, 'seitlich:', size=13), g2_t(56, 268, 'hebt sich auf', size=13, bold=False),
          line(410, 60, 410, 140, INK, 1.6), line(402, 140, 418, 140, INK, 1.6), line(190, 140, 402, 140, GRY, 1, '3 3'),
          line(480, 60, 480, 250, INK, 1.6), line(472, 250, 488, 250, INK, 1.6), line(330, 250, 472, 250, GRY, 1, '3 3'),
          g2_t(418, 106, 'h' + g2_sub('oben'), size=13), g2_t(488, 200, 'h' + g2_sub('unten'), size=13),
          g2_arr(640, 260, 640, 130, G2B, 5), g2_t(656, 180, 'Auftrieb', col=G2B), g2_t(656, 198, 'F' + g2_sub('A') + ' = Δp·A', size=13, col=G2B),
          g2_t(580, 330, 'F' + g2_sub('A') + ' = ρ' + g2_sub('Fl') + '·g·V' + g2_sub('verdrängt'), size=14)]
    save('p-auftrieb-quader', 780, 370, b)

    # PM4A Floating, hovering, sinking: the densities decide
    b = [rect(40, 90, 640, 250, G2W, INK, 3, 4), line(40, 90, 680, 90, G2B, 3)]
    # floating block: density 0.6 → 60 % under water
    b += [rect(90, 90 - 32, 100, 80, '#ffd8a8', INK, 3, 4), g2_arr(140, 98, 140, 50, G2B, 4), g2_arr(124, 98, 124, 146, G2R, 4),
          g2_t(150, 48, 'F' + g2_sub('A'), col=G2B), g2_t(84, 146, 'F' + g2_sub('G'), 'end', col=G2R),
          line(200, 90, 210, 90, INK, 1), g2_t(196, 124, '60 %', 'start', 13, False)]
    # hovering
    b += [rect(310, 170, 100, 80, '#ffd8a8', INK, 3, 4), g2_arr(370, 210, 370, 130, G2B, 4), g2_arr(350, 210, 350, 290, G2R, 4),
          g2_t(382, 146, 'F' + g2_sub('A'), col=G2B), g2_t(338, 286, 'F' + g2_sub('G'), 'end', col=G2R)]
    # sinking
    b += [rect(530, 190, 100, 80, '#ced4da', INK, 3, 4), g2_arr(590, 230, 590, 150, G2B, 4), g2_arr(570, 230, 570, 334, G2R, 4),
          g2_t(602, 164, 'F' + g2_sub('A'), col=G2B), g2_t(558, 328, 'F' + g2_sub('G'), 'end', col=G2R)]
    b += [g2_t(140, 380, 'schwimmt', 'middle', 15), g2_t(140, 400, 'ρ' + g2_sub('K') + ' &lt; ρ' + g2_sub('Fl'), 'middle', 14, False),
          g2_t(360, 380, 'schwebt', 'middle', 15), g2_t(360, 400, 'ρ' + g2_sub('K') + ' = ρ' + g2_sub('Fl'), 'middle', 14, False),
          g2_t(660, 380, 'sinkt', 'end', 15), g2_t(660, 400, 'ρ' + g2_sub('K') + ' &gt; ρ' + g2_sub('Fl'), 'end', 14, False),
          g2_t(220, 60, 'eingetaucht: Anteil ρ' + g2_sub('K') + ' : ρ' + g2_sub('Fl'), 'start', 13, False)]
    save('p-schwimmen', 720, 420, b)

    # PM4A Apparent weight: a stone on a spring scale in air and under water (example 3: 75 N, 3 l)
    def g2_scale(x, y, reading, rope):
        return (line(x, 20, x, y - 60, INK, 2) + rect(x - 22, y - 60, 44, 60, '#f1f3f5', INK, 2.5, 6) +
                f'<path d="M{x - 10} {y - 52} l20 6 l-20 6 l20 6 l-20 6 l20 6 l-20 6" fill="none" stroke="{INK}" stroke-width="1.8"/>' +
                g2_t(x + 30, y - 24, reading, 'start', 15) + line(x, y, x, y + rope, INK, 2))
    def g2_stone(cx, top): return f'<path d="M{cx - 30} {top + 2} q30 -14 60 0 q16 30 -6 52 q-24 14 -50 0 q-20 -26 -4 -52z" fill="#ced4da" stroke="{INK}" stroke-width="3"/>'
    b = [g2_scale(150, 110, '75 N', 30), g2_stone(150, 138),
         g2_arr(150, 168, 150, 258, G2R, 4), g2_t(162, 252, 'F' + g2_sub('G') + ' = 75 N', col=G2R), g2_t(150, 330, 'an Luft', 'middle', 15),
         rect(330, 150, 290, 170, G2W, INK, 3, 4), line(330, 150, 620, 150, G2B, 3),
         g2_scale(470, 110, '45 N', 88), g2_stone(470, 196),
         g2_arr(462, 226, 462, 316, G2R, 4), g2_t(450, 310, 'F' + g2_sub('G') + ' = 75 N', 'end', 13, col=G2R),
         g2_arr(484, 226, 484, 190, G2B, 4), g2_t(510, 238, 'Auftrieb 30 N', 'start', 13, col=G2B),
         g2_arr(446, 196, 446, 142, G2G, 3), g2_t(436, 176, 'Seil 45 N', 'end', 13, col=G2G),
         g2_t(475, 344, 'ganz unter Wasser (3 l verdrängt)', 'middle', 14),
         g2_t(640, 70, 'scheinbares Gewicht', 'start', 14), g2_t(640, 90, '= Gewicht − Auftrieb', 'start', 13, False), g2_t(640, 110, '= 75 N − 30 N = 45 N', 'start', 13, False)]
    save('p-scheinbares-gewicht', 830, 360, b)

    # PM4S Continuity: same volume flow, narrow part four times faster
    b = [f'<path d="M40 80 H300 C350 80 350 130 400 130 H730 M40 280 H300 C350 280 350 230 400 230 H730" fill="none" stroke="{INK}" stroke-width="3"/>',
         f'<path d="M40 80 H300 C350 80 350 130 400 130 H730 V230 H400 C350 230 350 280 300 280 H40Z" fill="{G2W}" stroke="none"/>',
         f'<path d="M40 80 H300 C350 80 350 130 400 130 H730 M40 280 H300 C350 280 350 230 400 230 H730" fill="none" stroke="{INK}" stroke-width="3"/>',
         rect(150, 82, 24, 196, '#ffc078', 'none', 0, 0), rect(410, 132, 96, 96, '#ffc078', 'none', 0, 0),
         g2_arr(70, 180, 120, 180, G2B, 4), g2_arr(520, 180, 720, 180, G2B, 4),
         g2_t(95, 168, 'v₁', 'middle', 15, col=G2B), g2_t(620, 168, 'v₂ = 4·v₁', 'middle', 14, col=G2B),
         g2_t(162, 64, 'gleiches Volumen', 'middle', 13, False), g2_t(458, 116, 'gleiches Volumen', 'middle', 13, False),
         g2_t(170, 310, 'Querschnitt A₁ (Durchmesser d)', 'middle', 14), g2_t(550, 262, 'A₂ = A₁/4 (Durchmesser d/2)', 'middle', 14),
         g2_t(370, 344, 'Volumenstrom Q = A₁·v₁ = A₂·v₂ überall gleich', 'middle', 15)]
    save('p-kontinuitaet', 760, 360, b)

    # PM4S Vessels in series and in parallel, like resistors
    def g2_vessel(x, y, w, label): return rect(x, y - 13, w, 26, '#ffd8a8', INK, 2.5, 13) + txt(x + w / 2, y + 5, label, 'middle', 14, True)
    b = [g2_t(190, 34, 'in Reihe', 'middle', 16), line(40, 110, 90, 110, INK, 3), g2_vessel(90, 110, 90, 'R₁'), line(180, 110, 210, 110, INK, 3), g2_vessel(210, 110, 90, 'R₂'), line(300, 110, 340, 110, INK, 3),
         g2_arr(40, 80, 90, 80, G2B, 3), g2_t(64, 70, 'Q', 'middle', 14, col=G2B), g2_arr(290, 80, 340, 80, G2B, 3), g2_t(316, 70, 'Q', 'middle', 14, col=G2B),
         g2_t(190, 170, 'R' + g2_sub('ges') + ' = R₁ + R₂', 'middle', 14), g2_t(190, 192, 'gleiches Q in beiden', 'middle', 13, False), g2_t(190, 212, 'Δp' + g2_sub('ges') + ' = Δp₁ + Δp₂', 'middle', 13, False),
         line(380, 30, 380, 240, GRY, 1.5, '5 5'),
         g2_t(575, 34, 'parallel', 'middle', 16), line(410, 110, 460, 110, INK, 3), line(460, 70, 460, 150, INK, 3),
         line(460, 70, 520, 70, INK, 3), g2_vessel(520, 70, 90, 'R₁'), line(610, 70, 670, 70, INK, 3),
         line(460, 150, 520, 150, INK, 3), g2_vessel(520, 150, 90, 'R₂'), line(610, 150, 670, 150, INK, 3), line(670, 70, 670, 150, INK, 3), line(670, 110, 720, 110, INK, 3),
         g2_arr(410, 90, 450, 90, G2B, 3), g2_t(426, 80, 'Q', 'middle', 14, col=G2B), g2_t(565, 50, 'Q₁', 'middle', 13, col=G2B), g2_t(565, 186, 'Q₂', 'middle', 13, col=G2B),
         g2_t(575, 214, '1/R' + g2_sub('ges') + ' = 1/R₁ + 1/R₂', 'middle', 14), g2_t(575, 236, 'gleiches Δp, Q = Q₁ + Q₂', 'middle', 13, False)]
    save('p-gefaesse', 760, 260, b)

    # PM5 Spring: force grows linearly, the energy is the triangle under the line
    X0, Y0 = 330, 300
    b = [axes(X0, Y0, 700, 50, 'Dehnung s', 'Kraft F', 40),
         f'<polygon points="{X0},{Y0} 600,{Y0} 600,100" fill="#ffe066" stroke="none"/>', curve([(X0, Y0), (660, 56)], G2P, 4),
         line(600, Y0, 600, 100, INK, 1.4, '4 4'), line(X0, 100, 600, 100, INK, 1.4, '4 4'),
         txt(600, Y0 + 22, 's', 'middle', 14, True), txt(X0 - 8, 105, 'D·s', 'end', 14, True),
         g2_t(510, 250, 'Fläche = E', 'middle', 14), g2_t(510, 270, '= ½·D·s²', 'middle', 14),
         g2_t(470, 150, 'F = D·s', 'end', 14, col=G2P)]
    # spring sketch, relaxed and stretched
    b += [line(40, 40, 260, 40, INK, 4), line(80, 40, 80, 60, INK, 2), line(200, 40, 200, 60, INK, 2)]
    for x, n, L in ((80, 8, 90), (200, 8, 160)):
        pts = [(x, 60)] + [(x + (12 if k % 2 else -12), 60 + (k + .5) * L / n) for k in range(n)] + [(x, 60 + L)]
        b.append(curve(pts, INK, 2.2))
    b += [txt(80, 176, 'ohne Last', 'middle', 13), rect(186, 220, 28, 20, '#ced4da', INK, 2, 3),
          line(90, 150, 230, 150, GRY, 1.3, '4 4'), g2_arr(240, 150, 240, 220, INK, 2), g2_arr(240, 220, 240, 150, INK, 2), g2_t(250, 192, 's', 'start', 15),
          g2_arr(200, 240, 200, 290, G2R, 3), g2_t(212, 286, 'F', 'start', 14, col=G2R)]
    save('p-feder', 760, 360, b)

    # PW1 Kelvin and Celsius: same steps, shifted by 273
    def g2_ky(k): return 312 - k * 0.66
    b = [rect(170, g2_ky(400), 20, g2_ky(0) - g2_ky(400), '#f1f3f5', INK, 2, 4), rect(430, g2_ky(400), 20, g2_ky(0) - g2_ky(400), '#f1f3f5', INK, 2, 4),
         g2_t(180, 26, 'Kelvin', 'middle', 15), g2_t(440, 26, 'Celsius', 'middle', 15)]
    for k, c, name in ((0, '−273 °C', 'absoluter Nullpunkt'), (273, '0 °C', 'Eis schmilzt'), (310, '37 °C', 'Körper'), (373, '100 °C', 'Wasser siedet')):
        y = g2_ky(k)
        b += [line(160, y, 460, y, GRY if k else INK, 1.4, '4 4'), g2_t(152, y + 5, f'{k} K', 'end', 14), g2_t(462, y + 5, c, 'start', 14), g2_t(560, y + 5, name, 'start', 13, False)]
    b += [g2_arr(250, g2_ky(150), 370, g2_ky(150), G2P, 3), g2_t(310, g2_ky(150) - 10, '− 273', 'middle', 14, col=G2P),
          g2_arr(370, g2_ky(110), 250, g2_ky(110), G2P, 3), g2_t(310, g2_ky(110) + 22, '+ 273', 'middle', 14, col=G2P),
          g2_t(310, 345, 'gleiche Schrittweite: 1 K = 1 °C Unterschied', 'middle', 13, False)]
    save('p-temperaturskalen', 740, 360, b)

    # PW1 Anomaly of water: highest density at 4 °C, a frozen lake
    RHO = [999.84, 999.90, 999.94, 999.96, 999.97, 999.96, 999.94, 999.90, 999.85, 999.78, 999.70, 999.61, 999.50]
    X0, Y0 = 120, 300
    def g2_ax(t): return X0 + t * 30
    def g2_ay(r): return Y0 - (r - 999.4) * 400
    b = [axes(X0, Y0, 490, 40, 'Temperatur in °C', 'Dichte in kg/m³', 70), curve([(g2_ax(t), g2_ay(r)) for t, r in enumerate(RHO)], G2B, 4)]
    for t in (0, 4, 8, 12): b += [line(g2_ax(t), Y0, g2_ax(t), Y0 + 5, INK, 1.6), txt(g2_ax(t), Y0 + 22, str(t), 'middle', 13)]
    for r in (999.5, 999.7, 999.9): b += [line(X0 - 5, g2_ay(r), X0, g2_ay(r), INK, 1.6), txt(X0 - 8, g2_ay(r) + 5, f'{r:.1f}'.replace('.', ','), 'end', 13)]
    b += [line(g2_ax(4), Y0, g2_ax(4), g2_ay(999.97), GRY, 1.4, '4 4'), dots([(g2_ax(4), g2_ay(999.97))], 5, INK),
          g2_t(g2_ax(4) + 10, g2_ay(999.97) - 12, 'größte Dichte bei 4 °C', 'start', 13)]
    # lake
    b += [f'<path d="M560 110 H760 L730 300 H590Z" fill="#a5d8ff" stroke="{INK}" stroke-width="2.5"/>', rect(560, 96, 200, 16, '#f8f9fa', INK, 2, 2),
          g2_t(660, 88, 'Eis, 0 °C', 'middle', 13), g2_t(660, 140, '0 bis 4 °C', 'middle', 13, False), g2_t(660, 240, 'unten 4 °C:', 'middle', 13), g2_t(660, 258, 'dichtestes Wasser', 'middle', 13, False),
          g2_t(660, 340, 'Der See friert von oben zu', 'middle', 13)]
    save('p-anomalie', 800, 360, b)

    # PW2 Ways the body loses heat
    b = [f'<ellipse cx="360" cy="80" rx="30" ry="34" fill="#ffd8a8" stroke="{INK}" stroke-width="3"/>',
         f'<rect x="312" y="118" width="96" height="150" rx="40" fill="#ffd8a8" stroke="{INK}" stroke-width="3"/>',
         rect(250, 268, 220, 22, '#adb5bd', INK, 2.5, 4), g2_t(262, 284, 'kalte Bank', 'start', 13, False)]
    b += [g2_arr(360, 262, 360, 300, G2R, 3), g2_t(250, 320, 'Leitung: direkter Kontakt', 'start', 14, col=G2R)]
    for k in range(3):
        y = 140 + k * 40
        b.append(f'<path d="M418 {y} q10 -8 20 0 t20 0 t20 0 t20 0" fill="none" stroke="{G2O}" stroke-width="3"/>' + g2_arr(498, y, 520, y, G2O, 3, 10))
    b += [g2_t(530, 166, 'Strahlung (Infrarot)', 'start', 14, col=G2O), g2_t(530, 186, 'auch ohne Luft', 'start', 13, False)]
    for x in (240, 268):
        b.append(f'<path d="M{x} 250 q-14 -40 0 -80 q14 -40 0 -80" fill="none" stroke="{G2B}" stroke-width="3"/>' + g2_arr(x, 92, x, 70, G2B, 3, 10))
    b += [g2_t(220, 120, 'Konvektion:', 'end', 14, col=G2B), g2_t(220, 140, 'warme Luft steigt,', 'end', 13, False), g2_t(220, 158, 'Wind verstärkt sie', 'end', 13, False)]
    b += [dots([(330, 110), (392, 114), (318, 140)], 4, G2B)]
    b += [''.join(f'<path d="M{x} {y} q6 -8 0 -16 q-6 -8 0 -16" fill="none" stroke="{G2GR}" stroke-width="2.4"/>' for x, y in ((404, 66), (420, 74), (436, 62))),
          g2_t(450, 56, 'Verdunstung von Schweiß', 'start', 14, col=G2P), g2_t(450, 76, 'kühlt auch bei Hitze', 'start', 13, False)]
    save('p-waermetransport', 760, 340, b)

    # PW3 First law: energy into the system counts positive (example 1)
    b = [rect(230, 92, 220, 168, '#e7f5ff', 'none', 0, 0), f'<path d="M230 40 V260 H450 V40" fill="none" stroke="{INK}" stroke-width="3"/>',
         rect(232, 70, 216, 22, '#495057', INK, 2, 3), line(340, 10, 340, 70, INK, 4),
         g2_t(340, 170, 'Gas', 'middle', 16), g2_t(340, 192, 'innere Energie U', 'middle', 14, False),
         g2_arr(390, 10, 390, 66, G2G, 4), g2_t(402, 30, 'Arbeit am Gas: W = +300 J', 'start', 14, col=G2G),
         g2_arr(228, 200, 110, 200, G2R, 4), g2_t(170, 188, 'Wärme hinaus:', 'middle', 13, col=G2R), g2_t(170, 226, 'Q = −100 J', 'middle', 14, col=G2R),
         g2_t(340, 300, 'ΔU = Q + W = −100 J + 300 J = +200 J', 'middle', 15),
         g2_t(340, 324, 'hinein: positiv · hinaus: negativ (Sicht des Systems)', 'middle', 13, False)]
    save('p-erster-hauptsatz', 680, 345, b)

    # PW3 Heat engine between two reservoirs, Carnot limit (500 K and 300 K)
    b = [rect(140, 20, 300, 54, '#ffc9c9', INK, 3, 10), g2_t(290, 54, 'warmer Speicher, 500 K', 'middle', 15),
         rect(140, 286, 300, 54, '#d0ebff', INK, 3, 10), g2_t(290, 320, 'kalter Speicher, 300 K', 'middle', 15),
         ring(290, 180, 46, INK, 3, '#e5dbff'), g2_t(290, 176, 'Maschine', 'middle', 13), g2_t(290, 194, 'η ≤ 40 %', 'middle', 13, False),
         f'<path d="M290 76 V132" stroke="#ffa8a8" stroke-width="40"/>', g2_arr(290, 100, 290, 134, G2R, 3),
         f'<path d="M336 180 H470" stroke="#b2f2bb" stroke-width="16"/>', g2_arr(450, 180, 520, 180, G2G, 4),
         f'<path d="M290 228 V284" stroke="#a5d8ff" stroke-width="24"/>', g2_arr(290, 250, 290, 284, G2B, 3),
         g2_t(320, 110, 'Q' + g2_sub('warm') + ' = 100 %', 'start', 14, col=G2R), g2_t(530, 186, 'Nutzarbeit ≤ 40 %', 'start', 14, col=G2G),
         g2_t(320, 262, 'Abwärme ≥ 60 %', 'start', 14, col=G2B),
         g2_t(530, 60, 'η' + g2_sub('max') + ' = 1 − T' + g2_sub('kalt') + '/T' + g2_sub('warm'), 'start', 14),
         g2_t(530, 82, '= 1 − 300/500 = 0,4', 'start', 14, False), g2_t(530, 112, 'Temperaturen in Kelvin', 'start', 13, False)]
    save('p-waermekraftmaschine', 780, 360, b)

    # PW4 Isobaric and isochoric changes: straight lines through 0 K, not through 0 °C
    def g2_kel(x0, y0, yl, name):
        X = lambda T: x0 + T * 0.62
        out = [arrow(x0, y0, x0 + 250, y0, 2.2), arrow(x0, y0, x0, y0 - 220, 2.2), g2_ylabel(x0 - 24, y0 - 110, yl),
               line(X(0), y0, X(373), y0 - 0.5 * 373, G2GR, 2, '6 5'), curve([(X(250), y0 - 0.5 * 250), (X(373), y0 - 0.5 * 373)], G2P, 4),
               txt(X(30), y0 - 0.5 * 60 - 51, 'verlängert', 'start', 13, False, G2GR)]
        for T, lb in ((0, '0 K'), (273, '273 K')): out += [line(X(T), y0, X(T), y0 + 6, INK, 1.6), txt(X(T), y0 + 22, lb, 'middle', 13)]
        out += [txt(X(273), y0 + 40, '(0 °C)', 'middle', 13), txt(x0 + 125, y0 + 64, 'Temperatur T', 'middle', 14, True), txt(x0 + 125, 22, name, 'middle', 15, True)]
        return out
    b = g2_kel(70, 250, 'Volumen V', 'p konstant: V/T = konstant') + g2_kel(430, 250, 'Druck p', 'V konstant: p/T = konstant')
    b += [g2_t(380, 345, 'Doppelte Kelvin-Temperatur heißt doppeltes V oder p, doppelte Celsius-Temperatur nicht', 'middle', 13, False)]
    save('p-zustandsaenderungen', 760, 360, b)

    # PW4 Partial pressures at sea level and at 5500 m
    def g2_pbar(y, total, label):
        s = 0.5; out = []; x = 140
        for share, col, name in ((0.78, '#a5d8ff', 'N₂ 78 %'), (0.21, '#ffc9c9', 'O₂ 21 %'), (0.01, '#dee2e6', '')):
            w = total * share * s
            out += [rect(x, y, w, 40, col, INK, 2, 0)]
            if name: out.append(txt(x + w / 2, y + 26, name if w > 80 else name.split()[0], 'middle', 13, True))
            x += w
        out += [g2_t(130, y + 26, label, 'end', 14), g2_t(x + 10, y + 26, f'{total} hPa', 'start', 14, False)]
        return out
    b = g2_pbar(60, 1013, 'Meereshöhe') + g2_pbar(150, 507, '5500 m')
    b += [g2_t(140, 132, 'O₂-Partialdruck = 21 % von 1013 hPa ≈ 213 hPa', 'start', 13, False),
          g2_t(140, 222, 'halber Gesamtdruck, gleiche Anteile: O₂ nur noch ≈ 106 hPa', 'start', 13, False)]
    save('p-partialdruck', 760, 250, b)
g2_draw()


# ---------------------------------------------------------------- Physics: optics, waves, electricity (figure pass for #96)
def g3_sub(main, idx): return f'{main}<tspan baseline-shift="sub" font-size="11">{idx}</tspan>'
def g3_arrow(x1, y1, x2, y2, col=INK, w=2.5):
    ang = math.atan2(y2 - y1, x2 - x1); L = 10
    p = [(x2, y2), (x2 - L*math.cos(ang - .45), y2 - L*math.sin(ang - .45)), (x2 - L*math.cos(ang + .45), y2 - L*math.sin(ang + .45))]
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 6*math.cos(ang):.1f}" y2="{y2 - 6*math.sin(ang):.1f}" stroke="{col}" stroke-width="{w}"/>'
            f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def g3_head(x1, y1, x2, y2, col=INK):
    """Only an arrowhead at the middle of the segment, pointing from (x1, y1) to (x2, y2)."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; ang = math.atan2(y2 - y1, x2 - x1); L = 11
    p = [(mx + L/2*math.cos(ang), my + L/2*math.sin(ang)), (mx - L/2*math.cos(ang) - L*.45*math.sin(ang), my - L/2*math.sin(ang) + L*.45*math.cos(ang)),
         (mx - L/2*math.cos(ang) + L*.45*math.sin(ang), my - L/2*math.sin(ang) - L*.45*math.cos(ang))]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def g3_ray(pts, col, w=2.6, dash=''):
    """A light ray through the points, with an arrowhead on each segment."""
    return curve(pts, col, w, dash) + ''.join(g3_head(*pts[i], *pts[i + 1], col) for i in range(len(pts) - 1))
def g3_dim(x1, x2, y, label, col=INK, size=13):
    """Horizontal dimension line with arrows at both ends and a label above."""
    return g3_arrow((x1 + x2) / 2, y, x1, y, col, 1.6) + g3_arrow((x1 + x2) / 2, y, x2, y, col, 1.6) + txt((x1 + x2) / 2, y - 7, label, size=size, bold=True, fill=col)
def g3_vdim(x, y1, y2, label, col=INK, anchor='start', size=13):
    return g3_arrow(x, (y1 + y2) / 2, x, y1, col, 1.6) + g3_arrow(x, (y1 + y2) / 2, x, y2, col, 1.6) + txt(x + (8 if anchor == 'start' else -8), (y1 + y2) / 2 + 5, label, anchor, size, True, col)
def g3_convex(x, top, bot, bulge=26, fill='#d0ebff'):
    m = (top + bot) / 2
    return f'<path d="M{x} {top} Q{x + bulge} {m} {x} {bot} Q{x - bulge} {m} {x} {top}Z" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
def g3_concave(x, top, bot, w=16, dip=10, fill='#d0ebff'):
    m = (top + bot) / 2
    return (f'<path d="M{x - w} {top} H{x + w} Q{x + w - 2*dip} {m} {x + w} {bot} H{x - w} Q{x - w + 2*dip} {m} {x - w} {top}Z" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>')
def g3_arc(cx, cy, r, a1, a2, col=INK, w=2.2):
    """Arc of radius r around (cx, cy) from angle a1 to a2 (degrees, mathematical: counter-clockwise, y up)."""
    p1 = (cx + r*math.cos(math.radians(a1)), cy - r*math.sin(math.radians(a1))); p2 = (cx + r*math.cos(math.radians(a2)), cy - r*math.sin(math.radians(a2)))
    sweep = 0 if a2 > a1 else 1
    return f'<path d="M{p1[0]:.1f} {p1[1]:.1f} A{r} {r} 0 0 {sweep} {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def g3_obj(x, y0, h, col=INK, w=4.5):
    """Object or image arrow from the axis (y0) to y0 - h (h < 0: pointing down)."""
    return g3_arrow(x, y0, x, y0 - h, col, w)
def g3_eye(cx, cy, r=72, lens_rx=10, lens_ry=30):
    return (ring(cx, cy, r, INK, 3, '#f8f9fa') + f'<path d="M{cx + r*math.cos(math.radians(40)):.1f} {cy - r*math.sin(math.radians(40)):.1f} A{r} {r} 0 0 1 {cx + r*math.cos(math.radians(40)):.1f} {cy + r*math.sin(math.radians(40)):.1f}" fill="none" stroke="#f08c00" stroke-width="6"/>'
            + f'<ellipse cx="{cx - r + 22}" cy="{cy}" rx="{lens_rx}" ry="{lens_ry}" fill="#d0ebff" stroke="{INK}" stroke-width="2.2"/>')
def g3_res(x, y, label, vertical=False):
    return (rect(x - 13, y - 30, 26, 60, '#fff3bf') + txt(x + 22, y + 5, label, 'start', 13, True)) if vertical else (rect(x - 30, y - 13, 60, 26, '#fff3bf') + txt(x, y - 22, label, size=13, bold=True))
G3_RAINBOW = ['#e03131', '#f76707', '#fab005', '#2f9e44', '#1c7ed6', '#7048e8']

# PO1 Reflection: angles against the normal (lesson example: 25° to the surface = 65° to the normal)
hx, hy, L = 350, 250, 260; a = math.radians(65)
px, py = hx - L*math.sin(a), hy - L*math.cos(a); qx = hx + L*math.sin(a)
b = [f'<rect x="70" y="{hy}" width="560" height="16" fill="#dee2e6" stroke="{INK}" stroke-width="2.5"/>',
     ''.join(line(x, hy + 16, x - 14, hy + 34, GRY, 2) for x in range(90, 640, 22)), txt(624, hy - 8, 'Spiegel', 'end', 13, True),
     line(hx, hy, hx, 50, INK, 1.6, '7 5'), txt(hx, 42, 'Lot', size=13, bold=True),
     g3_ray([(px, py), (hx, hy)], ORA, 3), g3_ray([(hx, hy), (qx, py)], ORA, 3),
     g3_arc(hx, hy, 70, 90, 155, PUR), txt(hx - 34, hy - 82, 'α = 65°', 'end', 14, True, PUR),
     g3_arc(hx, hy, 70, 25, 90, PUR), txt(hx + 34, hy - 82, 'α′ = 65°', 'start', 14, True, PUR),
     g3_arc(hx, hy, 140, 155, 180, GRN), txt(hx - 150, hy - 22, '25°', 'end', 14, True, GRN),
     txt(px - 6, py - 12, 'einfallender Strahl', 'start', 13), txt(qx + 6, py - 12, 'reflektierter Strahl', 'end', 13),
     txt(hx, 300, 'Einfallswinkel = Ausfallswinkel, beide gegen das Lot gemessen', size=14, bold=True),
     txt(hx, 322, '25° zur Oberfläche heißt 90° − 25° = 65° zum Lot', size=13)]
save('p-reflexion', 700, 340, b)

# PO1 Dispersion in a prism (refractive indices exaggerated so that the colours separate visibly)
def g3_refract(d, nrm, n1, n2):
    """Snell's law for unit direction d at a surface with unit normal nrm pointing against d."""
    c = -(nrm[0]*d[0] + nrm[1]*d[1]); r = n1 / n2; k = 1 - r*r*(1 - c*c)
    return (r*d[0] + (r*c - math.sqrt(k))*nrm[0], r*d[1] + (r*c - math.sqrt(k))*nrm[1])
def g3_hit(p, d, a, b_):
    """Intersection of the ray p + t·d with the line through a and b_."""
    ex, ey = b_[0] - a[0], b_[1] - a[1]; den = d[0]*ey - d[1]*ex
    t = ((a[0] - p[0])*ey - (a[1] - p[1])*ex) / den
    return (p[0] + t*d[0], p[1] + t*d[1])
A_, L_, R_ = (330, 50), (220, 260), (440, 260)
def g3_unit(v): n = math.hypot(*v); return (v[0]/n, v[1]/n)
nl = g3_unit((-(A_[1] - L_[1]), A_[0] - L_[0])); nl = nl if nl[0] < 0 else (-nl[0], -nl[1])          # outward normal of the left face
nr = g3_unit((-(R_[1] - A_[1]), R_[0] - A_[0])); nr = nr if nr[0] > 0 else (-nr[0], -nr[1])          # outward normal of the right face
p0 = (40, 200); d0 = g3_unit((1, -0.22)); h1 = g3_hit(p0, d0, A_, L_)
b = [f'<polygon points="{A_[0]},{A_[1]} {L_[0]},{L_[1]} {R_[0]},{R_[1]}" fill="#e7f5ff" stroke="{INK}" stroke-width="3"/>',
     curve([p0, h1], INK, 4) + g3_head(*p0, *h1), txt(60, 230, 'weißes Licht', 'start', 14, True)]
ends = []
for col, n in zip(G3_RAINBOW, (1.45, 1.49, 1.53, 1.57, 1.61, 1.65)):
    d1 = g3_refract(d0, nl, 1.0, n); h2 = g3_hit(h1, d1, A_, R_)
    d2 = g3_refract(d1, (-nr[0], -nr[1]), n, 1.0)             # the normal against d1 is the inward one
    e = (h2[0] + 190*d2[0], h2[1] + 190*d2[1]); ends.append(e)
    b += [curve([h1, h2], col, 1.8), curve([h2, e], col, 3)]
b += [txt(ends[0][0] + 8, ends[0][1] + 5, 'Rot', 'start', 14, True, G3_RAINBOW[0]), txt(ends[-1][0] + 8, ends[-1][1] + 5, 'Violett', 'start', 14, True, G3_RAINBOW[-1]),
      txt(330, 306, 'Blau und Violett haben im Glas die größere Brechzahl und werden stärker gebrochen', size=13, bold=True),
      txt(330, 326, '(Unterschiede zur Deutlichkeit übertrieben)', size=12)]
save('p-prisma', 740, 340, b)

# PO2 Magnifying glass: object inside the focal length (f = 120, g = 70 -> b = -168, B/G = 2.4)
lx, ay, f_, g_, G_ = 420, 240, 120, 70, 60
bb = 1 / (1 / f_ - 1 / g_); B_ = G_ * (-bb) / g_
ox, ix = lx - g_, lx + bb; top = ay - G_; itop = ay - B_
k1 = (ay - top) / f_                      # slope of the refracted parallel ray (through F')
k2 = (ay - top) / g_                      # slope of the centre ray
b = [line(30, ay, 710, ay, INK, 1.6), g3_convex(lx, 60, 330), dots([(lx - f_, ay), (lx + f_, ay)], 4.5, INK),
     txt(lx - f_, ay + 22, 'F', size=13, bold=True), txt(lx + f_, ay + 22, 'F′', size=13, bold=True),
     g3_ray([(ox, top), (lx, top), (700, top + k1*(700 - lx))], ORA), curve([(lx, top), (ix, itop)], ORA, 2, '6 5'),
     g3_ray([(ox, top), (540, top + k2*(540 - ox))], GRN), curve([(ox, top), (ix, itop)], GRN, 2, '6 5'),
     g3_obj(ox, ay, G_), g3_obj(ix, ay, B_, PUR, 4), txt(ox, ay + 40, 'Gegenstand', size=13, bold=True),
     txt(ix - 10, itop + 10, 'Bild: virtuell,', 'end', 13, True, PUR), txt(ix - 10, itop + 28, 'aufrecht, vergrößert', 'end', 13, True, PUR),
     txt(40, 306, 'g &lt; f (Lupe): Hinter der Linse laufen die', 'start', 13), txt(40, 324, 'Strahlen auseinander; das Auge verlängert', 'start', 13),
     txt(40, 342, 'sie rückwärts zum Bild auf der Gegenstandsseite.', 'start', 13)]
save('p-lupe', 740, 360, b)

# PO2 Diverging lens: always a virtual, upright, reduced image between F and the lens (f = -120, g = 220)
lx, ay, f_, g_, G_ = 420, 220, -120, 220, 80
bb = 1 / (1 / f_ - 1 / g_); B_ = G_ * (-bb) / g_
ox, ix = lx - g_, lx + bb; top = ay - G_; itop = ay - B_
k1 = (ay - top) / f_                       # refracted parallel ray: seems to come from F on the object side
k2 = (ay - top) / g_
b = [line(30, ay, 710, ay, INK, 1.6), g3_concave(lx, 70, 270), dots([(lx + f_, ay), (lx - f_, ay)], 4.5, INK),
     txt(lx + f_, ay + 22, 'F', size=13, bold=True), txt(lx - f_, ay + 22, 'F′', size=13, bold=True),
     g3_ray([(ox, top), (lx, top), (600, top + k1*(600 - lx))], ORA), curve([(lx, top), (lx + f_, ay)], ORA, 2, '6 5'),
     g3_ray([(ox, top), (560, top + k2*(560 - ox))], GRN),
     g3_obj(ox, ay, G_), g3_obj(ix, ay, B_, PUR, 4), txt(ox, ay + 22, 'Gegenstand', size=13, bold=True),
     txt(330, ay + 46, 'Bild: virtuell,', size=13, bold=True, fill=PUR), txt(330, ay + 64, 'aufrecht, verkleinert', size=13, bold=True, fill=PUR),
     line(70, 300, 100, 300, ORA, 3) + txt(108, 305, 'Parallelstrahl: läuft weg, als käme er von F', 'start', 12),
     line(70, 322, 100, 322, GRN, 3) + txt(108, 327, 'Mittelpunktstrahl: geradeaus', 'start', 12),
     line(70, 344, 100, 344, ORA, 2, '6 5') + txt(108, 349, 'rückwärts verlängert: schneidet den Mittelpunktstrahl im Bild', 'start', 12)]
save('p-zerstreuungslinse', 740, 364, b)

# PO2 Short sight and its correction with a minus lens
cy = 150
b = [g3_eye(200, cy, lens_ry=40), txt(200, 262, 'kurzsichtig: Brennpunkt vor der Netzhaut,', size=13, bold=True), txt(200, 280, 'auf der Netzhaut ein unscharfer Fleck', size=13)]
lens1 = 200 - 72 + 22; focus = (245, cy); ret = 272   # f = 95 px: the same eye as on the right (b = 122 px for a point 430 px in front)
for h in (-26, -13, 13, 26):
    y_end = focus[1] - h * (ret - focus[0]) / (focus[0] - lens1)
    b.append(g3_ray([(30, cy + h), (lens1, cy + h), focus, (ret, y_end)], '#e8590c', 2))
b += [dots([focus], 4, RED), lab(ret, cy, 330, 60, 'Netzhaut', 'end')]
b += [g3_eye(600, cy, lens_ry=40), g3_concave(420, 96, 204, 10, 7), txt(600, 262, 'mit Zerstreuungslinse (Minusglas):', size=13, bold=True), txt(600, 280, 'scharf auf der Netzhaut', size=13)]
lens2 = 600 - 72 + 22
for h in (-26, -13, 13, 26):
    y1 = cy + h + h * (lens2 - 420) / 300          # diverging after the minus lens, as if from a point 300 px in front of it (the far point)
    b.append(g3_ray([(360, cy + h), (420, cy + h), (lens2, y1), (672, cy)], '#e8590c', 2))
b += [dots([(672, cy)], 4, GRN), txt(420, 84, 'Minusglas', size=13, bold=True)]
save('p-kurzsichtig', 780, 300, b)

# PO3 Lens equation: g, b, f and the two similar triangles of the centre ray (f = 100, g = 170 -> b = 242.9, B = 100)
lx, ay, f_, g_, G_ = 380, 180, 100, 170, 70
bb = 1 / (1 / f_ - 1 / g_); B_ = G_ * bb / g_
ox, ix = lx - g_, lx + bb; top = ay - G_; ibot = ay + B_
b = [f'<polygon points="{ox},{ay} {ox},{top} {lx},{ay}" fill="#fff3bf"/>', f'<polygon points="{lx},{ay} {ix:.1f},{ay} {ix:.1f},{ibot:.1f}" fill="#e5dbff"/>',
     line(40, ay, 720, ay, INK, 1.6), g3_convex(lx, 50, 310), dots([(lx - f_, ay), (lx + f_, ay)], 4.5, INK),
     txt(lx - f_, ay - 10, 'F', size=13, bold=True), txt(lx + f_ + 4, ay - 10, 'F′', 'start', 13, True),
     g3_ray([(ox, top), (lx, top), (ix, ibot)], ORA), g3_ray([(ox, top), (ix, ibot)], GRN),
     g3_obj(ox, ay, G_), g3_obj(ix, ay, -B_, PUR, 4.5), txt(ox - 10, ay - G_ / 2 + 5, 'G', 'end', 15, True), txt(ix + 10, ay + B_ / 2 + 5, 'B', 'start', 15, True, PUR),
     line(ox, ay + 6, ox, 330, GRY, 1.2, '4 4'), line(lx, 312, lx, 330, GRY, 1.2, '4 4'), line(ix, ibot + 4, ix, 330, GRY, 1.2, '4 4'),
     g3_dim(ox, lx, 324, 'g'), g3_dim(lx, ix, 324, 'b', PUR), g3_dim(lx, lx + f_, 42, 'f'), line(lx + f_, 46, lx + f_, ay - 26, GRY, 1.2, '4 4'),
     txt(540, 76, '1/f = 1/g + 1/b', 'start', 16, True), txt(540, 100, 'B : G = b : g', 'start', 15, True), txt(540, 122, '(ähnliche Dreiecke)', 'start', 13)]
save('p-linsengleichung', 740, 345, b)

# PO3 Accommodation: same image distance, the lens becomes rounder for near objects
cy = 140
b = [g3_eye(220, cy, 72, 8, 32), txt(220, 248, 'Ferne: Linse flach, kleine Brechkraft', size=13, bold=True)]
l1 = 220 - 72 + 22
for h in (-22, -11, 11, 22): b.append(g3_ray([(30, cy + h), (l1, cy + h), (292, cy)], '#e8590c', 2))
b += [g3_eye(600, cy, 72, 15, 30), txt(560, 248, 'Nähe: Linse rund, große Brechkraft', size=13, bold=True)]
l2 = 600 - 72 + 22
b += [dots([(410, cy)], 5, INK), txt(410, cy - 14, 'naher Gegenstand', size=12)]
for h in (-22, -11, 11, 22): b.append(g3_ray([(410, cy), (l2, cy + h), (672, cy)], '#e8590c', 2))
b += [txt(400, 280, 'Die Bildweite (Linse bis Netzhaut) bleibt gleich; die Brechkraft ändert sich.', size=13)]
save('p-akkommodation', 760, 296, b)

# PO4 Harmonic oscillation: period T between two maxima, amplitude A from the rest position
x0, y0, Tp, Am = 90, 180, 200, 80
X3 = lambda t: x0 + t
b = [g3_arrow(x0, y0, 640, y0, INK, 2), g3_arrow(x0, 300, x0, 50, INK, 2), txt(640, y0 + 24, 'Zeit t', 'end', 14, True),
     f'<text x="52" y="{y0}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 52 {y0})">Auslenkung</text>',
     curve([(X3(t), y0 - Am*math.sin(2*math.pi*t/Tp)) for t in range(0, 481, 4)], PUR),
     line(X3(50), y0 - Am, X3(50), 56, GRY, 1.2, '4 4'), line(X3(250), y0 - Am, X3(250), 56, GRY, 1.2, '4 4'), g3_dim(X3(50), X3(250), 66, 'Periodendauer T'),
     g3_vdim(X3(450), y0, y0 - Am, 'Amplitude A', ORA), txt(640, y0 - 8, 'Ruhelage', 'end', 13),
     g3_dim(X3(150), X3(250), y0 + Am + 30, 'T/2', GRN), line(X3(150), y0 + Am, X3(150), y0 + Am + 38, GRY, 1.2, '4 4'), line(X3(250), y0 - Am, X3(250), y0 + Am + 38, GRY, 1.2, '4 4'),
     txt(X3(200), y0 + Am + 58, 'Umkehrpunkt zu Umkehrpunkt: eine halbe Periode', size=13), txt(470, 40, 'f = 1/T', 'start', 16, True)]
save('p-schwingung', 680, 330, b)

# PO4 Energy in a pendulum: potential energy at the turning points, kinetic energy at the bottom
pvx, pvy, Lp, amp = 360, 40, 220, math.radians(35)
bxl, byl = pvx - Lp*math.sin(amp), pvy + Lp*math.cos(amp); bxr = pvx + Lp*math.sin(amp); bot = pvy + Lp
b = [line(pvx - 60, pvy, pvx + 60, pvy, INK, 4), f'<path d="M{bxl:.1f} {byl:.1f} A{Lp} {Lp} 0 0 0 {bxr:.1f} {byl:.1f}" fill="none" stroke="{GRY}" stroke-width="2" stroke-dasharray="6 5"/>',
     line(pvx, pvy, bxl, byl, GRY, 1.6, '4 4'), line(pvx, pvy, bxr, byl, GRY, 1.6, '4 4'), line(pvx, pvy, pvx, bot, INK, 2),
     ring(bxl, byl, 14, INK, 2.5, '#ffe066'), ring(bxr, byl, 14, INK, 2.5, '#ffe066'), ring(pvx, bot, 14, INK, 2.5, '#ffa94d'),
     line(bxr + 18, byl, 600, byl, GRY, 1.2, '4 4'), line(pvx + 18, bot, 600, bot, GRY, 1.2, '4 4'), g3_vdim(590, byl, bot, 'h', INK, 'end'),
     g3_arrow(pvx + 20, bot + 26, pvx + 80, bot + 26, ORA, 3), txt(pvx, bot + 50, 'Ruhelage: v am größten, nur Bewegungsenergie', size=13, bold=True),
     txt(bxl - 22, byl - 10, 'Umkehrpunkt:', 'end', 13, True), txt(bxl - 22, byl + 8, 'v = 0, nur Lageenergie', 'end', 13),
     txt(bxr + 22, byl - 30, 'Umkehrpunkt', 'start', 13, True), txt(620, 140, 'm · g · h = ½ · m · v²', 'end', 14, True)]
save('p-pendel-energie', 700, 330, b)

# PO4 Damping: weak (amplitude decays by the same factor each period), critical and over-damped
x0, y0, Am, Tp = 90, 170, 110, 120.0
w0 = 2*math.pi / Tp; gam = 0.07 * w0
X4 = lambda t: x0 + t
weak = [(X4(t), y0 - Am*math.exp(-gam*t)*math.cos(math.sqrt(w0*w0 - gam*gam)*t)) for t in range(0, 561, 3)]
crit = [(X4(t), y0 - Am*(1 + w0*t)*math.exp(-w0*t)) for t in range(0, 561, 3)]
z = 3.0; r1, r2 = w0*(-z + math.sqrt(z*z - 1)), w0*(-z - math.sqrt(z*z - 1))
over = [(X4(t), y0 - Am*(r2*math.exp(r1*t) - r1*math.exp(r2*t)) / (r2 - r1)) for t in range(0, 561, 3)]
b = [g3_arrow(x0, y0, 670, y0, INK, 2), g3_arrow(x0, 300, x0, 40, INK, 2), txt(670, y0 + 46, 'Zeit', 'end', 14, True),
     f'<text x="52" y="{y0}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 52 {y0})">Auslenkung</text>',
     curve([(X4(t), y0 - Am*math.exp(-gam*t)) for t in range(0, 561, 6)], GRY, 1.6, '6 5'), curve([(X4(t), y0 + Am*math.exp(-gam*t)) for t in range(0, 561, 6)], GRY, 1.6, '6 5'),
     curve(weak, PUR, 3), curve(crit, GRN, 3.5), curve(over, ORA, 3.5),
     line(120, 316, 150, 316, PUR, 3) + txt(158, 321, 'schwach gedämpft: Takt bleibt, Ausschläge nehmen ab', 'start', 13),
     line(120, 338, 150, 338, GRN, 3.5) + txt(158, 343, 'aperiodischer Grenzfall: schnellste Rückkehr ohne Überschwingen', 'start', 13),
     line(120, 360, 150, 360, ORA, 3.5) + txt(158, 365, 'starke Dämpfung: langsames Zurückkriechen (Türschließer)', 'start', 13),
     txt(560, 56, 'Hüllkurve', 'start', 13, False, '#868e96')]
save('p-daempfung', 720, 380, b)

# PO4 Resonance curves: amplitude against the driving frequency for three dampings
X5 = lambda r: 100 + r * 260; Y5 = lambda A: 300 - A * 46
b = [axes(100, 300, 640, 50, 'Anregungsfrequenz f', 'Amplitude', 46), line(X5(1), 300, X5(1), 56, GRY, 1.3, '5 5'), txt(X5(1), 318, 'f₀', size=14, bold=True),
     txt(X5(1) + 6, 66, 'Eigenfrequenz', 'start', 13)]
for zeta, col, name, ty in ((0.1, PUR, 'schwache Dämpfung', 0), (0.25, BLU, 'mittlere', 0), (0.7, ORA, 'starke Dämpfung', 0)):
    pts = [(X5(r / 100), Y5(1 / math.sqrt((1 - (r/100)**2)**2 + (2*zeta*r/100)**2))) for r in range(0, 210, 1)]
    b.append(curve(pts, col, 3.2))
b += [txt(X5(1) - 24, Y5(5.0) + 4, 'schwache Dämpfung:', 'end', 13, True, PUR), txt(X5(1) - 24, Y5(5.0) + 22, 'hohe, scharfe Spitze', 'end', 13, True, PUR),
      txt(X5(1.24), Y5(2.0) - 4, 'mittlere Dämpfung', 'start', 13, True, BLU),
      txt(X5(1.55), Y5(0.75) - 10, 'starke Dämpfung', 'start', 13, True, ORA)]
save('p-resonanz', 680, 360, b)

# PO5 Transverse and longitudinal waves
b = [txt(30, 32, 'Transversalwelle (Seil): Teilchen schwingen quer zur Ausbreitung', 'start', 14, True)]
lam = 160
for i in range(31):
    x = 60 + i * 18; y = 100 - 32*math.sin(2*math.pi*(x - 60)/lam)
    b.append(dots([(x, y)], 5, PUR if i != 9 else ORA))
xq, yq = 60 + 9*18, 100 - 32*math.sin(2*math.pi*(9*18)/lam)
b += [g3_arrow(xq, yq, xq, yq - 36, ORA, 2), g3_arrow(xq, yq, xq, yq + 36, ORA, 2), dots([(xq, yq)], 5, ORA),
      g3_arrow(620, 100, 700, 100, INK, 3), txt(700, 126, 'Ausbreitung', 'end', 13)]
b += [txt(30, 190, 'Longitudinalwelle (Schall): Teilchen schwingen längs der Ausbreitung', 'start', 14, True)]
for row in (230, 250, 270):
    for i in range(48):
        x0_ = 60 + i * 11.6; x = x0_ + 10*math.sin(2*math.pi*(x0_ - 60)/240)
        b.append(dots([(x, row)], 3.6, ORA if (i == 14 and row == 250) else BLU))
b += [txt(180, 304, 'Verdichtung', size=13, bold=True), txt(300, 304, 'Verdünnung', size=13, bold=True), txt(420, 304, 'Verdichtung', size=13, bold=True), txt(540, 304, 'Verdünnung', size=13, bold=True),
      g3_arrow(60 + 14*11.6, 216, 60 + 14*11.6 - 22, 216, ORA, 2), g3_arrow(60 + 14*11.6, 216, 60 + 14*11.6 + 22, 216, ORA, 2),
      g3_arrow(630, 250, 710, 250, INK, 3), txt(710, 276, 'Ausbreitung', 'end', 13)]
save('p-quer-laengs', 740, 320, b)

# PO5 Electromagnetic spectrum: all at c, ordered by frequency
segs = [('Radio', 150, '#d0bfff'), ('Mikrowellen', 100, '#bac8ff'), ('Infrarot', 100, '#ffc9c9'), ('', 30, None), ('UV', 90, '#e5dbff'), ('Röntgen', 100, '#ced4da'), ('Gamma', 110, '#adb5bd')]
b = ['<defs><linearGradient id="g3spec" x1="0" x2="1"><stop offset="0" stop-color="#e03131"/><stop offset=".2" stop-color="#f76707"/><stop offset=".38" stop-color="#fab005"/>'
     '<stop offset=".58" stop-color="#2f9e44"/><stop offset=".8" stop-color="#1c7ed6"/><stop offset="1" stop-color="#7048e8"/></linearGradient></defs>']
x = 40
for name, w, col in segs:
    if col: b += [rect(x, 70, w, 50, col, INK, 2, 0), txt(x + w/2, 100, name, size=13, bold=True)]
    else: vx = x; b.append(f'<rect x="{x}" y="70" width="{w}" height="50" fill="url(#g3spec)" stroke="{INK}" stroke-width="2"/>')
    x += w
b += [txt(vx + 15, 58, 'sichtbares Licht', size=13, bold=True),
      line(vx, 120, 200, 180, GRY, 1.4, '4 4'), line(vx + 30, 120, 560, 180, GRY, 1.4, '4 4'),
      f'<rect x="200" y="180" width="360" height="34" rx="4" fill="url(#g3spec)" stroke="{INK}" stroke-width="2"/>',
      txt(200, 236, '750 nm (rot)', 'start', 13, True), txt(560, 236, '400 nm (violett)', 'end', 13, True),
      g3_arrow(120, 272, 660, 272, INK, 2.5), txt(390, 296, 'Frequenz und Photonenenergie steigen, die Wellenlänge sinkt', size=13, bold=True),
      txt(390, 34, 'Alle laufen im Vakuum mit c = 3 · 10⁸ m/s', size=14, bold=True)]
save('p-spektrum', 760, 312, b)

# PO5 Change of medium: frequency stays, wavelength shrinks with the speed
l1, l2, xb, y0 = 120, 80, 300, 150
def g3_w(x): return y0 - 48*math.sin(2*math.pi*(x - 60)/l1) if x <= xb else y0 - 48*math.sin(2*math.pi*(xb - 60)/l1 + 2*math.pi*(x - xb)/l2)
b = [f'<rect x="{xb}" y="50" width="400" height="200" fill="#d0ebff"/>', line(xb, 50, xb, 250, INK, 2.5),
     txt(60, 70, 'Medium 1: schneller (c₁)', 'start', 13, True), txt(xb + 14, 70, 'Medium 2: langsamer (c₂ &lt; c₁)', 'start', 13, True),
     line(60, y0, 700, y0, GRY, 1.2), curve([(x, g3_w(x)) for x in range(60, 701, 2)], PUR),
     g3_dim(90, 90 + l1, 234, 'λ₁'), line(90, y0 - 48, 90, 240, GRY, 1.1, '4 4'), line(90 + l1, y0 - 48, 90 + l1, 240, GRY, 1.1, '4 4'),
     g3_dim(xb + 20, xb + 20 + l2, 234, 'λ₂'), line(xb + 20, y0 - 48, xb + 20, 240, GRY, 1.1, '4 4'), line(xb + 20 + l2, y0 - 48, xb + 20 + l2, 240, GRY, 1.1, '4 4'),
     txt(380, 284, 'f bleibt gleich (die Grenzfläche gibt den Takt weiter); λ₂ : λ₁ = c₂ : c₁', size=13, bold=True)]
save('p-mediumwechsel', 760, 300, b)

# PO5U Echo principle: depth = c · t / 2 (lesson example: 40 µs at 1500 m/s -> 3 cm)
b = [f'<rect x="40" y="70" width="320" height="250" fill="#ffe3e3"/>', f'<rect x="40" y="230" width="320" height="90" fill="#fcc2d7"/>', line(40, 230, 360, 230, INK, 2.5),
     rect(150, 34, 100, 36, '#d0bfff', INK, 2.5, 8), txt(200, 57, 'Schallkopf', size=13, bold=True), txt(52, 92, 'Gewebe', 'start', 13, True), txt(52, 252, 'Grenzfläche', 'start', 13, True),
     g3_arrow(180, 74, 180, 226, ORA, 3), g3_arrow(220, 226, 220, 74, BLU, 3), txt(172, 160, 'Puls hin', 'end', 13, True, ORA), txt(228, 160, 'Echo zurück', 'start', 13, True, BLU),
     g3_vdim(328, 72, 228, 'd', INK, 'start', 15)]
X6 = lambda t: 420 + t * 5.2
pulse = lambda t, t0, a: a * math.exp(-((t - t0) / 1.3) ** 2) * math.sin(2*math.pi*(t - t0) / 1.1)
b += [g3_arrow(420, 200, 735, 200, INK, 2), g3_arrow(420, 280, 420, 80, INK, 2), txt(735, 188, 'Zeit in µs', 'end', 13, True),
      curve([(X6(t / 10), 200 - pulse(t / 10, 3, 70) - pulse(t / 10, 43, 34)) for t in range(0, 451)], PUR, 2.4),
      line(X6(3), 120, X6(3), 236, GRY, 1.2, '4 4'), line(X6(43), 120, X6(43), 236, GRY, 1.2, '4 4'), g3_dim(X6(3), X6(43), 248, 't = 40 µs'),
      txt(X6(3) + 4, 116, 'Sendepuls', 'start', 12), txt(X6(43) - 4, 150, 'Echo', 'end', 12),
      txt(570, 300, 'd = c · t / 2 = 1500 m/s · 40 µs / 2 = 3 cm', size=13, bold=True), txt(570, 320, 'die Laufzeit gilt für Hin- und Rückweg', size=13)]
save('p-echo', 760, 340, b)

# PO5U Doppler effect: wavefronts of a source moving to the right (v = 0.4 c)
sx, sy, c_, v_ = 440, 170, 30, 12
b = [ring(sx - v_*a, sy, c_*a, BLU, 2.2) for a in range(1, 6)]
b += [dots([(sx - v_*a, sy) for a in range(1, 6)], 2.6, GRY), ring(sx, sy, 10, INK, 2.5, '#ffd43b'), g3_arrow(sx + 12, sy, sx + 62, sy, ORA, 3), txt(sx + 40, sy - 10, 'v', size=15, bold=True, fill=ORA),
      txt(sx + 92, 60, 'vorn: Wellenfronten dichter', 'start', 13, True), txt(sx + 92, 78, '→ kürzere λ, höherer Ton', 'start', 13),
      txt(sx - 216, 60, 'hinten: weiter auseinander', 'end', 13, True), txt(sx - 216, 78, '→ längere λ, tieferer Ton', 'end', 13),
      txt(sx - 60, 346, 'Graue Punkte: wo die Quelle die einzelnen Wellenfronten ausgesandt hat', size=13)]
save('p-doppler', 760, 360, b)

# PO6 Double slit: path difference Δs = λ at the first bright fringe
s1, s2, scr, lam = (230, 150), (230, 210), 650, 15
b = [line(scr, 30, scr, 330, INK, 3), txt(scr + 4, 22, 'Schirm', 'middle', 13, True)]
b += [line(x, 40, x, 320, BLU, 1.6) for x in range(80, 216, lam)]
for s in (s1, s2):
    for k in range(1, 9): b.append(f'<path d="M{s[0]} {s[1] - lam*k} A{lam*k} {lam*k} 0 0 1 {s[0]} {s[1] + lam*k}" fill="none" stroke="{BLU}" stroke-width="1.2" opacity=".55"/>')
b += [rect(222, 30, 16, 112, '#495057', INK, 1, 0), rect(222, 158, 16, 44, '#495057', INK, 1, 0), rect(222, 218, 16, 112, '#495057', INK, 1, 0)]
ym = (s1[1] + s2[1]) / 2
def g3_ds(y): return math.hypot(scr - s2[0], y - s2[1]) - math.hypot(scr - s1[0], y - s1[1])
for y in range(32, 330, 2):
    I = math.cos(math.pi * g3_ds(y) / lam) ** 2
    b.append(f'<rect x="{scr + 4}" y="{y}" width="22" height="2" fill="#f59f00" opacity="{I:.2f}"/>')
yP = min(range(30, 180), key=lambda y: abs(g3_ds(y) - lam))
d1 = math.hypot(scr - s1[0], yP - s1[1]); u = g3_unit((s2[0] - scr, s2[1] - yP)); foot = (scr + d1*u[0], yP + d1*u[1])   # as far from P as the upper slit
b += [rect(174, s1[1] - 6, 34, s2[1] - s1[1] + 12, '#ffffff', 'none', 0, 0),
      curve([s1, (scr, yP)], PUR, 2), curve([s2, (scr, yP)], PUR, 2), f'<path d="M{s1[0]} {s1[1]} A{d1:.1f} {d1:.1f} 0 0 0 {foot[0]:.1f} {foot[1]:.1f}" fill="none" stroke="{GRY}" stroke-width="1.4" stroke-dasharray="3 3"/>', curve([s2, foot], ORA, 5),
      dots([(scr, yP)], 5, INK), txt(scr - 8, yP - 8, 'P: 1. heller Streifen', 'end', 13, True),
      txt(foot[0] + 8, foot[1] + 26, 'Δs = λ', 'start', 14, True, ORA), txt(scr - 8, ym + 5, '0. Ordnung (Δs = 0)', 'end', 12),
      g3_vdim(200, s1[1], s2[1], 'g', INK, 'end', 14), txt(130, 345, 'ebene Welle', size=13, bold=True), txt(440, 345, 'jeder Spalt sendet eine Kreiswelle', size=13)]
save('p-doppelspalt', 720, 360, b)

# PO6 Standing wave between fixed ends: L = 3 · λ/2
x0, x1, y0, Am = 80, 620, 140, 60
b = [rect(x0 - 16, 60, 16, 160, '#adb5bd', INK, 2, 0), rect(x1, 60, 16, 160, '#adb5bd', INK, 2, 0), line(x0, y0, x1, y0, GRY, 1.2)]
for k, op in ((1, 1), (0.6, .5), (-0.6, .5), (-1, 1)):
    b.append(f'<g opacity="{op}">' + curve([(x, y0 - k*Am*math.sin(3*math.pi*(x - x0)/(x1 - x0))) for x in range(x0, x1 + 1, 3)], PUR, 2.8) + '</g>')
kn = [x0 + (x1 - x0)*i/3 for i in range(4)]; ba = [x0 + (x1 - x0)*(i + .5)/3 for i in range(3)]
b += [dots([(x, y0) for x in kn], 5.5, RED), txt(kn[1], y0 - Am - 12, 'Knoten', size=13, bold=True, fill=RED), txt(kn[2], y0 - Am - 12, 'Knoten', size=13, bold=True, fill=RED),
      line(kn[1], y0 - Am - 6, kn[1], y0 - 9, RED, 1.2, '3 3'), line(kn[2], y0 - Am - 6, kn[2], y0 - 9, RED, 1.2, '3 3'),
      txt(ba[1], y0 - Am - 12, 'Bauch', size=13, bold=True, fill=PUR),
      g3_dim(kn[1], kn[2], 236, 'λ/2'), line(kn[1], y0 + 34, kn[1], 240, GRY, 1.1, '4 4'), line(kn[2], y0 + 34, kn[2], 240, GRY, 1.1, '4 4'),
      g3_dim(x0, x1, 280, 'L = 3 · λ/2 (2. Oberton)'), txt(350, 316, 'Zwischen festen Enden passen nur L = n · λ/2', size=13)]
save('p-stehende-welle', 700, 330, b)

# PO7 Inverse-square law: the same power on 1, 4, 9 squares
sx, sy = 60, 170
b = [ring(sx, sy, 10, INK, 2.5, '#ffd43b'), txt(sx, sy + 32, 'Quelle', size=13, bold=True)]
for k, x in ((1, 210), (2, 360), (3, 510)):
    hs = 20 * k
    b += [rect(x, sy - hs, 2*hs, 2*hs, ['#fff3bf', '#ffe8cc', '#ffd8a8'][k - 1], INK, 2, 0)]
    b += [line(x, sy - hs + 40*i, x + 2*hs, sy - hs + 40*i, INK, 1.2) + line(x + 40*i, sy - hs, x + 40*i, sy + hs, INK, 1.2) for i in range(1, k)]
for yy in (sy - 60, sy + 60): b.append(line(sx, sy, 510, yy, GRY, 1.4, '5 4'))
b.append(ring(sx, sy, 10, INK, 2.5, '#ffd43b'))
b += [txt(230, 240, 'Abstand r', size=13, bold=True), txt(230, 258, 'Fläche 1: I', size=13),
      txt(400, 254, 'Abstand 2r', size=13, bold=True), txt(400, 272, 'Fläche 4: I/4', size=13),
      txt(570, 270, 'Abstand 3r', size=13, bold=True), txt(570, 288, 'Fläche 9: I/9', size=13),
      txt(360, 40, 'Dieselbe Leistung verteilt sich auf eine Fläche, die mit r² wächst: I ∝ 1/r²', size=14, bold=True)]
save('p-abstandsgesetz', 720, 310, b)

# PL1 Field lines: from + to −; single charges and a pair (lines integrated numerically)
def g3_charge(x, y, sign): return ring(x, y, 15, INK, 2.5, '#ffc9c9' if sign > 0 else '#a5d8ff') + txt(x, y + 6, '+' if sign > 0 else '−', size=20, bold=True)
b = []
for cx, sign in ((110, 1), (300, -1)):
    for k in range(12):
        a = 2*math.pi*k/12; p1 = (cx + 20*math.cos(a), 160 + 20*math.sin(a)); p2 = (cx + 84*math.cos(a), 160 + 84*math.sin(a))
        b += [line(*p1, *p2, INK, 1.8), g3_head(*(p1 if sign > 0 else p2), *(p2 if sign > 0 else p1))]
    b.append(g3_charge(cx, 160, sign))
qs = [(520, 160, 1), (650, 160, -1)]
def g3_E(x, y):
    ex = ey = 0
    for qx, qy, q in qs:
        dx, dy = x - qx, y - qy; r3 = (dx*dx + dy*dy) ** 1.5; ex += q*dx/r3; ey += q*dy/r3
    return ex, ey
for k in range(14):
    a = 2*math.pi*(k + .5)/14; x, y = 520 + 17*math.cos(a), 160 + 17*math.sin(a); pts = [(x, y)]
    for _ in range(900):
        ex, ey = g3_E(x, y); n = math.hypot(ex, ey); x += 1.5*ex/n; y += 1.5*ey/n; pts.append((x, y))
        if math.hypot(x - 650, y - 160) < 17 or not (422 < x < 748 and 22 < y < 290): break
    b.append(curve(pts, INK, 1.8, ''))
    m = len(pts) // 2
    if len(pts) > 20: b.append(g3_head(*pts[m - 3], *pts[m + 3]))
    if math.hypot(x - 650, y - 160) >= 17:   # left the box: its mirror image runs into the minus charge
        mp = [(1170 - px, py) for px, py in pts]
        b.append(curve(mp, INK, 1.8, ''))
        if len(mp) > 20: b.append(g3_head(*mp[m + 3], *mp[m - 3]))
b += [g3_charge(520, 160, 1), g3_charge(650, 160, -1), line(400, 30, 400, 290, GRY, 1.2, '4 4'),
      txt(110, 280, 'positive Ladung:', size=13, bold=True), txt(110, 298, 'Feldlinien zeigen weg', size=13),
      txt(300, 280, 'negative Ladung:', size=13, bold=True), txt(300, 298, 'Feldlinien zeigen hin', size=13),
      txt(585, 310, 'Plus und Minus: von + nach −, dicht = stark', size=13, bold=True)]
save('p-feldlinien', 760, 325, b)

# PL1 Homogeneous field between plates: E = U/d, force and energy of a charge
pl, pr, top, bot = 200, 460, 60, 260
b = [rect(pl - 14, top, 14, bot - top, '#ffc9c9', INK, 2.5, 3), rect(pr, top, 14, bot - top, '#a5d8ff', INK, 2.5, 3)]
b += [txt(pl - 7, top + 22 + 32*i, '+', size=16, bold=True) for i in range(6)] + [txt(pr + 7, top + 22 + 32*i, '−', size=16, bold=True) for i in range(6)]
b += [g3_arrow(pl + 4, y, pr - 4, y, INK, 1.6) for y in range(78, 250, 28)]
b += [f'<path d="M{pl - 7} {top} V30 H{(pl + pr)/2 - 8} M{(pl + pr)/2 + 8} 30 H{pr + 7} V{top}" fill="none" stroke="{INK}" stroke-width="2.2"/>',
      line((pl + pr)/2 - 8, 16, (pl + pr)/2 - 8, 44, INK, 3), line((pl + pr)/2 + 8, 22, (pl + pr)/2 + 8, 38, INK, 5),
      txt((pl + pr)/2 - 16, 22, '+', 'end', 14, True), txt((pl + pr)/2 + 30, 20, 'U', 'start', 15, True),
      ring(300, 150, 11, INK, 2, '#ffd43b'), txt(300, 155, '+', size=14, bold=True), g3_arrow(312, 150, 380, 150, ORA, 4), txt(346, 181, 'F = Q · E', size=13, bold=True, fill=ORA),
      g3_dim(pl, pr, 290, 'Abstand d'), txt(500, 110, 'homogenes Feld:', 'start', 14, True), txt(500, 130, 'überall gleich stark', 'start', 13),
      txt(500, 148, 'und gleich gerichtet', 'start', 13), txt(500, 184, 'E = U / d', 'start', 16, True), txt(500, 214, 'von + nach −', 'start', 13),
      txt(500, 232, 'gewinnt die Ladung', 'start', 13), txt(500, 250, 'die Energie W = Q · U', 'start', 13)]
save('p-plattenfeld', 720, 310, b)

# PL1K Energy in a capacitor: area under the U-Q line
X7 = lambda q: 100 + q * 420; Y7 = lambda u: 290 - u * 220
b = [f'<polygon points="{X7(0)},{Y7(0)} {X7(1)},{Y7(0)} {X7(1)},{Y7(1)}" fill="#e5dbff"/>', axes(100, 290, 540, 50, 'Ladung Q', 'Spannung U', 40),
     curve([(X7(0), Y7(0)), (X7(1), Y7(1))], PUR, 3.5), line(X7(1), Y7(1), X7(1), 290, GRY, 1.3, '5 5'), line(100, Y7(1), X7(1), Y7(1), GRY, 1.3, '5 5'),
     txt(X7(1), 308, 'Q', size=14, bold=True), txt(92, Y7(1) + 5, 'U', 'end', 14, True),
     rect(X7(.12), Y7(.12), 16, 290 - Y7(.12), '#ffd43b', INK, 1.4, 0), rect(X7(.88), Y7(.88), 16, 290 - Y7(.88), '#ffd43b', INK, 1.4, 0),
     txt(X7(.66), 230, 'W = ½ · Q · U', size=16, bold=True), txt(X7(.66), 252, '= ½ · C · U²', size=14, bold=True),
     txt(560, 110, 'U wächst proportional zu Q.', 'start', 13), txt(560, 132, 'Die ersten Ladungen kommen', 'start', 13), txt(560, 150, 'bei kleiner Spannung hinein,', 'start', 13),
     txt(560, 168, 'die letzten gegen die volle.', 'start', 13), txt(560, 194, 'Fläche unter der Geraden', 'start', 13, True), txt(560, 212, '= gespeicherte Energie', 'start', 13, True)]
save('p-kondensator-energie', 780, 340, b)

# PL2 Coulomb: attraction and repulsion, and F ∝ 1/r² (lesson example: four times the distance -> 1/16)
b = [g3_charge(110, 80, 1), g3_charge(230, 80, 1), g3_arrow(94, 80, 40, 80, RED, 3.5), g3_arrow(246, 80, 300, 80, RED, 3.5), txt(170, 124, 'gleichnamig: Abstoßung', size=13, bold=True),
     g3_charge(90, 200, 1), g3_charge(250, 200, -1), g3_arrow(106, 200, 152, 200, RED, 3.5), g3_arrow(234, 200, 188, 200, RED, 3.5), txt(170, 244, 'ungleichnamig: Anziehung', size=13, bold=True),
     txt(170, 280, 'beide Kräfte gleich groß, entgegengesetzt', size=12)]
X8 = lambda r: 380 + (r - 0.5) * 92; Y8 = lambda F: 270 - F * 200
b += [axes(380, 270, 720, 40, 'Abstand r', 'Kraft F', 24), curve([(X8(r / 100), Y8(min(1.1, 1 / (r / 100) ** 2))) for r in range(96, 431, 2)], PUR, 3.2)]
for r, name in ((1, 'F'), (2, 'F/4'), (4, 'F/16')):
    b += [dots([(X8(r), Y8(1 / r**2))], 6, ORA), txt(X8(r), 290, f'{r}·r', size=13), txt(X8(r) + 8, Y8(1 / r**2) - 10, name, 'start', 14, True, ORA)]
b += [txt(560, 60, 'F = k · |Q₁ · Q₂| / r²', 'start', 14, True)]
save('p-coulomb', 760, 330, b)

# PL3 Characteristic curves: ohmic lines through the origin and an incandescent lamp
X9 = lambda u: 100 + u * 38; Y9 = lambda i: 290 - i * 380
def lamp(u, P=((0, 0), (3, .15), (6, .24), (9, .28), (12, .30))):
    """Monotone cubic (Fritsch-Carlson) through the lamp of lesson example 5: 150, 240, 280, 300 mA at 3, 6, 9, 12 V."""
    xs, ys = [p[0] for p in P], [p[1] for p in P]; d = [(ys[i + 1] - ys[i]) / 3 for i in range(4)]
    m = [d[0]] + [0 if d[i - 1]*d[i] <= 0 else 2 / (1/d[i - 1] + 1/d[i]) for i in range(1, 4)] + [d[3]]
    i = min(3, int(u // 3)); t = (u - xs[i]) / 3; h00, h10, h01, h11 = 2*t**3 - 3*t**2 + 1, t**3 - 2*t**2 + t, -2*t**3 + 3*t**2, t**3 - t**2
    return h00*ys[i] + h10*3*m[i] + h01*ys[i + 1] + h11*3*m[i + 1]
b = [axes(100, 290, 560, 50, 'Spannung U in V', 'Stromstärke I in A', 46)]
for u in (3, 6, 9, 12): b += [line(X9(u), 286, X9(u), 294, INK, 1.6), txt(X9(u), 312, str(u), size=13)]
for i in (0.2, 0.4, 0.6): b += [line(96, Y9(i), 104, Y9(i), INK, 1.6), txt(90, Y9(i) + 5, f'{i:.1f}'.replace('.', ','), 'end', 13)]
b += [curve([(X9(0), Y9(0)), (X9(12), Y9(0.6))], BLU, 3.2), curve([(X9(0), Y9(0)), (X9(12), Y9(0.3))], GRN, 3.2),
      curve([(X9(u / 20), Y9(lamp(u / 20))) for u in range(0, 241)], ORA, 3.2),
      curve([(X9(0), Y9(0)), (X9(6), Y9(lamp(6)))], INK, 1.6, '5 4'), dots([(X9(6), Y9(lamp(6)))], 5.5, INK),
      txt(X9(12) + 8, Y9(0.6) + 18, '20 Ω', 'start', 13, True, BLU), txt(X9(12) + 8, Y9(0.3) + 5, '40 Ω', 'start', 13, True, GRN),
      txt(X9(2.4), Y9(0.22), 'Glühlampe', 'end', 13, True, ORA)]
b += [txt(614, 100, 'Ohmscher Widerstand:', 'start', 13, True), txt(614, 118, 'Gerade durch den', 'start', 13), txt(614, 136, 'Ursprung; steiler =', 'start', 13),
      txt(614, 154, 'kleineres R', 'start', 13),
      txt(614, 194, 'Glühlampe:', 'start', 13, True), txt(614, 212, 'wird flacher, R wächst', 'start', 13), txt(614, 230, 'mit der Wärme;', 'start', 13),
      txt(614, 248, 'R = U/I für jeden Punkt', 'start', 13), txt(614, 266, '(gestrichelte Gerade)', 'start', 13)]
save('p-kennlinie', 800, 340, b)

# PL3 Resistance of a wire: R = ρ · l / A
def g3_wire(x, y, l, d): return rect(x, y - d/2, l, d, '#ffa94d', INK, 2, d/2) + f'<ellipse cx="{x + l}" cy="{y}" rx="{d/4}" ry="{d/2}" fill="#e8590c" stroke="{INK}" stroke-width="1.6"/>'
b = [txt(30, 40, 'R = ρ · l / A', 'start', 17, True), txt(200, 40, 'länger → größer, dicker → kleiner', 'start', 14),
     g3_wire(40, 90, 200, 16), txt(270, 95, 'Länge l, Querschnitt A: Widerstand R', 'start', 13, True),
     g3_wire(40, 150, 400, 16), txt(470, 155, '2 · l: 2 · R', 'start', 13, True),
     g3_wire(40, 220, 200, 32), txt(270, 214, 'doppelter Durchmesser: 4 · A', 'start', 13, True), txt(270, 232, '→ R/4', 'start', 13, True)]
save('p-drahtwiderstand', 720, 260, b)

# PL4 Measuring instruments: ammeter in series, voltmeter in parallel
def g3_meter(x, y, s, col): return ring(x, y, 20, INK, 2.5, col) + txt(x, y + 6, s, size=17, bold=True)
def g3_lamp(x, y): return ring(x, y, 20, INK, 2.5, '#fff3bf') + line(x - 14, y - 14, x + 14, y + 14, INK, 2) + line(x - 14, y + 14, x + 14, y - 14, INK, 2)
b = [f'<path d="M100 184 V70 H260 M300 70 H600 V170 M600 210 V300 H100 V196" fill="none" stroke="{INK}" stroke-width="2.5"/>', battery(100, 190),
     f'<path d="M430 70 V170 M430 210 V300" fill="none" stroke="{INK}" stroke-width="2.5"/>', dots([(430, 70), (430, 300)], 5, INK),
     g3_meter(280, 70, 'A', '#d0ebff'), g3_lamp(430, 190), g3_meter(600, 190, 'V', '#d3f9d8'), txt(82, 195, 'U', 'end', 14, True),
     txt(280, 38, 'Strommesser in Reihe', size=13, bold=True), txt(280, 112, 'sehr kleiner Innenwiderstand', size=12),
     txt(400, 195, 'Lampe', 'end', 13, True), txt(626, 186, 'Spannungsmesser', 'start', 13, True), txt(626, 204, 'parallel zur Lampe,', 'start', 12),
     txt(626, 220, 'sehr großer', 'start', 12), txt(626, 236, 'Innenwiderstand', 'start', 12)]
save('p-messgeraete', 790, 330, b)

# PL4 Mixed circuit (lesson example 5): 4 Ω in series with 10 Ω ∥ 40 Ω at 24 V
b = [f'<path d="M80 184 V70 H180 M240 70 H500 V136 M500 196 V290 H80 V196" fill="none" stroke="{INK}" stroke-width="2.5"/>', battery(80, 190),
     f'<path d="M380 70 V136 M380 196 V290" fill="none" stroke="{INK}" stroke-width="2.5"/>', dots([(380, 70), (380, 290)], 5, INK),
     g3_res(210, 70, '4 Ω'), g3_res(380, 166, '10 Ω', True), g3_res(500, 166, '40 Ω', True), txt(62, 195, '24 V', 'end', 14, True),
     g3_arrow(120, 70, 160, 70, RED, 2.5), txt(140, 58, '2 A', size=13, bold=True, fill=RED),
     g3_arrow(380, 96, 380, 126, RED, 2.5), txt(372, 112, '1,6 A', 'end', 13, True, RED), g3_arrow(500, 96, 500, 126, RED, 2.5), txt(492, 112, '0,4 A', 'end', 13, True, RED),
     txt(210, 112, '8 V', size=13, bold=True, fill=PUR), txt(440, 236, '16 V an beiden', size=13, bold=True, fill=PUR),
     txt(586, 100, '1. innen: 10 Ω ∥ 40 Ω = 8 Ω', 'start', 13), txt(586, 122, '2. gesamt: 4 Ω + 8 Ω = 12 Ω', 'start', 13),
     txt(586, 144, '3. I = 24 V : 12 Ω = 2 A', 'start', 13), txt(586, 166, '4. Parallelgruppe: 2 A · 8 Ω = 16 V', 'start', 13),
     txt(586, 188, '5. 40 Ω: 16 V : 40 Ω = 0,4 A', 'start', 13)]
save('p-gemischt', 830, 320, b)

# PL5 Energy as area under P(t): kettle 2.3 kW for 3 min
XA = lambda t: 100 + t * 90; YA = lambda p: 280 - p * 70
b = [f'<rect x="{XA(0)}" y="{YA(2.3)}" width="{XA(3) - XA(0)}" height="{280 - YA(2.3)}" fill="#ffe8cc"/>', axes(100, 280, 560, 50, 'Zeit t in min', 'Leistung P in kW', 46),
     curve([(XA(0), YA(2.3)), (XA(3), YA(2.3)), (XA(3), 280)], ORA, 3.5)]
for t in range(1, 6): b += [line(XA(t), 276, XA(t), 284, INK, 1.6), txt(XA(t), 302, str(t), size=13)]
for p in (1, 2, 3): b += [line(96, YA(p), 104, YA(p), INK, 1.6), txt(90, YA(p) + 5, str(p), 'end', 13)]
b += [txt(90, YA(2.3) + 5, '2,3', 'end', 13, True, ORA), txt(XA(1.5), 210, 'Fläche = Energie', size=15, bold=True), txt(XA(1.5), 234, 'W = P · t', size=15, bold=True),
      txt(590, 110, '2,3 kW · 0,05 h = 0,115 kWh', 'start', 13, True), txt(590, 132, '2300 W · 180 s = 414 kJ', 'start', 13, True), txt(590, 160, '(1 kWh = 3,6 · 10⁶ J)', 'start', 13)]
save('p-leistung-zeit', 820, 330, b)

# PL6 Transformer: voltages in the ratio of the turns (here 12 : 6, 230 V -> 115 V)
def g3_coil(x, y0, n, step=14):
    return ''.join(f'<path d="M{x - 30} {y0 + i*step} Q{x} {y0 + i*step - 8} {x + 30} {y0 + i*step + 6}" fill="none" stroke="#e8590c" stroke-width="4" stroke-linecap="round"/>' for i in range(n))
b = [f'<path d="M260 50 H480 V290 H260Z M296 86 H444 V254 H296Z" fill="#ced4da" fill-rule="evenodd" stroke="{INK}" stroke-width="2.5"/>',
     g3_coil(278, 90, 12), g3_coil(462, 132, 6),
     f'<path d="M248 90 H120 V150 M120 190 V{90 + 11*14} H248" fill="none" stroke="{INK}" stroke-width="2.2"/>', ring(120, 170, 20, INK, 2.5, '#fff'), txt(120, 176, '~', size=22, bold=True),
     f'<path d="M492 138 H620 V150 M620 190 V{132 + 5*14 + 6} H492" fill="none" stroke="{INK}" stroke-width="2.2"/>', g3_res(620, 170, '', True),
     txt(92, 160, 'U₁ = 230 V', 'end', 13, True), txt(92, 178, 'N₁ = 12', 'end', 13), txt(648, 166, 'U₂ = 115 V', 'start', 13, True), txt(648, 184, 'N₂ = 6', 'start', 13),
     txt(370, 40, 'Eisenkern', size=13, bold=True), txt(370, 322, 'U₁ : U₂ = N₁ : N₂ und I₁ : I₂ = N₂ : N₁ (Leistung bleibt gleich)', size=13, bold=True),
     txt(370, 344, 'nur mit Wechselspannung: Nur ein sich änderndes Magnetfeld induziert eine Spannung', size=12)]
save('p-trafo', 760, 356, b)

# ---- Biologie (b-*): own figures of the biology lessons ----

# Biologie, cell1
# ---------------------------------------------------------------- Biology: cells (BZ1-BZ3)
def b_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Arrow in any colour, head at (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(a - .45), y2 - head*math.sin(a - .45)), (x2 - head*math.cos(a + .45), y2 - head*math.sin(a + .45))]
    return line(x1, y1, x2 - 6*math.cos(a), y2 - 6*math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def b_rod(x, y, fill, stroke=INK, w=64, h=28): return rect(x - w/2, y - h/2, w, h, fill, stroke, 2.2, h/2)
def b_mem(d, w=10):
    """Membrane along an SVG path: dark double line (dark wide stroke, light narrow stroke on top)."""
    return (f'<path d="{d}" fill="none" stroke="#495057" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#e9ecef" stroke-width="{w - 5}" stroke-linecap="round" stroke-linejoin="round"/>')

# b-gram-faerbung: Gram stain, envelope of both groups and the cell colour after each of the four steps
VIO, GRED, GRYL = '#6a3d9a', '#d62728', '#868e96'
b = ['<defs><pattern id="bgram-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
     '<rect width="8" height="8" fill="#fff3bf"/><line x1="0" y1="0" x2="0" y2="8" stroke="#e8590c" stroke-width="3"/></pattern></defs>',
     rect(462, 14, 116, 318, '#e9ecef', 'none', 0, 10)]
def b_gmem(y, x0=24, x1=118): return rect(x0, y, x1 - x0, 8, '#ffe066', 'none', 0, 0) + line(x0, y, x1, y, INK, 1.6) + line(x0, y + 8, x1, y + 8, INK, 1.6)
def b_murein(y, h, x0=24, x1=118): return rect(x0, y, x1 - x0, h, 'url(#bgram-hatch)', INK, 1.6, 0)
COLX = [300, 410, 520, 630]
for k, name in enumerate(['Kristallviolett', 'Iod', 'Alkohol', 'Gegenfärbung']):
    b += [badge(COLX[k], 32, str(k + 1)), txt(COLX[k], 64, name, size=14, bold=True)]
# grampositiv: thick murein, no outer membrane
b += [txt(24, 104, 'grampositiv', 'start', 15, True), b_murein(114, 52), b_gmem(170),
      txt(128, 145, 'Murein (dick)', 'start', 14), txt(128, 179, 'Zellmembran', 'start', 14)]
# gramnegativ: outer membrane, thin murein in the space between, cell membrane
b += [txt(24, 236, 'gramnegativ', 'start', 15, True), b_gmem(248), b_murein(268, 10), b_gmem(290),
      txt(128, 257, 'äußere Membran', 'start', 14), txt(128, 278, 'Murein (dünn)', 'start', 14), txt(128, 299, 'Zellmembran', 'start', 14)]
for k, (top, bot) in enumerate([(VIO, VIO), (VIO, VIO), (VIO, '#ffffff'), (VIO, GRED)]):
    b += [b_rod(COLX[k], 145, top), b_rod(COLX[k], 273, bot, GRYL if bot == '#ffffff' else INK)]
b += [dots([(552, 262), (560, 276), (548, 288)], 3.5, VIO), b_arr(556, 296, 572, 312, VIO, 2, 8), txt(520, 324, 'ausgewaschen', size=14, fill=VIO),
      txt(630, 184, 'blauviolett', size=14, bold=True, fill=VIO), txt(630, 312, 'rot', size=14, bold=True, fill=GRED),
      txt(520, 356, 'hier trennen sich', size=14, bold=True), txt(520, 374, 'die Gruppen', size=14, bold=True)]
save('b-gram-faerbung', 720, 400, b)

# b-wachstumskurve: growth curve of a closed culture, log axis: lag, exponential (straight), stationary, death phase
def b_sp(z, s=.2): return s * math.log1p(math.exp(z / s)) if z / s < 50 else z
def b_logn(x):
    up = 6 + b_sp((x - 178) * 3 / 140)           # lag at 10⁶, then three decades in 150 px
    return 9 - b_sp(9 - up) - b_sp((x - 468) * 1.6 / 110)   # plateau at 10⁹, then a straight fall
YG = lambda L: 274 - (L - 5) * 48
b = []
for (x0, x1, col, name, notes) in [(100, 176, '#fff3bf', ['Lag-', 'Phase'], ['Anpassung']), (176, 326, '#d3f9d8', ['exponentielle', 'Phase'], ['Verdopplung je', 'Generationszeit']),
                                   (326, 460, '#d0ebff', ['stationäre', 'Phase'], ['Nährstoffe', 'knapp']), (460, 580, '#ffe3e3', ['Absterbe-', 'phase'], ['mehr Zellen', 'sterben als', 'entstehen'])]:
    b += [rect(x0, 20, x1 - x0, 270, col, 'none', 0, 0)] + [txt((x0 + x1) / 2, 38 + 16 * i, n, size=13, bold=True) for i, n in enumerate(name)]
    b += [txt((x0 + x1) / 2, 312 + 17 * i, n, size=13) for i, n in enumerate(notes)]
for L, sup in zip(range(5, 10), '⁵⁶⁷⁸⁹'):
    b += [line(100, YG(L), 580, YG(L), GRY, 1, '4 4'), txt(92, YG(L) + 5, '10' + sup, 'end', 13)]
b += [arrow(100, 290, 594, 290, 2.2), arrow(100, 290, 100, 26, 2.2), txt(596, 315, 'Zeit', 'start', 14, True),
      f'<text x="40" y="155" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 40 155)">lebende Zellen (log)</text>',
      curve([(x, YG(b_logn(x))) for x in range(102, 580, 2)], '#1864ab', 4)]
save('b-wachstumskurve', 640, 360, b)

# b-sekretionsweg: protein path rough ER -> Golgi -> exocytosis, membrane protein or lysosome; endocytosis -> endosome -> lysosome or back
BLUA = '#1c7ed6'
b = [f'<path d="M0 50 H580 Q600 50 600 70 V420 H0Z" fill="#fff3bf"/>',
     b_mem('M0 50 H182 C186 50 188 54 188 60 M212 60 C212 54 214 50 218 50 H580 Q600 50 600 70 V146 M600 174 V330 M600 346 V420', 10),
     b_mem('M188 60 C188 70 182 74 182 86 A18 18 0 1 0 218 86 C218 74 212 70 212 60', 10),   # pit closing to a vesicle
     dots([(194, 86), (206, 92), (200, 80)], 4, ORA), dots([(170, 24), (232, 30), (200, 32)], 4, ORA),
     txt(248, 30, 'Endozytose', 'start', 14, True, ORA), txt(660, 34, 'außen', size=14, bold=True)]
# nucleus with envelope, pore and mRNA
b += [ring(0, 330, 140, INK, 3, '#e5dbff'), ring(0, 330, 131, INK, 1.6), ring(114, 249, 9, 'none', 0, '#fff3bf'),
      txt(50, 370, 'Zellkern', size=14, bold=True), b_arr(84, 272, 158, 214, PUR, 2.5), txt(116, 210, 'mRNA', 'end', 14, True, PUR)]
# rough ER
for i, (x, q) in enumerate([(176, 40), (196, 52), (216, 62)]):
    b.append(f'<path d="M{x} {200 + i*6} q{q} {55 - i*6} 0 {110 - i*12}" fill="none" stroke="#ffa94d" stroke-width="8" stroke-linecap="round"/>')
b += [dots([(196, 214), (204, 255), (196, 296), (222, 214), (230, 255), (222, 292), (246, 222), (254, 255), (246, 286)], 3.4), txt(215, 342, 'raues ER', size=14, bold=True)]
# vesicle to Golgi, Golgi stack
b += [b_arr(262, 250, 330, 250, BLUA, 2.5), ring(292, 250, 8, INK, 1.8, '#d0ebff'), txt(296, 278, 'Vesikel', size=14)]
for i in range(4):
    b.append(f'<path d="M{344 - i*3} {228 + i*14} q{40 + i*3} -18 {80 + i*6} 0" fill="none" stroke="#f06595" stroke-width="7" stroke-linecap="round"/>')
b.append(txt(384, 312, 'Golgi-Apparat', size=14, bold=True))
# (1) exocytosis at the right membrane: open vesicle, dots released outside
b += [b_arr(432, 226, 562, 164, BLUA, 2.5), ring(492, 198, 9, INK, 1.8, '#d0ebff') + dots([(492, 198)], 3, BLUA), b_mem('M600 146 C590 146 568 146 568 160 C568 174 590 174 600 174', 7),
      dots([(612, 150), (626, 164), (614, 176), (640, 150), (636, 180)], 4, BLUA), txt(660, 210, 'Exozytose', size=14, bold=True)]
# (2) vesicle carrying a membrane protein, then the protein in the cell membrane
b += [b_arr(432, 262, 532, 300, BLUA, 2.5), ring(552, 304, 14, '#495057', 4, '#d0ebff'), rect(560, 292, 8, 12, '#1864ab', INK, 1.4, 2),
      b_arr(568, 316, 590, 330, BLUA, 2.5, 8), rect(593, 330, 14, 16, '#1864ab', INK, 1.6, 3),
      txt(614, 336, 'Membran-', 'start', 14, True), txt(614, 354, 'protein', 'start', 14, True)]
# (3) lysosome; endosome with degradation and recycling
b += [b_arr(388, 224, 412, 156, BLUA, 2.5), ring(399, 190, 8, INK, 1.8, '#d0ebff'), ring(424, 128, 28, INK, 2.5, '#b2f2bb'), txt(424, 133, 'pH 5', size=14, bold=True), txt(460, 112, 'Lysosom', 'start', 14, True),
      b_arr(220, 96, 260, 116, ORA, 2.5),
      f'<path d="M262 116 q6 -16 24 -10 q18 -8 22 10 q8 14 -8 22 q-14 10 -26 0 q-18 -6 -12 -22Z" fill="#ffe8cc" stroke="{INK}" stroke-width="2.2"/>',
      dots([(278, 118), (292, 126)], 4, ORA), txt(284, 162, 'Endosom', size=14, bold=True),
      b_arr(314, 124, 394, 128, ORA, 2.5), txt(354, 116, 'Abbau', size=14, fill=ORA),
      b_arr(296, 104, 316, 60, ORA, 2.5), txt(322, 84, 'Recycling', 'start', 14, fill=ORA)]
save('b-sekretionsweg', 720, 420, b)

# b-zytoskelett: microfilament 7 nm, intermediate filament 10 nm, microtubule 25 nm (hollow) to scale (2 px per nm); centriole 9 x 3
x0, x1 = 30, 330
def b_sine(y, amp, period, phase, col, w): return curve([(x, y + amp * math.sin((x - x0) / period * 2 * math.pi + phase)) for x in range(x0, x1 + 1, 2)], col, w)
b = [txt(x0, 46, 'Mikrofilament (Actin), 7 nm', 'start', 14, True)]
for ph, col in ((0, '#ff8787'), (math.pi, '#c92a2a')):   # two twisted bead strands
    b.append(dots([(x, 72 + 3.5 * math.sin((x - x0) / 60 * 2 * math.pi + ph)) for x in range(x0, x1 + 1, 7)], 3.6, col))
b += [txt(x0, 104, 'Zug, Bewegung, Teilungsring', 'start', 13),
      txt(x0, 152, 'Intermediärfilament, 10 nm', 'start', 14, True)]
b += [b_sine(180, 7.75, 46, k * 2 * math.pi / 3, '#2f9e44', 4.5) for k in range(3)]
b += [txt(x0, 214, 'Festigkeit (Keratin)', 'start', 13),
      txt(x0, 262, 'Mikrotubulus (Tubulin), 25 nm, hohl', 'start', 14, True),
      rect(x0, 272, x1 - x0, 50, '#d0ebff', INK, 2, 0)]
b += [line(x0, y, x1, y, '#74c0fc', 1.6) for y in (282, 292, 302, 312)]
b += [f'<ellipse cx="{x1}" cy="297" rx="13" ry="25" fill="#a5d8ff" stroke="{INK}" stroke-width="2"/>',
      f'<ellipse cx="{x1}" cy="297" rx="6" ry="14" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>',
      txt(x0, 346, 'Schienen, Spindel, Zilien', 'start', 13), line(370, 30, 370, 370, GRY, 1.2, '4 4')]
# centriole cross-section: 9 triplets in a ring, each slanted
cx, cy = 530, 120
for p in range(9):
    a = math.radians(-90 + 40 * p); t = a + math.radians(90 + 35)
    for j in (-1, 0, 1):
        r = 58 + 3 * j
        b.append(ring(cx + r * math.cos(a) + 9.5 * j * math.cos(t), cy + r * math.sin(a) + 11 * j * math.sin(t), 6, INK, 1.6, '#74c0fc'))
b += [txt(cx, 214, 'Zentriol: 9 × 3 Mikrotubuli', size=14, bold=True)]
# centrosome: two centrioles at right angles
b += [rect(444, 290, 78, 30, '#d0ebff', INK, 2, 4), f'<ellipse cx="522" cy="305" rx="7" ry="15" fill="#a5d8ff" stroke="{INK}" stroke-width="2"/>', rect(536, 246, 30, 78, '#d0ebff', INK, 2, 4), f'<ellipse cx="551" cy="246" rx="15" ry="7" fill="#a5d8ff" stroke="{INK}" stroke-width="2"/>',
      txt(525, 352, 'Zentrosom: 2 Zentriolen', size=14, bold=True), txt(525, 370, 'im rechten Winkel', size=13)]
save('b-zytoskelett', 680, 400, b)

# b-transport-saettigung: transport rate against outside concentration, linear diffusion vs saturating carrier 80·c/(3 + c)
XT = lambda c: 100 + c * 21; YT = lambda r: 300 - r * 2.3
b = [axes(100, 300, 520, 70, 'Konzentration außen in mmol/l', 'Transportrate (relativ)', 56), txt(310, 366, 'Konzentration innen konstant 0 mmol/l', size=13, fill='#495057')]
for c in (5, 10, 15, 20): b += [line(XT(c), 296, XT(c), 304, INK, 1.6), txt(XT(c), 322, str(c), size=13)]
for r in (25, 50, 75, 100): b += [line(96, YT(r), 104, YT(r), INK, 1.6), txt(90, YT(r) + 5, str(r), 'end', 13)]
b += [txt(90, 305, '0', 'end', 13), line(100, YT(80), XT(20), YT(80), BLU, 1.8, '7 5'), txt(108, YT(80) - 10, 'Maximum (alle Carrier besetzt)', 'start', 13, True, BLU),
      curve([(XT(0), YT(0)), (XT(20), YT(100))], '#868e96', 3.5), txt(XT(20) - 6, YT(100) - 4, 'einfache Diffusion', 'end', 13, True, '#495057'),
      curve([(XT(c / 10), YT(80 * (c / 10) / (3 + c / 10))) for c in range(0, 201)], BLU, 4), txt(XT(17), YT(68) + 30, 'Carrier', size=14, bold=True, fill=BLU)]
save('b-transport-saettigung', 600, 380, b)

# b-endozytose-exozytose: phagocytosis, pinocytosis, receptor-mediated endocytosis (clathrin), exocytosis, two steps each
GRNB, LDL, CLA, MY = '#2f9e44', '#f76707', '#1c7ed6', 150
def b_Y(x, y, ang, col='#7048e8'):
    """Receptor: stem from (x, y) in direction ang (degrees), two arms at its end."""
    a = math.radians(ang); ex, ey = x + 8 * math.cos(a), y + 8 * math.sin(a)
    arms = ''.join(line(ex, ey, ex + 8 * math.cos(a + s), ey + 8 * math.sin(a + s), col, 2.5) for s in (-.7, .7))
    return line(x, y, ex, ey, col, 2.5) + arms, (ex + 5 * math.cos(a), ey + 5 * math.sin(a))   # tip: the ligand in the fork
def b_bristles(cx, cy, r, a0, a1, n):
    return ''.join(line(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), cx + (r + 9) * math.cos(math.radians(a)), cy + (r + 9) * math.sin(math.radians(a)), CLA, 2.5)
                   for a in [a0 + (a1 - a0) * k / (n - 1) for k in range(n)])
b = [txt(10, 120, 'außen', 'start', 14, True), txt(10, 196, 'innen', 'start', 14, True)]
P = [60 + 175 * k for k in range(4)]   # left edge of each panel
for k, (title, note) in enumerate([('Phagozytose', ['große Partikel']), ('Pinozytose', ['Flüssigkeit,', 'unspezifisch']),
                                   ('rezeptorvermittelt', ['spezifisch,', 'über Rezeptoren']), ('Exozytose', ['Vesikel verschmilzt'])]):
    b += [txt(P[k] + 87, 36, title, size=15, bold=True)] + [txt(P[k] + 87, 300 + 17 * i, n, size=14) for i, n in enumerate(note)]
    if k: b.append(line(P[k], 50, P[k], 330, GRY, 1.2, '4 4'))
    b.append(b_arr(P[k] + 62, 266, P[k] + 112, 266, INK, 2.2, 8))
# 1 phagocytosis: arms around a bacterium, then a phagosome
a, c = P[0] + 60, P[0] + 130
b += [b_mem(f'M50 {MY} H{a - 62} Q{a - 52} {MY} {a - 52} {MY - 10} V96 A11 11 0 0 1 {a - 30} 96 V122 Q{a - 30} 132 {a - 20} 132 '   # one continuous membrane:
             f'H{a + 20} Q{a + 30} 132 {a + 30} 122 V96 A11 11 0 0 1 {a + 52} 96 V{MY - 10} Q{a + 52} {MY} {a + 62} {MY} H{P[1] - 4}'),   # pseudopods around the bacterium
      b_rod(a, 110, '#b2f2bb', GRNB, 40, 22), ring(c, 216, 34, '#495057', 9), ring(c, 216, 34, '#e9ecef', 4), b_rod(c, 216, '#b2f2bb', GRNB, 46, 22),
      txt(a, 70, 'Bakterium', size=14, fill=GRNB)]
# 2 pinocytosis: small pit with fluid and mixed particles, then a small vesicle
a, c = P[1] + 44, P[1] + 130
b_mix = lambda x, y: dots([(x - 6, y - 4)], 3.5, ORA) + dots([(x + 6, y - 2)], 3.5, GRNB) + dots([(x, y + 7)], 3.5, '#495057')
b += [f'<path d="M{a - 22} {MY} Q{a - 22} {MY + 34} {a} {MY + 34} Q{a + 22} {MY + 34} {a + 22} {MY}Z" fill="#d0ebff"/>',
      b_mem(f'M{P[1] + 4} {MY} H{a - 24} Q{a - 20} {MY} {a - 20} {MY + 10} Q{a - 20} {MY + 34} {a} {MY + 34} Q{a + 20} {MY + 34} {a + 20} {MY + 10} Q{a + 20} {MY} {a + 24} {MY} H{P[2] - 4}'),
      b_mix(a, MY + 16), ring(c, 206, 20, '#495057', 9, '#d0ebff'), ring(c, 206, 20, '#e9ecef', 4), b_mix(c, 206)]
# 3 receptor-mediated: Y receptors with LDL in a clathrin-coated pit, then a coated vesicle
a, c = P[2] + 48, P[2] + 128
pit = f'M{P[2] + 4} {MY} H{a - 36} Q{a - 32} {MY} {a - 32} {MY + 10} A32 32 0 0 0 {a + 32} {MY + 10} Q{a + 32} {MY} {a + 36} {MY} H{P[3] - 4}'
b += [b_bristles(a, MY + 10, 37, 12, 168, 10), b_mem(pit)]
for th in (40, 90, 140):   # receptors on the outer face of the pit, pointing into it, each with a bound LDL
    rad = math.radians(th); y_, tip = b_Y(a + 27 * math.cos(rad), MY + 10 + 27 * math.sin(rad), th + 180)
    b += [y_, dots([tip], 3.4, LDL)]
b += [b_bristles(c, 214, 32, 0, 345, 26), ring(c, 214, 28, '#495057', 9), ring(c, 214, 28, '#e9ecef', 4)]
for th in (45, 135, 225, 315):   # inside the vesicle, the receptors face its lumen
    rad = math.radians(th); y_, tip = b_Y(c + 23.5 * math.cos(rad), 214 + 23.5 * math.sin(rad), th + 180)
    b += [y_, dots([tip], 3.4, LDL)]
b += [txt(a + 4, 98, 'LDL', size=14, bold=True, fill=LDL), b_arr(a + 4, 104, a + 2, MY + 18, LDL, 1.6, 7),
      txt(a, MY + 76, 'Clathrin', size=14, bold=True, fill=CLA), dots([(a - 30, 108), (a + 44, 96)], 4.5, LDL), dots([(a - 16, 124)], 4, '#495057')]
# 4 exocytosis: vesicle under the membrane, then fused with its content released
a, c = P[3] + 44, P[3] + 130
b += [b_mem(f'M{P[3] + 4} {MY} H{c - 26} Q{c - 18} {MY} {c - 18} {MY + 10} Q{c - 18} {MY + 30} {c} {MY + 30} Q{c + 18} {MY + 30} {c + 18} {MY + 10} Q{c + 18} {MY} {c + 26} {MY} H750'),
      ring(a, 200, 20, '#495057', 9, '#fff3bf'), ring(a, 200, 20, '#e9ecef', 4), dots([(a - 7, 196), (a + 6, 193), (a, 207)], 4, PUR),
      dots([(c - 10, 128), (c + 8, 120), (c - 2, 106), (c + 18, 100)], 4, PUR), b_arr(c, MY + 20, c, 92, PUR, 1.8, 7)]
save('b-endozytose-exozytose', 760, 340, b)

# Biologie, cell2
# ---------------------------------------------------------------- Biology: cell cycle, meiosis, blood groups, viruses (BZ4-BZ7)
# Each figure is drawn inside its own function, so its local names stay out of the module namespace.
b_cell2_BLU, b_cell2_ORA, b_cell2_RED, b_cell2_GRN, b_cell2_GRY = '#1c7ed6', '#f76707', '#e03131', '#2f9e44', '#868e96'
def b_cell2_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Arrow in any colour (optionally dashed), head at (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(a - .45), y2 - head*math.sin(a - .45)), (x2 - head*math.cos(a + .45), y2 - head*math.sin(a + .45))]
    return line(x1, y1, x2 - 6*math.cos(a), y2 - 6*math.sin(a), col, w, dash) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def b_cell2_rod(x, y0, y1, col, col2=None, split=None, w=10, cen=None, bg='#ffffff'):
    """One chromatid from y0 to y1; below `split` it has colour col2 (crossing-over); `cen` draws the centromere waist."""
    col2 = col2 or col; split = split if split is not None else y1
    s = (f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{split}" stroke="{col}" stroke-width="{w}"/>'
         f'<line x1="{x}" y1="{split}" x2="{x}" y2="{y1}" stroke="{col2}" stroke-width="{w}"/>'
         f'<circle cx="{x}" cy="{y0}" r="{w/2}" fill="{col}"/><circle cx="{x}" cy="{y1}" r="{w/2}" fill="{col2}"/>')
    if cen is not None:
        s += f'<circle cx="{x - w*.72}" cy="{cen}" r="{w*.4}" fill="{bg}"/><circle cx="{x + w*.72}" cy="{cen}" r="{w*.4}" fill="{bg}"/>'
    return s
def b_cell2_sis(x, y0, cen, y1, col, splay=8, w=9):
    """Chromosome with two sister chromatids joined at the centromere (X shape)."""
    h = w / 2 + .5
    return ''.join(f'<polyline points="{x + k*(h + splay)},{y0} {x + k*h},{cen} {x + k*(h + splay)},{y1}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
                   for k in (-1, 1))
def b_cell2_band(x, y, letter, w=18):
    """Gene locus on a wide chromatid: light band with the allele letter."""
    return rect(x - w/2, y - 10, w, 20, '#ffffff', INK, 1.5, 3) + txt(x, y + 5, letter, size=14, bold=True)
def b_cell2_lab(px, py, tx, ty, text, anchor='start', size=13):
    """Label in 13 px with a leader line to the point (px, py)."""
    ex = tx - 4 if anchor == 'start' else tx + 4
    return line(px, py, ex, ty - 5, INK, 1.3) + ring(px, py, 3, INK, 0, INK) + txt(tx, ty, text, anchor, size)
def b_cell2_arc(cx, cy, r, a0, a1, col, w, dash=''):
    """Circular arc from angle a0 to a1 (degrees, clockwise, 0 = right)."""
    p0 = (cx + r*math.cos(math.radians(a0)), cy + r*math.sin(math.radians(a0)))
    p1 = (cx + r*math.cos(math.radians(a1)), cy + r*math.sin(math.radians(a1)))
    big = 1 if (a1 - a0) % 360 > 180 else 0
    return (f'<path d="M{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 {big} 1 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"'
            f'{" stroke-dasharray=\"" + dash + "\"" if dash else ""}/>')
def b_cell2_pol(cx, cy, r, a):
    return cx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a))
def b_cell2_light(x, y):
    """Traffic light (checkpoint), centred at (x, y)."""
    return rect(x - 8, y - 20, 16, 40, INK, INK, 1, 4) + ''.join(ring(x, y + dy, 4.5, INK, 0, c) for dy, c in ((-11, '#fa5252'), (0, '#fcc419'), (11, '#51cf66')))
def b_cell2_stop(x, y, r=12):
    """Red stop sign: here acts a drug."""
    pts = ' '.join(f'{x + r*math.cos(math.radians(22.5 + 45*k)):.1f},{y + r*math.sin(math.radians(22.5 + 45*k)):.1f}' for k in range(8))
    return f'<polygon points="{pts}" fill="{b_cell2_RED}" stroke="#ffffff" stroke-width="1.5"/>' + rect(x - r*.6, y - 2.2, r*1.2, 4.4, '#ffffff', 'none', 0, 1)
def b_cell2_scissors(x, y, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})" stroke="{INK}" stroke-width="2.2" fill="#ffffff">'
            f'<line x1="-12" y1="-6" x2="12" y2="5"/><line x1="-12" y1="6" x2="12" y2="-5"/><circle cx="-15" cy="-7" r="4.5"/><circle cx="-15" cy="7" r="4.5"/></g>')
def b_cell2_y(x, y, col, s=1.0, rot=0):
    """Antibody (Y), stem end at (x, y), arms pointing up before rotation."""
    return (f'<path d="M{x} {y} v{-12*s} l{-7*s} {-9*s} M{x} {y - 12*s} l{7*s} {-9*s}" fill="none" stroke="{col}" stroke-width="{3*s}" '
            f'stroke-linecap="round" stroke-linejoin="round" transform="rotate({rot} {x} {y})"/>')

# b-chromosom-chromatiden: one chromatid before S phase, two sister chromatids after it, a homologous pair with alleles A/a
def b_cell2_fig_chromosom():
    B, O = b_cell2_BLU, b_cell2_ORA
    b = [txt(95, 46, '1 Chromosom,', size=15, bold=True), txt(95, 66, '1 Chromatide', size=15, bold=True),
         b_cell2_rod(95, 100, 230, B, cen=145, w=11),
         b_cell2_arr(140, 165, 222, 165), txt(181, 152, 'Replikation', size=14),
         txt(300, 46, '1 Chromosom,', size=15, bold=True), txt(300, 66, '2 Chromatiden', size=15, bold=True),
         b_cell2_sis(300, 100, 145, 230, B, 9, 10),
         lab(300, 145, 334, 150, 'Zentromer'),
         line(287, 205, 291, 244, INK, 1.4), line(313, 205, 309, 244, INK, 1.4), dots([(287, 205), (313, 205)], 3.2, INK),
         txt(300, 262, 'Schwesterchromatiden', size=14),
         txt(95, 310, 'vor der S-Phase (G1)', size=14, bold=True), txt(300, 310, 'nach der S-Phase (G2)', size=14, bold=True),
         line(424, 28, 424, 322, '#ced4da', 1.5),
         f'<path d="M478 96 V84 H602 V96" fill="none" stroke="{INK}" stroke-width="2"/>', txt(540, 72, 'homologes Paar', size=15, bold=True),
         b_cell2_rod(490, 108, 230, B, cen=150, w=11), b_cell2_rod(590, 108, 230, O, cen=150, w=11),
         rect(481, 191, 18, 6, INK, INK, 0, 1), rect(581, 191, 18, 6, INK, INK, 0, 1),
         txt(470, 200, 'A', 'end', 16, True), txt(610, 200, 'a', 'start', 16, True),
         txt(492, 262, 'von der Mutter', size=13), txt(590, 262, 'vom Vater', size=13),
         txt(540, 296, 'gleiche Gene,', size=14), txt(540, 314, 'evtl. andere Allele', size=14)]
    save('b-chromosom-chromatiden', 640, 340, b)
b_cell2_fig_chromosom()

# b-zellzyklus: cell cycle ring G1 -> S -> G2 -> M (lengths to scale, M slightly widened), three checkpoints, G0 branch from G1
def b_cell2_fig_zellzyklus():
    cx, cy, r, w = 290, 222, 112, 62
    P = lambda rr, a: b_cell2_pol(cx, cy, rr, a)
    phases = [('G1', -90, 70, '#d3f9d8', 'ca. 11 h', -8), ('S', 70, 185, '#a5d8ff', 'ca. 8 h', 127), ('G2', 185, 245, '#fff3bf', 'ca. 4 h', 215), ('M', 245, 270, '#ffa8a8', '', 255.5)]
    b = []
    for name, a0, a1, col, dur, am in phases:
        b.append(b_cell2_arc(cx, cy, r, a0, a1, col, w))
    for name, a0, a1, col, dur, am in phases:   # borders
        x0, y0 = P(r - w/2, a0); x1, y1 = P(r + w/2, a0)
        b.append(line(x0, y0, x1, y1, '#ffffff', 3))
    b += [ring(cx, cy, r - w/2, INK, 2), ring(cx, cy, r + w/2, INK, 2)]
    for name, a0, a1, col, dur, am in phases:
        x, y = P(r, am)
        if dur: b += [txt(x, y - 2, name, size=17, bold=True), txt(x, y + 15, dur, size=13)]
        else: b.append(txt(x, y + 6, name, size=17, bold=True))
    # inside: M explained, S explained, direction
    b += [txt(cx, 168, 'M: Mitose +', size=13, bold=True), txt(cx, 184, 'Zytokinese (ca. 1 h)', size=13),
          txt(cx - 6, 264, 'S: DNA wird', size=13, bold=True), txt(cx - 6, 280, 'verdoppelt', size=13, bold=True),
          b_cell2_arc(cx, cy, 26, 200, 330, INK, 2.5)]
    hx, hy = P(26, 330)
    b.append(b_cell2_arr(hx - 6, hy - 6, hx + 3, hy + 3, INK, 2.5, 9))
    # interphase bracket
    b.append(b_cell2_arc(cx, cy, 154, -88, 243, '#495057', 2))
    for a in (-88, 243):
        x0, y0 = P(147, a); x1, y1 = P(161, a); b.append(line(x0, y0, x1, y1, '#495057', 2))
    b.append(txt(cx - 164, cy + 5, 'Interphase', 'end', 15, True))
    # checkpoints
    for a, (lx, ly, anc, lines) in [(70, (0, 0, 'start', ['DNA-Schaden?'])), (245, (0, 0, 'end', ['DNA vollständig', 'kopiert?'])), (266, (0, 0, 'start', ['alle Chromosomen', 'an der Spindel?']))]:
        x0, y0 = P(r - w/2, a); x1, y1 = P(r + w/2 + 12, a); b.append(line(x0, y0, x1, y1, INK, 3))
        x, y = P(184, a); b.append(b_cell2_light(x, y))
        tx = x + 14 if anc == 'start' else x - 14
        ty = y + 5 if len(lines) == 1 else y - 4
        b += [txt(tx, ty + 16*i, t, anc, 13, i == 0 and len(lines) > 1 or len(lines) == 1) for i, t in enumerate(lines)]
    # G0
    gx, gy = 508, 222
    x0, y0 = P(r + w/2, -10); b.append(b_cell2_arr(x0, y0, gx - 36, gy - 10))
    x1, y1 = P(r + w/2, 10); b.append(b_cell2_arr(gx - 35, gy + 14, x1 + 2, y1, INK, 2.2, 10, '6 4'))
    b += [ring(gx, gy, 34, INK, 2, '#dee2e6'), txt(gx, gy - 2, 'G0', size=17, bold=True), txt(gx, gy + 15, '(Ruhe)', size=13),
          txt(596, gy + 84, 'dauerhaft: Nervenzellen', 'end', 13), txt(596, gy + 102, 'zurück: z. B. Leberzellen', 'end', 13)]
    save('b-zellzyklus', 600, 420, b)
b_cell2_fig_zellzyklus()

# b-dna-gehalt-zellzyklus: DNA per cell over the cycle: m in G1, ramp in S, 2m through G2 and M, drop at cytokinesis
def b_cell2_fig_dnagehalt():
    X0, Y0 = 96, 250
    ym, y2m = 180, 110
    bands = [('G1', 96, 206, '#d3f9d8'), ('S', 206, 336, '#a5d8ff'), ('G2', 336, 426, '#fff3bf'), ('M', 426, 476, '#ffc9c9'), ('G1', 476, 596, '#d3f9d8')]
    b = []
    for n, x0, x1, col in bands:
        b += [rect(x0, 40, x1 - x0, Y0 - 40, col, 'none', 0, 0), txt((x0 + x1) / 2, 60, n, size=15, bold=True)]
    b += [line(X0, ym, 596, ym, '#adb5bd', 1, '4 4'), line(X0, y2m, 596, y2m, '#adb5bd', 1, '4 4'),
          b_cell2_arr(X0, Y0, 612, Y0, INK, 2.2), b_cell2_arr(X0, Y0, X0, 26, INK, 2.2),
          txt(X0 - 10, Y0 + 5, '0', 'end', 14), txt(X0 - 10, ym + 5, 'm', 'end', 15, True), txt(X0 - 10, y2m + 5, '2m', 'end', 15, True),
          txt(612, Y0 + 24, 'Zeit', 'end', 14, True),
          f'<text x="40" y="{(Y0 + 40) / 2}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 40 {(Y0 + 40) / 2})">DNA-Menge pro Zelle</text>',
          curve([(X0, ym), (206, ym), (336, y2m), (476, y2m), (476, ym), (596, ym)], '#1864ab', 4),
          txt(484, 150, 'Zytokinese', 'start', 14, True),
          line(452, y2m - 10, 452, y2m + 10, INK, 2), lab(452, y2m + 10, 444, 136, 'Anaphase:', 'end'),
          txt(444, 153, 'Chromatiden getrennt,', 'end', 14), txt(444, 170, 'DNA bleibt gleich', 'end', 14)]
    # chromosome icons under the axis
    for x, kind in [(151, 1), (381, 2), (451, 3), (536, 1)]:
        if kind == 1: b.append(b_cell2_rod(x, 272, 300, b_cell2_BLU, w=7))
        elif kind == 2: b.append(b_cell2_sis(x, 272, 284, 300, b_cell2_BLU, 4, 6))
        else: b += [line(x, 268, x, 304, '#adb5bd', 1.5, '3 3'), b_cell2_rod(x - 11, 276, 296, b_cell2_BLU, w=6), b_cell2_rod(x + 11, 276, 296, b_cell2_BLU, w=6)]
    b.append(txt(271, 292, 'Kopie läuft', size=13, fill='#495057'))
    save('b-dna-gehalt-zellzyklus', 640, 340, b)
b_cell2_fig_dnagehalt()

# b-unabhaengige-verteilung: two pairs in metaphase I, two possible orientations, four gamete types
def b_cell2_fig_verteilung():
    B, O = b_cell2_BLU, b_cell2_ORA
    b = []
    for k, (cx, orient) in enumerate([(170, ((B, O), (B, O))), (510, ((B, O), (O, B)))]):
        b += [txt(cx, 30, f'Anordnung {k + 1}', size=16, bold=True),
              f'<ellipse cx="{cx}" cy="140" rx="118" ry="88" fill="#fff3bf" stroke="{INK}" stroke-width="3"/>',
              line(cx, 60, cx, 220, '#495057', 1.6, '6 5')]
        (l1, r1), (l2, r2) = orient
        b += [b_cell2_sis(cx - 24, 82, 108, 134, l1, 6, 9), b_cell2_sis(cx + 24, 82, 108, 134, r1, 6, 9),
              b_cell2_sis(cx - 24, 162, 177, 192, l2, 5, 9), b_cell2_sis(cx + 24, 162, 177, 192, r2, 5, 9)]
        gam = [(cx - 64, l1, l2), (cx + 64, r1, r2)]
        for gx, cl, cs in gam:
            b += [b_cell2_arr(cx + (gx - cx) * .35, 228, gx, 264), ring(gx, 296, 30, INK, 2.5, '#fff3bf'),
                  b_cell2_rod(gx - 9, 280, 312, cl, w=7), b_cell2_rod(gx + 9, 288, 304, cs, w=7)]
            n = lambda c: 'blau' if c == B else 'orange'
            if cl == cs: b.append(txt(gx, 350, f'{n(cl)} + {n(cs)}', size=14))
            else: b += [txt(gx, 344, f'{n(cl)} lang +', size=14), txt(gx, 362, f'{n(cs)} kurz', size=14)]
    b += [lab(170, 214, 300, 236, 'Äquatorialebene'),
          ring(318, 112, 6, B, 0, B), txt(330, 117, 'Mutter', 'start', 13), ring(318, 136, 6, O, 0, O), txt(330, 141, 'Vater', 'start', 13),
          txt(340, 392, '2 Paare: 2² = 4 Keimzelltypen; Mensch: 2²³ ≈ 8 Mio.', size=15, bold=True)]
    save('b-unabhaengige-verteilung', 680, 404, b)
b_cell2_fig_verteilung()

# b-crossing-over: paired homologues (4 chromatids), chiasma between non-sister chromatids, 2 recombinant + 2 parental products
def b_cell2_fig_crossing():
    B, O, w = b_cell2_BLU, b_cell2_ORA, 16
    top, bot, yA, cen, yc0, yc1, yB = 80, 236, 104, 132, 152, 182, 210
    rel = (-42, -22, 22, 42)
    def pair_joins(cx):
        return rect(cx - 42, cen - 3, 20, 6, B, 'none', 0, 1) + rect(cx + 22, cen - 3, 20, 6, O, 'none', 0, 1)
    b = []
    for cx, title in ((100, 'Paarung'), (320, 'Chiasma'), (540, 'nach dem Austausch')):
        b.append(txt(cx, 40, title, size=16, bold=True))
    b.append(txt(100, 60, '(Prophase I)', size=13, fill='#495057'))
    # 1 pairing
    cx = 100
    for dx, col, (a1, a2) in zip(rel, (B, B, O, O), (('A', 'B'), ('A', 'B'), ('a', 'b'), ('a', 'b'))):
        b += [b_cell2_rod(cx + dx, top, bot, col, w=w)]
    b.append(pair_joins(cx))
    for dx, (a1, a2) in zip(rel, (('A', 'B'), ('A', 'B'), ('a', 'b'), ('a', 'b'))):
        b += [b_cell2_band(cx + dx, yA, a1), b_cell2_band(cx + dx, yB, a2)]
    # 2 chiasma: inner blue and inner orange chromatid cross between A and B
    cx = 320
    pl = lambda pts, col: f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    b += [b_cell2_rod(cx - 42, top, bot, B, w=w), b_cell2_rod(cx + 42, top, bot, O, w=w),
          pl([(cx + 22, top), (cx + 22, yc0), (cx - 22, yc1), (cx - 22, bot)], O),
          pl([(cx - 22, top), (cx - 22, yc0), (cx + 22, yc1), (cx + 22, bot)], B), pair_joins(cx)]
    for x, y, a in ((cx - 42, yA, 'A'), (cx - 42, yB, 'B'), (cx - 22, yA, 'A'), (cx + 22, yB, 'B'), (cx + 22, yA, 'a'), (cx - 22, yB, 'b'), (cx + 42, yA, 'a'), (cx + 42, yB, 'b')):
        b.append(b_cell2_band(x, y, a))
    b += [line(cx, (yc0 + yc1) / 2, cx, 258, INK, 1.4), ring(cx, (yc0 + yc1) / 2, 3.2, INK, 0, INK), txt(cx, 276, 'Chiasma', size=15, bold=True),
          txt(cx - 14, 300, 'Nicht-Schwesterchromatiden', size=13, fill='#495057'), txt(cx - 14, 316, 'tauschen Abschnitte', size=13, fill='#495057')]
    # 3 after the exchange
    cx = 540; sp = (yc0 + yc1) / 2
    for dx, c1, c2, a1, a2 in ((-42, B, B, 'A', 'B'), (-22, B, O, 'A', 'b'), (22, O, B, 'a', 'B'), (42, O, O, 'a', 'b')):
        b.append(b_cell2_rod(cx + dx, top, bot, c1, c2, sp, w=w))
    b.append(pair_joins(cx))
    for dx, a1, a2 in ((-42, 'A', 'B'), (-22, 'A', 'b'), (22, 'a', 'B'), (42, 'a', 'b')):
        b += [b_cell2_band(cx + dx, yA, a1), b_cell2_band(cx + dx, yB, a2)]
    b += [b_cell2_arr(168, 158, 250, 158), b_cell2_arr(388, 158, 470, 158), b_cell2_arr(cx, 250, cx, 272)]
    # meiotic products
    for k, (c1, c2, name) in enumerate(((B, B, 'AB'), (B, O, 'Ab'), (O, B, 'aB'), (O, O, 'ab'))):
        gx = cx - 108 + 72 * k
        b += [ring(gx, 304, 24, INK, 2.5, '#fff3bf'), b_cell2_rod(gx, 290, 318, c1, c2, 304, w=8), txt(gx, 346, name, size=15, bold=True)]
        if k in (1, 2): b.append(txt(gx + 22, 286, '★', size=16, fill='#f59f00'))
    b += [txt(cx, 370, '★ rekombinant', size=14, bold=True),
          txt(cx - 108, 368, 'Eltern-', size=13), txt(cx - 108, 384, 'kombination', size=13),
          txt(cx + 108, 368, 'Eltern-', size=13), txt(cx + 108, 384, 'kombination', size=13),
          txt(cx + 12, 266, 'Meioseprodukte', 'start', 13, fill='#495057')]
    save('b-crossing-over', 700, 396, b)
b_cell2_fig_crossing()

# b-keimzellbildung: spermatogenesis (1 -> 4 equal cells) next to oogenesis (1 egg + polar bodies, arrests)
def b_cell2_fig_keimzellen():
    M, F, MI = '#d0ebff', '#ffdeeb', '#c2255c'
    def sperm(x, y):
        return (f'<path d="M{x} {y + 6} q6 8 0 14 t0 14 t0 12" fill="none" stroke="{INK}" stroke-width="2"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="6" ry="8" fill="{M}" stroke="{INK}" stroke-width="2"/>')
    b = [txt(180, 30, 'Mann', size=17, bold=True), txt(540, 30, 'Frau', size=17, bold=True), line(360, 20, 360, 384, '#ced4da', 1.5)]
    # man
    xs2, xs4 = (205, 295), (182, 228, 274, 320)
    b += [ring(250, 72, 26, INK, 2.5, M), txt(250, 77, '2n', size=14, bold=True),
          txt(20, 68, 'primärer', 'start', 14, True), txt(20, 86, 'Spermatozyt (2n)', 'start', 14, True),
          txt(20, 132, 'Meiose I', 'start', 14, True, MI)]
    for x in xs2: b += [b_cell2_arr(250, 100, x, 154), ring(x, 176, 20, INK, 2.5, M), txt(x, 181, 'n', size=14, bold=True)]
    b += [txt(20, 172, 'sekundäre', 'start', 14, True), txt(20, 190, 'Spermatozyten (n)', 'start', 14, True), txt(20, 230, 'Meiose II', 'start', 14, True, MI)]
    for i, x in enumerate(xs4):
        px = xs2[i // 2]
        b += [b_cell2_arr(px, 198, x, 248), ring(x, 264, 13, INK, 2.2, M), b_cell2_arr(x, 280, x, 312, INK, 2, 8), sperm(x, 326)]
    b += [txt(20, 269, 'Spermatiden (n)', 'start', 14, True), txt(20, 340, 'Spermien', 'start', 14, True),
          txt(180, 400, '1 → 4 Spermien', size=15, bold=True)]
    # woman
    cx = 540
    b += [ring(cx, 72, 36, INK, 2.5, F), txt(cx, 77, '2n', size=14, bold=True),
          txt(374, 62, 'primäre', 'start', 14, True), txt(374, 80, 'Oozyte (2n)', 'start', 14, True),
          txt(374, 98, 'ruht in Prophase I,', 'start', 14), txt(374, 114, 'oft Jahrzehnte', 'start', 14),
          txt(374, 142, 'Meiose I', 'start', 14, True, MI), txt(374, 158, '(vor dem Eisprung)', 'start', 14),
          b_cell2_arr(cx, 110, cx, 150),
          ring(cx, 186, 33, INK, 2.5, F), txt(cx, 191, 'n', size=14, bold=True),
          ring(cx + 48, 160, 8, INK, 2, F), txt(cx + 58, 152, '1. Polkörperchen', 'start', 14),
          txt(374, 190, 'sekundäre', 'start', 14, True), txt(374, 208, 'Oozyte (n)', 'start', 14, True),
          txt(374, 226, 'hält in', 'start', 14), txt(374, 242, 'Metaphase II,', 'start', 14), txt(374, 258, 'Eisprung', 'start', 14),
          txt(374, 284, 'Meiose II', 'start', 14, True, MI), txt(374, 300, '(nach Eindringen', 'start', 14), txt(374, 316, 'des Spermiums)', 'start', 14),
          b_cell2_arr(cx, 222, cx, 284),
          ring(cx, 322, 34, INK, 2.5, F), txt(cx, 327, 'Eizelle', size=14, bold=True),
          ring(cx + 48, 296, 7, INK, 2, F), txt(cx + 58, 300, '2. Polkörperchen', 'start', 14),
          b_cell2_arr(cx + 54, 168, cx + 88, 206, INK, 1.8, 8, '5 4'), ring(cx + 90, 216, 6, INK, 2, F), ring(cx + 108, 216, 6, INK, 2, F),
          txt(540, 400, '1 → 1 Eizelle + bis zu 3 Polkörperchen', size=15, bold=True)]
    save('b-keimzellbildung', 720, 420, b)
b_cell2_fig_keimzellen()

# b-nondisjunction: nondisjunction in meiosis I (all four products abnormal) and in meiosis II (two abnormal, two normal)
def b_cell2_fig_nondisjunction():
    B, O, R, G = b_cell2_BLU, b_cell2_ORA, b_cell2_RED, b_cell2_GRN
    X = lambda x, y, col: b_cell2_sis(x, y - 15, y, y + 15, col, 4, 7)
    rod = lambda x, y, col: b_cell2_rod(x, y - 11, y + 11, col, w=6)
    b = []
    for yc, title, mi, gam in [
            (122, 'Fehler in Meiose I', ([B, O], []), [([B, O], 'n + 1'), ([B, O], 'n + 1'), ([], 'n − 1'), ([], 'n − 1')]),
            (350, 'Fehler in Meiose II', ([B], [O]), [([B, B], 'n + 1'), ([], 'n − 1'), ([O], 'normal'), ([O], 'normal')])]:
        b += [txt(20, yc - 92, title, 'start', 16, True), ring(80, yc, 42, INK, 2.5, '#fff3bf'), X(66, yc, B), X(94, yc, O),
              b_cell2_arr(120, yc - 14, 222, yc - 42), b_cell2_arr(120, yc + 14, 222, yc + 42), txt(168, yc + 5, 'Meiose I', size=14, bold=True)]
        for k, cont in enumerate(mi):
            my = yc - 48 + 96 * k
            b.append(ring(255, my, 33, INK, 2.5, '#fff3bf'))
            b += [X(255 + (i - (len(cont) - 1) / 2) * 24, my, c) for i, c in enumerate(cont)]
            for j in range(2):
                gy = yc - 69 + 46 * (2 * k + j)
                b.append(b_cell2_arr(289, my + (j - .5) * 16, 388, gy))
        b.append(txt(350, yc + 5, 'Meiose II', size=14, bold=True))
        for i, (cont, name) in enumerate(gam):
            gy = yc - 69 + 46 * i; ok = name == 'normal'
            b.append(ring(410, gy, 20, G if ok else R, 3, '#fff3bf'))
            b += [rod(410 + (j - (len(cont) - 1) / 2) * 12, gy, c) for j, c in enumerate(cont)]
            b.append(txt(440, gy + 5, name, 'start', 14, True, G if ok else R))
    b += [txt(214, 200, 'kein Chromosom', 'end', 14, fill='#495057'), txt(214, 216, 'dieses Paars', 'end', 14, fill='#495057')]
    # lightning at the failing division in meiosis II
    b += [f'<polygon points="336,234 326,254 335,254 327,272 346,248 337,248 346,234" fill="#ffd43b" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>',
          txt(354, 230, 'Chromatiden', 'start', 14, True, R), txt(354, 246, 'bleiben zusammen', 'start', 14, True, R)]
    b += [rect(506, 184, 206, 104, '#f8f9fa', '#ced4da', 1.5, 10),
          txt(518, 206, 'Befruchtung mit', 'start', 14), txt(518, 224, 'normaler Keimzelle:', 'start', 14),
          txt(518, 252, 'n + 1 → Trisomie (47)', 'start', 14, True), txt(518, 274, 'n − 1 → Monosomie (45)', 'start', 14, True)]
    save('b-nondisjunction', 720, 460, b)
b_cell2_fig_nondisjunction()

# b-agglutination: IgM antibodies crosslink erythrocytes carrying antigen A; test card read-out A Rh-positive
def b_cell2_fig_agglutination():
    RC, TRI, AB = '#ff8787', b_cell2_BLU, '#1864ab'
    R = 27
    cells = [(70, 120), (170, 112), (118, 200), (218, 200), (168, 288), (66, 290)]
    edges = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (2, 3), (2, 5)]
    def tri(x, y, a):
        p = [b_cell2_pol(x, y, R + 9, a), b_cell2_pol(x, y, R + 1, a - 8), b_cell2_pol(x, y, R + 1, a + 8)]
        return f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in p)}" fill="{TRI}" stroke="{INK}" stroke-width="1"/>'
    def igm(x, y, s, dirs):
        return ring(x, y, 3.5 * s, AB, 0, AB) + ''.join(b_cell2_y(x, y, AB, s, d + 90) for d in dirs)
    b = [txt(150, 40, 'Agglutination', size=16, bold=True)]
    for x, y in cells: b.append(ring(x, y, R, INK, 2.2, RC) + ring(x, y, 11, '#fa5252', 0, '#fa5252'))
    for i, j in edges:
        (x1, y1), (x2, y2) = cells[i], cells[j]
        a = math.degrees(math.atan2(y2 - y1, x2 - x1))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        D = math.hypot(x2 - x1, y2 - y1) / 2   # arm tip at 21s along, 7s across: put it exactly R + 9 from both centres
        s = (42*D - math.sqrt(1764*D*D - 1960*(D*D - (R + 9)**2))) / 980
        ar = math.radians(a); ux, uy, px, py = math.cos(ar), math.sin(ar), -math.sin(ar), math.cos(ar)
        tj = (mx + 21*s*ux - 7*s*px, my + 21*s*uy - 7*s*py); ti = (mx - 21*s*ux + 7*s*px, my - 21*s*uy + 7*s*py)
        b += [tri(x1, y1, math.degrees(math.atan2(ti[1] - y1, ti[0] - x1))), tri(x2, y2, math.degrees(math.atan2(tj[1] - y2, tj[0] - x2)))]
        b.append(igm(mx, my, s, (a, a + 180, a + 90, a + 230, a + 310)))
    for k, (x, y) in enumerate(cells):   # free antigens
        for a in ((150, 250), (300,), (20, 320), (330,), (90, 30), (150, 210))[k]: b.append(tri(x, y, a))
    b += [lab(193, 244, 252, 250, 'Anti-A (IgM)'), lab(59, 88, 250, 72, 'Antigen A'), lab(176, 290, 252, 306, 'Erythrozyt')]
    # inset IgM
    b += [igm(320, 128, 1.25, tuple(-90 + 72 * k for k in range(5))), txt(320, 182, 'IgM:', size=14, bold=True), txt(320, 200, '10 Bindungsstellen', size=14)]
    # test card
    b += [txt(559, 40, 'Testkarte', size=16, bold=True), rect(404, 60, 310, 210, '#f8f9fa', INK, 2, 14)]
    for k, (name, clump, l1, l2) in enumerate((('Anti-A', True, 'verklumpt:', 'Antigen da'), ('Anti-B', False, 'glatt:', 'Antigen fehlt'), ('Anti-D', True, 'verklumpt:', 'Antigen da'))):
        fx, fy = 462 + 97 * k, 160
        b.append(txt(fx, 96, name, size=15, bold=True))
        if clump:
            b.append(ring(fx, fy, 38, INK, 2, '#fff5f5'))
            for ox, oy, n in ((-14, -12, 7), (12, -4, 6), (-6, 16, 6), (16, 18, 4), (-22, 8, 3)):
                b.append(dots([(fx + ox + 5 * math.cos(t * 2.4), fy + oy + 5 * math.sin(t * 2.4) * (t % 3) / 2) for t in range(n)], 4.5, '#c92a2a'))
        else:
            b.append(ring(fx, fy, 38, INK, 2, '#ff8787'))
        b += [txt(fx, 226, l1, size=13, bold=clump), txt(fx, 243, l2, size=13, bold=clump)]
    b.append(txt(559, 300, 'Ergebnis: A Rh-positiv', size=16, bold=True))
    save('b-agglutination', 720, 380, b)
b_cell2_fig_agglutination()

# b-vertraeglichkeit: AB0 compatibility for red cells (recipient's antibodies count) and for plasma (donor's antibodies count)
def b_cell2_fig_vertraeglichkeit():
    G = ['0', 'A', 'B', 'AB']; AG = {'0': set(), 'A': {'A'}, 'B': {'B'}, 'AB': {'A', 'B'}}
    cs, y0 = 48, 104
    b = []
    for x0, title, ok, note in ((112, 'Erythrozyten', lambda d, r: AG[d] <= AG[r], 'zählt: Antikörper des Empfängers'),
                                (468, 'Plasma', lambda d, r: AG[r] <= AG[d], 'zählt: Antikörper des Spenders')):
        b += [txt(x0 + 2 * cs, 28, title, size=17, bold=True), txt(x0 + 2 * cs, y0 - 36, 'Empfänger', size=14, bold=True),
              f'<text x="{x0 - 50}" y="{y0 + 2 * cs}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 {x0 - 50} {y0 + 2 * cs})">Spender</text>']
        for i, g in enumerate(G):
            b += [txt(x0 + cs * i + cs / 2, y0 - 10, g, size=15, bold=True), txt(x0 - 12, y0 + cs * i + cs / 2 + 5, g, 'end', 15, True)]
            for j, r in enumerate(G):
                good = ok(g, r)
                b += [rect(x0 + cs * j + 2, y0 + cs * i + 2, cs - 4, cs - 4, '#b2f2bb' if good else '#e9ecef', '#2f9e44' if good else '#ced4da', 1.5, 6),
                      txt(x0 + cs * j + cs / 2, y0 + cs * i + cs / 2 + 7, '✓' if good else '✗', size=20, bold=True, fill='#2b8a3e' if good else '#adb5bd')]
        b.append(txt(x0 + 2 * cs, y0 + 4 * cs + 34, note, size=14, bold=True))
    save('b-vertraeglichkeit', 700, 340, b)
b_cell2_fig_vertraeglichkeit()

# b-rhesus-schwangerschaft: Rh- mother, Rh+ child: sensitisation at birth, IgG anti-D crosses the placenta in the 2nd pregnancy
def b_cell2_fig_rhesus():
    R, AB = b_cell2_RED, '#1864ab'
    def rbc(x, y, broken=False):
        if broken:
            return b_cell2_arc(x, y, 6, 0, 110, R, 3) + b_cell2_arc(x, y, 6, 160, 250, R, 3) + b_cell2_arc(x, y, 6, 290, 340, R, 3)
        return ring(x, y, 6.5, '#a61e4d', 1.2, '#ff6b6b') + ring(x + 5, y - 5, 2.2, INK, 0, INK)
    def person(cx):
        return [ring(cx - 40, 68, 20, INK, 2.5, '#fff0f6'),
                f'<path d="M{cx - 60} 96 H{cx - 20} Q{cx - 6} 96 {cx - 6} 112 V136 C{cx + 66} 146 {cx + 66} 262 {cx - 6} 272 V290 H{cx - 74} V110 Q{cx - 74} 96 {cx - 60} 96 Z" fill="#fff0f6" stroke="{INK}" stroke-width="2.5"/>',
                f'<ellipse cx="{cx + 14}" cy="204" rx="36" ry="50" fill="#ffe3e3" stroke="#c2255c" stroke-width="2"/>',
                f'<path d="M{cx + 10} 214 q-14 -14 -28 -10" fill="none" stroke="#c2255c" stroke-width="2.5"/>',
                f'<path d="M{cx - 18} 178 Q{cx - 26} 204 {cx - 18} 230" fill="none" stroke="#c2255c" stroke-width="10" stroke-linecap="round"/>',
                ring(cx + 24, 182, 12, INK, 2, '#ffe8cc'), f'<ellipse cx="{cx + 22}" cy="218" rx="14" ry="22" fill="#ffe8cc" stroke="{INK}" stroke-width="2"/>',
                txt(cx - 40, 262, 'Mutter', size=14), txt(cx - 40, 280, 'Rh−', size=15, bold=True),
                txt(cx + 56, 186, 'Kind', 'start', 14), txt(cx + 56, 204, 'Rh+', 'start', 15, True)]
    b = [line(240, 20, 240, 300, '#ced4da', 1.5), line(480, 20, 480, 300, '#ced4da', 1.5)]
    for i, title in enumerate(('1. Schwangerschaft', 'Geburt', '2. Schwangerschaft')):
        cx = 110 + 240 * i
        b += [txt(cx + 10, 28, title, size=16, bold=True)] + person(cx)
    # panel 1: only fetal cells, no antibodies
    cx = 110
    b += [rbc(cx + 18, 214), rbc(cx + 26, 230), txt(cx + 16, 74, 'noch keine', 'start', 14), txt(cx + 16, 92, 'Antikörper', 'start', 14)]
    # panel 2: fetal cells enter the mother's blood, anti-D and memory cells appear
    cx = 350
    b += [rbc(cx + 18, 214), rbc(cx - 46, 192), rbc(cx - 60, 212), rbc(cx - 32, 218),
          b_cell2_arr(cx + 4, 206, cx - 34, 206, R, 2.2, 9),
          b_cell2_y(cx - 60, 156, AB, .8), b_cell2_y(cx - 36, 150, AB, .8), b_cell2_y(cx - 50, 176, AB, .8, 30),
          ring(cx - 58, 238, 7, INK, 1.5, '#d0bfff'), ring(cx - 38, 240, 7, INK, 1.5, '#d0bfff'),
          txt(cx + 8, 60, 'danach möglich:', 'start', 13, True), b_cell2_lab(cx - 30, 146, cx + 8, 78, 'Anti-D (IgG) und', 'start', 13), txt(cx + 8, 94, 'Gedächtniszellen', 'start', 13)]
    # panel 3: many antibodies, IgG crosses the placenta, fetal red cells destroyed
    cx = 590
    for x, y, r in ((-62, 130, 0), (-40, 124, 20), (-56, 160, -20), (-30, 170, 10), (-62, 200, 0), (-40, 214, 30), (-60, 234, -15)):
        b.append(b_cell2_y(cx + x, y, AB, .8, r))
    b += [b_cell2_arr(cx - 30, 186, cx - 2, 186, AB, 2.2, 9), b_cell2_y(cx - 4, 250, AB, .7, 60),
          rbc(cx + 18, 220, True), rbc(cx + 28, 236, True), rbc(cx + 20, 204),
          b_cell2_lab(cx + 36, 228, cx + 14, 74, 'Zerstörung der', 'start', 14), txt(cx + 14, 92, 'Erythrozyten', 'start', 14)]
    # prophylaxis
    b += [rbc(30, 338), txt(46, 343, 'Rh+-Erythrozyt', 'start', 14), b_cell2_y(30, 380, AB, .8), txt(46, 375, 'Anti-D', 'start', 14),
          rect(190, 320, 370, 92, '#d3f9d8', '#2f9e44', 2, 10), b_cell2_arr(360, 320, 360, 296, '#2f9e44', 2.5), b_cell2_arr(214, 320, 170, 294, '#2f9e44', 2.5),
          txt(375, 340, 'Anti-D-Prophylaxe', size=14, bold=True), txt(375, 358, 'in der Schwangerschaft und nach der Geburt:', size=14),
          txt(375, 376, 'gespritztes Anti-D beseitigt die kindlichen', size=14), txt(375, 394, 'Zellen, bevor die Mutter selbst Anti-D bildet', size=14)]
    save('b-rhesus-schwangerschaft', 720, 424, b)
b_cell2_fig_rhesus()

# b-lytisch-lysogen: phage infection, lytic cycle (replication, lysis) and lysogenic cycle (prophage, copied at division, induction by UV)
def b_cell2_phage(x, y, s=1.0, rot=0):
    """Phage (head, tail, tail fibres) with the tail tip at (x, y), pointing down before rotation."""
    hexa = ' '.join(f'{11*math.cos(math.radians(30 + 60*k)):.1f},{-31 + 11*math.sin(math.radians(30 + 60*k)):.1f}' for k in range(6))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="2">'
            f'<polygon points="{hexa}" fill="#e5dbff"/><rect x="-3" y="-20" width="6" height="16" fill="#d0bfff"/>'
            f'<path d="M0 -4 L-9 4 M0 -4 L9 4" fill="none"/></g>')
def b_cell2_bact(x, y, w=124, h=54, fill='#d8f5a2'):
    return rect(x - w/2, y - h/2, w, h, fill, INK, 2.5, h/2)
def b_cell2_chrom(x, y, rx=34, ry=13, pro=True):
    """Circular bacterial chromosome (black), with the prophage (red segment) built in."""
    pts = lambda a0, a1: ' '.join(f'{x + rx*math.cos(math.radians(a)):.1f},{y + ry*math.sin(math.radians(a)):.1f}' for a in range(a0, a1 + 1, 6))
    s = f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    return s + (f'<polyline points="{pts(234, 306)}" fill="none" stroke="{b_cell2_RED}" stroke-width="5" stroke-linecap="round"/>' if pro else '')
def b_cell2_fig_lytisch():
    R = b_cell2_RED
    b = [b_cell2_bact(110, 130), b_cell2_phage(110, 103),
         f'<path d="M110 104 q-8 10 0 18 t0 18 q12 6 20 -2" fill="none" stroke="{R}" stroke-width="3" stroke-linecap="round"/>',
         txt(110, 184, 'Infektion', size=15, bold=True),
         txt(445, 38, 'lytischer Zyklus', size=16, bold=True, fill='#c2255c'),
         b_cell2_arr(186, 130, 250, 130), b_cell2_bact(330, 130)]
    for x, y in ((296, 118), (318, 142), (346, 116), (366, 140)):
        b.append(f'<path d="M{x} {y} q4 -6 8 0 t8 0" fill="none" stroke="{R}" stroke-width="2.5" stroke-linecap="round"/>')
    for x, y in ((290, 142), (330, 124), (352, 146), (372, 120), (308, 120)):
        hx = ' '.join(f'{x + 6*math.cos(math.radians(30 + 60*k)):.1f},{y + 6*math.sin(math.radians(30 + 60*k)):.1f}' for k in range(6))
        b.append(f'<polygon points="{hx}" fill="#e5dbff" stroke="{INK}" stroke-width="1.5"/>')
    b += [txt(330, 184, 'Vermehrung', size=15, bold=True), b_cell2_arr(410, 130, 474, 130),
          f'<path d="M556 103 H544 A27 27 0 0 0 544 157 H552" fill="#d8f5a2" stroke="{INK}" stroke-width="2.5"/>',
          f'<path d="M566 103 H578 A27 27 0 0 1 578 157 H570" fill="#d8f5a2" stroke="{INK}" stroke-width="2.5" transform="rotate(14 572 130)"/>']
    for x, y, r in ((520, 86, -40), (556, 74, 0), (600, 84, 40), (628, 130, 90), (500, 130, -90), (606, 180, 140), (530, 182, -140), (562, 132, 0)):
        b.append(b_cell2_phage(x, y, .62, r + 180))
    b += [txt(565, 222, 'Lyse', size=15, bold=True),
          b_cell2_arr(140, 162, 262, 290), txt(16, 300, 'lysogener Zyklus', 'start', 16, True, '#1864ab'),
          b_cell2_bact(330, 310), b_cell2_chrom(330, 310), b_cell2_lab(330, 297, 290, 362, 'Prophage', 'end', 14),
          b_cell2_arr(410, 310, 474, 310)]
    for y in (272, 348):
        b += [b_cell2_bact(560, y, 108, 48), b_cell2_chrom(560, y, 30, 11)]
    b += [txt(560, 396, 'Teilung: Prophage wird mitkopiert', size=14, bold=True),
          b_cell2_arr(400, 286, 400, 160, INK, 2.2, 10, '7 5'),
          f'<polygon points="424,206 414,226 423,226 415,244 434,220 425,220 434,206" fill="#ffd43b" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>',
          txt(442, 220, 'UV, Stress:', 'start', 14, True), txt(442, 238, 'Wechsel', 'start', 14)]
    save('b-lytisch-lysogen', 720, 420, b)
b_cell2_fig_lytisch()

# b-virostatika-angriffspunkte: HIV replication cycle with the targets of antivirals; influenza inset with neuraminidase
def b_cell2_virus(x, y, r=18, inner=''):
    sp = ''.join(line(*b_cell2_pol(x, y, r, a), *b_cell2_pol(x, y, r + 6, a), b_cell2_RED, 3) for a in range(0, 360, 40))
    return sp + ring(x, y, r, INK, 2.2, '#ffec99') + inner
def b_cell2_fig_virostatika():
    R, GRY = b_cell2_RED, '#868e96'
    wave = lambda x0, y, n, col=R: f'<path d="M{x0} {y} ' + ' '.join('q5 -7 10 0 t10 0' for _ in range(n)) + f'" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
    stop = lambda x, y, t: b_cell2_stop(x, y) + txt(x + 17, y + 5, t, 'start', 14, True, R)
    beads = lambda pts, rr=5: ''.join(ring(x, y, rr, INK, 1.2, '#9775fa') for x, y in pts)
    b = [rect(20, 110, 545, 320, '#fff9db', INK, 3, 30),
         f'<ellipse cx="290" cy="376" rx="175" ry="44" fill="#e5dbff" stroke="{INK}" stroke-width="2" stroke-dasharray="8 5"/>',
         line(140, 380, 440, 380, GRY, 6), line(268, 380, 318, 380, R, 6),
         txt(195, 368, 'Wirts-DNA', size=14, fill='#495057'), txt(293, 402, 'Provirus', size=14, bold=True, fill=R), txt(398, 400, 'Zellkern', size=14, fill='#495057'),
         txt(40, 300, 'HIV', 'start', 18, True), txt(40, 318, 'in einer', 'start', 13, fill='#495057'), txt(40, 334, 'T-Helferzelle', 'start', 13, fill='#495057')]
    # 1 attachment, 2 fusion
    b += [badge(32, 26, '1'), txt(50, 31, 'Anheften (CD4)', 'start', 14, True),
          f'<path d="M92 110 V96 M84 88 Q92 98 100 88" fill="none" stroke="{b_cell2_GRN}" stroke-width="3.5" stroke-linecap="round"/>',
          b_cell2_virus(92, 62, 16, wave(84, 62, 1)),
          badge(200, 26, '2'), txt(218, 31, 'Eindringen', 'start', 14, True),
          f'<path d="M218 110 A18 18 0 0 1 254 110" fill="#fff9db" stroke="{INK}" stroke-width="3"/>', line(221, 110, 251, 110, '#fff9db', 5),
          ''.join(line(*b_cell2_pol(236, 110, 19.5, a), *b_cell2_pol(236, 110, 26, a), R, 3) for a in range(200, 341, 35)),
          rect(226, 118, 24, 18, '#ffe066', INK, 1.8, 5), wave(228, 127, 1), txt(262, 72, 'Hülle', 'start', 13, fill='#495057'), txt(262, 88, 'verschmilzt', 'start', 13, fill='#495057'),
          stop(148, 158, 'Eintrittshemmer')]
    # 3 reverse transcription, integration
    b += [badge(36, 200, '3'), wave(56, 200, 4), b_cell2_arr(146, 200, 238, 200), txt(192, 188, 'reverse Transkriptase', size=14),
          line(246, 196, 326, 196, '#1864ab', 3), line(246, 204, 326, 204, '#1864ab', 3), txt(300, 186, 'DNA', size=14, bold=True, fill='#1864ab'),
          stop(178, 226, 'RT-Hemmer'),
          b_cell2_arr(300, 234, 294, 370), txt(306, 290, 'Integrase', 'start', 14), b_cell2_stop(318, 312), txt(335, 310, 'Integrase-', 'start', 14, True, R), txt(335, 326, 'hemmer', 'start', 14, True, R)]
    # 4 mRNA, host ribosome, polyprotein; 5 budding, maturation by the protease outside
    chain = [(452 - k * 3, 258 - k * 13) for k in range(10)]
    b += [f'<path d="M304 374 C330 328 432 346 439 298" fill="none" stroke="{R}" stroke-width="3"/>', b_cell2_arr(439, 304, 439, 287, R, 3, 9),
          txt(450, 320, 'virale mRNA', 'start', 13, True, R), badge(476, 346, '4'), txt(494, 351, 'Proteine', 'start', 14, True),
          f'<ellipse cx="438" cy="276" rx="16" ry="9" fill="#ced4da" stroke="{GRY}" stroke-width="2"/><ellipse cx="438" cy="264" rx="11" ry="7" fill="#ced4da" stroke="{GRY}" stroke-width="2"/>',
          txt(462, 284, 'Ribosom', 'start', 14, fill='#495057'), txt(462, 300, '(Wirt)', 'start', 14, fill='#495057'),
          beads(chain), txt(462, 190, 'Vorläufer-', 'start', 14), txt(462, 206, 'protein', 'start', 14),
          badge(356, 26, '5'), txt(374, 31, 'Ausschleusen', 'start', 14, True),
          b_cell2_virus(420, 94, 18, beads([(414, 90), (420, 98), (426, 90)], 3.5)), line(398, 110, 442, 110, '#ffec99', 4),
          b_cell2_arr(444, 82, 482, 70, INK, 2, 8),
          b_cell2_virus(508, 64, 18, ''.join(line(x, y, x + 6, y + 4, '#7048e8', 3) for x, y in ((499, 58), (507, 66), (500, 70), (510, 54)))),
          b_cell2_scissors(548, 50, 200), txt(522, 102, 'Protease: Reifung', size=14, bold=True),
          b_cell2_stop(470, 140), txt(487, 138, 'Protease-', 'start', 14, True, R), txt(487, 154, 'hemmer', 'start', 14, True, R)]
    # influenza inset
    b += [rect(598, 110, 150, 320, '#f1f3f5', '#ced4da', 1.5, 12), txt(673, 136, 'Grippe', size=15, bold=True),
          rect(606, 300, 134, 60, '#fff9db', 'none', 0, 0), line(606, 300, 740, 300, INK, 3),
          b_cell2_virus(673, 226, 18), line(673, 250, 673, 300, b_cell2_GRN, 3), b_cell2_scissors(694, 276, 180),
          txt(673, 162, 'Freisetzung', size=14, fill='#495057'), txt(673, 324, 'Neuraminidase', size=14, bold=True), txt(673, 342, 'löst ab', size=14),
          b_cell2_stop(673, 380), txt(673, 408, 'Neuraminidase-', size=14, bold=True, fill=R), txt(673, 424, 'hemmer', size=14, bold=True, fill=R)]
    save('b-virostatika-angriffspunkte', 760, 440, b)
b_cell2_fig_virostatika()

# b-impfung-immunantwort: antibody level over time: primary and secondary response (active), decay after passive immunisation
def b_cell2_fig_impfung():
    X0, Y0, U = 90, 310, 34
    X = lambda wk: X0 + 21 + wk * 40
    sm = lambda t: 0 if t <= 0 else 1 if t >= 1 else t * t * (3 - 2 * t)
    def act(wk):
        v = 1.1 * sm((wk - .7) / 1.3) * (math.exp(-(wk - 2) / 2.5) if wk > 2 else 1)
        return v + 6 * sm((wk - 6.3) / .7) * (math.exp(-(wk - 7) / 6) if wk > 7 else 1)
    pas = lambda wk: 3.6 * math.exp(-wk / 2.4)
    b = [line(X0, Y0 - U * k, X(12), Y0 - U * k, '#f1f3f5', 1) for k in range(1, 8)]
    for wk in range(0, 13, 2):
        b += [line(X(wk), Y0, X(wk), Y0 + 6, INK, 2), txt(X(wk), Y0 + 24, str(wk), size=14)]
    b += [b_cell2_arr(X0, Y0, X(12) + 22, Y0, INK, 2.2), b_cell2_arr(X0, Y0, X0, 30, INK, 2.2),
          txt(X(6), Y0 + 50, 'Zeit (Wochen)', size=14, bold=True),
          f'<text x="46" y="{(Y0 + 40) / 2}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 46 {(Y0 + 40) / 2})">Antikörper im Blut</text>',
          curve([(X(t / 20), Y0 - U * pas(t / 20)) for t in range(0, 241)], ORA, 4, '9 6'),
          curve([(X0, Y0)] + [(X(t / 20), Y0 - U * act(t / 20)) for t in range(0, 241)], '#1864ab', 4)]
    for wk, name in ((0, '1. Kontakt'), (6, '2. Kontakt')):
        b += [b_cell2_arr(X(wk), 52, X(wk), Y0 - 6, '#1864ab', 2, 9, '4 4'), txt(X(wk), 44, name, 'middle' if wk else 'start', 14, True, '#1864ab')]
    b += [b_cell2_lab(X(2), Y0 - U * act(2), X(3.1), 198, 'vor allem IgM,'), txt(X(3.1), 214, 'dann IgG;', 'start', 13), txt(X(3.1), 230, 'Gedächtniszellen', 'start', 13), txt(X(3.1), 246, 'entstehen', 'start', 13),
          b_cell2_lab(X(7.2), Y0 - U * act(7.2), X(8.4), 96, 'vor allem IgG,', 'start'), txt(X(8.4), 112, 'schnell dank', 'start', 13), txt(X(8.4), 128, 'Gedächtniszellen', 'start', 13),
          txt(X(0) + 10, Y0 - U * pas(0) - 8, 'Antikörper gespritzt', 'start', 13, True, ORA),
          line(452, 40, 484, 40, '#1864ab', 4), txt(492, 45, 'aktive Impfung / Infektion', 'start', 13),
          line(452, 64, 484, 64, ORA, 4, '9 6'), txt(492, 69, 'passive Impfung', 'start', 13)]
    save('b-impfung-immunantwort', 680, 380, b)
b_cell2_fig_impfung()

# Biologie, sense
# ---------------------------------------------------------------- Biology figures, group sense (BS1–BS4)
b_sense_RED, b_sense_GRN, b_sense_BLU, b_sense_GRY = '#e03131', '#2f9e44', '#1c7ed6', '#868e96'
b_sense_ORA, b_sense_PUR, b_sense_YEL, b_sense_RAY = '#f76707', '#7048e8', '#fcc419', '#f59f00'
b_sense_PERI, b_sense_ENDO = '#d0ebff', '#d3f9d8'
def b_sense_head(x2, y2, ang, col, head=10):
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def b_sense_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Straight arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    return line(x1, y1, round(x2 - 0.6*head*math.cos(ang), 1), round(y2 - 0.6*head*math.sin(ang), 1), col, w, dash) + b_sense_head(x2, y2, ang, col, head)
def b_sense_arc(cx, cy, r, a0, a1, col=INK, w=2.5, head=10, dash=''):
    """Arc arrow around (cx, cy) from angle a0 to a1 (degrees, SVG sense: positive = clockwise), head at a1."""
    n = 40
    pts = [(cx + r*math.cos(math.radians(a0 + (a1 - a0)*k/n)), cy + r*math.sin(math.radians(a0 + (a1 - a0)*k/n))) for k in range(n + 1)]
    ang = math.atan2(pts[-1][1] - pts[-3][1], pts[-1][0] - pts[-3][0])
    return curve(pts[:-2], col, w, dash) + b_sense_head(pts[-1][0], pts[-1][1], ang, col, head)
def b_sense_poly(pts, fill, stroke=INK, sw=2):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
def b_sense_smooth(keys, n=160):
    """Monotone cubic through the key points (t, v); returns n+1 sampled points."""
    t = [k[0] for k in keys]; v = [k[1] for k in keys]; m = len(keys)
    d = [(v[i+1] - v[i]) / (t[i+1] - t[i]) for i in range(m - 1)]
    s = [d[0]] + [0 if d[i-1] * d[i] <= 0 else 2 * d[i-1] * d[i] / (d[i-1] + d[i]) for i in range(1, m - 1)] + [d[-1]]
    out = []
    for j in range(n + 1):
        x = t[0] + (t[-1] - t[0]) * j / n
        i = min(max(k for k in range(m - 1) if t[k] <= x), m - 2)
        h = t[i+1] - t[i]; u = (x - t[i]) / h
        out.append((x, (2*u**3 - 3*u**2 + 1) * v[i] + (u**3 - 2*u**2 + u) * h * s[i] + (-2*u**3 + 3*u**2) * v[i+1] + (u**3 - u**2) * h * s[i+1]))
    return out

# b-fehlsichtigkeit: normal, short-sighted (too long) and long-sighted (too short) eye, each with its correcting glass
def b_sense_eye(L, cy, D, glass=0.0, f=100):
    """Eye with its lens at x=L and the retina at L+D; parallel rays; optional glass of focal length glass (px) 36 px in front."""
    x0, x1, ry = L - 18, L + D, 44
    cx, rx = (x0 + x1) / 2, (x1 - x0) / 2
    o = [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#f8f9fa" stroke="{INK}" stroke-width="2.5"/>',
         curve([(cx + rx*math.cos(math.radians(a)), cy + ry*math.sin(math.radians(a))) for a in range(-60, 61, 4)], b_sense_RED, 6)]
    G = L - 40
    for h in (-22, 0, 22):
        if glass:
            s1 = -h / glass; h1 = h + s1 * (L - G); s2 = s1 - h1 / f
            o += [line(G - 70, cy + h, G, cy + h, b_sense_RAY, 2.2), line(G, cy + h, L, cy + h1, b_sense_RAY, 2.2),
                  line(L, cy + h1, x1, cy + h1 + s2 * D, b_sense_RAY, 2.2)]
        else:
            o.append(line(L - 85, cy + h, L, cy + h, b_sense_RAY, 2.2))
            if D >= f:
                o.append(line(L, cy + h, x1, cy + h * (1 - D / f), b_sense_RAY, 2.2))
            else:
                o += [line(L, cy + h, x1, cy + h * (1 - D / f), b_sense_RAY, 2.2), line(x1, cy + h * (1 - D / f), L + f, cy, b_sense_RAY, 2, '5 4')]
    o.append(f'<ellipse cx="{L}" cy="{cy}" rx="8" ry="28" fill="#a5d8ff" stroke="{INK}" stroke-width="2"/>')
    if glass < 0:
        o.append(f'<path d="M{G-9} {cy-32} L{G+9} {cy-32} Q{G+2} {cy} {G+9} {cy+32} L{G-9} {cy+32} Q{G-2} {cy} {G-9} {cy-32} Z" fill="#e7f5ff" stroke="{INK}" stroke-width="2"/>')
    elif glass > 0:
        o.append(f'<path d="M{G} {cy-32} Q{G+16} {cy} {G} {cy+32} Q{G-16} {cy} {G} {cy-32} Z" fill="#e7f5ff" stroke="{INK}" stroke-width="2"/>')
    fx = x1 if glass or D == f else L + f
    o.append(f'<circle cx="{fx}" cy="{cy}" r="5" fill="{INK}"/>')
    return ''.join(o), fx
def b_sense_glass(D, f=100, gap=40):
    """Focal length of the glass that moves the image of a far object onto the retina at distance D behind the eye lens."""
    return gap + 1 / (1 / D - 1 / f)
def b_sense_fehlsichtigkeit():
    b = []
    rows = [(78, 'normalsichtig', 100, None), (232, 'kurzsichtig (Auge zu lang)', 140, 'mit Minusglas (Zerstreuungslinse)'),
            (386, 'weitsichtig (Auge zu kurz)', 66, 'mit Plusglas (Sammellinse)')]
    for cy, title, D, ctitle in rows:
        b.append(txt(20, cy - 54, title, 'start', 15, True))
        e, fx = b_sense_eye(110, cy, D)
        b.append(e)
        note = 'Bild auf der Netzhaut' if D == 100 else 'Bild vor der Netzhaut' if D > 100 else 'Bild hinter der Netzhaut'
        b.append(txt(fx, cy + 66, note, 'middle', 13))
        if ctitle:
            b.append(txt(370, cy - 54, ctitle, 'start', 15, True))
            e, fx = b_sense_eye(480, cy, D, b_sense_glass(D))
            b += [e, txt(480 + D / 2 - 9, cy + 66, 'Bild auf der Netzhaut', 'middle', 13)]
    b.append(line(345, 160, 345, 456, '#dee2e6', 2))
    return b
save('b-fehlsichtigkeit', 680, 460, b_sense_fehlsichtigkeit())

# b-stabchen-zapfen-dichte: density of rods and cones across the horizontal meridian of the retina
def b_sense_dichte():
    X = lambda d: 100 + (d + 80) * 3.2
    Y = lambda v: 290 - v * 1.4
    b = [rect(X(13), Y(165), X(18) - X(13), Y(0) - Y(165), '#e9ecef', 'none', 0, 0),
         txt(X(13), 44, 'blinder Fleck', 'start', 13, True, '#495057')]
    for v in range(0, 161, 40):
        b += [line(X(-80), Y(v), X(80), Y(v), '#f1f3f5', 1.5) if v else '', line(X(-80) - 5, Y(v), X(-80), Y(v), INK, 2), txt(X(-80) - 9, Y(v) + 5, str(v), 'end', 13)]
    for d in range(-80, 81, 20):
        b += [line(X(d), Y(0), X(d), Y(0) + 5, INK, 2), txt(X(d), Y(0) + 22, str(d).replace('-', '−'), 'middle', 13)]
    b.append(axes(X(-80), Y(0), X(80), Y(165), 'Abstand von der Fovea (Grad)', 'Zellen pro mm² (in Tausend)', 48))
    b += [txt(X(-80), Y(0) + 44, '← zur Schläfe', 'start', 13), txt(X(80), Y(0) + 44, 'zur Nase →', 'end', 13)]
    rk = [(0, 0), (4, 45), (9, 115), (20, 150), (35, 125), (55, 85), (80, 50)]
    rods = [(-x, v) for x, v in reversed(b_sense_smooth(rk))] + b_sense_smooth(rk)[1:]
    cones = [(d / 4, 5 + 145 * math.exp(-abs(d / 4) / 2.6)) for d in range(-320, 321)]
    blind = lambda pts: [[(X(d), Y(v)) for d, v in pts if d <= 13], [(X(d), Y(v)) for d, v in pts if d >= 18]]
    for seg in blind(rods):
        b.append(curve(seg, '#495057', 3.5))
    for seg in blind(cones):
        b.append(curve(seg, b_sense_BLU, 3.5))
    r13 = [v for d, v in rods if d <= 13][-1]; r18 = [v for d, v in rods if d >= 18][0]
    b += [curve([(X(13), Y(r13)), (X(13), Y(0)), (X(18), Y(0)), (X(18), Y(r18))], '#495057', 3.5),
          curve([(X(13), Y(5)), (X(13), Y(0)), (X(18), Y(0)), (X(18), Y(5))], b_sense_BLU, 3.5)]
    b += [txt(X(-40), Y(12), 'Zapfen', 'middle', 15, True, b_sense_BLU), txt(X(-40), Y(140), 'Stäbchen', 'middle', 15, True, '#495057'),
          txt(X(0), 44, 'Fovea', 'middle', 13, True)]
    return b
save('b-stabchen-zapfen-dichte', 640, 360, b_sense_dichte())

# b-fototransduktion: rod outer segment in the dark (cGMP high, channels open, depolarised) and in light (cascade, channels shut)
def b_sense_photo(x0, light):
    W = 320; cx = x0 + W / 2
    b = [rect(x0, 50, W, 250, '#fff9db', '#dee2e6', 1.5, 10),
         txt(cx, 32, 'Licht' if light else 'Dunkel', 'middle', 17, True)]
    # disc membrane (top) and plasma membrane (bottom)
    b += [rect(x0, 70, W, 22, '#f8ecd4', '#9c7c4a', 1.5, 4), txt(x0 + W - 8, 64, 'Disk-Membran', 'end', 13, False, '#495057'),
          rect(x0, 236, W, 22, '#f8ecd4', '#9c7c4a', 1.5, 4), txt(x0 + 8, 278, 'Zellmembran', 'start', 13, False, '#495057'),
          txt(x0 + W - 8, 292, 'außen', 'end', 13, True)]
    rnd = [(0.08, 0.1), (0.22, 0.55), (0.35, 0.25), (0.5, 0.7), (0.62, 0.15), (0.75, 0.5), (0.9, 0.3), (0.15, 0.85), (0.42, 0.95),
           (0.68, 0.88), (0.86, 0.75), (0.3, 0.6), (0.56, 0.4), (0.95, 0.05), (0.05, 0.45), (0.78, 0.98)]
    pts = rnd[:3] if light else rnd
    for u, v in pts:
        x, y = x0 + 20 + u * (W - 40), (152 if light else 116) + v * (76 if light else 104)
        b.append(ring(x, y, 7, b_sense_PUR, 1.5, '#e5dbff'))
    b.append(txt(x0 + 12, 230 if not light else 230, 'cGMP' + ('' if not light else ' (wenig)'), 'start', 14, True, b_sense_PUR))
    # cGMP-gated channel in the plasma membrane
    k = cx + 70
    if light:
        b += [rect(k - 16, 230, 14, 34, '#ffd8a8', INK, 2, 5), rect(k + 2, 230, 14, 34, '#ffd8a8', INK, 2, 5), txt(k, 222, 'zu', 'middle', 13, True)]
    else:
        b += [rect(k - 22, 230, 14, 34, '#ffd8a8', INK, 2, 5), rect(k + 8, 230, 14, 34, '#ffd8a8', INK, 2, 5),
              b_sense_arr(k, 296, k, 196, b_sense_ORA, 4, 13), txt(k + 14, 210, 'Na⁺', 'start', 15, True, b_sense_ORA), txt(k - 30, 290, 'offen', 'end', 13, True)]
    if light:
        rx = x0 + 34
        b += [f'<path d="M{rx-6} 38 L{rx+6} 52 L{rx-2} 54 L{rx+8} 70" fill="none" stroke="{b_sense_YEL}" stroke-width="4" stroke-linejoin="round"/>',
              b_sense_head(rx + 8, 72, math.radians(70), b_sense_YEL, 11),
              f'<ellipse cx="{rx+6}" cy="81" rx="15" ry="17" fill="#ffc9c9" stroke="{INK}" stroke-width="2"/>',
              txt(rx + 6, 122, 'Rhodopsin', 'middle', 13, True)]
        g = x0 + 128; p = x0 + 236
        b += [b_sense_arr(rx + 22, 96, g - 26, 103, INK, 2), ring(g - 10, 103, 13, INK, 2, '#ffec99'), ring(g + 12, 103, 11, INK, 2, '#ffec99'),
              txt(g, 132, 'G-Protein', 'middle', 13, True), txt(g, 147, '(Transducin)', 'middle', 13),
              b_sense_arr(g + 25, 103, p - 32, 103, INK, 2), f'<ellipse cx="{p}" cy="105" rx="30" ry="14" fill="#b2f2bb" stroke="{INK}" stroke-width="2"/>',
              txt(p, 110, 'PDE', 'middle', 13, True), txt(p, 132, 'cGMP → GMP', 'middle', 14, True, b_sense_PUR)]
    # result below
    b += [rect(x0, 312, W, 80, '#f8f9fa', '#dee2e6', 1.5, 10),
          txt(cx, 338, '−70 mV (hyperpolarisiert)' if light else '−40 mV (depolarisiert)', 'middle', 15, True)]
    n = 3 if light else 12
    b += [txt(x0 + 16, 372, 'wenig Glutamat' if light else 'viel Glutamat', 'start', 14, True)]
    b += [ring(x0 + 150 + 12 * (j % 12) + (6 if j % 2 else 0), 362 + (j % 2) * 10, 4, '#2b8a3e', 1.2, '#8ce99a') for j in range(n)]
    return b
def b_sense_fototransduktion():
    return b_sense_photo(14, False) + b_sense_photo(346, True)
save('b-fototransduktion', 680, 400, b_sense_fototransduktion())

# b-corti-organ: cross-section of one cochlear turn (three scalae, organ of Corti) with an enlarged hair cell
def b_sense_lab(px, py, tx, ty, text, anchor='start', size=13, bold=False):
    """Label at (tx, ty) with a leader line to (px, py)."""
    ex = tx - 4 if anchor == 'start' else tx + 4
    return line(px, py, ex, ty - 5, INK, 1.3) + f'<circle cx="{px}" cy="{py}" r="3" fill="{INK}"/>' + txt(tx, ty, text, anchor, size, bold)
def b_sense_hairs(bx, by, a, n=5, step=11, L0=12, dL=8, w=3):
    """Staircase bundle on a cell top: n hairs from bx to the right, tallest at the right, all tilted by a degrees (+ = right)."""
    o = []
    for k in range(n):
        L = L0 + dL * k; x = bx + step * k
        o.append(line(x, by, round(x + L * math.sin(math.radians(a)), 1), round(by - L * math.cos(math.radians(a)), 1), '#862e9c', w))
    return ''.join(o)
def b_sense_corti():
    cx, cy, r = 215, 255, 190
    A, B = (112, 288), (cx + r * math.cos(math.radians(-62)), cy + r * math.sin(math.radians(-62)))
    arc = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-62, 13, 2)]
    C = arc[-1]
    bm = lambda x: A[1] + (x - A[0]) * (C[1] - A[1]) / (C[0] - A[0])
    xl = cx - math.sqrt(r * r - (A[1] - cy) ** 2)
    b = [ring(cx, cy, r, INK, 3, b_sense_PERI), b_sense_poly([A] + arc, b_sense_ENDO, INK, 0),
         line(A[0], A[1], B[0], B[1], INK, 1.8), line(xl, A[1], A[0], A[1], '#adb5bd', 12), ring(cx, cy, r, INK, 3)]
    # organ of Corti on the basilar membrane
    b.append(f'<path d="M180 {bm(180):.1f} Q262 222 350 {bm(350):.1f} Z" fill="#fff0f6" stroke="{INK}" stroke-width="1.5"/>')
    for x in (208, 280, 302, 324):   # outer bundles reach into the tectorial membrane, the inner bundle stands free below it
        top = 254 if x == 208 else 252
        b += [rect(x - 8, top, 16, bm(x) - top - 6, '#ffc9c9', INK, 1.6, 5), b_sense_hairs(x - 6, top, 0, 3, 6, 3 if x == 208 else 4, 2, 2)]
    b.append(f'<path d="M118 276 Q128 236 175 229 L345 227 L345 247 L240 248 Q226 236 210 236 Q190 236 178 246 Q140 254 126 280 Z" fill="#ffe066" stroke="{INK}" stroke-width="1.5"/>')
    b.append(line(A[0], A[1], C[0], C[1], INK, 5))
    b.append(curve([(208, bm(208) - 6), (150, A[1] + 1), (xl + 4, A[1])], b_sense_YEL, 4))
    b += [txt(150, 140, 'Vorhoftreppe', 'middle', 15, True), txt(150, 160, '(Perilymphe)', 'middle', 13),
          txt(215, 410, 'Paukentreppe', 'middle', 15, True), txt(215, 430, '(Perilymphe)', 'middle', 13),
          txt(312, 158, 'mittlerer Gang', 'middle', 13, True), txt(320, 176, 'Endolymphe:', 'middle', 13), txt(326, 194, 'viel K⁺, +80 mV', 'middle', 13, True),
          txt(262, 220, 'Deckmembran', 'middle', 13)]
    b += [b_sense_lab(208, 274, 66, 336, 'innere Haarzelle'), b_sense_lab(302, 272, 236, 356, 'äußere Haarzellen'),
          b_sense_lab(270, bm(270), 280, 318, 'Basilarmembran', 'start'), b_sense_lab(60, A[1], 50, 316, 'Hörnerv'),
          line(245, 278, 184, 368, INK, 1.3), f'<circle cx="245" cy="278" r="3" fill="{INK}"/>', txt(176, 382, 'Corti-Organ', 'middle', 13, True)]
    # inset: one hair cell enlarged
    X0, X1 = 432, 628
    b += [rect(X0, 50, X1 - X0, 400, '#ffffff', INK, 2, 10), txt((X0 + X1) / 2, 74, 'Haarzelle, vergrößert', 'middle', 14, True),
          rect(X0 + 2, 86, X1 - X0 - 4, 124, b_sense_ENDO, 'none', 0, 0), line(X0, 210, X1, 210, '#adb5bd', 1.5),
          txt(X0 + 10, 104, 'Endolymphe', 'start', 13)]
    b += [rect(462, 210, 140, 150, '#ffc9c9', INK, 2.2, 16), b_sense_hairs(500, 210, 18, 5, 15, 30, 14, 4)]
    b.append(b_sense_carr_q((500, 120), (540, 96), (586, 112), INK))
    kt = (515 + 44 * math.sin(math.radians(18)), 210 - 44 * math.cos(math.radians(18)))   # tip of the second stereocilium (channel)
    b += [f'<polyline points="470,130 {kt[0] - 2:.1f},{kt[1] - 3:.1f} 513,212 511,236" fill="none" stroke="{b_sense_GRN}" stroke-width="3.5" stroke-linejoin="round"/>',
          b_sense_head(511, 246, math.radians(92), b_sense_GRN, 12), txt(466, 136, 'K⁺', 'end', 16, True, b_sense_GRN)]
    b += [txt(540, 270, 'innen −50 mV', 'middle', 13), txt(540, 290, '→ depolarisiert', 'middle', 13, True),
          txt(532, 334, 'Ca²⁺ → Glutamat', 'middle', 13, True),
          dots([(522, 368), (532, 374), (542, 368), (552, 374)], 3.5, b_sense_GRN),
          curve([(536, 384), (536, 412), (560, 430)], b_sense_YEL, 5), txt(572, 420, 'Hörnerv', 'start', 13)]
    return b
def b_sense_carr_q(p0, c, p1, col=INK, w=2.2, head=10):
    """Quadratic curved arrow p0 → p1 bending through control point c."""
    ang = math.atan2(p1[1] - c[1], p1[0] - c[0])
    return (f'<path d="M{p0[0]} {p0[1]} Q{c[0]} {c[1]} {p1[0] - 0.6*head*math.cos(ang):.1f} {p1[1] - 0.6*head*math.sin(ang):.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
            + b_sense_head(p1[0], p1[1], ang, col, head))
save('b-corti-organ', 640, 480, b_sense_corti())

# b-tonotopie-basilarmembran: unrolled basilar membrane, place map of frequencies, travelling waves of a high and a low tone
def b_sense_tonotopie():
    X = lambda u: 80 + u * 540
    b = [b_sense_poly([(X(0), 88), (X(1), 69), (X(1), 121), (X(0), 102)], '#ffd8a8', INK, 2),
         txt(X(0), 32, 'Basis (am ovalen Fenster)', 'start', 14, True), txt(X(0), 52, 'schmal, straff', 'start', 13),
         txt(X(1), 32, 'Spitze', 'end', 14, True), txt(X(1), 52, 'breit, schlaff', 'end', 13)]
    for u, f in [(0, '20 kHz'), (0.47, '2 kHz'), (0.85, '200 Hz'), (1, '20 Hz')]:
        b += [line(X(u), 128, X(u), 136, INK, 2), txt(X(u), 154, f, 'middle', 13, True)]
    b.append(line(X(0), 128, X(1), 128, INK, 1.5))
    def wave(pk, y0, col, cyc, rise, fall):
        env = lambda u: (u / pk) ** rise if u <= pk else max(0.0, math.cos((u - pk) / fall * math.pi / 2))
        us = [k / 600 for k in range(601)]
        us = [u for u in us if u <= pk + fall]
        up = [(X(u), y0 - 34 * env(u)) for u in us]; lo = [(X(u), y0 + 34 * env(u)) for u in us]
        wv = [(X(u), y0 - 34 * env(u) * math.sin(2 * math.pi * cyc * (u / pk) ** 1.6)) for u in us]
        return [b_sense_poly(up + lo[::-1], col + '22', 'none', 0), curve(up, col, 1.5, '4 3'), curve(lo, col, 1.5, '4 3'),
                line(X(0), y0, X(1), y0, '#dee2e6', 1.5), curve(wv, col, 2.5), line(X(pk), y0 - 40, X(pk), 124, col, 1.5, '3 4')]
    b += wave(0.19, 212, b_sense_RED, 6, 1.8, 0.06) + wave(0.92, 286, b_sense_BLU, 4, 2.2, 0.06)
    b += [txt(X(0.29), 206, 'hoher Ton (8 kHz)', 'start', 14, True, b_sense_RED),
          txt(X(0.42), 256, 'tiefer Ton (100 Hz)', 'start', 14, True, b_sense_BLU)]
    b += [b_sense_arr(X(0), 326, X(1), 326, INK, 2.2), txt(X(0.5), 350, 'Wanderwelle läuft von der Basis zur Spitze', 'middle', 13)]
    return b
save('b-tonotopie-basilarmembran', 680, 360, b_sense_tonotopie())

# b-haarzelle-richtung: vestibular hair cell at rest, bent towards and away from the kinocilium, with the firing of its fibre
def b_sense_haarzelle():
    b = []
    for cx, title, a, state, n, rate in [(115, 'Ruhe', 0, 'Ruhepotenzial', 6, 'Ruheaktivität'),
                                         (340, 'zum Kinozilium', 18, 'Depolarisation', 12, 'feuert schneller'),
                                         (565, 'vom Kinozilium weg', -18, 'Hyperpolarisation', 2, 'feuert langsamer')]:
        b += [txt(cx, 30, title, 'middle', 15, True), rect(cx - 74, 130, 148, 86, '#ffc9c9', INK, 2.2, 18),
              b_sense_hairs(cx - 38, 130, a, 5, 13, 22, 10, 3.5)]
        kx = cx + 30; L = 82
        b.append(line(kx, 130, round(kx + L * math.sin(math.radians(a)), 1), round(130 - L * math.cos(math.radians(a)), 1), b_sense_PUR, 6))
        b += [txt(cx, 180, state, 'middle', 14, True), line(cx, 216, cx, 252, b_sense_YEL, 5)]
        b += [line(cx - 92, 286, cx + 92, 286, INK, 2)]
        b += [line(cx - 92 + 184 * (k + 0.5) / n, 286, cx - 92 + 184 * (k + 0.5) / n, 258, INK, 2.5) for k in range(n)]
        b.append(txt(cx, 316, rate, 'middle', 14, True))
        if a > 0:
            hx = cx - 25; tx, ty = hx + 32 * math.sin(math.radians(a)), 130 - 32 * math.cos(math.radians(a))   # tip of the second stereocilium
            b += [f'<polyline points="{cx - 72},66 {tx - 2:.1f},{ty - 2:.1f} {hx},130 {hx - 1},146" fill="none" stroke="{b_sense_GRN}" stroke-width="3.5" stroke-linejoin="round"/>',
                  b_sense_head(hx - 1, 156, math.radians(94), b_sense_GRN, 11), txt(cx - 76, 82, 'K⁺', 'end', 16, True, b_sense_GRN)]
    b += [b_sense_lab(145, 66, 168, 62, 'Kinozilium'), b_sense_lab(115, 240, 132, 244, 'Nervenfaser')]
    b.append(txt(340, 346, 'Aktionspotenziale der Nervenfaser', 'middle', 13, False, '#495057'))
    return b
save('b-haarzelle-richtung', 680, 360, b_sense_haarzelle())

# b-cupula-drehung: semicircular canal seen from above at the start, during and at the end of a clockwise head rotation
def b_sense_canal(px, cy, bend, head, flow, title, l1, l2):
    """Canal ring with ampulla and cupula; head = 'start'/'run'/'stop', flow = +1 clockwise, -1 counter-clockwise, 0 none."""
    ay = cy + 66
    b = [txt(px, 24, title, 'middle', 15, True),
         f'<ellipse cx="{px}" cy="{ay}" rx="30" ry="21" fill="{b_sense_PERI}" stroke="{INK}" stroke-width="2.2"/>',
         ring(px, cy, 70, INK, 2.2, b_sense_PERI), f'<ellipse cx="{px}" cy="{ay}" rx="28.5" ry="19.5" fill="{b_sense_PERI}"/>',
         ring(px, cy, 52, INK, 2.2, '#ffffff')]
    b += [f'<path d="M{px-7} {ay+21} Q{px} {ay+12} {px+7} {ay+21} Z" fill="#ffa8a8" stroke="{INK}" stroke-width="1.5"/>',
          curve([(px, ay + 16), (px + bend * 0.25, ay + 2), (px + bend, cy + 54)], '#e64980', 8)]
    if head == 'stop':
        b += [b_sense_arc(px, cy, 92, -150, -30, '#adb5bd', 2.5, 11, '6 5'), txt(px, cy - 74, 'Stopp', 'middle', 14, True, b_sense_RED)]
    else:
        b.append(b_sense_arc(px, cy, 92, -150, -30, INK, 4 if head == 'start' else 2.5, 13))
    if flow:
        a0, a1 = (-40, -140) if flow < 0 else (-140, -40)
        b.append(b_sense_arc(px, cy, 61, a0, a1, b_sense_BLU, 2.2, 9))
    b += [txt(px, cy + 116, l1, 'middle', 14, False, b_sense_BLU), txt(px, cy + 140, l2, 'middle', 15, True)]
    return b
def b_sense_cupula():
    cy = 138
    b = b_sense_canal(120, cy, 15, 'start', -1, 'Anfahren', 'Endolymphe bleibt zurück', 'Signal: Drehung')
    b += b_sense_canal(360, cy, 0, 'run', 0, 'gleichförmig (nach 20–30 s)', 'Endolymphe dreht mit', 'kein Drehsignal')
    b += b_sense_canal(600, cy, -15, 'stop', 1, 'Abbremsen', 'Endolymphe strömt weiter', 'Signal: Gegendrehung')
    b += [txt(120 - 70, cy - 74, 'Kopf', 'end', 13, True), txt(360, cy + 6, 'Bogengang', 'middle', 14),
          line(360, cy + 54, 360, cy + 40, INK, 1.3), f'<circle cx="360" cy="{cy + 54}" r="3" fill="{INK}"/>', txt(360, cy + 34, 'Cupula', 'middle', 14)]
    return b
save('b-cupula-drehung', 720, 300, b_sense_cupula())

# b-makula-otolithen: utricle macula upright, tilted and accelerated forwards; the otolith layer bends the hairs
def b_sense_macula(px, cy, rot, s):
    """Macula block centred at (px, cy), rotated by rot degrees; gel and otoliths shifted by s along the block."""
    o = [f'<g transform="translate({px} {cy}) rotate({rot})">']
    for k in range(5):
        x = -48 + 24 * k
        o.append(rect(x - 10, 20, 20, 36, '#ffc9c9', INK, 1.6, 6))
    o.append(rect(-62 + s, -24, 124, 40, '#dee2e6', '#868e96', 1.5, 8))
    for k in range(5):
        x = -48 + 24 * k
        for j, L in enumerate((26, 32, 38)):
            hx = x - 4 + 4 * j
            o.append(f'<path d="M{hx} 20 Q{hx} {20 - L/2} {hx + s * 0.9:.1f} {20 - L}" fill="none" stroke="#862e9c" stroke-width="2"/>')
    for k in range(11):
        x = -59 + s + 11.3 * k; y = -30 - (k % 2) * 4
        o.append(f'<rect x="{x:.1f}" y="{y}" width="9" height="9" transform="rotate(45 {x+4.5:.1f} {y+4.5})" fill="#ffffff" stroke="{INK}" stroke-width="1.4"/>')
    o.append('</g>')
    return ''.join(o)
def b_sense_makula():
    cy = 168
    b = [txt(360, 24, 'Utriculus', 'middle', 16, True)]
    b += [txt(150, 58, 'aufrecht, in Ruhe', 'middle', 15, True), b_sense_macula(150, cy, 0, 0),
          b_sense_arr(150, 232, 150, 268, INK, 2.5), txt(150, 288, 'Schwerkraft', 'middle', 14)]
    b += [b_sense_lab(94, cy - 30, 80, cy - 40, 'Otolithen', 'end', 14), b_sense_lab(90, cy - 4, 80, cy + 2, 'Gallerte', 'end', 14),
          b_sense_lab(92, cy + 38, 80, cy + 44, 'Haarzellen', 'end', 14)]
    b += [txt(385, 58, 'Kopf geneigt', 'middle', 15, True), b_sense_macula(385, cy - 6, 28, 11),
          b_sense_arr(318, 226, 318, 262, INK, 2.5), txt(318, 284, 'Schwerkraft', 'middle', 14)]
    b += [txt(615, 58, 'Beschleunigung', 'middle', 15, True), b_sense_macula(615, cy, 0, -12),
          b_sense_arr(555, 250, 675, 250, b_sense_RED, 3.5, 12), txt(615, 284, 'Kopf beschleunigt →', 'middle', 14, True, b_sense_RED)]
    return b
save('b-makula-otolithen', 720, 300, b_sense_makula())

# b-camp-kaskade: glucagon → receptor → G protein → adenylyl cyclase → cAMP → PKA → phosphorylase kinase → phosphorylase → glucose
def b_sense_pc(x, y):
    return ring(x, y, 9, INK, 1.5, '#ffd8a8') + txt(x, y + 4.5, 'P', 'middle', 11, True)
def b_sense_camp():
    M0, M1, R0 = 96, 128, 548
    b = [rect(20, M0, R0 + 24 - 20, M1 - M0, '#f8ecd4', '#9c7c4a', 1.5, 0), rect(R0, M0, 24, 500 - M0, '#f8ecd4', '#9c7c4a', 1.5, 0),
         txt(536, 82, 'außen', 'end', 14, True), txt(530, 160, 'Zytosol', 'end', 14, True)]
    # receptor with 7 transmembrane helices, hormone on top
    d = 'M110 78'
    for i in range(7):
        x = 114 + i * 10
        d += f' L{x} {M0 - 6 if i % 2 == 0 else M1 + 6}' if i == 0 else f' Q{x - 5} {M0 - 14 if i % 2 else M1 + 14} {x} {M0 - 6 if i % 2 else M1 + 6}'
        d += f' L{x} {M1 + 6 if i % 2 == 0 else M0 - 6}'
    d += ' L180 146'
    b += [f'<path d="{d}" fill="none" stroke="#4c6ef5" stroke-width="4" stroke-linejoin="round"/>',
          rect(126, 64, 36, 22, '#ff8787', INK, 1.8, 8), txt(118, 80, 'Glukagon', 'end', 14, True), txt(146, 160, 'Rezeptor', 'middle', 13, True)]
    # G protein (α, β, γ), adenylyl cyclase
    b += [ring(200, 146, 11, INK, 1.8, '#fff3bf'), ring(218, 139, 8, INK, 1.8, '#fff3bf'), ring(256, 146, 14, INK, 1.8, '#ffe066'),
          txt(256, 151, 'α', 'middle', 13, True), txt(232, 184, 'G-Protein', 'middle', 13, True), txt(232, 202, 'Gα: GDP → GTP', 'middle', 13),
          b_sense_arr(268, 138, 298, 126, INK, 2), rect(300, M0 - 8, 52, M1 - M0 + 16, '#b2f2bb', INK, 2, 10),
          txt(326, 82, 'Adenylatcyclase', 'middle', 13, True)]
    b += [b_sense_arr(326, 136, 326, 178, INK, 2.2), txt(334, 162, 'ATP → cAMP', 'start', 13, True, b_sense_PUR)]
    cyc = [(296, 196), (314, 206), (334, 194), (352, 208), (306, 222), (326, 226), (346, 224), (366, 196), (370, 218)]
    b += [ring(x, y, 6, b_sense_PUR, 1.5, '#e5dbff') for x, y in cyc]
    # phosphodiesterase branch
    b += [b_sense_arr(380, 210, 402, 210, '#868e96', 2), rect(404, 196, 140, 28, '#f1f3f5', '#868e96', 1.6, 8),
          txt(474, 215, 'Phosphodiesterase', 'middle', 13, False, '#495057'),
          b_sense_arr(478, 226, 478, 250, '#868e96', 2), txt(478, 266, 'AMP (abschalten)', 'middle', 13, False, '#495057')]
    # PKA: R2C2 holoenzyme, cAMP frees the two catalytic subunits
    b.append(b_sense_carr_q((300, 232), (250, 250), (214, 276), INK))
    b += [rect(150, 280, 40, 18, '#ced4da', INK, 1.6, 6), rect(150, 302, 40, 18, '#ced4da', INK, 1.6, 6),
          ring(204, 289, 10, INK, 1.6, '#8ce99a'), ring(204, 311, 10, INK, 1.6, '#8ce99a'),
          txt(98, 296, 'Protein-', 'middle', 13, True), txt(98, 312, 'kinase A', 'middle', 13, True),
          b_sense_arr(220, 300, 262, 300, INK, 2.2), ring(278, 292, 10, INK, 1.6, '#8ce99a'), ring(300, 306, 10, INK, 1.6, '#8ce99a'),
          txt(318, 300, 'aktiv', 'start', 13, True, '#2b8a3e')]
    # kinase chain
    b += [b_sense_arr(290, 318, 290, 346, INK, 2.2), box(196, 348, 188, 32, 'Phosphorylase-Kinase', '#d3f9d8', 13), b_sense_pc(384, 350),
          b_sense_arr(290, 380, 290, 404, INK, 2.2), box(176, 406, 228, 32, 'Glykogen-Phosphorylase (an)', '#d3f9d8', 13), b_sense_pc(404, 408),
          b_sense_arr(290, 438, 290, 462, INK, 2.2), box(136, 464, 308, 32, 'Glykogen → Glucose-1-P → … → Glucose', '#fff3bf', 13)]
    b += [txt(480, 440, 'Glykogen-Synthase', 'middle', 13, True, '#868e96'), txt(470, 458, '(aus)', 'middle', 13, True, '#868e96'), b_sense_pc(500, 453),
          line(366, 296, 480, 296, '#adb5bd', 1.6, '5 4'), b_sense_arr(480, 296, 480, 424, '#adb5bd', 1.6, 9, '5 4')]
    b += [b_sense_arr(444, 480, 612, 480, INK, 2.5), txt(626, 446, 'Glucose', 'middle', 13, True), txt(626, 464, 'ins Blut', 'middle', 13, True)]
    # amplification wedge
    b += [b_sense_poly([(54, 180), (58, 180), (80, 496), (32, 496)], '#e5dbff', b_sense_PUR, 1.5), txt(58, 170, 'Verstärkung', 'middle', 13, True, b_sense_PUR)]
    return b
save('b-camp-kaskade', 680, 520, b_sense_camp())

# b-hormondruesen: body outline with the main endocrine glands and their hormones, coloured by hormone class
def b_sense_gbox(x, y, w, lines, px, py, side):
    """Label box at (x, y) of width w with lines [(svg text, size, bold)], leader to the gland at (px, py)."""
    h = 10 + 17 * len(lines)
    ex = x + w if side == 'left' else x
    o = [line(ex, y + 14, px, py, '#868e96', 1.3), f'<circle cx="{px}" cy="{py}" r="2.8" fill="{INK}"/>', rect(x, y, w, h, '#ffffff', '#ced4da', 1.5, 8)]
    for k, (t, sz, bd) in enumerate(lines):
        o.append(txt(x + 8, y + 19 + 17 * k, t, 'start', sz, bd))
    return ''.join(o)
def b_sense_hormondruesen():
    P, S, A = b_sense_BLU, '#e8590c', b_sense_GRN
    PF, SF, AF = '#a5d8ff', '#ffc078', '#8ce99a'
    c = lambda t, col: f'<tspan fill="{col}">{t}</tspan>'
    b = [f'<path d="M281 176 L232 188 Q202 196 202 232 L214 420 Q206 500 218 580 L382 580 Q394 500 386 420 L398 232 Q398 196 368 188 L319 176 Z" fill="#f8f9fa" stroke="#adb5bd" stroke-width="3"/>',
         rect(281, 140, 38, 44, '#f8f9fa', 'none', 0, 0), line(281, 140, 281, 177, '#adb5bd', 3), line(319, 140, 319, 177, '#adb5bd', 3),
         ring(300, 92, 54, '#adb5bd', 3, '#f8f9fa')]
    b += [f'<ellipse cx="300" cy="98" rx="11" ry="6" fill="{PF}" stroke="{INK}" stroke-width="1.5"/>', line(300, 104, 300, 112, INK, 1.8),
          ring(300, 116, 6, INK, 1.5, PF), ring(318, 88, 5, INK, 1.5, AF)]
    b += [f'<ellipse cx="290" cy="166" rx="9" ry="13" fill="{AF}" stroke="{INK}" stroke-width="1.5"/>',
          f'<ellipse cx="310" cy="166" rx="9" ry="13" fill="{AF}" stroke="{INK}" stroke-width="1.5"/>', rect(294, 166, 12, 7, AF, 'none', 0, 2),
          dots([(285, 160), (285, 174), (315, 160), (315, 174)], 2.8, P)]
    for x in (250, 350):
        b += [f'<ellipse cx="{x}" cy="410" rx="16" ry="27" fill="#e9ecef" stroke="#868e96" stroke-width="1.5"/>',
              b_sense_poly([(x - 20, 388), (x, 356), (x + 20, 388)], SF, INK, 1.5), b_sense_poly([(x - 9, 383), (x, 368), (x + 9, 383)], AF, 'none', 0)]
    b += [f'<path d="M266 398 Q300 382 338 388 Q350 394 338 400 Q300 404 272 412 Q258 410 266 398 Z" fill="{PF}" stroke="{INK}" stroke-width="1.5"/>']
    b += [rect(226, 594, 148, 76, '#ffffff', '#ced4da', 1.5, 8), line(300, 622, 300, 662, '#ced4da', 1.5),
          txt(300, 612, 'je nach Geschlecht', 'middle', 12, False, '#868e96'),
          f'<ellipse cx="248" cy="644" rx="10" ry="7" fill="{SF}" stroke="{INK}" stroke-width="1.5"/>',
          f'<ellipse cx="278" cy="644" rx="10" ry="7" fill="{SF}" stroke="{INK}" stroke-width="1.5"/>',
          f'<ellipse cx="324" cy="644" rx="8" ry="11" fill="{SF}" stroke="{INK}" stroke-width="1.5"/>',
          f'<ellipse cx="348" cy="644" rx="8" ry="11" fill="{SF}" stroke="{INK}" stroke-width="1.5"/>']
    L, R, W = 12, 412, 176
    b += [b_sense_gbox(L, 36, W, [('Hypothalamus', 14, True), (c('Freisetzungshormone,', P), 13, False), (c('ADH, Oxytocin', P), 13, False)], 292, 98, 'left'),
          b_sense_gbox(L, 150, W, [('Schilddrüse', 14, True), (c('T₃, T₄', A) + ', ' + c('Calcitonin', P), 13, False)], 286, 166, 'left'),
          b_sense_gbox(L, 300, W, [('Nebennierenrinde', 14, True), (c('Cortisol, Aldosteron', S), 13, False)], 247, 364, 'left'),
          b_sense_gbox(L, 372, W, [('Nebennierenmark', 14, True), (c('Adrenalin, Noradrenalin', A), 13, False)], 250, 379, 'left'),
          b_sense_gbox(L, 600, W, [('Eierstöcke', 14, True), (c('Östrogene, Progesteron', S), 13, False)], 240, 644, 'left')]
    b += [b_sense_gbox(R, 26, W, [('Zirbeldrüse', 14, True), (c('Melatonin', A), 13, False)], 320, 88, 'right'),
          b_sense_gbox(R, 96, W, [('Hypophyse', 14, True), (c('TSH, ACTH, LH, FSH,', P), 13, False), (c('Wachstumshormon,', P), 13, False), (c('Prolaktin', P), 13, False)], 304, 117, 'right'),
          b_sense_gbox(R, 196, W, [('Nebenschilddrüsen', 14, True), (c('Parathormon', P), 13, False)], 315, 174, 'right'),
          b_sense_gbox(R, 404, W, [('Bauchspeicheldrüse', 14, True), ('Inselzellen:', 13, True), (c('Insulin (B-Zellen),', P), 13, False), (c('Glukagon (A-Zellen)', P), 13, False)], 330, 393, 'right'),
          b_sense_gbox(R, 600, W, [('Hoden', 14, True), (c('Testosteron', S), 13, False)], 356, 644, 'right')]
    x = 84
    for col, fill, t in [(P, PF, 'Peptid'), (S, SF, 'Steroid'), (A, AF, 'Aminosäure-Abkömmling')]:
        b += [rect(x, 688, 16, 16, fill, col, 1.5, 4), txt(x + 22, 701, t, 'start', 13, True, col)]
        x += 22 + {'Peptid': 70, 'Steroid': 80}.get(t, 0)
    return b
save('b-hormondruesen', 600, 720, b_sense_hormondruesen())

# Biologie, nerve
# ---------------------------------------------------------------- Biology figures, group nerve (BS5R, BS5, BM1, BM2)
b_K, b_NA, b_CL, b_CA, b_AN = '#2ca02c', '#ff7f0e', '#1f77b4', '#7048e8', '#adb5bd'
b_GRN, b_RED, b_GRY = '#2f9e44', '#e03131', '#868e96'
def b_head(x2, y2, ang, col, head=10):
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def b_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Straight arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    return line(x1, y1, round(x2 - 0.6*head*math.cos(ang), 1), round(y2 - 0.6*head*math.sin(ang), 1), col, w, dash) + b_head(x2, y2, ang, col, head)
def b_carr(p0, c1, c2, p3, col=INK, w=2.5, head=10, dash=''):
    """Cubic Bezier arrow from p0 to p3 with the head at p3."""
    ang = math.atan2(p3[1] - c2[1], p3[0] - c2[0])
    e = (p3[0] - 0.6*head*math.cos(ang), p3[1] - 0.6*head*math.sin(ang))
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="M{p0[0]:.1f} {p0[1]:.1f} C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {e[0]:.1f} {e[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"{d}/>'
            + b_head(p3[0], p3[1], ang, col, head))
def b_sub(base, sub, rest='', fs=11):
    """Text with a lowered index: b_sub('E', 'K', ' −90') gives E with index K, then ' −90'."""
    dx = ' dx="4"' if rest.startswith(' ') else ''
    r = f'<tspan dy="-4"{dx}>{rest.lstrip().replace(" ", chr(160))}</tspan>' if rest else ''
    return f'{base}<tspan font-size="{fs}" dy="4">{sub}</tspan>' + r
def b_smooth(keys, n=200):
    """Monotone cubic (Fritsch-Carlson) through the key points (t, v); returns n+1 sampled points."""
    t = [k[0] for k in keys]; v = [k[1] for k in keys]; m = len(keys)
    d = [(v[i+1] - v[i]) / (t[i+1] - t[i]) for i in range(m - 1)]
    s = [d[0]] + [0 if d[i-1] * d[i] <= 0 else 2 * d[i-1] * d[i] / (d[i-1] + d[i]) for i in range(1, m - 1)] + [d[-1]]
    out = []
    for j in range(n + 1):
        x = t[0] + (t[-1] - t[0]) * j / n
        i = min(max(k for k in range(m - 1) if t[k] <= x), m - 2)
        h = t[i+1] - t[i]; u = (x - t[i]) / h
        out.append((x, (2*u**3 - 3*u**2 + 1) * v[i] + (u**3 - 2*u**2 + u) * h * s[i] + (-2*u**3 + 3*u**2) * v[i+1] + (u**3 - u**2) * h * s[i+1]))
    return out
def b_bilayer(x0, x1, y0, y1, gaps=(), step=14, r=6):
    """Membrane band from x0 to x1 between y0 and y1 (two rows of lipid heads), left open in the gaps (a, b)."""
    out = [rect(x0, y0, x1 - x0, y1 - y0, '#f8ecd4', 'none', 0, 0)]
    x = x0 + step / 2
    while x < x1:
        if not any(a - r <= x <= b + r for a, b in gaps):
            out.append(ring(x, y0 + r, r, '#9c7c4a', 1.4, '#e8c98f') + ring(x, y1 - r, r, '#9c7c4a', 1.4, '#e8c98f'))
        x += step
    return ''.join(out)

# b-ionenverteilung: ion concentrations at rest, K⁺ and Na⁺ channels and the Na⁺/K⁺ pump in the membrane
b = []
M0, M1 = 182, 242
b.append(b_bilayer(20, 590, M0, M1, gaps=[(201, 259), (329, 369), (448, 514)]))
b += [txt(30, 36, 'außen', 'start', 16, True), txt(30, 282, 'innen', 'start', 16, True), txt(90, 36, '(mmol/l)', 'start', 13)]
for k, (s, c) in enumerate([('Na⁺  145', b_NA), ('Cl⁻  110', b_CL), ('K⁺  5', b_K)]):
    b.append(txt(30, 64 + 24 * k, s, 'start', 15, True, c))
for k, (s, c) in enumerate([('K⁺  150', b_K), ('Na⁺  15', b_NA), ('Cl⁻  10', b_CL), ('A⁻  (Proteine)', '#495057')]):
    b.append(txt(30, 310 + 24 * k, s, 'start', 15, True, c))
for x in range(30, 590, 20):
    if not any(a - 6 <= x <= c + 6 for a, c in [(201, 259), (329, 369), (448, 514)]):
        b += [txt(x, M0 - 6, '+', 'middle', 15, True, b_RED), txt(x, M1 + 18, '−', 'middle', 17, True)]
# K⁺ channel (wide pore), Na⁺ channel (narrow pore), pump
b += [rect(203, M0 - 12, 20, M1 - M0 + 24, '#b2f2bb', INK, 2, 8), rect(237, M0 - 12, 20, M1 - M0 + 24, '#b2f2bb', INK, 2, 8),
      rect(331, M0 - 12, 17, M1 - M0 + 24, '#ffd8a8', INK, 2, 7), rect(350, M0 - 12, 17, M1 - M0 + 24, '#ffd8a8', INK, 2, 7),
      rect(450, M0 - 16, 62, M1 - M0 + 32, '#d0bfff', INK, 2.2, 20)]
b += [b_arr(230, 290, 230, 112, b_K, 7, 18), txt(244, 124, 'K⁺', 'start', 16, True, b_K),
      b_arr(349, 112, 349, 290, b_NA, 2, 9), txt(359, 124, 'Na⁺', 'start', 15, True, b_NA),
      b_arr(466, 288, 466, 108, b_NA, 3, 11), txt(458, 124, '3 Na⁺', 'end', 15, True, b_NA),
      b_arr(496, 108, 496, 288, b_K, 3, 11), txt(506, 282, '2 K⁺', 'start', 15, True, b_K)]
b += [txt(230, 82, 'K⁺-Kanal (offen)', 'middle', 14, True), txt(349, 82, 'Na⁺-Kanal', 'middle', 14, True),
      txt(481, 82, 'Na⁺/K⁺-ATPase', 'middle', 14, True), txt(481, 318, 'ATP → ADP + Pᵢ', 'middle', 13)]
# organic anions: large, stay inside
for x, y in [(300, 352), (380, 366), (600, 322)]:
    b.append(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="17" fill="#dee2e6" stroke="{INK}" stroke-width="1.8"/>' + txt(x, y + 5, 'A⁻', 'middle', 14, True, '#495057'))
b += [txt(664, 206, '−70 mV', 'end', 16, True), txt(664, 226, '(innen)', 'end', 13)]
save('b-ionenverteilung', 680, 400, b)

# b-gleichgewichtspotenziale: voltage scale with the equilibrium potentials, rest, threshold and AP peak
A = 250
Y = lambda mv: 480 - (mv + 100) / 230 * 420
b = [line(30, Y(0), 500, Y(0), '#ced4da', 2), b_arr(A, Y(-100), A, 44, INK, 2.2), txt(A, 26, 'Membranpotenzial (mV)', 'middle', 15, True)]
for mv in range(-100, 130, 20):
    b += [line(A - 5, Y(mv), A + 5, Y(mv), INK, 2), txt(A - 10, Y(mv) + 5, ('+' if mv > 0 else '') + str(mv).replace('-', '−'), 'end', 13, mv == 0)]
for mv, t1 in [(-70, 'Ruhepotenzial −70'), (-55, 'Schwelle −55'), (30, 'Spitze AP +30')]:
    b += [line(A - 62, Y(mv), A, Y(mv), b_GRY, 2.5), txt(A - 68, Y(mv) + 5, t1, 'end', 14, True, '#495057')]
b.append(txt(A - 68, Y(-70) + 22, '(Membran jetzt)', 'end', 13))
for mv, sub, val, col in [(-90, 'K', ' −90', b_K), (60, 'Na', ' +60', b_NA), (120, 'Ca', ' ≈ +120', b_CA)]:
    b += [line(A, Y(mv), A + 74, Y(mv), col, 3.5), f'<text x="{A + 80}" y="{Y(mv) + 6}" font-size="15" font-weight="800" fill="{col}">{b_sub("E", sub, val)}</text>']
b += [line(A + 52, Y(-70), A + 74, Y(-70), b_CL, 3.5), f'<text x="{A + 80}" y="{Y(-70) + 6}" font-size="15" font-weight="800" fill="{b_CL}">{b_sub("E", "Cl", " ≈ −70")}</text>']
b += [b_carr((A + 7, Y(-70) - 6), (A + 150, Y(-60)), (A + 150, Y(40)), (A + 30, Y(60) + 5), b_NA, 3),
      b_carr((A + 7, Y(-70) + 5), (A + 44, Y(-72)), (A + 44, Y(-86)), (A + 30, Y(-90) - 5), b_K, 3),
      ring(A, Y(-70), 7, INK, 1, INK)]
b += [f'<text x="{A + 132}" y="{Y(5)}" font-size="14" font-weight="800" fill="{b_NA}">{b_sub("g", "Na", " steigt")}</text>', txt(A + 132, Y(5) + 20, '→ Depolarisation', 'start', 14, True, b_NA),
      f'<text x="{A + 20}" y="506" font-size="14" font-weight="800" fill="{b_K}">{b_sub("g", "K", " steigt → Hyperpolarisation")}</text>']
save('b-gleichgewichtspotenziale', 520, 520, b)

# b-ap-leitfaehigkeit: membrane potential (top) and g_Na, g_K (bottom) during an action potential, refractory periods
X = lambda t: 100 + t * 92
Y = lambda mv: 214 - (mv + 90) / 130 * 170
G = lambda g: 352 - g * 94
b = [txt(30, 30, 'Membranpotenzial (mV)', 'start', 14, True), txt(30, 244, 'Leitfähigkeit (relativ)', 'start', 14, True)]
b += [line(100, 214, 100, 44, INK, 2.2), line(100, 214, X(5), 214, '#ced4da', 1.5), line(100, 352, 100, 252, INK, 2.2), b_arr(100, 352, X(5) + 16, 352, INK, 2.2)]
for mv, t1 in [(30, '+30'), (0, '0'), (-55, '−55'), (-70, '−70'), (-90, '−90')]:
    b += [line(95, Y(mv), 100, Y(mv), INK, 2), txt(90, Y(mv) + 5, t1, 'end', 13)]
for mv, t1 in [(-55, 'Schwelle'), (-70, 'Ruhe')]:
    b += [line(100, Y(mv), X(5), Y(mv), '#adb5bd', 1.4, '5 5'), txt(X(5) + 8, Y(mv) + 5, t1, 'start', 13)]
for t in range(6):
    b += [line(X(t), 352, X(t), 358, INK, 2), txt(X(t), 376, str(t), 'middle', 13)]
b.append(txt(X(2.5), 398, 'Zeit (ms)', 'middle', 14, True))
ap = b_smooth([(0, -70), (0.5, -70), (0.62, -64), (0.75, -40), (0.9, 10), (1.0, 30), (1.12, 18), (1.5, -30), (2.0, -70), (2.5, -80), (3.5, -75), (4.5, -70), (5, -70)])
gna = b_smooth([(0, 0.03), (0.5, 0.03), (0.65, 0.12), (0.78, 0.6), (0.9, 1.0), (1.0, 0.88), (1.25, 0.38), (1.5, 0.12), (1.8, 0.03), (5, 0.03)])
gk = b_smooth([(0, 0.05), (0.9, 0.05), (1.2, 0.28), (1.6, 0.6), (2.0, 0.6), (2.5, 0.38), (3.5, 0.13), (4.5, 0.05), (5, 0.05)])
for x in (0.6, 2.0, 4.5):
    b.append(line(X(x), 44, X(x), 416, '#ced4da', 1.3, '3 4'))
b += [curve([(X(t), Y(v)) for t, v in ap], PUR, 4), curve([(X(t), G(v)) for t, v in gk], b_K, 4), curve([(X(t), G(v)) for t, v in gna], b_NA, 4)]
b += [f'<text x="{X(0.82)}" y="{G(1) + 4}" text-anchor="end" font-size="15" font-weight="800" fill="{b_NA}">{b_sub("g", "Na")}</text>',
      f'<text x="{X(2.1)}" y="{G(0.6) - 8}" font-size="15" font-weight="800" fill="{b_K}">{b_sub("g", "K")}</text>',
      b_arr(X(1.55), G(0.98), X(1.2), G(0.62), b_NA, 1.8, 8), txt(X(1.6), G(0.98) + 5, 'Inaktivierung', 'start', 13, False, b_NA)]
b += [rect(X(0.6), 410, X(2.0) - X(0.6), 26, '#495057', INK, 0, 4), txt((X(0.6) + X(2.0)) / 2, 428, 'absolut refraktär', 'middle', 13, True, '#ffffff'),
      rect(X(2.0), 410, X(4.5) - X(2.0), 26, '#dee2e6', INK, 0, 4), txt((X(2.0) + X(4.5)) / 2, 428, 'relativ refraktär', 'middle', 13, True)]
save('b-ap-leitfaehigkeit', 640, 456, b)

# b-natriumkanal-zustaende: voltage-gated Na⁺ channel closed (activatable), open, inactivated
def b_nachan(cx, act_open, ball_in, M0=110, M1=170):
    """Na⁺ channel as two pillars; activation gate on the outer side, ball-and-chain inactivation gate inside."""
    out = [b_bilayer(cx - 72, cx + 72, M0, M1, gaps=[(cx - 34, cx + 34)]),
           rect(cx - 33, M0 - 12, 22, M1 - M0 + 24, '#ffd8a8', INK, 2, 8), rect(cx + 11, M0 - 12, 22, M1 - M0 + 24, '#ffd8a8', INK, 2, 8)]
    if act_open:
        out.append(line(cx - 12, M0 - 10, cx - 24, M0 - 36, PUR, 6))
    else:
        out.append(line(cx - 12, M0 - 10, cx + 12, M0 - 10, PUR, 6))
    if ball_in:
        out.append(f'<path d="M{cx + 20} {M1 + 12} q-2 14 -12 16 q-8 0 -8 -8" fill="none" stroke="{INK}" stroke-width="2"/>' + ring(cx, M1 + 2, 10, INK, 2, b_RED))
    else:
        out.append(f'<path d="M{cx + 20} {M1 + 12} q2 16 14 18" fill="none" stroke="{INK}" stroke-width="2"/>' + ring(cx + 42, M1 + 32, 10, INK, 2, b_RED))
    return ''.join(out)
C = (122, 345, 568)
b = [b_nachan(C[0], False, False), b_nachan(C[1], True, False), b_nachan(C[2], True, True)]
b += [txt(C[0], 30, 'geschlossen (aktivierbar)', 'middle', 15, True), txt(C[1], 30, 'offen', 'middle', 15, True), txt(C[2], 30, 'inaktiviert', 'middle', 15, True),
      txt(24, 96, 'außen', 'start', 13), txt(24, 196, 'innen', 'start', 13)]
b += [b_arr(C[1], 56, C[1], 206, b_NA, 4, 14), txt(C[1] + 10, 66, 'Na⁺', 'start', 15, True, b_NA)]
b += [txt(C[0], 232, '−70 mV', 'middle', 14), txt(C[1], 232, 'Depolarisation', 'middle', 14), txt(C[2], 232, 'nach ~1 ms', 'middle', 14)]
b += [b_arr(196, 140, 254, 140, INK, 2.5), txt(225, 118, 'Schwelle', 'middle', 13), txt(225, 166, 'erreicht', 'middle', 13),
      b_arr(426, 140, 484, 140, INK, 2.5), txt(455, 118, 'von', 'middle', 13), txt(455, 166, 'selbst', 'middle', 13),
      b_carr((C[2], 244), (C[2], 276), (C[0], 276), (C[0], 246), INK, 2.5), txt(C[1], 292, 'Membran wieder negativ (Refraktärzeit)', 'middle', 14, True)]
b += [lab(C[0] + 4, 100, C[0] + 60, 66, 'Aktivierungstor', 'start'), lab(C[0] + 48, 208, C[0] + 66, 214, 'Inaktivierungstor', 'start')]
save('b-natriumkanal-zustaende', 680, 300, b)

# b-saltatorische-leitung: continuous conduction (unmyelinated) versus saltatory conduction (myelinated, nodes of Ranvier)
b = [txt(20, 76, 'marklos', 'start', 15, True)]
b += [rect(140, 64, 520, 24, '#fff3bf', INK, 2.2, 12)]
for x in range(152, 660, 22):
    b += [rect(x - 3, 58, 6, 8, b_NA, 'none', 0, 2), rect(x - 3, 86, 6, 8, b_NA, 'none', 0, 2)]
    if x + 22 < 660:
        b.append(b_arr(x + 4, 48, x + 18, 48, INK, 1.6, 6))
b.append(txt(400, 120, 'kontinuierlich, etwa 1 m/s', 'middle', 14, True))
NODES = [150, 270, 390, 510, 630]
b.append(txt(20, 220, 'myelinisiert', 'start', 15, True))
for a, c in zip(NODES, NODES[1:]):
    b.append(f'<rect x="{a + 9}" y="186" width="{c - a - 18}" height="52" rx="22" fill="#d0ebff" stroke="{INK}" stroke-width="2"/>')
b.append(rect(140, 200, 520, 24, '#fff3bf', INK, 2.2, 12))
for x in NODES:
    b += [rect(x - 6, 192, 12, 9, b_NA, 'none', 0, 2), rect(x - 6, 223, 12, 9, b_NA, 'none', 0, 2)]
for a, c in zip(NODES, NODES[1:]):
    b.append(b_carr((a + 4, 184), (a + 30, 140), (c - 30, 140), (c - 4, 182), b_NA, 2.5))
b += [lab(590, 234, 600, 274, 'Myelin', 'start'),
      b_arr(424, 212, 478, 212, INK, 1.6, 8, '4 3'), lab(450, 214, 440, 274, 'Strom im Inneren', 'end'),
      lab(270, 236, 250, 274, 'Ranvier-Schnürring', 'end'), txt(400, 310, 'saltatorisch, bis etwa 100 m/s', 'middle', 14, True)]
save('b-saltatorische-leitung', 680, 330, b)

# b-temperatur-ph-optimum: enzyme activity against temperature (optimum 37 °C) and against pH (pepsin, trypsin)
X = lambda T: 70 + T * 3.6
V = lambda a: 250 - a * 190
def b_tact(T):
    """RGT rise (factor 2 per 10 °C) times a denaturation step; the optimum lies at 37 °C, value 1 there."""
    f = lambda t: 2 ** (t / 10) / (1 + math.exp((t - 40.9) / 2.5))
    return f(T) / f(37)
b = [axes(70, 250, X(70), 44, 'Temperatur (°C)', 'Aktivität', 26)]
for T in range(0, 71, 10):
    b += [line(X(T), 250, X(T), 256, INK, 2), txt(X(T), 272, str(T), 'middle', 13)]
b += [line(X(37), 250, X(37), V(1), '#adb5bd', 1.4, '5 5'), curve([(X(T / 4), V(b_tact(T / 4))) for T in range(0, 281)], PUR, 4),
      txt(X(41), V(1) + 4, 'Optimum 37 °C', 'start', 14, True),
      txt(X(3), V(0.78), 'schnellere', 'start', 13), txt(X(3), V(0.78) + 17, 'Teilchen', 'start', 13), txt(X(3), V(0.78) + 34, '(RGT)', 'start', 13),
      txt(X(50) + 4, V(0.6), 'Denaturierung', 'start', 13)]
P = lambda ph: 420 + ph * 20
gauss = lambda ph, m, s: math.exp(-((ph - m) / s) ** 2 / 2)
b += [axes(420, 250, P(12), 44, 'pH', 'Aktivität', 26)]
for ph in range(0, 13, 2):
    b += [line(P(ph), 250, P(ph), 256, INK, 2), txt(P(ph), 272, str(ph), 'middle', 13)]
b += [curve([(P(k / 20), V(gauss(k / 20, 2, 0.95))) for k in range(0, 241)], b_RED, 4), curve([(P(k / 20), V(gauss(k / 20, 8, 1.0))) for k in range(0, 241)], b_CL, 4),
      txt(P(3.1), V(0.85), 'Pepsin', 'start', 14, True, b_RED), txt(P(9.1), V(0.85), 'Trypsin', 'start', 14, True, b_CL)]
save('b-temperatur-ph-optimum', 680, 320, b)

# b-hemmtypen: where the inhibitor binds: competitive (active site), noncompetitive (other site), uncompetitive (ES complex only)
def b_enzyme(cx, cy, skew=0):
    """Enzyme blob with a V-shaped active site on top (apex moved by skew) and a round second site on the right."""
    return (f'<path d="M{cx-80} {cy-18} Q{cx-80} {cy-48} {cx-50} {cy-48} L{cx-18} {cy-48} L{cx+skew} {cy-22} L{cx+18} {cy-48} L{cx+50} {cy-48} '
            f'Q{cx+80} {cy-48} {cx+80} {cy-18} L{cx+80} {cy-12} A12 12 0 0 0 {cx+80} {cy+12} L{cx+80} {cy+18} Q{cx+80} {cy+48} {cx+50} {cy+48} '
            f'L{cx-50} {cy+48} Q{cx-80} {cy+48} {cx-80} {cy+18} Z" fill="#dee2e6" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>' + txt(cx - 30, cy + 22, 'Enzym', 'middle', 13, True, '#495057'))
def b_substrate(x, y, col=b_GRN, round_top=False):
    """Substrate (green) or substrate-like inhibitor: block with a V tip at (x, y)."""
    top = f'L{x+16} {y-40} Q{x} {y-54} {x-16} {y-40}' if round_top else f'L{x+16} {y-46} L{x-16} {y-46}'
    return f'<path d="M{x} {y} L{x+16} {y-24} {top} L{x-16} {y-24} Z" fill="{col}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
C = (125, 365, 605); CY = 160
b = [txt(C[0], 30, 'kompetitiv', 'middle', 16, True), txt(C[1], 30, 'nichtkompetitiv', 'middle', 16, True), txt(C[2], 30, 'unkompetitiv', 'middle', 16, True)]
b += [b_enzyme(C[0], CY), b_substrate(C[0], CY - 24, b_RED, True), b_substrate(C[0] - 62, CY - 70), txt(C[0] - 34, CY - 92, '⇄', 'middle', 20, True),
      lab(C[0] + 12, CY - 33, C[0] + 40, CY - 92, 'aktives Zentrum', 'start')]   # dot on the enzyme's pocket wall
b += [b_enzyme(C[1], CY), b_substrate(C[1], CY - 24), ring(C[1] + 80, CY, 12, INK, 2.2, b_RED), lab(C[1] + 90, CY - 6, C[1] + 66, CY - 70, 'andere Stelle', 'start')]
b += [b_enzyme(C[2], CY), b_substrate(C[2], CY - 24), rect(C[2] + 17, CY - 66, 22, 18, b_RED, INK, 2.2, 5)]
b += [f'<text x="{C[0]}" y="268" text-anchor="middle" font-size="14">{b_sub("K", "m", " steigt,")}<tspan dx="5">{b_sub("V", "max", " bleibt")}</tspan></text>',
      f'<text x="{C[1]}" y="268" text-anchor="middle" font-size="14">{b_sub("V", "max", " sinkt,")}<tspan dx="5">{b_sub("K", "m", " bleibt")}</tspan></text>',
      f'<text x="{C[2]}" y="268" text-anchor="middle" font-size="14">{b_sub("V", "max", " und")}<tspan dx="5">{b_sub("K", "m", " sinken")}</tspan></text>',
      txt(C[0], 244, 'verdrängt das Substrat', 'middle', 13), txt(C[1], 244, 'Enzym stillgelegt', 'middle', 13), txt(C[2], 244, 'bindet nur an den ES-Komplex', 'middle', 13)]
save('b-hemmtypen', 720, 290, b)

# b-allosterie: allosteric enzyme with activator (active site fits) and inhibitor (active site narrowed); sigmoid curves shifted
def b_allo(cx, top, half, col):
    """Enzyme with the active site on top (half width of its mouth: half) and a diamond regulator in the site below."""
    bot = top + 70
    e = (f'<path d="M{cx-64} {top+18} Q{cx-64} {top} {cx-46} {top} L{cx-half} {top} L{cx-10} {top+22} L{cx+10} {top+22} L{cx+half} {top} L{cx+46} {top} '
         f'Q{cx+64} {top} {cx+64} {top+18} L{cx+64} {bot-18} Q{cx+64} {bot} {cx+46} {bot} L{cx+14} {bot} L{cx} {bot-14} L{cx-14} {bot} L{cx-46} {bot} '
         f'Q{cx-64} {bot} {cx-64} {bot-18} Z" fill="#dee2e6" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>')
    d = f'<polygon points="{cx},{bot-14} {cx+14},{bot} {cx},{bot+14} {cx-14},{bot}" fill="{col}" stroke="{INK}" stroke-width="2.2"/>'
    return e + d
def b_sub_trap(cx, y):
    """Substrate: trapezoid that fits an active site of mouth half width 22."""
    return f'<polygon points="{cx-21},{y} {cx+21},{y} {cx+10},{y+21} {cx-10},{y+21}" fill="{b_GRN}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
EX = 200
b = [b_allo(EX, 44, 22, b_GRN), b_sub_trap(EX, 44), b_allo(EX, 204, 15, b_RED), b_sub_trap(EX, 204 - 11.5)]   # narrowed site: substrate only half in
b += [txt(EX + 82, 134, 'Aktivator', 'start', 14, True, b_GRN), txt(EX + 82, 294, 'Hemmstoff', 'start', 14, True, b_RED),
      txt(EX + 82, 64, 'Substrat', 'start', 14, True, b_GRN), txt(EX + 82, 84, 'passt', 'start', 13), txt(EX + 82, 224, 'passt', 'start', 13), txt(EX + 82, 242, 'schlechter', 'start', 13),
      lab(EX - 16, 52, EX - 86, 40, 'aktives', 'end'), txt(EX - 86, 58, 'Zentrum', 'end', 15),
      lab(EX - 10, 120, EX - 86, 140, 'allosterisches', 'end'), txt(EX - 86, 158, 'Zentrum', 'end', 15)]
SX = lambda c: 420 + c * 14.4
SV = lambda v: 262 - v * 200
hill = lambda c, k: c ** 3 / (k ** 3 + c ** 3)
b += [axes(420, 262, SX(15), 50, 'Substratkonzentration', 'Geschwindigkeit', 22), line(420, SV(1), SX(15), SV(1), '#adb5bd', 1.4, '5 5'),
      f'<text x="{SX(15)}" y="{SV(1) - 8}" text-anchor="end" font-size="13" font-weight="800" fill="#495057">{b_sub("V", "max", " gleich")}</text>']
for k, col in [(3, INK), (1.8, b_GRN), (5, b_RED)]:
    b.append(curve([(SX(i / 20), SV(hill(i / 20, k))) for i in range(0, 301)], col, 4))
for k, (t1, col) in enumerate([('mit Aktivator', b_GRN), ('ohne Regler', INK), ('mit Hemmstoff', b_RED)]):
    b += [line(526, SV(0.36) + k * 22, 548, SV(0.36) + k * 22, col, 4), txt(556, SV(0.36) + k * 22 + 5, t1, 'start', 13, True, col)]
save('b-allosterie', 680, 320, b)

# b-phosphorylierung-glykogen: kinase cascade phosphorylates phosphorylase (active) and synthase (inactive); phosphatase reverses
def b_box(x, y, w, h, main, fill, sub=None):
    """Rounded box with a bold line and an optional second line, both 13 px."""
    return (rect(x, y, w, h, fill, INK, 2.2, 12) + txt(x + w / 2, y + h / 2 + (5 if not sub else -4), main, 'middle', 13, True)
            + (txt(x + w / 2, y + h / 2 + 15, sub, 'middle', 13) if sub else ''))
b = []
for x, w, t1, sub in [(12, 174, 'Glukagon / Adrenalin', None), (204, 72, 'cAMP', None), (300, 124, 'Proteinkinase A', None), (448, 232, 'Kinasekaskade', 'u. a. Phosphorylasekinase')]:
    b.append(b_box(x, 18, w, 48, t1, '#fff3bf' if x < 290 else '#ffe8cc', sub))
b += [b_arr(186, 42, 202, 42, INK, 2.2, 9), b_arr(276, 42, 298, 42, INK, 2.2, 9), b_arr(424, 42, 446, 42, INK, 2.2, 9)]
b += [b_box(20, 362, 100, 44, 'Insulin', '#fff3bf'), b_arr(120, 384, 148, 384, INK, 2.2, 9), b_box(150, 362, 190, 44, 'Proteinphosphatase 1', '#e7f5ff')]
R = ((176, 'Glykogenphosphorylase', ('inaktiv', 'aktiv: Glykogenabbau'), ('#e9ecef', '#d3f9d8')),
     (292, 'Glykogensynthase', ('aktiv: Glykogenaufbau', 'inaktiv'), ('#d3f9d8', '#e9ecef')))
for cy, name, (s0, s1), (f0, f1) in R:
    b += [b_box(30, cy - 25, 210, 50, name, f0, s0), b_box(470, cy - 25, 210, 50, name, f1, s1),
          ring(672, cy - 25, 12, INK, 2, '#ffd43b'), txt(672, cy - 20, 'P', 'middle', 13, True),
          b_arr(262, cy - 10, 430, cy - 10, INK, 2.5), b_arr(430, cy + 10, 262, cy + 10, INK, 2.5),
          txt(330, cy - 18, 'Kinase, ATP → ADP', 'middle', 13), txt(370, cy + 28, 'Phosphatase, Pᵢ ab', 'middle', 13)]
KC, PC = '#e8590c', '#1971c2'
# PKA phosphorylates the synthase directly; the cascade (phosphorylase kinase) the phosphorylase; white gap where they cross
b += [f'<polyline points="412,66 412,92 440,92 440,{292 - 40} 420,{292 - 40}" fill="none" stroke="{KC}" stroke-width="2" stroke-dasharray="6 4"/>', b_arr(420, 292 - 40, 420, 292 - 14, KC, 2, 9, '6 4'),
      line(432, 176 - 40, 448, 176 - 40, '#ffffff', 8),
      f'<polyline points="456,66 456,{176 - 40} 420,{176 - 40}" fill="none" stroke="{KC}" stroke-width="2" stroke-dasharray="6 4"/>', b_arr(420, 176 - 40, 420, 176 - 14, KC, 2, 9, '6 4'),
      f'<polyline points="250,362 250,{176 + 40} 280,{176 + 40}" fill="none" stroke="{PC}" stroke-width="2" stroke-dasharray="6 4"/>', b_arr(280, 176 + 40, 280, 176 + 14, PC, 2, 9, '6 4'),
      f'<polyline points="250,{292 + 40} 280,{292 + 40}" fill="none" stroke="{PC}" stroke-width="2" stroke-dasharray="6 4"/>', b_arr(280, 292 + 40, 280, 292 + 14, PC, 2, 9, '6 4')]
save('b-phosphorylierung-glykogen', 700, 420, b)

# Biologie, energy
# ---------------------------------------------------------------- Biology: energy metabolism (BM3-BM7)
# Every figure is drawn inside its own function so that only b_energy_* names reach the module level.
b_energy_RED, b_energy_GRN, b_energy_BLU, b_energy_GRY = '#e03131', '#2f9e44', '#1c7ed6', '#868e96'
b_energy_PUR, b_energy_ORA, b_energy_YEL, b_energy_BRN = '#7048e8', '#e8590c', '#fcc419', '#8d5524'
def b_energy_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Straight arrow in any colour, head at (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(a - .45), y2 - head*math.sin(a - .45)), (x2 - head*math.cos(a + .45), y2 - head*math.sin(a + .45))]
    return line(x1, y1, x2 - 6*math.cos(a), y2 - 6*math.sin(a), col, w, dash) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def b_energy_carr(x1, y1, cx, cy, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Curved arrow (quadratic Bézier through the control point cx, cy), head at (x2, y2)."""
    a = math.atan2(y2 - cy, x2 - cx)
    p = [(x2, y2), (x2 - head*math.cos(a - .45), y2 - head*math.sin(a - .45)), (x2 - head*math.cos(a + .45), y2 - head*math.sin(a + .45))]
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="M{x1} {y1} Q{cx} {cy} {x2 - 6*math.cos(a):.1f} {y2 - 6*math.sin(a):.1f}" fill="none" stroke="{col}" stroke-width="{w}"{d}/>'
            f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def b_energy_box(x, y, w, h, lines, fill='#f3f0ff', stroke=INK, sizes=(15, 13), step=18, cols=None):
    """Rounded box with centred lines: the first bold, the others normal."""
    n = len(lines); y0 = y + h/2 - (n - 1) * step / 2 + 5
    out = rect(x, y, w, h, fill, stroke, 2.2, 10)
    for i, t in enumerate(lines):
        out += txt(x + w/2, y0 + i*step, t, 'middle', sizes[0] if i == 0 else sizes[1], i == 0, (cols or {}).get(i, INK))
    return out
def b_energy_poly(pts, fill, stroke=INK, sw=2.2):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
def b_energy_wave(x1, x2, y, col=INK, w=2.5):
    """Wavy bond between x1 and x2 at height y."""
    n = 4; dx = (x2 - x1) / n
    return f'<path d="M{x1} {y}' + ''.join(f' q{dx/4:.1f} -6 {dx/2:.1f} 0 t{dx/2:.1f} 0' for _ in range(n)) + f'" fill="none" stroke="{col}" stroke-width="{w}"/>'
def b_energy_bracket(x1, x2, y, col=INK):
    return f'<path d="M{x1} {y - 7} V{y} H{x2} V{y - 7}" fill="none" stroke="{col}" stroke-width="2"/>'

# b-atp-aufbau: ATP schematic, adenine + ribose = adenosine, then alpha, beta, gamma phosphate; brackets for adenosine, AMP, ADP, ATP
def b_energy_atp_aufbau():
    b = []
    cy = 110
    # adenine: six-ring fused with a five-ring (purine), NH2 on top
    hx, r = 88, 30
    hexa = [(hx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a))) for a in range(-30, 330, 60)]
    xm = hx + r*math.cos(math.radians(30)); R5 = r / (2*math.sin(math.radians(36))); a5 = r / (2*math.tan(math.radians(36)))
    pent = [(xm + a5 + R5*math.cos(math.radians(a)), cy + R5*math.sin(math.radians(a))) for a in (144, 216, 288, 0, 72)]
    n9 = pent[4]   # lower right vertex of the five-ring: N9 carries the ribose; C6 (top vertex) the NH₂
    b += [b_energy_poly(hexa, '#a5d8ff'), b_energy_poly(pent, '#a5d8ff'), line(hexa[5][0], hexa[5][1], hexa[5][0], hexa[5][1] - 18, INK, 2.2),
          txt(hexa[5][0], hexa[5][1] - 22, 'NH₂', 'middle', 13, True), txt(n9[0] + 2, n9[1] + 18, 'N9', 'middle', 13, True, '#1864ab'), txt(110, 172, 'Adenin', 'middle', 15, True, '#1864ab')]
    # ribose: pentagon with O at the top; C1' upper left (to adenine), C4' upper right (C5' to the phosphates), OH at 2' and 3'
    rx = 226; R = 34
    rib = [(rx + R*math.cos(math.radians(a)), cy + 6 + R*math.sin(math.radians(a))) for a in (-90, -18, 54, 126, 198)]
    b += [line(n9[0], n9[1], rib[4][0], rib[4][1], INK, 2.2), b_energy_poly(rib, '#ffd8a8'), txt(rib[0][0], rib[0][1] + 5, 'O', 'middle', 13, True),
          f'<circle cx="{rib[0][0]}" cy="{rib[0][1]}" r="9" fill="#ffd8a8"/>', txt(rib[0][0], rib[0][1] + 5, 'O', 'middle', 13, True),
          txt(rx, cy + 14, 'Ribose', 'middle', 13, True, '#d9480f'),
          line(rib[3][0], rib[3][1], rib[3][0] - 6, rib[3][1] + 18, INK, 2), txt(rib[3][0] - 10, rib[3][1] + 34, 'OH', 'middle', 13),
          line(rib[2][0], rib[2][1], rib[2][0] + 6, rib[2][1] + 18, INK, 2), txt(rib[2][0] + 10, rib[2][1] + 34, 'OH', 'middle', 13)]
    # phosphates
    PX = [330, 396, 462]; py = 96; pr = 21
    c4 = rib[1]
    b += [f'<path d="M{c4[0]:.1f} {c4[1]:.1f} L{c4[0] + 20:.1f} {py} H{PX[0] - pr}" fill="none" stroke="{INK}" stroke-width="2.5"/>',
          b_energy_wave(PX[0] + pr, PX[1] - pr, py), b_energy_wave(PX[1] + pr, PX[2] - pr, py)]
    for x, g in zip(PX, 'αβγ'):
        b += [ring(x, py, pr, INK, 2.2, '#ffe066'), txt(x, py + 6, 'P', 'middle', 16, True), txt(x, py + 40, g, 'middle', 15, True)]
    b += [txt(x + 19, py - 15, '−', 'middle', 18, True, b_energy_RED) for x in PX] + [txt(PX[2] + 23, py + 20, '−', 'middle', 18, True, b_energy_RED)]
    # bond labels with leader lines
    b += [txt(250, 34, 'Esterbindung', 'middle', 13, True), line(258, 40, 285, py - 2, INK, 1.4),
          txt(396, 34, 'Anhydridbindungen', 'middle', 13, True), line(380, 40, 363, py - 6, INK, 1.4), line(412, 40, 429, py - 6, INK, 1.4)]
    # hydrolysis of the gamma phosphate
    b += [b_energy_arr(PX[2] + 18, py - 14, 494, 66, b_energy_GRY, 2.5), txt(500, 40, '+ H₂O →', 'start', 13, True, '#495057'), txt(500, 58, 'ADP + Pᵢ', 'start', 13, True, '#495057'),
          txt(500, 78, 'ΔG°′ ≈ −30 kJ/mol', 'start', 13, False, '#495057')]
    # brackets: adenosine, AMP, ADP, ATP
    x0 = 62
    for i, (x2, name) in enumerate([(262, 'Adenosin'), (PX[0] + pr + 4, 'AMP'), (PX[1] + pr + 4, 'ADP'), (PX[2] + pr + 4, 'ATP')]):
        y = 206 + 24 * i
        b += [b_energy_bracket(x0, x2, y), txt(x2 + 10, y + 5, name, 'start', 14, True)]
    save('b-atp-aufbau', 640, 310, b)
b_energy_atp_aufbau()

# b-atp-zyklus: ATP cycle, catabolism builds ATP from ADP + Pi, work in the cell splits it; storage in glycogen and fat, not in ATP
def b_energy_atp_zyklus():
    b = [b_energy_box(270, 34, 110, 44, ['ATP'], '#b2f2bb', sizes=(18, 13)),
         b_energy_box(255, 276, 140, 44, ['ADP + Pᵢ'], '#dee2e6', sizes=(17, 13)),
         b_energy_carr(286, 274, 172, 176, 282, 82, b_energy_GRN, 6, 16), b_energy_carr(364, 82, 478, 176, 368, 274, b_energy_RED, 6, 16),
         txt(250, 134, 'Aufbau', 'start', 15, True, b_energy_GRN), txt(400, 134, 'Spaltung', 'end', 15, True, b_energy_RED),
         txt(325, 172, 'rund 1000 Runden', 'middle', 13), txt(325, 190, 'pro Molekül', 'middle', 13), txt(325, 208, 'und Tag', 'middle', 13)]
    # inputs: nutrients (with storage) and creatine phosphate
    b += [b_energy_box(14, 128, 160, 92, ['Nährstoffe abbauen', '(Glucose, Fett)', 'Glykolyse, Citratzyklus,', 'Atmungskette'], '#ffe3e3', b_energy_RED, (14, 13), 18),
          b_energy_arr(176, 174, 222, 174, INK, 2.5),
          b_energy_box(14, 290, 160, 44, ['Speicher:', 'Glykogen, Fett'], '#fff3bf', sizes=(13, 13), step=17), line(94, 222, 94, 288, INK, 2, '6 4'),
          b_energy_box(14, 50, 140, 36, ['Kreatinphosphat'], '#f8f9fa', sizes=(13, 13)), b_energy_arr(156, 72, 230, 110, INK, 2)]
    # outputs: work in the cell
    ys = [110, 176, 242]
    for y, name in zip(ys, ['Muskelarbeit', 'Ionenpumpen', 'Synthesen']):
        b.append(b_energy_arr(424, 176, 472, y, INK, 2))
    ic = 492
    b += [line(ic - 12, 110, ic + 12, 110, INK, 3), rect(ic - 16, 100, 6, 20, '#495057', INK, 1, 2), rect(ic + 10, 100, 6, 20, '#495057', INK, 1, 2),    # dumbbell
          rect(ic - 16, 160, 32, 32, '#d0bfff', INK, 2, 8), b_energy_arr(ic, 190, ic, 160, INK, 2, 8),                                                # pump
          ''.join(ring(ic - 12 + 12 * k, 242, 6, INK, 1.8, '#ffd8a8') for k in range(3))]                                                            # beads
    b += [txt(516, y + 5, n, 'start', 14, True) for y, n in zip(ys, ['Muskelarbeit', 'Ionenpumpen', 'Synthesen'])]
    save('b-atp-zyklus', 640, 350, b)
b_energy_atp_zyklus()

# b-nad-pendel: NAD+ shuttles electrons: reduced in catabolism, reoxidised in the respiratory chain or by lactate formation (LDH)
def b_energy_nad_pendel():
    b = [b_energy_box(16, 60, 180, 104, ['Abbauweg', 'Substrat-H₂ → Substrat', 'Oxidation'], '#ffe8cc', b_energy_ORA, (16, 13), 24),
         b_energy_box(444, 60, 180, 104, ['Atmungskette', 'O₂ → H₂O', 'Reduktion'], '#d0ebff', b_energy_BLU, (16, 13), 24)]
    # upper arrow: NADH + H+ carries 2 e- to the right; lower arrow: NAD+ comes back
    b += [b_energy_carr(198, 84, 320, 0, 442, 84, '#1864ab', 5, 14), txt(320, 28, 'NADH + H⁺', 'middle', 16, True, '#1864ab'),
          dots([(306, 60), (322, 60)], 6, b_energy_YEL), txt(336, 66, '2 e⁻', 'start', 15, True),
          b_energy_carr(442, 144, 320, 236, 198, 144, '#74c0fc', 5, 14), txt(320, 216, 'NAD⁺', 'middle', 16, True, '#339af0')]
    # alternative without O2: LDH, inside the loop
    b += [b_energy_box(232, 98, 176, 52, ['ohne O₂ (LDH):', 'Pyruvat → Lactat'], '#e9ecef', b_energy_GRY, (13, 13), 18),
          b_energy_arr(250, 58, 262, 96, '#495057', 2, 8, '5 4'), b_energy_arr(388, 152, 390, 182, '#495057', 2, 8, '5 4'),
          txt(320, 270, 'NAD⁺ wird nicht verbraucht, der Vorrat ist klein:', 'middle', 13),
          txt(320, 290, 'NADH muss ständig wieder zu NAD⁺ werden.', 'middle', 13)]
    save('b-nad-pendel', 640, 310, b)
b_energy_nad_pendel()

# b-cori-zyklus: muscle makes lactate from glucose (+2 ATP), the liver makes glucose from 2 lactate (-4 ATP, -2 GTP), blood in between
def b_energy_cori():
    b = [rect(214, 30, 212, 268, '#fff0f0', 'none', 0, 0), txt(320, 56, 'Blut', 'middle', 16, True, '#c92a2a'),
         rect(16, 30, 200, 268, '#ffe3e3', b_energy_RED, 3, 16), txt(116, 58, 'Muskel', 'middle', 17, True, '#c92a2a'),
         rect(424, 30, 200, 268, '#f3e3d3', b_energy_BRN, 3, 16), txt(524, 58, 'Leber', 'middle', 17, True, b_energy_BRN)]
    # muscle: glucose (bottom) -> 2 lactate (top)
    b += [txt(34, 115, '2 Lactat', 'start', 15, True), txt(34, 245, 'Glucose', 'start', 15, True), b_energy_arr(60, 222, 60, 128, INK, 3),
          txt(78, 170, 'Glykolyse', 'start', 14, True), rect(78, 182, 64, 24, '#d3f9d8', b_energy_GRN, 2, 8), txt(110, 199, '+2 ATP', 'middle', 13, True, b_energy_GRN)]
    # liver: 2 lactate (top) -> glucose (bottom)
    b += [txt(444, 115, '2 Lactat', 'start', 15, True), txt(444, 245, 'Glucose', 'start', 15, True), b_energy_arr(470, 128, 470, 222, INK, 3),
          txt(486, 170, 'Gluconeogenese', 'start', 14, True), rect(486, 182, 124, 24, '#ffe3e3', b_energy_RED, 2, 8),
          txt(548, 199, '−4 ATP, −2 GTP', 'middle', 13, True, b_energy_RED)]
    # transport in the blood
    b += [b_energy_arr(112, 110, 438, 110, INK, 3), txt(320, 100, 'Lactat', 'middle', 15, True),
          b_energy_arr(438, 240, 112, 240, INK, 3), txt(320, 230, 'Glucose', 'middle', 15, True),
          txt(320, 322, 'pro Runde kostet der Zyklus den Körper netto 4 ATP-Äquivalente', 'middle', 13)]
    save('b-cori-zyklus', 640, 340, b)
b_energy_cori()

# b-glykolyse-schritte: the ten steps of glycolysis, investment phase (-2 ATP), payoff phase twice (+4 ATP, +2 NADH)
def b_energy_glykolyse():
    cx = 220
    b = [rect(14, 58, 612, 214, '#fff5f5', 'none', 0, 12), rect(14, 330, 612, 388, '#ebfbee', 'none', 0, 12),
         txt(530, 150, 'Investitionsphase', 'middle', 15, True, b_energy_RED), txt(530, 172, '−2 ATP', 'middle', 15, True, b_energy_RED),
         txt(530, 466, 'Ertragsphase,', 'middle', 15, True, b_energy_GRN), txt(530, 488, 'läuft 2 ×', 'middle', 15, True, b_energy_GRN),
         txt(530, 514, '+4 ATP, +2 NADH', 'middle', 14, False, b_energy_GRN), txt(24, 34, 'im Zytosol', 'start', 14, True, '#495057')]
    def side(y1, y2, top, bot, col):
        """Side reaction on the right of a main arrow: top species in, bottom species out."""
        return b_energy_carr(cx + 70, y1 + 4, cx + 22, (y1 + y2) / 2, cx + 70, y2 - 6, col, 2, 8) + txt(cx + 76, y1 + 9, top, 'start', 13, True, col) + txt(cx + 76, y2 + 2, bot, 'start', 13, True, col)
    def step(y1, y2, n, enzyme=None, irrev=False):
        out = b_energy_arr(cx, y1, cx, y2, INK, 5 if irrev else 2.5, 16 if irrev else 10)
        out += ''.join(badge(cx - 22 - 26 * (len(n) - 1 - k), (y1 + y2) / 2, m) for k, m in enumerate(n))
        if enzyme: out += txt(cx - 40 - 26 * (len(n) - 1), (y1 + y2) / 2 + 5, enzyme, 'end', 13)
        return out
    names = [(40, 'Glucose (6 C)'), (110, 'Glucose-6-phosphat'), (176, 'Fructose-6-phosphat'), (248, 'Fructose-1,6-bisphosphat (6 C)'),
             (318, '2 Glycerinaldehyd-3-phosphat (je 3 C)'), (390, '1,3-Bisphosphoglycerat'), (462, '3-Phosphoglycerat'), (534, '2-Phosphoglycerat'),
             (606, 'Phosphoenolpyruvat'), (682, '2 Pyruvat (je 3 C)')]
    b += [txt(cx, y, t, 'middle', 15, True) for i, (y, t) in enumerate(names)]
    b += [step(48, 94, ['1'], 'Hexokinase', True), side(56, 88, 'ATP', 'ADP', b_energy_RED),
          step(118, 160, ['2']),
          step(184, 232, ['3'], 'PFK (Schlüsselenzym)', True), side(192, 226, 'ATP', 'ADP', b_energy_RED)]
    # steps 4 and 5: cleavage into two triose phosphates
    b += [b_energy_arr(cx, 256, cx - 30, 300, INK, 2.5), b_energy_arr(cx, 256, cx + 30, 300, INK, 2.5),
          badge(cx - 76, 280, '4'), badge(cx - 50, 280, '5'), txt(cx + 48, 284, 'Aldolase, Isomerase', 'start', 13)]
    b += [step(326, 374, ['6'], 'GAPDH'), side(332, 368, 'NAD⁺ + Pᵢ', 'NADH + H⁺', b_energy_BLU),
          step(398, 446, ['7']), side(404, 438, 'ADP', 'ATP', b_energy_GRN),
          step(470, 518, ['8'], 'Phosphoglyceratmutase'),
          step(542, 590, ['9'], 'Enolase'), txt(cx + 22, 571, '⊣ Fluorid hemmt', 'start', 13, True, b_energy_RED),
          step(614, 666, ['10'], None, True), txt(cx - 66, 645, 'Pyruvatkinase', 'end', 13), side(622, 658, 'ADP', 'ATP', b_energy_GRN)]
    # legend and summary
    b += [b_energy_arr(440, 30, 486, 30, INK, 5, 16), txt(494, 35, 'nicht umkehrbar', 'start', 13),
          b_energy_box(60, 732, 520, 44, ['netto: 2 ATP, 2 NADH, 2 Pyruvat, kein CO₂'], '#fff3bf', sizes=(15, 13))]
    save('b-glykolyse-schritte', 640, 792, b)
b_energy_glykolyse()

# b-pyruvat-wege: pyruvate at the fork: with O2 to acetyl-CoA in the matrix (CO2, NADH), without O2 to lactate (human) or ethanol + CO2 (yeast)
def b_energy_pyruvat():
    b = [rect(412, 14, 294, 352, '#fff4e6', 'none', 0, 14), line(404, 14, 404, 366, '#495057', 3), line(412, 14, 412, 366, '#495057', 3),
         txt(20, 34, 'Zytosol', 'start', 15, True, '#495057'), txt(698, 354, 'Mitochondrium (Matrix)', 'end', 15, True, b_energy_ORA),
         ring(200, 96, 50, INK, 2.5, '#fff3bf'), txt(200, 92, 'Pyruvat', 'middle', 15, True), txt(200, 112, '(3 C)', 'middle', 13)]
    # (1) with O2 into the matrix: PDH, CO2 and NADH
    b += [b_energy_arr(252, 96, 520, 96, INK, 3), txt(320, 86, 'mit O₂', 'middle', 14, True),
          b_energy_carr(456, 96, 460, 60, 488, 44, b_energy_GRY, 2, 8), txt(494, 48, 'CO₂', 'start', 14, True, '#495057'),
          b_energy_carr(432, 106, 434, 132, 460, 138, b_energy_BLU, 2, 8), txt(466, 143, 'NAD⁺ → NADH', 'start', 13, True, b_energy_BLU),
          b_energy_box(524, 72, 170, 48, ['Acetyl-CoA', '(2 C)'], '#fff3bf', sizes=(15, 13), step=18),
          b_energy_arr(609, 122, 609, 196, INK, 2.5), txt(609, 218, 'Citratzyklus', 'middle', 14, True)]
    # (2) without O2, human: lactate; (3) without O2, yeast: ethanol + CO2
    b += [b_energy_arr(172, 138, 96, 268, INK, 3), txt(134, 162, 'O₂-Mangel oder', 'end', 13, True), txt(128, 180, 'hoher Bedarf,', 'end', 13, True), txt(122, 198, 'Mensch', 'end', 13, True),
          txt(112, 226, 'NADH → NAD⁺', 'end', 13, True, b_energy_BLU),
          b_energy_box(20, 270, 150, 48, ['Lactat', '(3 C)'], '#ffe3e3', sizes=(15, 13), step=18),
          b_energy_arr(228, 138, 304, 268, INK, 3), txt(270, 166, 'ohne O₂, Hefe', 'start', 14, True),
          b_energy_carr(258, 190, 300, 180, 330, 192, b_energy_GRY, 2, 8), txt(334, 198, 'CO₂', 'start', 14, True, '#495057'),
          txt(300, 250, 'NADH → NAD⁺', 'start', 13, True, b_energy_BLU),
          b_energy_box(234, 270, 150, 48, ['Ethanol', '(2 C)'], '#e7f5ff', sizes=(15, 13), step=18),
          txt(202, 348, 'beide: kein ATP, aber NAD⁺ zurück', 'middle', 13)]
    save('b-pyruvat-wege', 720, 380, b)
b_energy_pyruvat()

# b-citratzyklus: citric acid cycle, eight intermediates with C numbers clockwise; CO2, NADH, GTP, FADH2 outside, acetyl-CoA and H2O in
def b_energy_citrat():
    cx, cy, R = 320, 338, 200
    pos = lambda a, r=R: (cx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a)))
    b = [ring(cx, cy, R, '#adb5bd', 4)]
    # clockwise direction: arrow heads on the ring between the boxes
    for a in [-67.5 + 45 * k for k in range(8)]:
        x1, y1 = pos(a - 4); x2, y2 = pos(a + 4)
        b.append(b_energy_arr(x1, y1, x2, y2, '#868e96', 4, 14))
    names = [('Citrat', 6), ('Isocitrat', 6), ('α-Ketoglutarat', 5), ('Succinyl-CoA', 4), ('Succinat', 4), ('Fumarat', 4), ('Malat', 4), ('Oxalacetat', 4)]
    for k, (n, c) in enumerate(names):
        x, y = pos(-90 + 45 * k)
        b.append(b_energy_box(x - 62, y - 25, 124, 50, [n, f'{c} C'], '#f3f0ff' if c == 4 else '#e5dbff' if c == 6 else '#d0bfff', sizes=(14, 13), step=18))
    def out(a, items, inward=False):
        """Side arrows on the outer edge at angle a; items = [(text, colour)]."""
        x0, y0 = pos(a, R + 6); x1, y1 = pos(a, R + 46)
        o = b_energy_arr(x1, y1, x0, y0, items[0][1], 2.5, 9) if inward else b_energy_arr(x0, y0, x1, y1, items[0][1], 2.5, 9)
        tx, ty = pos(a, R + 54)
        anchor = 'start' if math.cos(math.radians(a)) > .3 else 'end' if math.cos(math.radians(a)) < -.3 else 'middle'
        dy = 14 if math.sin(math.radians(a)) > .3 else 0
        for i, (t, col) in enumerate(items):
            o += txt(tx, ty + dy + i * 18 - (len(items) - 1) * 9 + 5, t, anchor, 14, True, col)
        return o
    b += [out(-22.5, [('CO₂', '#495057'), ('NADH', b_energy_BLU)]), out(22.5, [('CO₂', '#495057'), ('NADH', b_energy_BLU)]),
          out(67.5, [('GTP', b_energy_GRN)]), out(112.5, [('FADH₂', b_energy_PUR), ('Komplex II', b_energy_PUR)]),
          out(157.5, [('H₂O', '#0b7285')], True), out(202.5, [('NADH', b_energy_BLU)])]
    # acetyl-CoA enters between oxaloacetate and citrate
    ex, ey = pos(-112.5, R + 4)
    b += [b_energy_carr(120, 52, ex - 30, 52, ex, ey, INK, 3, 12), txt(20, 40, 'Acetyl-CoA (2 C)', 'start', 15, True)]
    b += [txt(cx, cy - 46, 'Mitochondrienmatrix', 'middle', 15, True, b_energy_ORA), txt(cx, cy - 8, 'pro Runde:', 'middle', 14, True),
          txt(cx, cy + 14, '2 CO₂, 3 NADH,', 'middle', 14), txt(cx, cy + 34, '1 FADH₂, 1 GTP', 'middle', 14)]
    save('b-citratzyklus', 640, 640, b)
b_energy_citrat()

# b-beta-oxidation: palmitate activated in the cytosol, carried into the matrix, 7 rounds of four steps, 7 FADH2, 7 NADH, 8 acetyl-CoA
def b_energy_beta():
    b = [b_energy_box(16, 20, 150, 44, ['Fettsäure (16 C)'], '#fff3bf', sizes=(14, 13)),
         b_energy_arr(168, 42, 336, 42, INK, 2.5), txt(252, 30, 'Aktivierung im Zytosol:', 'middle', 13), txt(252, 62, 'ATP → AMP + PPᵢ', 'middle', 13, True, b_energy_RED), txt(252, 80, '(2 ATP-Äquivalente)', 'middle', 13, False, b_energy_RED),
         b_energy_box(340, 20, 150, 44, ['Acyl-CoA (16 C)'], '#ffe8cc', sizes=(14, 13)),
         rect(0, 94, 640, 14, '#e9ecef', 'none', 0, 0), line(0, 94, 640, 94, '#495057', 2.5), line(0, 108, 640, 108, '#495057', 2.5),
         txt(16, 88, 'Zytosol', 'start', 13, True, '#495057'), txt(16, 128, 'Matrix', 'start', 13, True, b_energy_ORA),
         b_energy_arr(415, 66, 415, 138, INK, 3), txt(424, 128, 'Carnitin, in die Matrix', 'start', 13, True)]
    steps = [('FAD → FADH₂', b_energy_PUR), ('+ H₂O', '#0b7285'), ('NAD⁺ → NADH', b_energy_BLU), ('+ CoA', INK)]
    rows = [(140, '16 C → 14 C', 1), (222, '14 C → 12 C', 1), (318, '4 C → 2 Acetyl-CoA', 2)]
    for i, (y, lab_, n_out) in enumerate(rows):
        x0 = 16 + 22 * i
        b += [rect(x0, y, 440 - 22 * i, 64, '#f8f9fa', INK, 1.8, 10), txt(x0 + 12, y + 24, f'Runde {"1" if i == 0 else "2" if i == 1 else "7"}: {lab_}', 'start', 14, True)]
        x = x0 + 12
        for k, (t, col) in enumerate(steps):
            b.append(txt(x, y + 50, t, 'start', 13, True, col))
            x += {0: 116, 1: 64, 2: 124, 3: 0}[k]
            if k < 3: b.append(txt(x - 9, y + 50, '›', 'middle', 15, True, '#868e96'))
        ax = 456
        b += [b_energy_arr(ax, y + 32, 480, y + 32, b_energy_ORA, 2.5), txt(486, y + 37, ('2 × ' if n_out == 2 else '') + 'Acetyl-CoA', 'start', 13, True, b_energy_ORA),
              txt(486, y + 55, '(je 2 C)' if n_out == 2 else '(2 C)', 'start', 13, False, b_energy_ORA)]
        if i < 2: b.append(b_energy_arr(x0 + 30, y + 64, x0 + 52, y + 78 + (18 if i == 1 else 0), INK, 2.5))
    b += [txt(110, 308, '…  Runden 3 bis 6  …', 'start', 14, True, '#868e96')]
    b += [b_energy_box(480, 400, 150, 92, ['7 Runden:', '7 FADH₂, 7 NADH', '8 Acetyl-CoA', '→ Citratzyklus'], '#fff3bf', sizes=(14, 13), step=19),
          txt(16, 424, 'Jede Runde kürzt die Kette um 2 C:', 'start', 13), txt(16, 444, 'Oxidation (FAD), Wasseranlagerung,', 'start', 13),
          txt(16, 464, 'Oxidation (NAD⁺), Spaltung mit CoA.', 'start', 13)]
    save('b-beta-oxidation', 640, 510, b)
b_energy_beta()

# b-atmungskette: complexes I-IV, Q, cytochrome c and ATP synthase in the inner membrane; electrons (yellow) to O2, H+ pumped up (4, 0, 4, 2), back through the synthase
def b_energy_atmungskette():
    W, top, bot = 700, 166, 238
    EY = '#f59f00'
    b = [rect(0, top, W, bot - top, '#fff9db', 'none', 0, 0)]
    for x in range(8, W, 16):
        b += [line(x - 2, top + 8, x - 2, 196, '#adb5bd', 1.5), line(x + 2, top + 8, x + 2, 196, '#adb5bd', 1.5), line(x - 2, 208, x - 2, bot - 8, '#adb5bd', 1.5), line(x + 2, 208, x + 2, bot - 8, '#adb5bd', 1.5),
              ring(x, top + 4, 6, 'none', 0, '#ffd43b'), ring(x, bot - 4, 6, 'none', 0, '#ffd43b')]
    b += [txt(12, 28, 'Intermembranraum (viele H⁺)', 'start', 15, True), txt(12, 388, 'Matrix (wenige H⁺)', 'start', 15, True),
          txt(12, 270, 'innere', 'start', 13, True), txt(12, 288, 'Membran', 'start', 13, True),
          txt(688, 28, 'H⁺-Zahlen: pro Elektronenpaar', 'end', 13, False, b_energy_RED)]
    # proteins (drawn 40 px further left through the group)
    b += ['<g transform="translate(-40 0)">', rect(110, 140, 80, 128, '#d0bfff', INK, 2.5, 18), rect(228, 198, 50, 64, '#eebefa', INK, 2.5, 14),
          b_energy_poly(on_ring(314, 202, 16, 6, 0), '#ffa94d', INK, 2), rect(354, 146, 70, 116, '#a5d8ff', INK, 2.5, 18),
          rect(508, 146, 70, 116, '#96f2d7', INK, 2.5, 18), ring(466, 136, 23, INK, 2.2, '#ffc9c9'),
          rect(642, 166, 56, 72, '#ffd8a8', INK, 2.5, 12), rect(665, 238, 10, 40, '#ffd8a8', INK, 2, 3), ring(670, 306, 32, INK, 2.5, '#ffc078')]
    b += [txt(150, 256, 'I', 'middle', 18, True), txt(253, 256, 'II', 'middle', 16, True), txt(314, 207, 'Q', 'middle', 14, True),
          txt(389, 256, 'III', 'middle', 18, True), txt(543, 256, 'IV', 'middle', 18, True), txt(466, 141, 'Cyt c', 'middle', 13, True)]
    # electron path (yellow)
    def epath(pts, head=True):
        o = curve(pts, EY, 4.5)
        if head: o += b_energy_arr(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], EY, 4.5, 12)
        return o
    b += [epath([(140, 292), (140, 186), (290, 186), (300, 194)]), epath([(253, 286), (253, 222), (298, 210)]),
          epath([(330, 202), (372, 202), (443, 146)]), epath([(488, 146), (526, 200), (526, 282)])]
    b += [txt(140, 308, 'NADH → NAD⁺', 'middle', 13, True), txt(253, 302, 'FADH₂ → FAD', 'middle', 13, True), txt(270, 322, '(Succinat → Fumarat)', 'middle', 13),
          txt(526, 302, '½ O₂ + 2 H⁺ → H₂O', 'middle', 13, True)]
    # protons
    for x, n in [(170, '4 H⁺'), (408, '4 H⁺'), (562, '2 H⁺')]:
        b += [b_energy_arr(x, 284, x, 108, b_energy_RED, 3, 12), txt(x, 98, n, 'middle', 15, True, b_energy_RED)]
    b += [txt(253, 98, '0', 'middle', 15, True, b_energy_GRY),
          b_energy_arr(670, 106, 670, 250, b_energy_GRN, 4, 14), txt(670, 98, 'H⁺', 'middle', 15, True, b_energy_GRN),
          txt(670, 360, 'ADP + Pᵢ → ATP', 'middle', 13, True, b_energy_GRN), txt(670, 380, 'ATP-Synthase', 'middle', 13, True),
          b_energy_arr(610, 128, 610, 270, b_energy_GRY, 2.5, 10, '6 4'), txt(610, 120, 'Entkoppler', 'middle', 13, False, '#495057')]
    # inhibitors
    for x, n in [(150, 'Rotenon'), (389, 'Antimycin'), (543, 'Cyanid, CO'), (670, 'Oligomycin')]:
        b.append(txt(x, 62, '✕ ' + n, 'middle', 13, True, '#868e96'))
    b.append('</g>')
    save('b-atmungskette', W, 400, b)
b_energy_atmungskette()

# b-sauerstoffelektrode: O2 in the chamber over time: slow, fast with ADP, slow when ADP is used up and with oligomycin, very fast with uncoupler, flat with cyanide
def b_energy_o2():
    X = lambda t: 90 + t * 50; Y = lambda p: 320 - p * 2.3
    pts = [(0, 100), (2, 95), (3.5, 75), (5, 72), (6.5, 69), (8, 35), (10, 35)]
    b = [axes(90, 320, 590, 70, 'Zeit in min', 'O₂ in der Lösung in %', 50)]
    for p in range(0, 101, 25):
        b += [line(90, Y(p), 590, Y(p), '#e9ecef', 1), txt(82, Y(p) + 5, str(p), 'end', 13)]
    for t in range(0, 11, 2):
        b += [line(X(t), 320, X(t), 326, INK, 2), txt(X(t), 344, str(t), 'middle', 13)]
    events = [(2, 'ADP', 0), (5, 'ADP + Oligomycin', 1), (6.5, 'Entkoppler', 0), (8, 'Cyanid', 1)]
    for t, n, row in events:
        b += [line(X(t), 50 + 20 * row, X(t), 320, '#adb5bd', 1.5, '5 4'), txt(X(t), 42 + 20 * row, n, 'middle', 13, True)]
    b += [txt(100, 150, 'Start:', 'start', 13, True), txt(100, 168, 'Mitochondrien', 'start', 13, True), txt(100, 186, '+ Substrat', 'start', 13, True),
          b_energy_arr(110, 136, 94, 104, INK, 2, 8),
          curve([(X(t), Y(p)) for t, p in pts], b_energy_BLU, 4)]
    # white patches interrupt the dashed event lines behind the labels they would cross
    b += [rect(X(4.25) - 58, Y(73.5) + 27, 116, 18, '#ffffff', 'none', 0, 3), rect(X(7.25) + 8, Y(52) - 10, 92, 18, '#ffffff', 'none', 0, 3)]
    b += [txt(X(1), Y(97.5) - 12, 'langsam', 'middle', 13, False, '#495057'), txt(X(2.75) + 10, Y(85) + 4, 'schnell', 'start', 13, True, b_energy_BLU),
          txt(X(4.25), Y(73.5) + 22, 'langsam', 'middle', 13, False, '#495057'), txt(X(4.25), Y(73.5) + 40, '(ADP verbraucht)', 'middle', 13, False, '#495057'),
          txt(X(5.75), Y(70.5) - 12, 'langsam', 'middle', 13, False, '#495057'), txt(X(7.25) + 12, Y(52) + 4, 'sehr schnell', 'start', 13, True, b_energy_BLU),
          txt(X(9) + 12, Y(35) - 12, 'Verbrauch = 0', 'middle', 13, True, '#495057')]
    save('b-sauerstoffelektrode', 640, 380, b)
b_energy_o2()

# Biologie, gen
# ---------------------------------------------------------------- Biology: genetics (BG1-BG4)
b_gen_A_COL, b_gen_a_COL = '#3b6ea5', '#f08c00'          # allele A / B blue, allele a / b orange (chromosomes, HW square)
b_gen_BG = {'A': '#a5d8ff', 'B': '#b2f2bb', 'AB': '#d0bfff', '0': '#dee2e6'}   # blood groups, same in both blood group figures
def b_gen_brace(x1, y1, x2, y2, d=10):
    """Curly brace from (x1, y1) to (x2, y2), horizontal or vertical, its tip pointing d px to the left of the direction."""
    if y1 == y2:
        m, y = (x1 + x2) / 2, y1
        return (f'<path d="M{x1} {y+d} Q{x1} {y} {x1+d} {y} L{m-d} {y} Q{m} {y} {m} {y-d} Q{m} {y} {m+d} {y} L{x2-d} {y} Q{x2} {y} {x2} {y+d}" '
                f'fill="none" stroke="{INK}" stroke-width="2"/>')
    m, x = (y1 + y2) / 2, x1
    return (f'<path d="M{x+d} {y1} Q{x} {y1} {x} {y1+d} L{x} {m-d} Q{x} {m} {x-d} {m} Q{x} {m} {x} {m+d} L{x} {y2-d} Q{x} {y2} {x+d} {y2}" '
            f'fill="none" stroke="{INK}" stroke-width="2"/>')
def b_gen_rot(x, y, text, size=14, bold=False):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}"{" font-weight=\"800\"" if bold else ""} transform="rotate(-90 {x} {y})">{text}</text>'
def b_gen_legend(y, x0):
    """Pedigree legend in one row: square man, circle woman, filled affected, open healthy (as in stammbaum.svg)."""
    def sm(x, mann, typ): return f'<g transform="translate({x} {y}) scale(.6) translate({-x} {-y})">{person(x, y, mann, typ)}</g>'
    return (sm(x0, True, 'gesund') + txt(x0 + 20, y + 5, 'Mann', 'start', 14) + sm(x0 + 110, False, 'gesund') + txt(x0 + 130, y + 5, 'Frau', 'start', 14)
            + sm(x0 + 220, True, 'krank') + sm(x0 + 250, False, 'krank') + txt(x0 + 270, y + 5, 'betroffen', 'start', 14)
            + txt(x0 + 370, y + 5, 'leer: gesund', 'start', 14))

# b-dihybrid-kreuzung: Punnett square AaBb x AaBb, 16 cells coloured by phenotype 9 : 3 : 3 : 1
b_gen_gam = ['AB', 'Ab', 'aB', 'ab']
b_gen_pheno = {(True, True): '#c6d9ec', (True, False): '#fdd9b5', (False, True): '#cfe8c9', (False, False): '#dee2e6'}
b = [txt(320, 34, 'AaBb × AaBb', size=18, bold=True), txt(384, 64, 'Eizellen', size=14), b_gen_rot(72, 270, 'Spermien')]
for i, g in enumerate(b_gen_gam):
    b += [box(168 + i * 108, 76, 108, 38, g, '#f1f3f5', 17), box(92, 122 + i * 74, 70, 74, g, '#f1f3f5', 17)]
for r, gr in enumerate(b_gen_gam):
    for c, gc in enumerate(b_gen_gam):
        ga, gb = ''.join(sorted(gr[0] + gc[0])), ''.join(sorted(gr[1] + gc[1]))
        b.append(box(168 + c * 108, 122 + r * 74, 108, 74, ga + gb, b_gen_pheno[('A' in ga, 'B' in gb)], 19, False))
for k, (key, t) in enumerate([((True, True), 'A und B dominant: 9'), ((True, False), 'nur A dominant: 3'),
                              ((False, True), 'nur B dominant: 3'), ((False, False), 'beide rezessiv: 1')]):
    x, y = 120 + (k % 2) * 220, 452 + (k // 2) * 36
    b += [rect(x, y - 17, 24, 24, b_gen_pheno[key], INK, 2), txt(x + 34, y, t, 'start', 15)]
b.append(txt(320, 538, 'jedes Feld: 1/16', size=15, bold=True))
save('b-dihybrid-kreuzung', 640, 560, b)

# b-genkopplung: linked genes A-B; without crossing-over only parental gametes, one crossover between the loci gives recombinants
def b_gen_rod(x, y0, y1, top, bot=None, w=14):
    """Chromosome rod from y0 to y1; upper half colour top, lower half bot (recombinant if different)."""
    bot = bot or top; m = (y0 + y1) / 2
    r = w / 2
    return (rect(x - r, y0, w, y1 - y0, bot, 'none', 0, r)
            + f'<path d="M{x - r} {m} V{y0 + r} A{r} {r} 0 0 1 {x + r} {y0 + r} V{m} Z" fill="{top}"/>'
            + rect(x - r, y0, w, y1 - y0, 'none', INK, 1.8, r))
def b_gen_locus(x, y, w=14): return line(x - w/2 - 3, y, x + w/2 + 3, y, INK, 3)
b_gen_YA, b_gen_YB = 118, 202          # heights of the loci A/a and B/b
b = [txt(150, 40, 'ohne Crossing-over', size=16, bold=True), txt(520, 40, 'mit Crossing-over', size=16, bold=True),
     line(296, 24, 296, 326, '#adb5bd', 1.5, '6 5')]
# left: homologous pair, then the two gametes
b += [b_gen_rod(80, 80, 240, b_gen_A_COL), b_gen_rod(112, 80, 240, b_gen_a_COL)]
b += [b_gen_locus(x, y) for x in (80, 112) for y in (b_gen_YA, b_gen_YB)]
b += [txt(60, b_gen_YA + 6, 'A', 'end', 17, True), txt(60, b_gen_YB + 6, 'B', 'end', 17, True),
      txt(132, b_gen_YA + 6, 'a', 'start', 17, True), txt(132, b_gen_YB + 6, 'b', 'start', 17, True),
      arrow(154, 160, 192, 160)]
for x, col, t in ((220, b_gen_A_COL, 'AB'), (262, b_gen_a_COL, 'ab')):
    b += [b_gen_rod(x, 80, 240, col), b_gen_locus(x, b_gen_YA), b_gen_locus(x, b_gen_YB), txt(x, 266, t, size=17, bold=True)]
b += [txt(241, 298, 'Elterntypen', size=14, bold=True), txt(241, 316, '(nur diese)', size=14)]
# right: four chromatids, the inner blue and orange (non-sister) chromatids cross between the loci (chiasma)
b_gen_cx = [352, 372, 398, 418]
b += [rect(b_gen_cx[0] - 7, 80, 14, 160, b_gen_A_COL, INK, 1.8, 7), rect(b_gen_cx[3] - 7, 80, 14, 160, b_gen_a_COL, INK, 1.8, 7)]
for xa, xb, col in ((b_gen_cx[1], b_gen_cx[2], b_gen_A_COL), (b_gen_cx[2], b_gen_cx[1], b_gen_a_COL)):
    d = f'M{xa} 87 L{xa} 140 L{xb} 180 L{xb} 233'
    b += [f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="15.6" stroke-linecap="round" stroke-linejoin="round"/>',
          f'<path d="{d}" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>']
b += [b_gen_locus(x, y) for x in b_gen_cx for y in (b_gen_YA, b_gen_YB)]
b += [txt(334, b_gen_YA + 6, 'A', 'end', 17, True), txt(334, b_gen_YB + 6, 'B', 'end', 17, True),
      txt(436, b_gen_YA + 6, 'a', 'start', 17, True), txt(436, b_gen_YB + 6, 'b', 'start', 17, True),
      line(385, 160, 385, 268, INK, 1.4), f'<circle cx="385" cy="160" r="3.5" fill="{INK}"/>', txt(385, 286, 'Chiasma', size=14, bold=True), arrow(458, 160, 492, 160)]
for x, top, bot, t in ((506, b_gen_A_COL, None, 'AB'), (544, b_gen_a_COL, None, 'ab'),
                       (616, b_gen_A_COL, b_gen_a_COL, 'Ab*'), (660, b_gen_a_COL, b_gen_A_COL, 'aB*')):
    b += [b_gen_rod(x, 80, 240, top, bot), b_gen_locus(x, b_gen_YA), b_gen_locus(x, b_gen_YB), txt(x + (4 if '*' in t else 0), 266, t, size=17, bold=True)]
b += [txt(520, 298, 'Elterntypen', size=13, bold=True), txt(520, 316, '2 von 4', size=13),
      txt(644, 298, 'Rekombinanten', size=13, bold=True), txt(644, 316, '2 von 4', size=13),
      txt(360, 358, 'Über viele Meiosen sind Rekombinanten selten; je größer der', size=15, bold=True),
      txt(360, 380, 'Abstand von A und B, desto häufiger (höchstens 50 %)', size=15, bold=True)]
save('b-genkopplung', 720, 400, b)

# b-hardy-weinberg: square with sides p + q (p = 0,6); areas are the genotype frequencies p², pq, pq, q²
b_gen_x0, b_gen_y0, b_gen_s = 170, 112, 320
b_gen_m = b_gen_s * 0.6
b = [txt(b_gen_x0 + b_gen_s / 2, 44, 'Eizellen', size=15, bold=True), b_gen_rot(62, b_gen_y0 + b_gen_s / 2, 'Spermien', 15, True)]
for (x, y, w, h, g, f, v, col) in [(0, 0, b_gen_m, b_gen_m, 'AA', 'p²', '0,36', '#a5c8ec'), (b_gen_m, 0, b_gen_s - b_gen_m, b_gen_m, 'Aa', 'pq', '0,24', '#e5dbff'),
                                    (0, b_gen_m, b_gen_m, b_gen_s - b_gen_m, 'Aa', 'pq', '0,24', '#e5dbff'), (b_gen_m, b_gen_m, b_gen_s - b_gen_m, b_gen_s - b_gen_m, 'aa', 'q²', '0,16', '#ffd8a8')]:
    cx, cy = b_gen_x0 + x + w / 2, b_gen_y0 + y + h / 2
    b += [rect(b_gen_x0 + x, b_gen_y0 + y, w, h, col, INK, 2.5, 0), txt(cx, cy - 6, g, size=22, bold=True), txt(cx, cy + 20, f'{f} = {v}', size=16)]
b += [b_gen_brace(b_gen_x0 + 4, b_gen_y0 - 12, b_gen_x0 + b_gen_m - 4, b_gen_y0 - 12), b_gen_brace(b_gen_x0 + b_gen_m + 4, b_gen_y0 - 12, b_gen_x0 + b_gen_s - 4, b_gen_y0 - 12),
      txt(b_gen_x0 + b_gen_m / 2, b_gen_y0 - 32, 'A: p', size=17, bold=True, fill=b_gen_A_COL), txt(b_gen_x0 + (b_gen_s + b_gen_m) / 2, b_gen_y0 - 32, 'a: q', size=17, bold=True, fill='#d9480f'),
      b_gen_brace(b_gen_x0 - 12, b_gen_y0 + 4, b_gen_x0 - 12, b_gen_y0 + b_gen_m - 4), b_gen_brace(b_gen_x0 - 12, b_gen_y0 + b_gen_m + 4, b_gen_x0 - 12, b_gen_y0 + b_gen_s - 4),
      txt(b_gen_x0 - 30, b_gen_y0 + b_gen_m / 2 + 6, 'A: p', 'end', 17, True, b_gen_A_COL), txt(b_gen_x0 - 30, b_gen_y0 + (b_gen_s + b_gen_m) / 2 + 6, 'a: q', 'end', 17, True, '#d9480f'),
      txt(280, 470, 'p² + 2pq + q² = (p + q)² = 1', size=18, bold=True),
      txt(280, 498, 'Beispiel p = 0,6; q = 0,4: 0,36 + 0,48 + 0,16 = 1', size=15)]
save('b-hardy-weinberg', 560, 520, b)

# b-traeger-und-kranke: 10 000 people at q = 0,01: about 200 healthy carriers (one icon each) against 1 patient
def b_gen_icon(x, y, col): return f'<circle cx="{x}" cy="{y - 5}" r="3.2" fill="{col}"/><path d="M{x - 4.5} {y + 7} v-5 a4.5 4.5 0 0 1 9 0 v5 z" fill="{col}"/>'
b = [txt(320, 34, 'unter 10 000 Menschen, q = 0,01', size=17, bold=True)]
b += [b_gen_icon(52 + c * 16, 72 + r * 17, '#5c7cfa') for r in range(10) for c in range(20)]
b += [b_gen_icon(520, 150, '#e03131'), ring(520, 150, 17, '#e03131', 2),
      txt(196, 260, '≈ 200 Träger (Aa), gesund', size=16, bold=True, fill='#3b5bdb'),
      txt(196, 284, '2pq · 10 000 ≈ 198 ≈ 200', size=14),
      txt(520, 260, '1 krank (aa)', size=16, bold=True, fill='#c92a2a'),
      txt(520, 284, 'q² · 10 000 = 1', size=14),
      txt(520, 205, 'übrige ≈ 9 800: AA', size=14, fill='#868e96')]
save('b-traeger-und-kranke', 640, 300, b)

# b-stammbaum-autosomal-dominant: three generations, affected in every generation, father-to-son transmission
def b_gen_couple(x1, x2, y): return line(x1 + 21, y, x2 - 21, y, INK, 2.5)
def b_gen_kids(xm, y, ys, xs, yc):
    """Descent line from the couple line at (xm, y) to a sibling bar at ys over the children xs (symbols centred at yc)."""
    d = f'M{xm} {y} V{ys} M{min(xs + [xm])} {ys} H{max(xs + [xm])}' + ''.join(f' M{x} {ys} V{yc - 21}' for x in xs)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
b_gen_Y = (88, 196, 304)
b = [txt(30, 34, 'Autosomal-dominanter Erbgang', 'start', 16, True)]
b += [txt(30, y + 6, g, 'middle', 16, True) for y, g in zip(b_gen_Y, ('I', 'II', 'III'))]
b += [b_gen_couple(250, 370, b_gen_Y[0]), b_gen_kids(310, b_gen_Y[0], 146, [110, 265, 420, 570], b_gen_Y[1]),
      person(250, b_gen_Y[0], True, 'krank'), person(370, b_gen_Y[0], False, 'gesund'),
      txt(250, b_gen_Y[0] + 40, 'Aa', size=14), txt(370, b_gen_Y[0] + 40, 'aa', size=14)]
b_gen_II = [(110, True, 'krank', 'Aa'), (175, False, 'gesund', 'aa'), (265, False, 'gesund', 'aa'), (330, True, 'gesund', 'aa'),
            (420, False, 'krank', 'Aa'), (485, True, 'gesund', 'aa'), (570, True, 'gesund', 'aa')]
b += [b_gen_couple(110, 175, b_gen_Y[1]), b_gen_couple(265, 330, b_gen_Y[1]), b_gen_couple(420, 485, b_gen_Y[1])]
b += [b_gen_kids(142.5, b_gen_Y[1], 254, [112, 172], b_gen_Y[2]), b_gen_kids(297.5, b_gen_Y[1], 254, [297.5], b_gen_Y[2]),
      b_gen_kids(452.5, b_gen_Y[1], 254, [422, 482], b_gen_Y[2])]
b_gen_III = [(112, True, 'krank', 'Aa'), (172, False, 'gesund', 'aa'), (297.5, False, 'gesund', 'aa'), (422, False, 'krank', 'Aa'), (482, True, 'gesund', 'aa')]
for yy, row in ((b_gen_Y[1], b_gen_II), (b_gen_Y[2], b_gen_III)):
    for x, mann, typ, g in row:
        b += [person(x, yy, mann, typ), txt(x, yy + 40, g, size=14)]
b.append(b_gen_legend(394, 110))
save('b-stammbaum-autosomal-dominant', 640, 420, b)

# b-stammbaum-x-dominant: affected father -> all daughters affected, all sons healthy; affected mother -> half of the children
b_gen_XA, b_gen_Xa = 'Xᴬ', 'Xᵃ'
b = [txt(180, 36, 'betroffener Vater', size=16, bold=True), txt(540, 36, 'betroffene Mutter', size=16, bold=True),
     line(360, 22, 360, 340, '#adb5bd', 1.5, '6 5'), txt(22, 116, 'I', 'middle', 16, True), txt(22, 236, 'II', 'middle', 16, True)]
for (xf, xm, fam, kids, note) in [
        (120, 240, ('krank', 'gesund', b_gen_XA + 'Y', b_gen_Xa + b_gen_Xa),
         [(75, False, 'krank', b_gen_XA + b_gen_Xa), (145, False, 'krank', b_gen_XA + b_gen_Xa), (215, True, 'gesund', b_gen_Xa + 'Y'), (285, True, 'gesund', b_gen_Xa + 'Y')],
         'alle Töchter krank, alle Söhne gesund|(Mutter gesund)'),
        (480, 600, ('gesund', 'krank', b_gen_Xa + 'Y', b_gen_XA + b_gen_Xa),
         [(435, True, 'krank', b_gen_XA + 'Y'), (505, True, 'gesund', b_gen_Xa + 'Y'), (575, False, 'krank', b_gen_XA + b_gen_Xa), (645, False, 'gesund', b_gen_Xa + b_gen_Xa)],
         'je Kind 1/2, Söhne wie Töchter|(Vater gesund)')]:
    b += [b_gen_couple(xf, xm, 110), b_gen_kids((xf + xm) / 2, 110, 186, [k[0] for k in kids], 230),
          person(xf, 110, True, fam[0]), person(xm, 110, False, fam[1]),
          txt(xf, 80, fam[2], size=14), txt(xm, 80, fam[3], size=14)]
    for x, mann, typ, g in kids:
        b += [person(x, 230, mann, typ), txt(x, 270, g, size=14)]
    b += [txt((xf + xm) / 2, 310 + 20 * k, t, size=14, bold=True) for k, t in enumerate(note.split('|'))]
b.append(b_gen_legend(372, 150))
save('b-stammbaum-x-dominant', 720, 400, b)

# b-bedingte-wahrscheinlichkeit: Aa x Aa; the condition "healthy" strikes aa, 2 of the 3 remaining are carriers
b_gen_cell = {'AA': '#d0ebff', 'Aa': '#ffd8a8', 'aA': '#ffd8a8', 'aa': '#e9ecef'}
def b_gen_carrier(x, y): return f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>'
b = [txt(150, 30, 'Kinder von Aa × Aa', size=15, bold=True), txt(495, 30, 'nur gesunde Kinder', size=15, bold=True)]
for i, g in enumerate('Aa'):
    b += [box(80 + i * 70, 44, 70, 32, g, '#f1f3f5', 17), box(44, 80 + i * 60, 32, 60, g, '#f1f3f5', 17)]
for r in range(2):
    for c in range(2):
        g = 'Aa'[r] + 'Aa'[c]; x, y = 80 + c * 70, 80 + r * 60
        b.append(box(x, y, 70, 60, g, b_gen_cell[g], 19, False))
        if g in ('Aa', 'aA'): b.append(b_gen_carrier(x + 60, y + 10))
b += ['<g opacity="0.5">' + line(156, 146, 214, 194, '#e03131', 5) + line(214, 146, 156, 194, '#e03131', 5) + '</g>',
      txt(150, 226, 'aa krank: gestrichen', size=14, bold=True, fill='#c92a2a'),
      arrow(238, 140, 368, 140), txt(303, 128, 'Bedingung:', size=14), txt(303, 164, 'gesund', size=14, bold=True)]
for k, g in enumerate(['AA', 'Aa', 'aA']):
    x = 390 + k * 80
    b.append(box(x, 110, 70, 60, g, b_gen_cell[g], 19, False))
    if g != 'AA': b.append(b_gen_carrier(x + 60, 120))
b += [b_gen_carrier(440, 196), txt(452, 201, '= Träger', 'start', 14),
      txt(495, 236, 'Träger: 2 von 3 = 2/3', size=17, bold=True),
      txt(320, 296, 'ohne Bedingung: Aa = 2 von 4 = 1/2', size=14)]
save('b-bedingte-wahrscheinlichkeit', 640, 320, b)

# b-blutgruppen-kreuzung: A0 x B0 gives AB, A, B and 0, each 1/4
b_gen_bgname = {'AB': 'AB', 'A0': 'A', 'B0': 'B', '00': '0'}
b = [txt(290, 36, 'Mutter A (A0) × Vater B (B0)', size=17, bold=True), txt(320, 68, 'Eizellen (Mutter)', size=14), b_gen_rot(84, 230, 'Spermien (Vater)')]
for i, (gm, gv) in enumerate(zip('A0', 'B0')):
    b += [box(170 + i * 150, 80, 150, 36, gm, '#f1f3f5', 18), box(110, 122 + i * 110, 54, 110, gv, '#f1f3f5', 18)]
for r, gv in enumerate('B0'):
    for c, gm in enumerate('A0'):
        g = ''.join(sorted(gm + gv, key='AB0'.index)); x, y = 170 + c * 150, 122 + r * 110
        b += [rect(x, y, 150, 110, b_gen_BG[b_gen_bgname[g]], INK, 2.2, 12), txt(x + 75, y + 50, g, size=24, bold=True),
              txt(x + 75, y + 80, 'Blutgruppe ' + b_gen_bgname[g], size=15)]
b.append(txt(320, 380, 'jede Blutgruppe 1/4', size=16, bold=True))
save('b-blutgruppen-kreuzung', 560, 410, b)

# b-blutgruppen-eltern-kinder: possible child blood groups for every pair of parental blood groups (all genotypes considered)
b_gen_geno = {'0': ['00'], 'A': ['AA', 'A0'], 'B': ['BB', 'B0'], 'AB': ['AB']}
def b_gen_pheno_of(a1, a2): return '0' if a1 == a2 == '0' else ''.join(sorted({a1, a2} - {'0'}))
def b_gen_children(p1, p2):
    out = {b_gen_pheno_of(a1, a2) for g1 in b_gen_geno[p1] for g2 in b_gen_geno[p2] for a1 in g1 for a2 in g2}
    return [g for g in ('A', 'B', 'AB', '0') if g in out]
def b_gen_chip(x, y, g): return rect(x - 22, y - 15, 44, 30, b_gen_BG[g], INK, 1.8, 8) + txt(x, y + 6, g, size=16, bold=True)
b_gen_grp = ['0', 'A', 'B', 'AB']
b = [rect(20, 20, 90, 60, '#f1f3f5', INK, 2, 0), txt(65, 56, 'Eltern', size=15, bold=True)]
for i, g in enumerate(b_gen_grp):
    b += [rect(110 + i * 117, 20, 117, 60, b_gen_BG[g], INK, 2, 0), txt(168.5 + i * 117, 58, g, size=22, bold=True),
          rect(20, 80 + i * 105, 90, 105, b_gen_BG[g], INK, 2, 0), txt(65, 140 + i * 105, g, size=22, bold=True)]
for r, p1 in enumerate(b_gen_grp):
    for c, p2 in enumerate(b_gen_grp):
        x, y = 110 + c * 117, 80 + r * 105; kids = b_gen_children(p1, p2)
        b.append(rect(x, y, 117, 105, '#ffffff', INK, 2, 0))
        n = len(kids)
        pos = {1: [(0, 0)], 2: [(-27, 0), (27, 0)], 3: [(-27, -20), (27, -20), (0, 20)], 4: [(-27, -20), (27, -20), (-27, 20), (27, 20)]}[n]
        b += [b_gen_chip(x + 58.5 + dx, y + 52.5 + dy, g) for (dx, dy), g in zip(pos, kids)]
save('b-blutgruppen-eltern-kinder', 600, 520, b)

# Biologie, mol1
# ---------------------------------------------------------------- Biology: nucleic acids, replication, gene transfer, transcription (BN1-BN4)
b_mol1_BLU, b_mol1_DBL, b_mol1_GRY, b_mol1_RED = '#1c7ed6', '#1b3a8c', '#868e96', '#e03131'
b_mol1_GRN, b_mol1_ORA, b_mol1_YEL, b_mol1_SUG = '#2f9e44', '#f76707', '#ffd43b', '#ffd8a8'
def b_mol1_pent(b_mol1_cx, cy, b_mol1_r, fill=b_mol1_SUG):
    """Sugar ring as a pentagon with the ring O at the top; returns (svg, {name: point}) with C1' right, C2' lower right,
    C3' lower left, C4' left."""
    p = [(b_mol1_cx + b_mol1_r * math.cos(math.radians(a)), cy + b_mol1_r * math.sin(math.radians(a))) for a in (-90, -18, 54, 126, 198)]
    b_mol1_s = f'<polygon points="{" ".join(f"{b_mol1_x:.1f},{b_mol1_y:.1f}" for b_mol1_x, b_mol1_y in p)}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
    return b_mol1_s, dict(zip(('O', 'C1', 'C2', 'C3', 'C4'), p))
def b_mol1_nt(b_mol1_x, b_mol1_y, letter, fill, w=24, b_mol1_col=INK):
    """One nucleotide as a lettered square, top left corner (x, y)."""
    return rect(b_mol1_x, b_mol1_y, w, w, fill, INK, 1.5, 4) + txt(b_mol1_x + w / 2, b_mol1_y + w / 2 + 5, letter, 'middle', 14, True, b_mol1_col)
def b_mol1_scis(b_mol1_x, b_mol1_y, b_mol1_col=INK):
    """Small open scissors, blades pointing down to the cut at (x, y)."""
    return (line(b_mol1_x - 6, b_mol1_y - 20, b_mol1_x + 4, b_mol1_y, b_mol1_col, 2.2) + line(b_mol1_x + 6, b_mol1_y - 20, b_mol1_x - 4, b_mol1_y, b_mol1_col, 2.2)
            + ring(b_mol1_x - 7, b_mol1_y - 24, 4.5, b_mol1_col, 2, '#fff') + ring(b_mol1_x + 7, b_mol1_y - 24, 4.5, b_mol1_col, 2, '#fff'))
def b_mol1_tick(b_mol1_x, b_mol1_y): return f'<polyline points="{b_mol1_x-7},{b_mol1_y} {b_mol1_x-2},{b_mol1_y+6} {b_mol1_x+8},{b_mol1_y-7}" fill="none" stroke="{b_mol1_GRN}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
def b_mol1_cross(b_mol1_x, b_mol1_y): return line(b_mol1_x - 6, b_mol1_y - 6, b_mol1_x + 6, b_mol1_y + 6, b_mol1_RED, 3.5) + line(b_mol1_x - 6, b_mol1_y + 6, b_mol1_x + 6, b_mol1_y - 6, b_mol1_RED, 3.5)

# b-nukleotid: one nucleotide (P at C5', base at C1', OH at C3', H at C2') and a three-nucleotide strand from 5' to 3'
b = [txt(20, 32, 'Ein Nukleotid', 'start', 15, True), txt(400, 32, 'Ein DNA-Strang', 'start', 15, True)]
b_mol1_s, b_mol1_v = b_mol1_pent(165, 212, 62)
b_mol1_c5 = (b_mol1_v['C4'][0], b_mol1_v['C4'][1] - 56)
b += [line(*b_mol1_v['C4'], *b_mol1_c5, INK, 2.5), line(*b_mol1_c5, 72, 104, INK, 2.5), ring(60, 94, 22, INK, 2.2, b_mol1_YEL), txt(60, 100, 'P', 'middle', 17, True),
      txt(60, 138, 'Phosphat', 'middle', 13), dots([b_mol1_c5], 3.5, INK), txt(b_mol1_c5[0] + 10, b_mol1_c5[1] + 5, '5′', 'start', 14, True),
      line(*b_mol1_v['C1'], 238, b_mol1_v['C1'][1], INK, 2.5), rect(238, b_mol1_v['C1'][1] - 20, 66, 40, '#a5d8ff', INK, 2, 6), txt(271, b_mol1_v['C1'][1] + 5, 'Base', 'middle', 14, True),
      txt(271, b_mol1_v['C1'][1] + 42, 'A, G, C', 'middle', 13), txt(271, b_mol1_v['C1'][1] + 59, 'oder T', 'middle', 13),
      line(*b_mol1_v['C3'], b_mol1_v['C3'][0], 296, INK, 2.5), txt(b_mol1_v['C3'][0], 314, 'OH', 'middle', 15, True, b_mol1_RED),
      line(*b_mol1_v['C2'], b_mol1_v['C2'][0], 296, INK, 2.5), txt(b_mol1_v['C2'][0], 314, 'H', 'middle', 15, True), txt(b_mol1_v['C2'][0], 334, 'RNA: OH', 'middle', 13, False, '#868e96'),
      b_mol1_s, ring(*b_mol1_v['O'], 11, INK, 2, '#fff'), txt(b_mol1_v['O'][0], b_mol1_v['O'][1] + 5, 'O', 'middle', 13, True),
      txt(165, 222, 'Desoxy-', 'middle', 13), txt(165, 238, 'ribose', 'middle', 13)]
for b_mol1_k, (b_mol1_dx, b_mol1_dy) in zip(('C1', 'C2', 'C3', 'C4'), ((-16, 6), (-8, -8), (8, -8), (16, 6))):
    b.append(txt(b_mol1_v[b_mol1_k][0] + b_mol1_dx, b_mol1_v[b_mol1_k][1] + b_mol1_dy, {'C1': '1′', 'C2': '2′', 'C3': '3′', 'C4': '4′'}[b_mol1_k], 'middle', 13, True))
# right: strand of three nucleotides, P - sugar - P - sugar - P - sugar, 5' end at the top
b_mol1_px, b_mol1_step = 380, 88
for b_mol1_i, b_mol1_base in enumerate('ACG'):
    b_mol1_py = 74 + b_mol1_i * b_mol1_step
    b_mol1_s, b_mol1_v = b_mol1_pent(b_mol1_px + 40, b_mol1_py + 56, 24)
    b_mol1_c5 = (b_mol1_v['C4'][0], b_mol1_py + 26)
    b_mol1_nxt = (b_mol1_px, b_mol1_py + b_mol1_step) if b_mol1_i < 2 else (b_mol1_v['C3'][0], b_mol1_py + b_mol1_step - 6)
    b += [line(b_mol1_px, b_mol1_py, *b_mol1_c5, INK, 2.2), line(*b_mol1_c5, *b_mol1_v['C4'], INK, 2.2), line(*b_mol1_v['C3'], *b_mol1_nxt, INK, 2.2), line(*b_mol1_v['C1'], b_mol1_px + 76, b_mol1_v['C1'][1], INK, 2.2),
          ring(b_mol1_px, b_mol1_py, 13, INK, 2, b_mol1_YEL), txt(b_mol1_px, b_mol1_py + 5, 'P', 'middle', 13, True), b_mol1_s,
          rect(b_mol1_px + 76, b_mol1_v['C1'][1] - 14, 30, 28, '#a5d8ff', INK, 1.8, 5), txt(b_mol1_px + 91, b_mol1_v['C1'][1] + 5, b_mol1_base, 'middle', 14, True)]
b += [txt(b_mol1_v['C3'][0], 74 + 2 * b_mol1_step + b_mol1_step + 10, 'OH', 'middle', 14, True, b_mol1_RED), txt(b_mol1_v['C3'][0] + 26, 74 + 3 * b_mol1_step + 10, '3′-Ende (OH)', 'start', 13, True),
      txt(b_mol1_px + 24, 56, '5′-Ende (Phosphat)', 'middle', 13, True),
      line(396, 155, 494, 172, INK, 1.4), dots([(396, 155)], 3.2, INK),
      txt(500, 172, 'Phosphodiester-', 'start', 13), txt(500, 189, 'bindung', 'start', 13),
      arrow(342, 92, 342, 330, 2.2), f'<text x="326" y="211" text-anchor="middle" font-size="13" font-weight="800" transform="rotate(90 326 211)">Leserichtung 5′ → 3′</text>']
save('b-nukleotid', 640, 380, b)

# b-chromatin-verpackung: from the 2 nm double helix via nucleosomes, fibre and loops to the metaphase chromosome
def b_mol1_bead(b_mol1_x, b_mol1_y, b_mol1_r=13):
    """Nucleosome: grey histone octamer with the DNA wrapped about twice around it."""
    return (ring(b_mol1_x, b_mol1_y, b_mol1_r, INK, 1.5, '#adb5bd')
            + f'<ellipse cx="{b_mol1_x}" cy="{b_mol1_y}" rx="{b_mol1_r+4}" ry="{b_mol1_r*0.45:.1f}" transform="rotate(25 {b_mol1_x} {b_mol1_y})" fill="none" stroke="{b_mol1_BLU}" stroke-width="3"/>'
            + f'<ellipse cx="{b_mol1_x}" cy="{b_mol1_y}" rx="{b_mol1_r+4}" ry="{b_mol1_r*0.45:.1f}" transform="rotate(-20 {b_mol1_x} {b_mol1_y})" fill="none" stroke="{b_mol1_BLU}" stroke-width="3"/>')
b_mol1_yt, b_mol1_yb, b_mol1_ym = 92, 228, 160
b = []
b_mol1_cx = 62   # (1) double helix
b_mol1_h1 = [(b_mol1_cx + 13 * math.sin((b_mol1_y - b_mol1_yt) / 34 * math.pi), b_mol1_y) for b_mol1_y in range(b_mol1_yt, b_mol1_yb + 1, 2)]
b_mol1_h2 = [(b_mol1_cx - 13 * math.sin((b_mol1_y - b_mol1_yt) / 34 * math.pi), b_mol1_y) for b_mol1_y in range(b_mol1_yt, b_mol1_yb + 1, 2)]
b += [line(b_mol1_cx + 13 * math.sin((b_mol1_y - b_mol1_yt) / 34 * math.pi), b_mol1_y, b_mol1_cx - 13 * math.sin((b_mol1_y - b_mol1_yt) / 34 * math.pi), b_mol1_y, '#adb5bd', 2) for b_mol1_y in range(b_mol1_yt + 6, b_mol1_yb, 11)]
b += [curve(b_mol1_h1, b_mol1_DBL, 4), curve(b_mol1_h2, b_mol1_BLU, 4), txt(b_mol1_cx, 70, '2 nm', 'middle', 13, True), line(b_mol1_cx - 14, 77, b_mol1_cx + 14, 77, INK, 1.5)]
b += [txt(b_mol1_cx, 262, 'DNA-Doppel-', 'middle', 13), txt(b_mol1_cx, 279, 'helix', 'middle', 13)]
b_mol1_cx = 190  # (2) beads on a string
b_mol1_bp = [(b_mol1_cx - 16, 104), (b_mol1_cx + 16, 140), (b_mol1_cx - 16, 180), (b_mol1_cx + 16, 216)]
b.append(curve([(b_mol1_cx, b_mol1_yt - 6)] + b_mol1_bp + [(b_mol1_cx, b_mol1_yb + 8)], b_mol1_BLU, 2.5))
b += [b_mol1_bead(b_mol1_x, b_mol1_y) for b_mol1_x, b_mol1_y in b_mol1_bp]
b += [txt(b_mol1_cx, 262, 'Nukleosomen:', 'middle', 13), txt(b_mol1_cx, 279, 'DNA um', 'middle', 13), txt(b_mol1_cx, 296, '8 Histone', 'middle', 13)]
b_mol1_cx = 315  # (3) fibre of packed nucleosomes
for b_mol1_k in range(16):
    b_mol1_y = b_mol1_yt + 6 + b_mol1_k * 8.4; b_mol1_x = b_mol1_cx + 14 * math.sin(b_mol1_k * 1.9)
    b.append(ring(b_mol1_x, b_mol1_y, 8, b_mol1_BLU, 2, '#adb5bd'))
b += [txt(b_mol1_cx, 262, 'Chromatin-', 'middle', 13), txt(b_mol1_cx, 279, 'faser', 'middle', 13)]
b_mol1_cx = 440  # (4) loops on a central axis
for b_mol1_k in range(5):
    b_mol1_y = b_mol1_yt + 12 + b_mol1_k * 28
    for b_mol1_sgn in (-1, 1):
        b.append(f'<path d="M{b_mol1_cx} {b_mol1_y} C{b_mol1_cx + b_mol1_sgn*60} {b_mol1_y - 22}, {b_mol1_cx + b_mol1_sgn*60} {b_mol1_y + 30}, {b_mol1_cx} {b_mol1_y + 10}" fill="none" stroke="#748ffc" stroke-width="5" stroke-linecap="round"/>')
b += [line(b_mol1_cx, b_mol1_yt, b_mol1_cx, b_mol1_yb, '#495057', 6), txt(b_mol1_cx, 262, 'Schleifen an', 'middle', 13), txt(b_mol1_cx, 279, 'einem Gerüst', 'middle', 13)]
b_mol1_cx = 580  # (5) metaphase chromosome: two sister chromatids joined at the centromere
b += [f'<path d="M{b_mol1_cx-18} {b_mol1_yt+4} Q{b_mol1_cx+2} {b_mol1_ym} {b_mol1_cx-18} {b_mol1_yb-4}" fill="none" stroke="{PUR}" stroke-width="20" stroke-linecap="round"/>',
      f'<path d="M{b_mol1_cx+18} {b_mol1_yt+4} Q{b_mol1_cx-2} {b_mol1_ym} {b_mol1_cx+18} {b_mol1_yb-4}" fill="none" stroke="{PUR}" stroke-width="20" stroke-linecap="round"/>',
      ring(b_mol1_cx, b_mol1_ym, 5, INK, 1.5, '#fff'), txt(b_mol1_cx, 70, 'etwa 1 µm breit', 'middle', 13, True),
      line(b_mol1_cx + 6, b_mol1_ym, 626, b_mol1_ym, INK, 1.4), txt(632, b_mol1_ym + 5, 'Zentromer', 'start', 13),
      line(b_mol1_cx + 24, 112, 626, 108, INK, 1.4), dots([(b_mol1_cx + 24, 112)], 3.2, INK), txt(632, 106, 'Schwester-', 'start', 13), txt(632, 122, 'chromatide', 'start', 13),
      f'<polyline points="{b_mol1_cx-20},222 {b_mol1_cx-20},244 626,244" fill="none" stroke="{INK}" stroke-width="1.4"/>',
      dots([(b_mol1_cx - 20, 222)], 3.2, INK), txt(632, 241, 'Schwester-', 'start', 13), txt(632, 257, 'chromatide', 'start', 13),
      txt(b_mol1_cx, 262, 'Metaphase-', 'middle', 13, True), txt(b_mol1_cx, 279, 'Chromosom', 'middle', 13, True)]
for b_mol1_xa in (96, 222, 352, 488):
    b.append(arrow(b_mol1_xa, b_mol1_ym, b_mol1_xa + 24, b_mol1_ym, 2.2))
b += [arrow(40, 322, 690, 322, 2), txt(365, 346, 'immer dichter gepackt', 'middle', 14, True)]
save('b-chromatin-verpackung', 720, 360, b)

# b-meselson-stahl: bands in the density gradient at start and after 1, 2, 3 generations in 14N, with the double helices below
b_mol1_HV, b_mol1_HY, b_mol1_LT = 180, 150, 120           # band heights: heavy (low in the tube), hybrid, light
b_mol1_bandcol = {b_mol1_HV: b_mol1_RED, b_mol1_HY: PUR, b_mol1_LT: b_mol1_BLU}
b = []
for b_mol1_y, b_mol1_t in ((b_mol1_LT, 'leicht (¹⁴N)'), (b_mol1_HY, 'hybrid'), (b_mol1_HV, 'schwer (¹⁵N)')):
    b += [line(140, b_mol1_y, 690, b_mol1_y, '#adb5bd', 1.3, '5 5'), txt(130, b_mol1_y + 5, b_mol1_t, 'end', 14, True, b_mol1_bandcol[b_mol1_y])]
b_mol1_tubes = [('Start', [(b_mol1_HV, 8)], ['100 % schwer'], 1, 0),
         ('1. Generation', [(b_mol1_HY, 8)], ['100 % hybrid'], 2, 2),
         ('2. Generation', [(b_mol1_HY, 8), (b_mol1_LT, 8)], ['50 % hybrid', '50 % leicht'], 4, 2),
         ('3. Generation', [(b_mol1_HY, 4), (b_mol1_LT, 12)], ['25 % hybrid', '75 % leicht'], 8, 2)]
for b_mol1_i, (b_mol1_head, b_mol1_bands, b_mol1_share, b_mol1_n, b_mol1_hyb) in enumerate(b_mol1_tubes):
    b_mol1_cx = 212 + b_mol1_i * 136
    b += [txt(b_mol1_cx, 40, b_mol1_head, 'middle', 14, True),
          f'<path d="M{b_mol1_cx-24} 58 V196 A24 24 0 0 0 {b_mol1_cx+24} 196 V58" fill="#f8f9fa" stroke="{INK}" stroke-width="2.5"/>', line(b_mol1_cx - 30, 58, b_mol1_cx + 30, 58, INK, 2.5)]
    b += [rect(b_mol1_cx - 20, b_mol1_y - b_mol1_t / 2, 40, b_mol1_t, b_mol1_bandcol[b_mol1_y], 'none', 0, 2) for b_mol1_y, b_mol1_t in b_mol1_bands]
    b += [txt(b_mol1_cx, 252 + 18 * b_mol1_k, b_mol1_s, 'middle', 13) for b_mol1_k, b_mol1_s in enumerate(b_mol1_share)]
    b_mol1_x0 = b_mol1_cx - (b_mol1_n * 18 - 12) / 2
    for b_mol1_k in range(b_mol1_n):
        b_mol1_x = b_mol1_x0 + b_mol1_k * 18
        if b_mol1_i == 0: b_mol1_c1, b_mol1_c2 = b_mol1_RED, b_mol1_RED
        else: b_mol1_c1, b_mol1_c2 = (b_mol1_RED, b_mol1_BLU) if b_mol1_k < b_mol1_hyb else (b_mol1_BLU, b_mol1_BLU)
        b += [line(b_mol1_x, 304, b_mol1_x, 344, b_mol1_c1, 3.5), line(b_mol1_x + 6, 304, b_mol1_x + 6, 344, b_mol1_c2, 3.5)]
b += [txt(130, 322, 'Doppel-', 'end', 14, True), txt(130, 340, 'helices', 'end', 14, True),
      line(150, 394, 172, 394, b_mol1_RED, 4), txt(180, 399, 'schwerer Strang (¹⁵N)', 'start', 13),
      line(380, 394, 402, 394, b_mol1_BLU, 4), txt(410, 399, 'leichter Strang (¹⁴N)', 'start', 13)]
save('b-meselson-stahl', 720, 420, b)

# b-dna-reparatur: proofreading (3'->5' exonuclease), mismatch repair in the new (unmethylated) strand, nucleotide excision of a thymine dimer
b_mol1_P = 26                    # pitch of the nucleotide squares
def b_mol1_row(b_mol1_x0, b_mol1_y, b_mol1_seq, b_mol1_cols, fill='#e9ecef'):
    """A strand as a row of lettered squares; cols maps a position to its fill colour."""
    return ''.join(b_mol1_nt(b_mol1_x0 + b_mol1_k * b_mol1_P, b_mol1_y, ch, b_mol1_cols.get(b_mol1_k, fill), b_mol1_col='#fff' if b_mol1_cols.get(b_mol1_k) in (b_mol1_RED, b_mol1_GRN) else INK) for b_mol1_k, ch in enumerate(b_mol1_seq))
def b_mol1_ends(b_mol1_x0, b_mol1_n, b_mol1_y, left, right):
    return txt(b_mol1_x0 - 6, b_mol1_y + 17, left, 'end', 13, True) + txt(b_mol1_x0 + b_mol1_n * b_mol1_P + 4, b_mol1_y + 17, right, 'start', 13, True)
b_mol1_XA, b_mol1_XB = 50, 484   # left drawing (before), right drawing (after)
b = [line(14, 158, 706, 158, '#ced4da', 1.5), line(14, 318, 706, 318, '#ced4da', 1.5)]
# panel 1: proofreading; template 3'-TACGTACG-5', the new strand 5'-ATGC... got a G opposite T
b.append(txt(20, 28, 'Korrekturlesen (während des Einbaus)', 'start', 15, True))
for b_mol1_x0, b_mol1_last, b_mol1_col in ((b_mol1_XA, 'G', b_mol1_RED), (b_mol1_XB, 'A', b_mol1_GRN)):
    b += [f'<ellipse cx="{b_mol1_x0 + 5 * b_mol1_P}" cy="92" rx="48" ry="34" fill="#d3f9d8" stroke="#2b8a3e" stroke-width="2"/>',
          b_mol1_row(b_mol1_x0, 66, 'ATGC' + b_mol1_last, {4: b_mol1_col}, '#a5d8ff'), b_mol1_ends(b_mol1_x0, 5, 66, '5′', '3′'),
          b_mol1_row(b_mol1_x0, 94, 'TACGTACG', {}), b_mol1_ends(b_mol1_x0, 8, 94, '3′', '5′')]
b_mol1_rx = b_mol1_XA + 4 * b_mol1_P + 12          # centre of the wrong G
b += [txt(b_mol1_XA + 5 * b_mol1_P, 146, 'Polymerase', 'middle', 13, True, '#2b8a3e'),
      f'<path d="M{b_mol1_rx} 64 C{b_mol1_rx} 34, {b_mol1_rx + 48} 34, {b_mol1_rx + 48} 56" fill="none" stroke="{b_mol1_RED}" stroke-width="2.2"/>',
      f'<polygon points="{b_mol1_rx + 48},66 {b_mol1_rx + 42},54 {b_mol1_rx + 54},54" fill="{b_mol1_RED}"/>',
      txt(290, 78, '3′→5′-Exonuklease', 'start', 13, True, b_mol1_RED), txt(290, 96, 'entfernt das', 'start', 13, False, b_mol1_RED),
      txt(290, 112, 'falsche G', 'start', 13, False, b_mol1_RED), arrow(432, 106, 458, 106, 2.5),
      txt(b_mol1_XB + 5 * b_mol1_P, 146, 'richtig weiterbauen', 'middle', 13, True, b_mol1_GRN)]
# panel 2: mismatch repair (E. coli); new 5'-GATCAGTC-3' with a wrong G at position 4 (old strand T); only the old strand's GATC carries CH3 on its A
b.append(txt(20, 186, 'Fehlpaarungsreparatur (nach der Replikation)', 'start', 15, True))
for b_mol1_x0, b_mol1_done in ((b_mol1_XA, False), (b_mol1_XB, True)):
    b += [b_mol1_row(b_mol1_x0, 228, 'GATC' + ('A' if b_mol1_done else 'G') + 'GTC', {b_mol1_k: b_mol1_GRN for b_mol1_k in range(2, 7)} if b_mol1_done else {4: b_mol1_RED}, '#a5d8ff'),
          b_mol1_ends(b_mol1_x0, 8, 228, '5′', '3′'), b_mol1_row(b_mol1_x0, 256, 'CTAGTCAG', {}), b_mol1_ends(b_mol1_x0, 8, 256, '3′', '5′')]
    b += [txt(b_mol1_x0 + b_mol1_k * b_mol1_P + 12, 298, 'CH₃', 'middle', 13, True, '#495057') for b_mol1_k in (2,)]
b += [f'<rect x="{b_mol1_XA + 2*b_mol1_P - 3}" y="223" width="{5*b_mol1_P + 4}" height="34" rx="6" fill="none" stroke="{INK}" stroke-width="1.8" stroke-dasharray="5 4"/>',
      b_mol1_scis(b_mol1_XA + 2 * b_mol1_P - 1, 222), b_mol1_scis(b_mol1_XA + 7 * b_mol1_P - 1, 222),
      txt(282, 246, 'neu', 'start', 13, True, b_mol1_BLU), txt(282, 274, 'alt, methyliert', 'start', 13, True, '#495057'), txt(282, 298, '(Beispiel E. coli)', 'start', 13, False, '#495057'),
      arrow(432, 268, 458, 268, 2.5), txt(b_mol1_XB + 4 * b_mol1_P, 220, 'Polymerase füllt, Ligase schließt', 'middle', 13, False, b_mol1_GRN)]
# panel 3: nucleotide excision repair; upper 5'-GCATTGCA-3' with a thymine dimer (positions 3-4), lower 3'-CGTAACGT-5'
b.append(txt(20, 346, 'Nukleotid-Exzisionsreparatur (UV-Schaden)', 'start', 15, True))
for b_mol1_x0, b_mol1_done in ((b_mol1_XA, False), (b_mol1_XB, True)):
    b += [b_mol1_row(b_mol1_x0, 398, 'GCATTGCA', {b_mol1_k: b_mol1_GRN for b_mol1_k in range(1, 7)} if b_mol1_done else {3: '#ffc078', 4: '#ffc078'}),
          b_mol1_ends(b_mol1_x0, 8, 398, '5′', '3′'), b_mol1_row(b_mol1_x0, 426, 'CGTAACGT', {}), b_mol1_ends(b_mol1_x0, 8, 426, '3′', '5′')]
b_mol1_x0 = b_mol1_XA
b += [f'<path d="M{b_mol1_x0 + 3*b_mol1_P + 6} 390 v-7 h{b_mol1_P + 12} v7" fill="none" stroke="{b_mol1_ORA}" stroke-width="3"/>',
      f'<polyline points="{b_mol1_x0 + 4*b_mol1_P + 30},354 {b_mol1_x0 + 4*b_mol1_P + 18},368 {b_mol1_x0 + 4*b_mol1_P + 28},368 {b_mol1_x0 + 4*b_mol1_P + 14},382" fill="none" stroke="{b_mol1_ORA}" stroke-width="2.5" stroke-linejoin="round"/>',
      txt(b_mol1_x0 + 4 * b_mol1_P + 36, 372, 'UV', 'start', 13, True, b_mol1_ORA), txt(282, 416, 'Thymin-Dimer', 'start', 13, True, b_mol1_ORA), b_mol1_scis(b_mol1_x0 + b_mol1_P - 1, 392), b_mol1_scis(b_mol1_x0 + 7 * b_mol1_P - 1, 392),
      f'<rect x="{b_mol1_x0 + b_mol1_P - 3}" y="393" width="{6*b_mol1_P + 4}" height="34" rx="6" fill="none" stroke="{INK}" stroke-width="1.8" stroke-dasharray="5 4"/>',
      txt(20, 472, 'Stück heraus (beim Menschen etwa 30 Nukleotide)', 'start', 13),
      arrow(432, 438, 458, 438, 2.5), txt(b_mol1_XB + 4 * b_mol1_P, 472, 'Lücke nach dem Gegenstrang gefüllt', 'middle', 13, False, b_mol1_GRN)]
save('b-dna-reparatur', 720, 490, b)

# b-gentransfer-wege: conjugation, transformation, transduction, and which intervention blocks which
def b_mol1_rod(b_mol1_x, b_mol1_y, w=92, h=42): return rect(b_mol1_x, b_mol1_y, w, h, '#f1f3f5', b_mol1_GRY, 3, h / 2)
b = [txt(120, 32, 'Konjugation', 'middle', 15, True), txt(360, 32, 'Transformation', 'middle', 15, True), txt(600, 32, 'Transduktion', 'middle', 15, True),
     line(240, 16, 240, 206, '#dee2e6', 1.5), line(480, 16, 480, 206, '#dee2e6', 1.5)]
# conjugation
b += [line(108, 104, 132, 104, b_mol1_GRY, 12), b_mol1_rod(18, 84), b_mol1_rod(130, 84), rect(106, 98, 28, 12, '#f1f3f5', 'none', 0, 2),
      line(108, 98, 132, 98, b_mol1_GRY, 2.5), line(108, 110, 132, 110, b_mol1_GRY, 2.5),
      ring(70, 105, 12, b_mol1_ORA, 3.5), f'<path d="M82 105 C 100 104, 130 104, 150 108" fill="none" stroke="{b_mol1_ORA}" stroke-width="3"/>',
      line(120, 96, 120, 72, INK, 1.4), txt(120, 66, 'Plasmabrücke', 'middle', 13),
      txt(120, 176, 'Zellkontakt', 'middle', 14, True)]
# transformation: burst cell releases DNA pieces, one enters an intact cell
b += [f'<path d="M262 84 h40 l6 10 l-8 8 l10 10 l-6 14 h-42 a21 21 0 0 1 0 -42z" fill="#f1f3f5" stroke="{b_mol1_GRY}" stroke-width="3" stroke-dasharray="10 5"/>',
      b_mol1_rod(376, 96)]
for b_mol1_x, b_mol1_y in ((330, 80), (340, 128), (352, 100)):
    b.append(f'<path d="M{b_mol1_x} {b_mol1_y} q5 -8 10 0 t10 0" fill="none" stroke="{b_mol1_ORA}" stroke-width="3"/>')
b += [f'<path d="M378 116 q6 -8 12 0 t12 0" fill="none" stroke="{b_mol1_ORA}" stroke-width="3"/>', arrow(360, 108, 380, 114, 1.8),
      txt(276, 144, 'zerfallene', 'middle', 13, False, '#495057'), txt(276, 159, 'Zelle', 'middle', 13, False, '#495057'), txt(360, 176, 'freie DNA', 'middle', 14, True)]
# transduction: phage on a bacterium injecting (bacterial) DNA
b_mol1_hx = ' '.join(f'{630 + 17*math.cos(math.radians(a)):.1f},{63 + 17*math.sin(math.radians(a)):.1f}' for a in range(30, 390, 60))
b += [b_mol1_rod(584, 104), f'<polygon points="{b_mol1_hx}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>',
      f'<path d="M622 61 q4 -6 8 0 t8 0" fill="none" stroke="{b_mol1_ORA}" stroke-width="3"/>',
      rect(626, 75, 8, 24, '#dee2e6', INK, 1.8, 2), line(626, 99, 614, 106, INK, 2), line(634, 99, 646, 106, INK, 2),
      line(630, 99, 630, 118, b_mol1_ORA, 2.5), f'<path d="M630 118 q6 6 0 10 t2 6" fill="none" stroke="{b_mol1_ORA}" stroke-width="3"/>',
      txt(606, 62, 'Phage mit', 'end', 13, False, '#495057'), txt(606, 78, 'Bakterien-DNA', 'end', 13, False, '#495057'),
      txt(630, 176, 'Phage', 'middle', 14, True)]
# table
b_mol1_cols = (390, 510, 630)
b += [rect(14, 206, 692, 222, '#f8f9fa', '#dee2e6', 1.5, 10)]
b += [txt(b_mol1_c, 232, b_mol1_n, 'middle', 13, True) for b_mol1_c, b_mol1_n in zip(b_mol1_cols, ('Konjugation', 'Transformation', 'Transduktion'))]
b_mol1_rows = [('DNA-abbauendes Enzym', '(DNase)', (True, False, True)),
        ('Bakterienfilter', '(Viren und DNA passieren)', (False, True, True)),
        ('virendichter Filter', '(DNA passiert)', (False, True, False))]
for b_mol1_r, (b_mol1_t1, b_mol1_t2, b_mol1_ok) in enumerate(b_mol1_rows):
    b_mol1_y = 270 + b_mol1_r * 56
    b += [line(24, b_mol1_y - 26, 696, b_mol1_y - 26, '#dee2e6', 1.5), txt(28, b_mol1_y, b_mol1_t1, 'start', 14, True), txt(28, b_mol1_y + 18, b_mol1_t2, 'start', 13)]
    for b_mol1_c, b_mol1_o in zip(b_mol1_cols, b_mol1_ok):
        b += [(b_mol1_tick if b_mol1_o else b_mol1_cross)(b_mol1_c - 34, b_mol1_y + 4), txt(b_mol1_c - 20, b_mol1_y + 9, 'läuft' if b_mol1_o else 'blockiert', 'start', 14, True, b_mol1_GRN if b_mol1_o else b_mol1_RED)]
save('b-gentransfer-wege', 720, 440, b)

# b-transkriptionsblase: RNA polymerase opens the DNA, reads the template 3'->5', makes RNA 5'->3', DNA closes behind it
b_mol1_yu, b_mol1_yl = 150, 172               # upper (coding) and lower (template) strand of the closed DNA
b_mol1_bx0, b_mol1_bx1 = 330, 486             # bubble
def b_mol1_bub(b_mol1_y, b_mol1_dy):
    return f'M30 {b_mol1_y} H{b_mol1_bx0} C{b_mol1_bx0 + 30} {b_mol1_y + b_mol1_dy}, {b_mol1_bx1 - 30} {b_mol1_y + b_mol1_dy}, {b_mol1_bx1} {b_mol1_y} H690'
b = [rect(52, 136, 84, 50, '#dee2e6', 'none', 0, 6), txt(94, 126, 'Promotor', 'middle', 13, True),
     rect(606, 136, 84, 50, '#dee2e6', 'none', 0, 6), txt(648, 126, 'Terminator', 'middle', 13, True)]
b += [line(b_mol1_x, b_mol1_yu, b_mol1_x, b_mol1_yl, '#adb5bd', 2) for b_mol1_x in list(range(40, b_mol1_bx0, 14)) + list(range(b_mol1_bx1 + 8, 690, 14))]
b += [line(b_mol1_x, 196, b_mol1_x, 210, '#adb5bd', 2) for b_mol1_x in range(368, 452, 12)]
b_mol1_rna = f'M228 62 C 270 70, 300 100, 330 130 S 350 196, 370 196 H452'
b += [f'<path d="{b_mol1_rna}" fill="none" stroke="{b_mol1_RED}" stroke-width="5" stroke-linecap="round"/>',
      f'<path d="{b_mol1_bub(b_mol1_yu, -56)}" fill="none" stroke="{b_mol1_DBL}" stroke-width="5"/>',
      f'<path d="{b_mol1_bub(b_mol1_yl, 56)}" fill="none" stroke="{b_mol1_GRY}" stroke-width="5"/>',
      f'<ellipse cx="410" cy="164" rx="84" ry="74" fill="#b2f2bb" fill-opacity=".38" stroke="{INK}" stroke-width="2.2"/>',
      txt(410, 258, 'RNA-Polymerase', 'middle', 14, True, '#2b8a3e'),
      txt(22, b_mol1_yu + 5, '5′', 'end', 14, True, b_mol1_DBL), txt(698, b_mol1_yu + 5, '3′', 'start', 14, True, b_mol1_DBL),
      txt(22, b_mol1_yl + 10, '3′', 'end', 14, True, '#495057'), txt(698, b_mol1_yl + 10, '5′', 'start', 14, True, '#495057'),
      txt(232, b_mol1_yu - 12, 'codierender Strang', 'middle', 13, True, b_mol1_DBL), txt(232, b_mol1_yl + 26, 'Matrizenstrang', 'middle', 13, True, '#495057'),
      txt(218, 60, '5′', 'end', 15, True, b_mol1_RED), txt(240, 46, 'mRNA', 'start', 14, True, b_mol1_RED),
      lab(452, 196, 530, 250, '3′-Ende wächst'),
      arrow(360, 52, 470, 52, 3), txt(415, 40, 'Laufrichtung', 'middle', 14, True)]
b[-2] = b[-2].replace('<text ', f'<text fill="{b_mol1_RED}" font-weight="800" ', 1)
# inset with three bases
b += [rect(30, 236, 290, 94, '#f8f9fa', '#dee2e6', 1.5, 8)]
for b_mol1_k, (b_mol1_name, b_mol1_seq, b_mol1_col) in enumerate((('codierender Strang', '5′-ATG-3′', b_mol1_DBL), ('mRNA', '5′-AUG-3′', b_mol1_RED), ('Matrize', '3′-TAC-5′', '#495057'))):
    b += [txt(176, 262 + 26 * b_mol1_k, b_mol1_name, 'end', 13, False, b_mol1_col), txt(190, 262 + 26 * b_mol1_k, b_mol1_seq, 'start', 15, True, b_mol1_col)]
save('b-transkriptionsblase', 720, 340, b)

# b-mrna-reifung: gene -> pre-mRNA (cap, poly-A) -> spliced mature mRNA; alternative splicing gives two variants
b_mol1_EX = {'E1': ('#4dabf7', 50), 'E2': ('#51cf66', 40), 'E3': ('#ff922b', 50), 'E4': ('#9775fa', 60)}
b_mol1_IN = 66
def b_mol1_exon(b_mol1_x, b_mol1_y, b_mol1_name, h=24):
    b_mol1_col, w = b_mol1_EX[b_mol1_name]
    return rect(b_mol1_x, b_mol1_y - h / 2, w, h, b_mol1_col, INK, 1.8, 4) + txt(b_mol1_x + w / 2, b_mol1_y + 5, b_mol1_name, 'middle', 13, True, INK), b_mol1_x + w
def b_mol1_mrna(b_mol1_x, b_mol1_y, exons, cap=True, tail=True):
    """Spliced mRNA: cap, exons back to back, poly-A; returns (svg, right end)."""
    b_mol1_s = ''; b_mol1_x0 = b_mol1_x
    for e in exons:
        b_mol1_t, b_mol1_x = b_mol1_exon(b_mol1_x, b_mol1_y, e); b_mol1_s += b_mol1_t
    b_mol1_s = line(b_mol1_x0 - 8, b_mol1_y, b_mol1_x + 6, b_mol1_y, b_mol1_RED, 3) + b_mol1_s
    if cap: b_mol1_s += ring(b_mol1_x0 - 12, b_mol1_y, 7, INK, 1.5, '#495057')
    if tail: b_mol1_s += txt(b_mol1_x + 8, b_mol1_y + 5, 'AAAA', 'start', 13, True, b_mol1_RED); b_mol1_x += 50
    return b_mol1_s, b_mol1_x
def b_mol1_gene(b_mol1_x, b_mol1_y, base_col, w=3):
    b_mol1_s = ''; segs = []
    for b_mol1_k, e in enumerate(('E1', 'E2', 'E3', 'E4')):
        b_mol1_t, x1 = b_mol1_exon(b_mol1_x, b_mol1_y, e); segs.append(b_mol1_t); b_mol1_x = x1
        if b_mol1_k < 3: segs.insert(0, line(b_mol1_x, b_mol1_y, b_mol1_x + b_mol1_IN, b_mol1_y, base_col, w)); b_mol1_x += b_mol1_IN
    return ''.join(segs), b_mol1_x
b_mol1_gx = 196
b = [txt(20, 78, 'Gen (DNA)', 'start', 14, True), txt(20, 178, 'Vorläufer-', 'start', 14, True), txt(20, 196, 'mRNA', 'start', 14, True), txt(20, 278, 'reife mRNA', 'start', 14, True)]
b_mol1_g, b_mol1_xe = b_mol1_gene(b_mol1_gx, 74, '#495057')
b += [line(116, 74, b_mol1_xe + 20, 74, '#495057', 3), rect(116, 62, b_mol1_gx - 116, 24, '#dee2e6', INK, 1.8, 4), txt((116 + b_mol1_gx) / 2, 79, 'Promotor', 'middle', 13), b_mol1_g,
      f'<path d="M{b_mol1_gx} 60 V42 H{b_mol1_gx + 16}" fill="none" stroke="{INK}" stroke-width="2.2"/><polygon points="{b_mol1_gx+24},42 {b_mol1_gx+14},36 {b_mol1_gx+14},48" fill="{INK}"/>',
      txt(b_mol1_gx + 30, 47, 'Start', 'start', 13, True)]
b += [txt(b_mol1_gx + 50 + b_mol1_IN / 2, 102, 'Intron', 'middle', 13, False, '#495057')]
b += [arrow(420, 98, 420, 160, 2.2), txt(430, 134, 'Transkription', 'start', 13, True)]
b_mol1_g, b_mol1_xe2 = b_mol1_gene(b_mol1_gx, 182, b_mol1_RED)
b += [b_mol1_g, ring(b_mol1_gx - 8, 182, 7, INK, 1.5, '#495057'), txt(b_mol1_xe2 + 6, 187, 'AAAA…', 'start', 13, True, b_mol1_RED),
      txt(b_mol1_gx - 8, 214, 'Kappe (5′)', 'middle', 13, True), txt(b_mol1_xe2 + 30, 214, 'Poly-A-Schwanz (3′)', 'middle', 13, True)]
b += [arrow(420, 200, 420, 258, 2.2), txt(430, 234, 'Spleißen', 'start', 13, True)]
for b_mol1_k in range(3):
    b_mol1_x = 570 + b_mol1_k * 54
    b += [ring(b_mol1_x - 6, 252, 11, b_mol1_RED, 2.5, 'none'), f'<path d="M{b_mol1_x - 6} 263 q6 6 12 1 t12 1" fill="none" stroke="{b_mol1_RED}" stroke-width="2.5" stroke-linecap="round"/>',
          dots([(b_mol1_x - 6, 263)], 3.5, b_mol1_RED)]   # lariat: loop closed at the branch point (dot), free 3' tail
b.append(txt(624, 290, 'Introns entfernt', 'middle', 13, False, '#495057'))
b_mol1_s, b_mol1_xm = b_mol1_mrna(b_mol1_gx, 276, ('E1', 'E2', 'E3', 'E4'))
b += [b_mol1_s, arrow(b_mol1_xm + 6, 276, b_mol1_xm + 50, 276, 2.2), txt(b_mol1_xm + 28, 298, 'durch die', 'middle', 13), txt(b_mol1_xm + 28, 314, 'Kernpore', 'middle', 13)]
b += [line(14, 330, 706, 330, '#ced4da', 1.5), txt(20, 356, 'alternatives Spleißen', 'start', 15, True)]
for b_mol1_x0, b_mol1_exs, b_mol1_nb, b_mol1_name in ((60, ('E1', 'E2', 'E3', 'E4'), 11, 'Variante 1'), (420, ('E1', 'E3', 'E4'), 8, 'Variante 2')):
    b_mol1_s, b_mol1_xr = b_mol1_mrna(b_mol1_x0 + 30, 392, b_mol1_exs)
    b += [b_mol1_s, txt(b_mol1_x0 + 30 - 12, 374, b_mol1_name + ': ' + '–'.join(b_mol1_exs), 'start', 13, True),
          arrow(b_mol1_x0 + 50, 410, b_mol1_x0 + 50, 438, 2)]
    b += [dots([(b_mol1_x0 + 72 + b_mol1_k * 15, 450 + 5 * math.sin(b_mol1_k * 1.3)) for b_mol1_k in range(b_mol1_nb)], 6.5, '#2f9e44'),
          txt(b_mol1_x0 + 72 + b_mol1_nb * 15 + 4, 455, 'Protein', 'start', 13)]
save('b-mrna-reifung', 720, 480, b)

# Biologie, mol2
# ---------------------------------------------------------------- Biology: genetic code, mutations, PCR (BN5, BN6, BT1)
b_mol2_RED, b_mol2_GRN, b_mol2_BLU, b_mol2_ORA, b_mol2_GRY = '#c92a2a', '#2b8a3e', '#1864ab', '#e8590c', '#868e96'
def b_mol2_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Arrow in any colour, head at (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(a - .45), y2 - head*math.sin(a - .45)), (x2 - head*math.cos(a + .45), y2 - head*math.sin(a + .45))]
    return line(x1, y1, x2 - 0.6*head*math.cos(a), y2 - 0.6*head*math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def b_mol2_head(x, y, ang, col, head=9):
    """Arrowhead alone, tip at (x, y), pointing in direction ang (radians)."""
    p = [(x, y), (x - head*math.cos(ang - .45), y - head*math.sin(ang - .45)), (x - head*math.cos(ang + .45), y - head*math.sin(ang + .45))]
    return f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in p)}" fill="{col}"/>'

# b-codesonne: the standard genetic code as a sun, first base (5′) inside, third base (3′) outside
b_mol2_CX, b_mol2_CY = 320, 362
b_mol2_R = (0, 66, 132, 200, 286)
b_mol2_AA3 = {'F': 'Phe', 'L': 'Leu', 'S': 'Ser', 'Y': 'Tyr', '*': 'Stopp', 'C': 'Cys', 'W': 'Trp', 'P': 'Pro', 'H': 'His', 'Q': 'Gln',
              'R': 'Arg', 'I': 'Ile', 'M': 'Met', 'T': 'Thr', 'N': 'Asn', 'K': 'Lys', 'V': 'Val', 'A': 'Ala', 'D': 'Asp', 'E': 'Glu', 'G': 'Gly'}
# standard code (NCBI table 1), codons in the order U C A G for the first, second and third base
b_mol2_CODE = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
def b_mol2_pt(r, th): return (b_mol2_CX + r * math.sin(math.radians(th)), b_mol2_CY - r * math.cos(math.radians(th)))
def b_mol2_sector(r0, r1, a0, a1, fill, stroke='#adb5bd', sw=1.2):
    """Ring sector between radii r0, r1 and angles a0, a1 (degrees, clockwise from the top)."""
    big = 1 if a1 - a0 > 180 else 0
    (x0, y0), (x1, y1) = b_mol2_pt(r1, a0), b_mol2_pt(r1, a1)
    if r0 == 0:
        d = f'M{b_mol2_CX} {b_mol2_CY} L{x0:.1f} {y0:.1f} A{r1} {r1} 0 {big} 1 {x1:.1f} {y1:.1f}Z'
    else:
        (x2, y2), (x3, y3) = b_mol2_pt(r0, a1), b_mol2_pt(r0, a0)
        d = f'M{x0:.1f} {y0:.1f} A{r1} {r1} 0 {big} 1 {x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} A{r0} {r0} 0 {big} 0 {x3:.1f} {y3:.1f}Z'
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def b_mol2_letter(r, th, s, size, col=INK):
    x, y = b_mol2_pt(r, th)
    return txt(f'{x:.1f}', f'{y + size * .36:.1f}', s, 'middle', size, True, col)
def b_mol2_radial(r, th, s, size, col=INK):
    """Text centred at radius r, running along the radius, never upside down."""
    x, y = b_mol2_pt(r, th)
    rot = th - 90 if th <= 180 else th + 90
    return (f'<text transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})" x="0" y="{size * .36:.1f}" text-anchor="middle" '
            f'font-size="{size}" font-weight="800" fill="{col}">{s}</text>')
b_mol2_ex = 'UGG'   # example path, blue
b = []
for i, b1 in enumerate('UCAG'):
    b.append(b_mol2_sector(0, b_mol2_R[1], 90 * i, 90 * i + 90, '#e7f5ff' if b1 == 'U' else '#e9ecef'))
    for j, b2 in enumerate('UCAG'):
        a = 90 * i + 22.5 * j
        b.append(b_mol2_sector(b_mol2_R[1], b_mol2_R[2], a, a + 22.5, '#d0ebff' if b1 + b2 == 'UG' else '#f1f3f5'))
        for k, b3 in enumerate('UCAG'):
            cod, aa = b1 + b2 + b3, b_mol2_CODE[16 * i + 4 * j + k]
            fill = '#a5d8ff' if cod == b_mol2_ex else '#ffc9c9' if aa == '*' else '#b2f2bb' if cod == 'AUG' else '#f8f9fa'
            b.append(b_mol2_sector(b_mol2_R[2], b_mol2_R[3], a + 5.625 * k, a + 5.625 * (k + 1), fill))
        # amino-acid band: one sector per run of equal amino acids inside this second-base sector
        k = 0
        while k < 4:
            aa = b_mol2_CODE[16 * i + 4 * j + k]; n = 1
            while k + n < 4 and b_mol2_CODE[16 * i + 4 * j + k + n] == aa: n += 1
            a0, a1 = a + 5.625 * k, a + 5.625 * (k + n)
            b_mol2_cods = [b1 + b2 + 'UCAG'[k + m] for m in range(n)]
            col = b_mol2_RED if aa == '*' else b_mol2_GRN if aa == 'M' else b_mol2_BLU if b_mol2_ex in b_mol2_cods else INK
            fill = '#ffe3e3' if aa == '*' else '#d3f9d8' if aa == 'M' else '#ffffff'
            b.append(b_mol2_sector(b_mol2_R[3], b_mol2_R[4], a0, a1, fill))
            b.append(b_mol2_radial(220 if aa == 'M' else 229, (a0 + a1) / 2, b_mol2_AA3[aa], 16, col))
            if aa == 'M': b.append(b_mol2_radial(262, (a0 + a1) / 2, 'Start', 13, b_mol2_GRN))
            k += n
# letters on top of all sectors
for i, b1 in enumerate('UCAG'):
    b.append(b_mol2_letter(38, 90 * i + 45, b1, 32, b_mol2_BLU if b1 == 'U' else INK))
    for j, b2 in enumerate('UCAG'):
        b.append(b_mol2_letter(100, 90 * i + 22.5 * j + 11.25, b2, 22, b_mol2_BLU if b1 + b2 == 'UG' else INK))
        for k, b3 in enumerate('UCAG'):
            b.append(b_mol2_letter(167, 90 * i + 22.5 * j + 5.625 * (k + .5), b3, 16, b_mol2_BLU if b1 + b2 + b3 == b_mol2_ex else INK))
for q in range(4):   # quarter borders drawn strong
    x1, y1 = b_mol2_pt(b_mol2_R[4], 90 * q)
    b.append(line(b_mol2_CX, b_mol2_CY, f'{x1:.1f}', f'{y1:.1f}', INK, 1.8))
b += [ring(b_mol2_CX, b_mol2_CY, r, INK, 1.8) for r in b_mol2_R[1:]]
b += [b_mol2_arr(b_mol2_CX, b_mol2_CY, b_mol2_CX, b_mol2_CY - b_mol2_R[4] - 34, INK, 3, 13),
      ring(b_mol2_CX, b_mol2_CY, 5, INK, 1, INK),
      txt(b_mol2_CX + 12, 36, '5′ → 3′: innen beginnen', 'start', 15, True),
      txt(16, 662, '1. Base innen, 2. Mitte, 3. außen', 'start', 14),
      txt(16, 682, 'Beispiel (blau): U → G → G = Trp', 'start', 14, False, b_mol2_BLU),
      txt(624, 662, 'grün: Start (AUG = Met)', 'end', 14, False, b_mol2_GRN),
      txt(624, 682, 'rot: Stopp (UAA, UAG, UGA)', 'end', 14, False, b_mol2_RED)]
save('b-codesonne', 640, 696, b)

# b-trna-beladung: synthetase charges a tRNA with Trp; the anticodon 3′-ACC-5′ pairs antiparallel with the codon 5′-UGG-3′
def b_mol2_clover(cx, top, s=1.0, col='#9775fa', fill='#e5dbff', w=3):
    """Cloverleaf tRNA, acceptor stem on top; mirrored so the 3′ end is on the left (anticodon read 3′→5′ left to right).
    Returns svg and the y of the anticodon base row."""
    g = lambda v: v * s
    sw = f'stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    jy = top + g(96)                                     # junction of the arms
    o = [f'<path d="M{cx - g(10)} {top} V{jy - g(8)} H{cx - g(58)} M{cx + g(10)} {top + g(14)} V{jy - g(8)} H{cx + g(58)} '
         f'M{cx - g(58)} {jy + g(8)} H{cx - g(10)} V{jy + g(50)} M{cx + g(58)} {jy + g(8)} H{cx + g(10)} V{jy + g(50)}" {sw}/>']
    for i in range(4):                                   # base-pair rungs in the stems
        y = top + g(22 + i * 16); o.append(line(cx - g(10), y, cx + g(10), y, col, max(1, w * .5)))
        y = jy + g(18 + i * 9) if i < 3 else None
        if y: o.append(line(cx - g(10), y, cx + g(10), y, col, max(1, w * .5)))
    for i in range(3):
        for sx in (-1, 1):
            x = cx + sx * g(22 + i * 12); o.append(line(x, jy - g(8), x, jy + g(8), col, max(1, w * .5)))
    o += [ring(cx - g(80), jy, g(22), col, w, fill), ring(cx + g(80), jy, g(22), col, w, fill),
          f'<path d="M{cx - g(10)} {jy + g(50)} C{cx - g(46)} {jy + g(60)} {cx - g(46)} {jy + g(100)} {cx - g(30)} {jy + g(106)} '
          f'H{cx + g(30)} C{cx + g(46)} {jy + g(100)} {cx + g(46)} {jy + g(60)} {cx + g(10)} {jy + g(50)}" {sw}/>']
    return ''.join(o), jy + g(106)
b_mol2_tx = 400
b_mol2_cl, b_mol2_ay = b_mol2_clover(b_mol2_tx, 70, 1.0)
b = [b_mol2_cl,
     line(b_mol2_tx - 10, 70, b_mol2_tx - 10, 52, '#9775fa', 3), ring(b_mol2_tx - 10, 34, 18, INK, 2, '#ffa94d'), txt(b_mol2_tx - 10, 39, 'Trp', 'middle', 13, True),
     txt(b_mol2_tx - 24, 66, 'CCA-3′', 'end', 14, True), txt(b_mol2_tx + 20, 90, '5′', 'start', 14, True),
     txt(b_mol2_tx + 32, 39, 'Aminosäure am 3′-Ende', 'start', 13)]
# anticodon (3′-ACC-5′ from left to right) and codon (5′-UGG-3′); pairs A–U, C–G, C–G
b_mol2_mx = [b_mol2_tx - 32, b_mol2_tx, b_mol2_tx + 32]
for x, ac, co in zip(b_mol2_mx, 'ACC', 'UGG'):
    b += [rect(x - 13, b_mol2_ay - 12, 26, 26, '#e5dbff', INK, 1.8, 4), txt(x, b_mol2_ay + 7, ac, 'middle', 16, True),
          line(x, b_mol2_ay + 16, x, b_mol2_ay + 34, INK, 2, '3 3'),
          rect(x - 13, b_mol2_ay + 36, 26, 26, '#ffe8cc', INK, 1.8, 4), txt(x, b_mol2_ay + 55, co, 'middle', 16, True)]
b_mol2_my = b_mol2_ay + 49
b += [txt(b_mol2_mx[0] - 22, b_mol2_ay + 7, '3′', 'end', 14, True), txt(b_mol2_mx[2] + 22, b_mol2_ay + 7, '5′', 'start', 14, True),
      txt(b_mol2_mx[0] - 46, b_mol2_ay - 20, 'Anticodon', 'end', 14, True),
      line(262, b_mol2_my, b_mol2_mx[0] - 14, b_mol2_my, b_mol2_ORA, 4), line(b_mol2_mx[2] + 14, b_mol2_my, 580, b_mol2_my, b_mol2_ORA, 4),
      txt(252, b_mol2_my + 5, '5′', 'end', 14, True), txt(590, b_mol2_my + 5, '3′', 'start', 14, True), txt(300, b_mol2_my - 10, 'mRNA', 'middle', 14, True),
      f'<rect x="{b_mol2_mx[0] - 19}" y="{b_mol2_ay + 30}" width="102" height="38" rx="7" fill="none" stroke="{b_mol2_ORA}" stroke-width="2.5"/>',
      txt(b_mol2_tx, b_mol2_ay + 90, 'Codon', 'middle', 14, True)]
# synthetase on the left
b += [f'<path d="M30 165 C26 118 92 100 135 108 C190 118 212 160 198 196 C184 236 110 246 70 228 C40 214 32 190 30 165Z" fill="#e5dbff" stroke="{INK}" stroke-width="2.5"/>',
      ring(76, 152, 18, INK, 2, '#ffa94d'), txt(76, 157, 'Trp', 'middle', 13, True),
      b_mol2_clover(146, 128, .4, '#9775fa', '#f3f0ff', 2)[0],
      txt(118, 266, 'Synthetase', 'middle', 15, True), txt(118, 285, '(je Aminosäure eine)', 'middle', 13),
      b_mol2_arr(34, 68, 60, 112, INK, 2.2), txt(18, 60, 'ATP', 'start', 14, True),
      b_mol2_arr(120, 106, 132, 70, INK, 2.2), txt(110, 60, 'AMP + Diphosphat', 'start', 14, True),
      b_mol2_arr(206, 150, 296, 118, INK, 3), txt(212, 188, 'beladen', 'start', 14, True)]
b += [rect(520, 140, 154, 100, '#f8f9fa', '#adb5bd', 1.5, 10), txt(597, 166, 'Das Ribosom prüft', 'middle', 14),
      txt(597, 186, 'nur: Passt das', 'middle', 14), txt(597, 206, 'Anticodon zum', 'middle', 14), txt(597, 226, 'Codon?', 'middle', 14)]
save('b-trna-beladung', 680, 400, b)

# b-ribosom-stellen: one elongation cycle, sites E, P, A from 5′ to 3′; chain moves from the P-site tRNA to the A-site tRNA
b_mol2_BEAD = {'Met': '#ffd43b', 'Ala': '#8ce99a', 'Trp': '#ff8787', 'Lys': '#74c0fc'}
def b_mol2_trna(x, y0, beads=(), up=False):
    """tRNA body from y0 down to y0 + 56 at x; beads listed from the attached one outward (N-terminus last)."""
    o = [rect(x - 9, y0, 18, 56, '#d0bfff', INK, 2, 5)]
    for n, aa in enumerate(beads):
        by = y0 - 10 - n * 19
        if n: o.append(line(x, by + 19, x, by, INK, 2.5))
        o.append(ring(x, by, 9, INK, 1.8, b_mol2_BEAD[aa]))
    return ''.join(o)
b_mol2_COD = ['GCU', 'UGG', 'AAA', 'CUG']
def b_mol2_ribo(b_mol2_X0, shift):
    b_mol2_cen = lambda i: b_mol2_X0 + 46 + 46 * i
    xl = b_mol2_cen(shift) - 28
    o = [rect(xl, 140, 148, 112, '#ffd8a8', INK, 2.5, 34)]
    for i in range(3): o.append(rect(b_mol2_cen(shift + i) - 19, 168, 38, 84, '#fff4e6', '#e8590c', 1.2, 6))
    o += [rect(xl, 262, 148, 40, '#ffe8cc', INK, 2.5, 18),
          line(b_mol2_X0 + 22, 257, b_mol2_X0 + 216, 257, b_mol2_ORA, 4), txt(b_mol2_X0 + 14, 262, '5′', 'end', 14, True), txt(b_mol2_X0 + 222, 262, '3′', 'start', 14, True)]
    o += [txt(b_mol2_cen(i), 286, c, 'middle', 14, True) for i, c in enumerate(b_mol2_COD)]
    o += [txt(b_mol2_cen(shift + i), 324, s, 'middle', 16, True) for i, s in enumerate('EPA')]
    return ''.join(o), b_mol2_cen
b = []
for k, b_mol2_title in enumerate(['1. tRNA kommt an', '2. Peptidbindung', '3. Weiterrücken']):
    b_mol2_X0 = 6 + k * 250
    b_mol2_rb, b_mol2_cen = b_mol2_ribo(b_mol2_X0, 1 if k == 2 else 0)
    b += [txt(b_mol2_X0 + 120, 28, b_mol2_title, 'middle', 15, True), b_mol2_rb]
    if k < 2: b.append(b_mol2_arr(b_mol2_X0 + 236, 110, b_mol2_X0 + 256, 110, INK, 2.5))
    if k == 0:
        b += [b_mol2_trna(b_mol2_cen(1), 196, ['Trp', 'Ala', 'Met']), txt(b_mol2_cen(1) + 4, 128, 'N-Terminus', 'end', 13, True),
              b_mol2_trna(b_mol2_cen(2), 76, ['Lys']), b_mol2_arr(b_mol2_cen(2), 138, b_mol2_cen(2), 166, INK, 2.2)]
    if k == 1:
        b += [b_mol2_trna(b_mol2_cen(1), 196), b_mol2_trna(b_mol2_cen(2), 196, ['Lys', 'Trp', 'Ala', 'Met']), txt(b_mol2_cen(2), 108, 'N-Terminus', 'middle', 13, True),
              f'<polyline points="{b_mol2_cen(2)-9},176.5 {b_mol2_cen(2)-4.5},172 {b_mol2_cen(2)},181 {b_mol2_cen(2)+4.5},172 {b_mol2_cen(2)+9},176.5" fill="none" stroke="{b_mol2_RED}" stroke-width="2.4" stroke-linejoin="round"/>',
              line(b_mol2_cen(2) + 10, 178, b_mol2_X0 + 204, 86, INK, 1.4), txt(b_mol2_X0 + 210, 62, 'Peptidbindung', 'middle', 13, True), txt(b_mol2_X0 + 210, 80, '(rRNA)', 'middle', 13)]
    if k == 2:
        b += [b_mol2_trna(b_mol2_cen(2), 196, ['Lys', 'Trp', 'Ala', 'Met']), txt(b_mol2_cen(2), 108, 'N-Terminus', 'middle', 13, True),
              b_mol2_trna(b_mol2_cen(1) - 38, 66), b_mol2_arr(b_mol2_cen(1) - 14, 186, b_mol2_cen(1) - 34, 132, INK, 2.2),
              b_mol2_arr(b_mol2_X0 + 102, 344, b_mol2_X0 + 146, 344, INK, 2.5), txt(b_mol2_X0 + 158, 349, 'GTP', 'start', 13, True),
              txt(b_mol2_X0 + 124, 370, '1 Codon in Richtung 3′', 'middle', 13, True)]
save('b-ribosom-stellen', 760, 380, b)

# b-punktmutationen: original mRNA and four mutants: silent, missense, nonsense, frameshift by one inserted base
b_mol2_rows = [('Original', None, [('AUG', 'Met'), ('GAA', 'Glu'), ('AAA', 'Lys'), ('UGG', 'Trp'), ('CCU', 'Pro')], {}, ''),
               ('still', None, [('AUG', 'Met'), ('GAG', 'Glu'), ('AAA', 'Lys'), ('UGG', 'Trp'), ('CCU', 'Pro')], {(1, 2)}, 'ok'),
               ('Missense', None, [('AUG', 'Met'), ('GUA', 'Val'), ('AAA', 'Lys'), ('UGG', 'Trp'), ('CCU', 'Pro')], {(1, 1)}, 'mis'),
               ('Nonsense', None, [('AUG', 'Met'), ('UAA', 'Stopp'), ('AAA', ''), ('UGG', ''), ('CCU', '')], {(1, 0)}, 'non'),
               ('Raster-', 'verschiebung', [('AUG', 'Met'), ('GGA', 'Gly'), ('AAA', 'Lys'), ('AUG', 'Met'), ('GCC', 'Ala'), ('U…', '')], {(1, 0)}, 'shift')]
b = []
for r, (name, b_mol2_name2, b_mol2_cods, b_mol2_hits, b_mol2_kind) in enumerate(b_mol2_rows):
    y = 22 + r * 78
    b.append(txt(20, y + (24 if not b_mol2_name2 else 14), name, 'start', 15, True))
    if b_mol2_name2: b += [txt(20, y + 32, b_mol2_name2, 'start', 15, True), txt(20, y + 52, '(+1 Base)', 'start', 13)]
    for c, (cod, aa) in enumerate(b_mol2_cods):
        x = 186 + c * 80
        b_mol2_grey = b_mol2_kind == 'non' and c > 1
        b.append(rect(x, y, 70 if len(cod) == 3 else 30, 34, '#f8f9fa' if not b_mol2_grey else '#ffffff', '#adb5bd' if b_mol2_grey else INK, 1.6, 6))
        for p, base in enumerate(cod.rstrip('…')):
            bx = x + 14 + p * 21
            if (c, p) in b_mol2_hits: b.append(rect(bx - 9, y + 4, 18, 26, '#ffe066', 'none', 0, 3))
            b.append(txt(bx, y + 24, base, 'middle', 18, True, '#adb5bd' if b_mol2_grey else INK))
        if cod == 'U…': b.append(txt(x + 44, y + 24, '…', 'middle', 18, True))
        b_mol2_changed = b_mol2_kind in ('mis', 'shift') and aa and aa != b_mol2_rows[0][2][c][1]   # differs from the original at this position
        col = b_mol2_RED if aa == 'Stopp' else b_mol2_ORA if b_mol2_changed else b_mol2_GRN if b_mol2_kind == 'ok' else INK
        if aa: b.append(txt(x + 35, y + 56, aa, 'middle', 15, True, col))
    b_mol2_note = {'ok': ('✓ gleiches', 'Protein', b_mol2_GRN), 'mis': ('andere', 'Aminosäure', b_mol2_ORA), 'non': ('Kette bricht', 'früh ab', b_mol2_RED)}.get(b_mol2_kind)
    if b_mol2_note: b += [txt(588, y + 14, b_mol2_note[0], 'start', 14, True, b_mol2_note[2]), txt(588, y + 32, b_mol2_note[1], 'start', 14, True, b_mol2_note[2])]
b += [f'<path d="M266 402 v8 H660 v-8" fill="none" stroke="{b_mol2_ORA}" stroke-width="2"/>', txt(463, 432, 'alle folgenden Basen neu gruppiert', 'middle', 14, True, b_mol2_ORA)]
save('b-punktmutationen', 700, 446, b)

# b-chromosomenmutationen: deletion, duplication, inversion, reciprocal translocation of a chromosome A–H
b_mol2_SEG = {'A': '#ffc9c9', 'B': '#ffd8a8', 'C': '#ffec99', 'D': '#d8f5a2', 'E': '#b2f2bb', 'F': '#c5f6fa', 'G': '#d0bfff', 'H': '#fcc2d7',
              'M': '#dbe4ee', 'N': '#c3d1e0', 'O': '#adc0d4', 'P': '#9db3ca', 'Q': '#8ea7c0', 'R': '#7f9bb7'}
def b_mol2_chrom(x, y, segs, b_mol2_cen, sw=30, h=30, gap_after=None, mark=()):
    """Chromosome as a bar of lettered segments; b_mol2_cen = number of segments before the centromere.
    gap_after: index after which a small gap (lost piece) is shown; mark: indices outlined thick (dashed)."""
    o, b_mol2_xs = [], []
    for n, s in enumerate(segs):
        if n == b_mol2_cen: x += 14
        if gap_after is not None and n == gap_after + 1: x += 12
        rx = 10 if n in (0, len(segs) - 1) else 0
        o.append(rect(x, y, sw, h, b_mol2_SEG[s], INK, 1.8, rx))
        if n == 0 and rx: o.append(rect(x + sw / 2, y, sw / 2, h, b_mol2_SEG[s], 'none', 0, 0) + line(x + sw / 2, y, x + sw, y, INK, 1.8) + line(x + sw / 2, y + h, x + sw, y + h, INK, 1.8) + line(x + sw, y, x + sw, y + h, INK, 1.8))
        if n == len(segs) - 1 and rx: o.append(rect(x, y, sw / 2, h, b_mol2_SEG[s], 'none', 0, 0) + line(x, y, x + sw / 2, y, INK, 1.8) + line(x, y + h, x + sw / 2, y + h, INK, 1.8) + line(x, y, x, y + h, INK, 1.8))
        if n in mark: o.append(f'<rect x="{x + 2}" y="{y + 2}" width="{sw - 4}" height="{h - 4}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="4 3"/>')
        o.append(txt(x + sw / 2, y + h / 2 + 6, s, 'middle', 16, True))
        b_mol2_xs.append(x); x += sw
        if n == b_mol2_cen - 1: o.append(rect(x, y + h / 2 - 6, 14, 12, '#868e96', 'none', 0, 3))
    return ''.join(o), b_mol2_xs
def b_mol2_clen(n, gap=False): return n * 30 + 14 + (12 if gap else 0)
b = [txt(24, 44, 'normal', 'start', 15, True), b_mol2_chrom(360 - b_mol2_clen(8) / 2, 24, 'ABCDEFGH', 4)[0]]
b += [rect(14, 86, 340, 134, '#ffffff', '#ced4da', 1.5, 12), rect(366, 86, 340, 134, '#ffffff', '#ced4da', 1.5, 12),
      rect(14, 232, 340, 200, '#ffffff', '#ced4da', 1.5, 12), rect(366, 232, 340, 200, '#ffffff', '#ced4da', 1.5, 12)]
# deletion
b.append(txt(30, 112, 'Deletion', 'start', 15, True))
b_mol2_cs, b_mol2_xs = b_mol2_chrom(184 - b_mol2_clen(7, True) / 2, 140, 'ABDEFGH', 3, gap_after=1)
b += [b_mol2_cs, f'<g opacity=".5">{rect(b_mol2_xs[1] + 21, 96, 30, 30, b_mol2_SEG["C"], INK, 1.8, 0)}{txt(b_mol2_xs[1] + 36, 117, "C", "middle", 16, True)}</g>',
      txt(b_mol2_xs[1] + 58, 118, '✗', 'start', 20, True, b_mol2_RED), txt(b_mol2_xs[1] + 80, 116, 'fehlt', 'start', 13, True, b_mol2_RED),
      line(b_mol2_xs[1] + 36, 128, b_mol2_xs[1] + 36, 172, b_mol2_RED, 2, '3 3'),
      txt(184, 204, 'Genmenge verändert', 'middle', 14, True, b_mol2_RED)]
# duplication
b.append(txt(382, 112, 'Duplikation', 'start', 15, True))
b += [b_mol2_chrom(536 - b_mol2_clen(10) / 2, 140, 'ABCDEFEFGH', 4, mark=(6, 7))[0], txt(536, 204, 'Genmenge verändert', 'middle', 14, True, b_mol2_RED)]
# inversion
b.append(txt(30, 258, 'Inversion', 'start', 15, True))
b_mol2_cs, b_mol2_xs = b_mol2_chrom(184 - b_mol2_clen(8) / 2, 312, 'ADCBEFGH', 4)
b += [b_mol2_cs, f'<path d="M{b_mol2_xs[3] + 22} 306 C{b_mol2_xs[3] + 14} 274 {b_mol2_xs[1] + 16} 274 {b_mol2_xs[1] + 8} 306" fill="none" stroke="{INK}" stroke-width="2.2"/>',
      b_mol2_head(b_mol2_xs[1] + 8, 307, math.radians(105), INK), b_mol2_head(b_mol2_xs[3] + 22, 307, math.radians(75), INK),
      txt(184, 404, 'Genmenge gleich (balanciert)', 'middle', 14, True, b_mol2_GRN)]
# reciprocal translocation, right ends aligned
b.append(txt(382, 258, 'Translokation (reziprok)', 'start', 15, True))
b_mol2_xe = 656
b_mol2_c1, b_mol2_x1s = b_mol2_chrom(b_mol2_xe - b_mol2_clen(8), 284, 'ABCDEFQR', 4)
b_mol2_c2, b_mol2_x2s = b_mol2_chrom(b_mol2_xe - b_mol2_clen(6), 346, 'MNOPGH', 3)
b += [b_mol2_c1, b_mol2_c2, f'<path d="M{b_mol2_xe + 6} 302 C{b_mol2_xe + 34} 312 {b_mol2_xe + 34} 348 {b_mol2_xe + 6} 360" fill="none" stroke="{INK}" stroke-width="2.2"/>',
      b_mol2_head(b_mol2_xe + 4, 301, math.radians(195), INK), b_mol2_head(b_mol2_xe + 4, 361, math.radians(165), INK),
      txt(536, 404, 'Genmenge gleich (balanciert)', 'middle', 14, True, b_mol2_GRN)]
save('b-chromosomenmutationen', 720, 446, b)

# b-pcr-produkte: the first three PCR cycles; primers with 3′ ends facing each other; exact-length strands from cycle 2, double strands from cycle 3
b_mol2_T0, b_mol2_T1 = 38, 62          # target region in sequence units (template 0 … 100)
def b_mol2_strand(b_mol2_X, y, u0, u1, col, new, three_right, w=4):
    """One strand from u0 to u1 at height y. A new strand of exact target length (green) ends in an arrowhead whose tip
    sits exactly on the target boundary; a long new strand ends in a ragged zigzag at its undefined 3′ end."""
    x0, x1 = b_mol2_X(u0), b_mol2_X(u1)
    if not new: return line(x0, y, x1, y, col, w)
    e, d = (x1, 1) if three_right else (x0, -1)        # 3′ end and its direction
    if col == b_mol2_GN:
        return line(x0 + (0 if three_right else 6), y, x1 - (6 if three_right else 0), y, col, w) + b_mol2_head(e, y, 0 if three_right else math.pi, col, 8)
    z = ' '.join(f'{e + d * 3 * i:.1f},{y + (0 if i == 0 else (-4 if i % 2 else 4))}' for i in range(4))
    return line(x0, y, x1, y, col, w) + f'<polyline points="{z}" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>'
def b_mol2_duplex(x0, y, s, top, bot, gap=12):
    """Small double strand; top runs 5′→3′ left to right, bottom 3′→5′. top/bot = (u0, u1, colour, new)."""
    b_mol2_X = lambda u: x0 + u * s
    o = [rect(b_mol2_X(b_mol2_T0), y - 5, (b_mol2_T1 - b_mol2_T0) * s, gap + 10, '#fff3bf', 'none', 0, 2)]
    o.append(b_mol2_strand(b_mol2_X, y, *top[:3], top[3], True))
    o.append(b_mol2_strand(b_mol2_X, y + gap, *bot[:3], bot[3], False))
    return ''.join(o)
b_mol2_K, b_mol2_RD, b_mol2_BL, b_mol2_GN = INK, '#e03131', '#1c7ed6', '#2f9e44'
b_mol2_OT, b_mol2_OB = (0, 100, b_mol2_K, False), (0, 100, b_mol2_K, False)
b_mol2_EF, b_mol2_ER = (b_mol2_T0, b_mol2_T1, b_mol2_GN, True), (b_mol2_T0, b_mol2_T1, b_mol2_GN, True)
def b_mol2_LF(end): return (b_mol2_T0, end, b_mol2_RD, True)    # long strand from the forward primer, open 3′ end
def b_mol2_LR(end): return (end, b_mol2_T1, b_mol2_BL, True)    # long strand from the reverse primer, open 3′ end
b = []
for y, name, n in [(70, 'Start', '1 Doppelstrang'), (172, 'Zyklus 1', '2 Doppelstränge'), (250, 'Zyklus 2', '4 Doppelstränge'), (330, 'Zyklus 3', '8 Doppelstränge')]:
    b += [txt(16, y, name, 'start', 15, True), txt(16, y + 19, n, 'start', 13)]
# start: separated strands with both primers bound
b_mol2_X = lambda u: 160 + u * 4.4
b += [rect(b_mol2_X(b_mol2_T0), 34, (b_mol2_T1 - b_mol2_T0) * 4.4, 76, '#fff3bf', 'none', 0, 4),
      line(b_mol2_X(0), 44, b_mol2_X(100), 44, INK, 3.5), line(b_mol2_X(0), 100, b_mol2_X(100), 100, INK, 3.5),
      txt(b_mol2_X(0) - 8, 49, '5′', 'end', 14, True), txt(b_mol2_X(100) + 8, 49, '3′', 'start', 14, True), txt(b_mol2_X(0) - 8, 105, '3′', 'end', 14, True), txt(b_mol2_X(100) + 8, 105, '5′', 'start', 14, True),
      b_mol2_arr(b_mol2_X(b_mol2_T1), 56, b_mol2_X(b_mol2_T1 - 9), 56, b_mol2_BL, 4, 11), b_mol2_arr(b_mol2_X(b_mol2_T0), 88, b_mol2_X(b_mol2_T0 + 9), 88, b_mol2_RD, 4, 11),
      txt(b_mol2_X(b_mol2_T1) + 6, 76, 'Rückwärts-Primer', 'start', 13, True, b_mol2_BL), txt(b_mol2_X(b_mol2_T0) - 6, 76, 'Vorwärts-Primer', 'end', 13, True, b_mol2_RD),
      txt(b_mol2_X(50), 128, '3′-Enden zeigen aufeinander zu', 'middle', 13, True)]
# cycle 1
b += [b_mol2_duplex(160, 160, 2.3, b_mol2_OT, b_mol2_LR(14)), b_mol2_duplex(440, 160, 2.3, b_mol2_LF(84), b_mol2_OB),
      txt(160 + 14 * 2.3, 196, 'lang, offenes Ende', 'start', 13, True, b_mol2_BL), txt(440 + 84 * 2.3, 196, 'lang, offenes Ende', 'end', 13, True, b_mol2_RD)]
# cycle 2: two duplexes keep the old strands, two have a strand of exactly the target length
b_mol2_S = 1.32
for c, (t, u) in enumerate([(b_mol2_OT, b_mol2_LR(20)), (b_mol2_EF, b_mol2_LR(14)), (b_mol2_LF(84), b_mol2_ER), (b_mol2_LF(80), b_mol2_OB)]):
    b.append(b_mol2_duplex(150 + c * 140, 240, b_mol2_S, t, u))
b += [txt(150 + 140 * 1.5 + 50 * b_mol2_S, 282, 'neu: genau von Primer zu Primer (grün)', 'middle', 13, True, b_mol2_GN)]
# cycle 3: eight duplexes, the two of exact length boxed
b_mol2_C3 = [[(b_mol2_OT, b_mol2_LR(18)), (b_mol2_EF, b_mol2_LR(14)), (b_mol2_EF, b_mol2_LR(20)), (b_mol2_EF, b_mol2_ER)],
             [(b_mol2_LF(82), b_mol2_OB), (b_mol2_LF(84), b_mol2_ER), (b_mol2_LF(80), b_mol2_ER), (b_mol2_EF, b_mol2_ER)]]
for rr, row in enumerate(b_mol2_C3):
    for c, (t, u) in enumerate(row): b.append(b_mol2_duplex(150 + c * 140, 318 + rr * 36, b_mol2_S, t, u))
b += [rect(150 + 3 * 140 + 30 * b_mol2_S, 304, 40 * b_mol2_S, 78, 'none', b_mol2_GN, 2.5, 8),
      txt(616, 400, '2 von 8 Doppelsträngen', 'middle', 13, True, b_mol2_GN),
      txt(616, 418, 'genau Ziellänge', 'middle', 13, True, b_mol2_GN),
      txt(16, 448, 'Nach n Zyklen: 2ⁿ Doppelstränge, davon 2ⁿ − 2n mit genau der Ziellänge.', 'start', 14, True)]
save('b-pcr-produkte', 720, 464, b)

# b-pcr-ct-kurven: real-time PCR, three samples 10 000 / 1000 / 100 copies, Ct 20 / 23,3 / 26,6, similar plateaus
b_mol2_X = lambda c: 90 + c * 13.5; b_mol2_Y = lambda f: 290 - f * 200
b_mol2_THR, b_mol2_SL = 0.15, 2.0
b = [line(90, 290, 640, 290, INK, 2.2), b_mol2_arr(90, 290, 90, 40, INK, 2.2),
     f'<text x="52" y="170" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 52 170)">Fluoreszenz (relativ)</text>',
     txt(b_mol2_X(40), 334, 'Zyklus', 'middle', 14, True)]
for c in range(0, 41, 5): b += [line(b_mol2_X(c), 290, b_mol2_X(c), 296, INK, 2), txt(b_mol2_X(c), 312, str(c), 'middle', 13)]
b += [line(90, b_mol2_Y(b_mol2_THR), 630, b_mol2_Y(b_mol2_THR), '#495057', 1.6, '7 5'), txt(98, b_mol2_Y(b_mol2_THR) - 8, 'Schwelle', 'start', 13, True, '#495057')]
b.append(curve([(b_mol2_X(c / 4), b_mol2_Y(0.012 + 0.004 * math.sin(c))) for c in range(0, 161)], '#adb5bd', 3))
b.append(txt(b_mol2_X(40), b_mol2_Y(0.012) - 10, 'Negativkontrolle', 'end', 13, True, '#868e96'))
for n, (b_mol2_ct, b_mol2_plat, col, name, row) in enumerate([(20, 1.0, '#1c3f94', '10 000 Kopien', 0), (23.3, .95, '#0ca678', '1000 Kopien', 1), (26.6, .98, '#4dabf7', '100 Kopien', 0)]):
    m = b_mol2_ct + b_mol2_SL * math.log(b_mol2_plat / b_mol2_THR - 1)       # logistic curve crossing the threshold exactly at b_mol2_ct
    f = lambda c: b_mol2_plat / (1 + math.exp(-(c - m) / b_mol2_SL))
    b += [line(b_mol2_X(b_mol2_ct), b_mol2_Y(b_mol2_THR), b_mol2_X(b_mol2_ct), 290, col, 1.6, '3 3'), curve([(b_mol2_X(c / 4), b_mol2_Y(f(c / 4))) for c in range(0, 161)], col, 3.5),
          ring(b_mol2_X(b_mol2_ct), b_mol2_Y(b_mol2_THR), 4.5, INK, 1.5, col),
          txt(b_mol2_X(b_mol2_ct), 340 + row * 20, 'Ct ≈ ' + str(b_mol2_ct).replace('.', ','), 'middle', 13, True, col),
          line(110, 66 + n * 22, 134, 66 + n * 22, col, 4), txt(142, 71 + n * 22, name, 'start', 13, True)]
b += [f'<path d="M{b_mol2_X(20)} 286 v-6 H{b_mol2_X(23.3)} v6" fill="none" stroke="{INK}" stroke-width="1.6"/>',
      line(b_mol2_X(21.65), 280, b_mol2_X(16), 216, INK, 1.2), txt(b_mol2_X(16) - 4, 198, '≈ 3,3 Zyklen = Faktor 10', 'end', 13, True), txt(b_mol2_X(16) - 4, 215, 'bei idealer Verdopplung', 'end', 13),
      txt(b_mol2_X(40), 50, 'Plateau: Primer und', 'end', 13, True), txt(b_mol2_X(40), 68, 'Nukleotide knapp', 'end', 13, True)]
save('b-pcr-ct-kurven', 680, 380, b)

# b-str-vaterschaft: STR gel, child has one maternal band (140) and one paternal band (152) found only in man B
b_mol2_LANES = [('Marker', [130, 140, 150, 160]), ('Mutter', [140, 148]), ('Kind', [140, 152]), ('Mann A', [144, 160]), ('Mann B', [152, 156]), ('Mann C', [136, 148])]
b_mol2_PINK, b_mol2_PAT = '#e64980', '#1c7ed6'
b_mol2_LX = lambda i: 160 + i * 66; b_mol2_BY = lambda L: 116 + (160 - L) * 6.4
b = [rect(124, 72, 400, 260, '#f1f3f5', INK, 2, 8)]
for i, (name, b_mol2_bands) in enumerate(b_mol2_LANES):
    b += [txt(b_mol2_LX(i), 60, name, 'middle', 14, True), rect(b_mol2_LX(i) - 22, 80, 44, 10, '#495057', 'none', 0, 2)]
    for L in b_mol2_bands:
        col = b_mol2_PINK if (L == 140 and name in ('Mutter', 'Kind')) else b_mol2_PAT if (L == 152 and name in ('Kind', 'Mann B')) else '#868e96' if name == 'Marker' else '#343a40'
        b.append(rect(b_mol2_LX(i) - 22, b_mol2_BY(L) - 4, 44, 8, col, 'none', 0, 2))
for L in (130, 140, 150, 160): b.append(txt(116, b_mol2_BY(L) + 5, f'{L} bp', 'end', 13))
b += [line(b_mol2_LX(2) + 24, b_mol2_BY(152), b_mol2_LX(4) - 24, b_mol2_BY(152), b_mol2_PAT, 1.8, '5 4'), line(b_mol2_LX(1) + 24, b_mol2_BY(140), b_mol2_LX(2) - 24, b_mol2_BY(140), b_mol2_PINK, 1.8, '5 4'),
      txt(116, 90, 'Taschen', 'end', 13, True), txt(544, 92, '−', 'middle', 22, True), txt(544, 330, '+', 'middle', 22, True),
      b_mol2_arr(544, 104, 544, 306, INK, 2.2),
      f'<text x="570" y="205" text-anchor="middle" font-size="13" font-weight="800" transform="rotate(90 570 205)">Wanderrichtung</text>']
b += [txt(b_mol2_LX(3), 360, '✗', 'middle', 22, True, b_mol2_RED), txt(b_mol2_LX(4), 360, '✓', 'middle', 22, True, b_mol2_GRN), txt(b_mol2_LX(5), 360, '✗', 'middle', 22, True, b_mol2_RED),
      rect(24, 376, 14, 10, b_mol2_PINK, 'none', 0, 2), txt(44, 386, 'von der Mutter', 'start', 13),
      rect(160, 376, 14, 10, b_mol2_PAT, 'none', 0, 2), txt(180, 386, 'vom Vater', 'start', 13),
      txt(616, 386, '✗ an diesem Ort ausgeschlossen', 'end', 13, True, b_mol2_RED), txt(616, 410, '✓ möglich', 'end', 13, True, b_mol2_GRN),
      txt(24, 410, 'Länge = 100 bp + 4 bp × Wiederholungen', 'start', 13)]
save('b-str-vaterschaft', 640, 420, b)

# Biologie, tech
# ---------------------------------------------------------------- Biology figures, group tech (BT2, BT3, BV1, BV2)
b_tech_RNA, b_tech_DNA, b_tech_DNA2, b_tech_GRY = '#e03131', '#1c7ed6', '#2f9e44', '#868e96'
def b_tech_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Straight arrow in any colour, head at (x2, y2)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, round(x2 - 0.6*head*math.cos(ang), 1), round(y2 - 0.6*head*math.sin(ang), 1), col, w, dash)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def b_tech_rot(x, y, text, size=14, bold=True, fill=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{fill}"{" font-weight=\"800\"" if bold else ""} transform="rotate(-90 {x} {y})">{text}</text>'
def b_tech_rand(seed):
    """Small deterministic pseudo-random generator (no import): returns a function giving floats in [0, 1)."""
    st = [seed]
    def nxt():
        st[0] = (st[0] * 1103515245 + 12345) % 2147483648
        return st[0] / 2147483648
    return nxt
def b_tech_ends(x0, x1, y, left, right, col=INK):
    """5′/3′ labels at both ends of a horizontal strand from x0 to x1."""
    return txt(x0 - 8, y + 5, left, 'end', 14, True, col) + txt(x1 + 8, y + 5, right, 'start', 14, True, col)

# b-cdna-herstellung: mRNA with poly-A tail, oligo-dT primer + reverse transcriptase, RNA-DNA hybrid with RNA degraded, double-stranded cDNA
def b_tech_cdna():
    X0, XA, X1 = 90, 410, 520                                   # strand start, start of the poly-A tail, strand end
    def wavy(y):
        pts = [(x, y + 4 * math.sin((x - X0) / 14)) for x in range(X0, XA + 1, 2)]
        return curve(pts + [(X1, y)], b_tech_RNA, 4)
    def letters(x0, x1, y, ch, col):
        n = 6; return ''.join(txt(x0 + (k + .5) * (x1 - x0) / n, y, ch, 'middle', 13, True, col) for k in range(n))
    def blob(x, y, t, rx=24):
        return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="14" fill="#adb5bd" stroke="{INK}" stroke-width="2"/>' + txt(x, y + 5, t, 'middle', 13, True)
    def head(n, y, t):
        return badge(30, y - 5, str(n)) + txt(52, y, t, 'start', 15, True)
    b = []
    # 1 mRNA
    y = 70
    b += [head(1, 34, 'mRNA'), wavy(y), letters(XA, X1, y - 9, 'A', b_tech_RNA), b_tech_ends(X0, X1, y, '5′', '3′', b_tech_RNA)]
    # 2 primer binds, RT extends its 3' end to the left
    y = 158
    b += [head(2, 120, 'Oligo-dT-Primer bindet an den Poly-A-Schwanz'), wavy(y), letters(XA, X1, y - 9, 'A', b_tech_RNA),
          txt(X0 - 8, y + 5, '5′', 'end', 14, True, b_tech_RNA), txt(X1 + 8, y + 5, '3′', 'start', 14, True, b_tech_RNA),
          line(XA, y + 24, X1, y + 24, b_tech_DNA, 4), letters(XA, X1, y + 44, 'T', b_tech_DNA),
          txt(X1 + 8, y + 29, '5′', 'start', 14, True, b_tech_DNA), blob(XA - 18, y + 24, 'RT'), txt(XA - 48, y + 29, '3′', 'end', 14, True, b_tech_DNA),
          b_tech_arr(XA - 74, y + 24, XA - 170, y + 24, INK, 2.5), txt(XA - 122, y + 48, 'RT verlängert nach links', 'middle', 13),
          txt(X1 + 30, y + 29, 'Primer', 'start', 13, False, b_tech_DNA)]
    # 3 RNA-DNA hybrid, RNA degraded
    y = 278
    sx = 240
    b += [head(3, 246, 'RNA-DNA-Hybrid'), line(X0, y, X1, y, b_tech_RNA, 4, '9 6'), line(X0, y + 22, X1, y + 22, b_tech_DNA, 4),
          b_tech_ends(X0, X1, y, '5′', '3′', b_tech_RNA), b_tech_ends(X0, X1, y + 22, '3′', '5′', b_tech_DNA),
          ring(sx - 6, y - 16, 5, INK, 2), ring(sx + 6, y - 16, 5, INK, 2), line(sx - 4, y - 11, sx + 8, y + 6, INK, 2), line(sx + 4, y - 11, sx - 8, y + 6, INK, 2),
          txt(sx + 20, y - 10, 'RNA wird abgebaut', 'start', 13, True, b_tech_RNA), txt(X1 + 30, y + 27, '1. DNA-Strang', 'start', 13, False, b_tech_DNA)]
    # 4 double-stranded cDNA: second strand 5' left -> 3' right, polymerase at its growing 3' end
    y = 382
    b += [head(4, 350, 'doppelsträngige cDNA'), line(X0, y, X1 - 40, y, b_tech_DNA2, 4), line(X0, y + 22, X1, y + 22, b_tech_DNA, 4),
          txt(X0 - 8, y + 5, '5′', 'end', 14, True, b_tech_DNA2), b_tech_ends(X0, X1, y + 22, '3′', '5′', b_tech_DNA),
          blob(X1 - 40, y, 'Pol', 22), b_tech_arr(X1 - 14, y - 2, X1 + 22, y - 2, INK, 2.2, 9),
          txt(X1 + 30, y + 5, 'DNA-Polymerase', 'start', 13), txt(X1 - 40, y - 22, '3′', 'middle', 14, True, b_tech_DNA2)]
    b.append(txt(X1 + 30, y + 27, '(T statt U)', 'start', 13, False, b_tech_GRY))
    save('b-cdna-herstellung', 680, 420, b)
b_tech_cdna()

# b-gen-vs-cdna: gene with promoter, exons and introns -> spliced mRNA (exons only, cap, poly-A) -> cDNA (exons only)
def b_tech_genvs():
    EX, IN, PR = '#4dabf7', ORA, '#adb5bd'
    xs = [(108, 168), (288, 348), (468, 528)]            # exon positions in the gene
    def exon(x, y, w, h, n, stroke=INK):
        return rect(x, y, w, h, EX, stroke, 2, 4) + txt(x + w / 2, y + h / 2 + 5, f'Exon {n}', 'middle', 13, True)
    b = [txt(30, 30, 'Gen (genomische DNA)', 'start', 15, True)]
    y = 56
    b += [rect(22, y, 82, 28, PR, INK, 2, 4), txt(63, y + 19, 'Promotor', 'middle', 13, True)]
    for k, (a, e) in enumerate(xs):
        b.append(exon(a, y, e - a, 28, k + 1))
        if k < 2:
            b += [line(e, y + 14, xs[k + 1][0], y + 14, IN, 6), txt((e + xs[k + 1][0]) / 2, y - 4, 'Intron', 'middle', 13, True, IN)]
    b += [txt(548, y + 10, 'abgelesen:', 'start', 13), txt(548, y + 28, '9000 bp', 'start', 13, True)]
    b += [arrow(220, 92, 220, 128), txt(234, 115, 'Transkription + Spleißen', 'start', 13, True)]
    # mature mRNA: exons joined, cap left, poly-A right
    y = 160
    b += [txt(30, 154, 'reife mRNA', 'start', 15, True, b_tech_RNA), ring(98, y + 14, 7, b_tech_RNA, 2, b_tech_RNA)]
    for k in range(3):
        b.append(exon(108 + 60 * k, y, 60, 28, k + 1, b_tech_RNA))
    b += [txt(292, y + 19, 'AAAA', 'start', 13, True, b_tech_RNA), txt(548, y + 10, '1500 Basen', 'start', 13, True), txt(548, y + 28, '+ Poly-A', 'start', 13)]
    b += [arrow(220, 196, 220, 232), txt(234, 219, 'reverse Transkriptase (+ 2. Strang)', 'start', 13, True)]
    # cDNA: two strands
    y = 262
    b += [txt(30, 256, 'cDNA', 'start', 15, True, b_tech_DNA)]
    for k in range(3):
        b.append(exon(108 + 60 * k, y, 60, 18, k + 1, b_tech_DNA))
        b.append(rect(108 + 60 * k, y + 20, 60, 14, '#a5d8ff', b_tech_DNA, 2, 3))
    b += [txt(292, y + 14, 'AAAA', 'start', 13, True, b_tech_DNA), txt(292, y + 33, 'TTTT', 'start', 13, True, b_tech_DNA),
          txt(548, y + 14, '1500 bp', 'start', 13, True), txt(548, y + 32, '+ Poly-A', 'start', 13),
          txt(30, 326, 'Kein Promotor, keine Introns: nur die Exons in derselben Reihenfolge, dazu Poly-A', 'start', 13),
          txt(30, 346, '(nicht maßstabsgetreu)', 'start', 13, False, b_tech_GRY)]
    save('b-gen-vs-cdna', 680, 360, b)
b_tech_genvs()

# b-rt-qpcr-kurven: two sigmoid amplification curves crossing the threshold at cycles 22 and 25, flat -RT control
def b_tech_qpcr():
    X = lambda c: 90 + c * 12.5
    Y = lambda f: 320 - f * 250
    s = 2.2
    F = lambda c, ct: 1 / (1 + math.exp(-(c - ct - s * math.log(4)) / s))      # crosses 0.2 exactly at c = ct
    b = [axes(90, 320, 590, 40, 'Zyklus', 'Signal (Fluoreszenz)', 30)]
    for c in range(0, 41, 5):
        b += [line(X(c), 320, X(c), 326, INK, 2), txt(X(c), 342, str(c), 'middle', 13)]
    b += [line(90, Y(.2), 600, Y(.2), INK, 2, '8 5'), txt(600, Y(.2) - 8, 'Schwelle', 'end', 13, True)]
    b += [line(X(22), Y(.2), X(22), 320, b_tech_DNA, 2, '3 4'), line(X(25), Y(.2), X(25), 320, ORA, 2, '3 4')]
    b += [curve([(X(c / 4), Y(.012)) for c in range(0, 161)], '#adb5bd', 3), txt(590, Y(.012) - 10, 'Kontrolle ohne RT', 'end', 13, True, b_tech_GRY)]
    for ct, col, name in ((22, b_tech_DNA, 'Probe A'), (25, ORA, 'Probe B')):
        b.append(curve([(X(c / 4), Y(F(c / 4, ct) * .96 + .012)) for c in range(0, 161)], col, 4))
    cA = 22 + s * math.log(4) + s * math.log(.6 / .4)       # cycle where A reaches 0.6
    b += [txt(X(cA) - 10, Y(.6) + 4, 'Probe A', 'end', 14, True, b_tech_DNA), txt(X(cA + 3) + 10, Y(.6) + 4, 'Probe B', 'start', 14, True, ORA),
          txt(X(22) - 8, Y(.2) - 8, 'Ct = 22', 'end', 13, True, b_tech_DNA), txt(X(25) + 8, Y(.2) + 20, 'Ct = 25', 'start', 13, True, ORA),
          txt(110, 70, 'A ist 3 Zyklen früher über der Schwelle:', 'start', 13), txt(110, 90, '2³ = 8-mal so viel RNA am Anfang', 'start', 13, True),
          txt(110, 110, '(ideale Verdopplung, vergleichbare Proben)', 'start', 13, False, '#495057')]
    save('b-rt-qpcr-kurven', 640, 380, b)
b_tech_qpcr()

# b-restriktionsschnitt: EcoRI cuts G^AATTC on both strands -> 5' overhangs AATT; a foreign EcoRI end pairs, ligase seals the two nicks
def b_tech_ecori():
    D = 22                                                   # letter spacing
    TOP = 'ACGAATTCTG'; BOT = 'TGCTTAAGAC'                   # top 5'->3', bottom 3'->5' (complementary)
    GTOP = {3: 'A', 4: 'A', 5: 'T', 6: 'T', 7: 'C', 8: 'G', 9: 'T'}; GBOT = {7: 'G', 8: 'C', 9: 'A'}
    OH = '#ffd8a8'
    def L(x, y, ch): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="17" font-weight="800" font-family="DejaVu Sans Mono, monospace">{ch}</text>'
    def strand(x0, y, cols, seq, col, oh=()):
        """Letters of one strand at columns cols (x = x0 + col * D), backbone line above (top) or below (bottom)."""
        s = ''.join(rect(x0 + c * D - 10, y - 17, 20, 23, OH, 'none', 0, 3) for c in cols if c in oh)
        return s + ''.join(L(x0 + c * D, y, seq[c]) for c in cols)
    def bb(x0, y, c0, c1, col): return line(x0 + c0 * D - 10, y, x0 + c1 * D + 10, y, col, 4)
    def pairs(x0, yt, cols, dash=''): return ''.join(line(x0 + c * D, yt + 6, x0 + c * D, yt + 18, '#adb5bd', 2, dash) for c in cols)
    def head(n, y, t): return badge(30, y - 5, str(n)) + txt(52, y, t, 'start', 15, True)
    b = []
    # 1 intact site with the staggered cut
    x0, yt = 236, 78; yb = yt + 34
    b += [head(1, 30, 'EcoRI erkennt GAATTC'), rect(x0 + 2 * D - 12, yt - 22, 6 * D + 2, 62, '#fff3bf', '#f08c00', 2, 6),
          bb(x0, yt - 22, 0, 9, b_tech_DNA), bb(x0, yb + 8, 0, 9, b_tech_DNA), pairs(x0, yt, range(10)),
          strand(x0, yt, range(10), TOP, b_tech_DNA), strand(x0, yb, range(10), BOT, b_tech_DNA),
          b_tech_ends(x0 - 12, x0 + 9 * D + 12, yt - 5, '5′', '3′'), b_tech_ends(x0 - 12, x0 + 9 * D + 12, yb - 5, '3′', '5′'),
          f'<path d="M{x0 + 2.5 * D} {yt - 30} V{yt + 12} H{x0 + 6.5 * D} V{yb + 16}" fill="none" stroke="{b_tech_RNA}" stroke-width="2.5" stroke-dasharray="6 4"/>',
          txt(x0 + 2.5 * D, yt - 36, 'Schnitt', 'middle', 13, True, b_tech_RNA), txt(x0 + 6.5 * D, yb + 36, 'Schnitt', 'middle', 13, True, b_tech_RNA),
          txt(498, yt + 2, 'beide Stränge 5′→3′', 'start', 13), txt(498, yt + 20, 'gelesen: GAATTC', 'start', 13)]
    # 2 pieces with 5' overhangs AATT, and a foreign (green) DNA with the same end
    yt = 200; yb = yt + 34
    xl, xr, xg = 60, 262 - 3 * D, 470 - 3 * D
    b += [head(2, 154, 'Klebrige Enden: Überhang AATT'),
          bb(xl, yt - 22, 0, 2, b_tech_DNA), bb(xl, yb + 8, 0, 6, b_tech_DNA), pairs(xl, yt, range(3)),
          strand(xl, yt, range(3), TOP, b_tech_DNA), strand(xl, yb, range(7), BOT, b_tech_DNA, range(3, 7)),
          bb(xr, yt - 22, 3, 9, b_tech_DNA), bb(xr, yb + 8, 7, 9, b_tech_DNA), pairs(xr, yt, range(7, 10)),
          strand(xr, yt, range(3, 10), TOP, b_tech_DNA, range(3, 7)), strand(xr, yb, range(7, 10), BOT, b_tech_DNA),
          bb(xg, yt - 22, 3, 9, b_tech_DNA2), bb(xg, yb + 8, 7, 9, b_tech_DNA2), pairs(xg, yt, range(7, 10)),
          strand(xg, yt, range(3, 10), ''.join(GTOP.get(c, ' ') for c in range(10)), b_tech_DNA2, range(3, 7)),
          strand(xg, yb, range(7, 10), ''.join(GBOT.get(c, ' ') for c in range(10)), b_tech_DNA2),
          txt(xl - 20, yt - 1, '5′', 'end', 14, True), txt(xl - 20, yb - 1, '3′', 'end', 14, True),
          txt(xg + 9 * D + 20, yt - 1, '3′', 'start', 14, True), txt(xg + 9 * D + 20, yb - 1, '5′', 'start', 14, True),
          txt(xl + 6 * D + 14, yb - 1, '5′', 'start', 13, True, ORA), txt(xr + 3 * D - 14, yt - 1, '5′', 'end', 13, True, ORA),
          txt(xg + 3 * D - 14, yt - 1, '5′', 'end', 13, True, ORA),
          txt((xl + xr + 9 * D) / 2, yb + 34, 'Blau: die beiden Teile der geschnittenen DNA', 'middle', 13, False, b_tech_DNA),
          txt(xg + 6 * D, yb + 34, 'Grün: fremde DNA, auch mit EcoRI', 'middle', 13, False, b_tech_DNA2)]
    # 3 blue left piece + green piece paired; two nicks closed by ligase
    x0, yt = 330, 334; yb = yt + 34
    b += [head(3, 290, 'Basenpaarung, dann Ligase'),
          bb(x0, yt - 22, 0, 2, b_tech_DNA), line(x0 + 3 * D - 8, yt - 22, x0 + 9 * D + 10, yt - 22, b_tech_DNA2, 4),
          line(x0 - 10, yb + 8, x0 + 6 * D + 8, yb + 8, b_tech_DNA, 4), bb(x0, yb + 8, 7, 9, b_tech_DNA2),
          pairs(x0, yt, (0, 1, 2, 7, 8, 9)), pairs(x0, yt, range(3, 7), '2 3'),
          strand(x0, yt, range(3), TOP, b_tech_DNA), strand(x0, yt, range(3, 10), ''.join(GTOP.get(c, ' ') for c in range(10)), b_tech_DNA2, range(3, 7)),
          strand(x0, yb, range(7), BOT, b_tech_DNA, range(3, 7)), strand(x0, yb, range(7, 10), ''.join(GBOT.get(c, ' ') for c in range(10)), b_tech_DNA2),
          b_tech_ends(x0 - 12, x0 + 9 * D + 12, yt - 5, '5′', '3′'), b_tech_ends(x0 - 12, x0 + 9 * D + 12, yb - 5, '3′', '5′'),
          b_tech_arr(x0 + 2.5 * D - 26, yt - 46, x0 + 2.5 * D - 3, yt - 26, b_tech_RNA, 2.2, 9),
          b_tech_arr(x0 + 6.5 * D + 30, yb + 30, x0 + 6.5 * D + 3, yb + 12, b_tech_RNA, 2.2, 9),
          txt(52, yt - 4, 'Die Ligase schließt die', 'start', 13, True), txt(52, yt + 16, 'zwei Lücken im Rückgrat', 'start', 13, True), txt(52, yt + 36, '(rote Pfeile).', 'start', 13)]
    save('b-restriktionsschnitt', 680, 400, b)
b_tech_ecori()

# b-insertionsinaktivierung: empty plasmid (ampR + tetR) vs. recombinant (gene inside tetR); replica plating ampicillin -> tetracycline
def b_tech_insert():
    AMP, TET, GEN = b_tech_DNA, b_tech_DNA2, b_tech_RNA
    def arc(cx, cy, r, a0, a1, col, w=10):
        p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
        p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
        return f'<path d="M{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 {1 if a1 - a0 > 180 else 0} 1 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
    def plas(cx, cy, rec):
        s = ring(cx, cy, 46, '#ced4da', 10) + arc(cx, cy, 46, 110, 200, AMP) + txt(cx - 62, cy + 46, 'ampR', 'end', 14, True, AMP)
        if rec:
            s += arc(cx, cy, 46, -60, -30, TET) + arc(cx, cy, 46, 0, 30, TET) + arc(cx, cy, 46, -30, 0, GEN, 14)
            s += txt(cx + 64, cy + 5, 'Gen', 'start', 14, True, GEN)
            s += txt(cx + 50, cy - 50, 'tetR', 'start', 14, True, TET) + line(cx + 48, cy - 55, cx + 84, cy - 55, INK, 2.5)
            s += txt(cx + 50, cy - 32, 'zerstört', 'start', 14, False, GEN)
        else:
            s += arc(cx, cy, 46, -60, 30, TET) + txt(cx + 60, cy - 30, 'tetR', 'start', 14, True, TET)
        return s
    b = [plas(120, 110, False), txt(120, 190, 'leeres Plasmid', 'middle', 14, True),
         plas(120, 290, True), txt(120, 370, 'rekombinantes Plasmid', 'middle', 14, True)]
    pos = [(-34, -46), (20, -46), (46, 0), (14, 42), (-30, 34), (-46, -2)]      # colony positions 1 to 6
    grows = {2, 5}                                                               # empty plasmid: grows on tetracycline
    for cx, name, tet in ((400, 'Ampicillin', False), (616, 'Tetracyclin', True)):
        b += [ring(cx, 190, 86, INK, 3, '#fff9db'), ring(cx, 190, 80, '#adb5bd', 1.5), txt(cx, 88, name, 'middle', 15, True)]
        for k, (dx, dy) in enumerate(pos):
            n = k + 1
            if tet and n not in grows:
                b.append(ring(cx + dx, 190 + dy, 13, '#adb5bd', 2, 'none', '4 3'))
                b.append(txt(cx + dx, 190 + dy + 5, str(n), 'middle', 14, False, '#adb5bd'))
            else:
                b += [ring(cx + dx, 190 + dy, 13, INK, 2, '#e9d8a6'), txt(cx + dx, 190 + dy + 5, str(n), 'middle', 14, True)]
            if not tet and n not in grows:
                b.append(ring(cx + dx, 190 + dy, 19, GEN, 2.5))
    b += [b_tech_arr(490, 190, 526, 190, INK, 2.5), rect(494, 140, 28, 18, '#ced4da', INK, 2, 3), line(508, 140, 508, 124, INK, 4),
          txt(508, 116, 'Stempel', 'middle', 14, True),
          txt(400, 300, 'rot umkreist: rekombinant,', 'middle', 14, True, GEN), txt(400, 318, 'hier abnehmen', 'middle', 14, True, GEN),
          txt(616, 300, 'wachsen nur 2 und 5:', 'middle', 14), txt(616, 318, 'leeres Plasmid', 'middle', 14),
          txt(490, 362, 'Zellen ohne Plasmid wachsen auf keiner der beiden Platten.', 'middle', 14, False, b_tech_GRY)]
    save('b-insertionsinaktivierung', 720, 400, b)
b_tech_insert()

# b-gelelektrophorese: wells at the minus pole, DNA runs to plus; size ladder (log spacing), two sample lanes
def b_tech_gel():
    Y = lambda s: 120 + (math.log10(5000) - math.log10(s)) * 240
    BAND = '#1c3d7a'
    lanes = [(230, 'Standard'), (320, 'Beispiel 1'), (410, 'Beispiel 2')]
    b = [txt(320, 28, '− (Minuspol)', 'middle', 15, True), rect(180, 66, 280, 334, '#e9ecef', INK, 2.5, 6), txt(320, 428, '+ (Pluspol)', 'middle', 15, True)]
    for x, name in lanes:
        b += [txt(x, 56, name, 'middle', 13, True), rect(x - 24, 76, 48, 10, INK, INK, 0, 2)]
    def band(x, s, h=6): return rect(x - 22, Y(s) - h / 2, 44, h, BAND, 'none', 0, 2)
    for s in (5000, 3000, 2000, 1500, 1000, 500):
        b += [band(230, s), txt(170, Y(s) + 5, f'{s} bp', 'end', 13)]
    b += [band(320, 2000), band(320, 1800), band(320, 1200), band(410, 3000), band(410, 2500, 10)]
    b += [line(434, Y(2500), 470, Y(2500), INK, 1.4), txt(476, Y(2500) + 5, '2 Stücke', 'start', 13, True),
          b_tech_arr(60, 110, 60, 370, INK, 2.5), b_tech_rot(40, 240, 'Laufrichtung der DNA', 13),
          txt(476, 370, 'klein =', 'start', 13, True), txt(476, 388, 'weit', 'start', 13, True)]
    save('b-gelelektrophorese', 560, 440, b)
b_tech_gel()

# b-natuerliche-selektion: before (few resistant), during antibiotic (sensitive die), after (resistant multiplied)
def b_tech_selection():
    GR, RD = '#adb5bd', b_tech_RNA
    def rod(x, y, a, col, dead=False):
        s = f'<rect x="{x - 9}" y="{y - 4.5}" width="18" height="9" rx="4.5" fill="{col}" stroke="{INK}" stroke-width="1.2" transform="rotate({a:.0f} {x:.1f} {y:.1f})"{" opacity=\".35\"" if dead else ""}/>'
        if dead: s += line(x - 6, y - 6, x + 6, y + 6, INK, 1.5) + line(x - 6, y + 6, x + 6, y - 6, INK, 1.5)
        return s
    def spots(x0, n, seed):
        """n rods at random spots, at least 21 px apart (rods are 18 px long, so they never touch)."""
        r = b_tech_rand(seed); pts = []
        for _ in range(20000):
            if len(pts) == n: break
            x, y = x0 + 13 + r() * 124, 67 + r() * 150
            if all((x - px) ** 2 + (y - py) ** 2 >= 21 ** 2 for px, py, _a in pts): pts.append((x, y, r() * 180))
        return pts
    panels = [(20, 'vorher'), (275, 'während'), (530, 'danach')]
    b = []
    for x0, t in panels:
        b += [rect(x0, 54, 150, 176, '#f8f9fa', INK, 2, 14), txt(x0 + 75, 40, t, 'middle', 15, True)]
    red1 = {7, 26}
    for k, (x, y, a) in enumerate(spots(20, 32, 7)):
        b.append(rod(x, y, a, RD if k in red1 else GR))
    for k, (x, y, a) in enumerate(spots(275, 32, 7)):
        b.append(rod(x, y, a, RD) if k in red1 else rod(x, y, a, GR, True))
    for k, (x, y, a) in enumerate(spots(530, 26, 11)):
        b.append(rod(x, y, a, GR if k == 13 else RD))
    b += [b_tech_arr(178, 150, 267, 150, INK, 2.5), b_tech_arr(433, 150, 522, 150, INK, 2.5),
          rect(208, 112, 28, 12, '#ffffff', INK, 1.5, 6), f'<path d="M222 112 h8 a6 6 0 0 1 0 12 h-8 z" fill="{ORA}" stroke="{INK}" stroke-width="1.5"/>',
          txt(222, 140, 'Antibiotikum', 'middle', 13, True), txt(477, 140, 'Vermehrung', 'middle', 13, True),
          txt(95, 252, 'zufällige Mutation:', 'middle', 13), txt(95, 270, 'wenige resistent', 'middle', 13),
          txt(350, 252, 'empfindliche', 'middle', 13), txt(350, 270, 'sterben', 'middle', 13),
          txt(605, 252, 'Anteil resistenter', 'middle', 13), txt(605, 270, 'Bakterien gestiegen', 'middle', 13),
          rod(250, 302, 0, GR), txt(266, 307, 'empfindlich', 'start', 13), rod(390, 302, 0, RD), txt(406, 307, 'resistent', 'start', 13)]
    save('b-natuerliche-selektion', 700, 320, b)
b_tech_selection()

# b-selektionsformen: directional, stabilizing, disruptive selection on a bell-shaped trait distribution
def b_tech_forms():
    G = lambda x, m, sd: math.exp(-((x - m) / sd) ** 2 / 2)
    BL, GR, RD = b_tech_DNA, '#adb5bd', b_tech_RNA
    after = [lambda x: G(x, .65, .14), lambda x: 1.5 * G(x, .5, .09), lambda x: .8 * G(x, .24, .1) + .8 * G(x, .76, .1)]
    bad = [(.25,), (.2, .8), (.5,)]
    titles = ['gerichtet', 'stabilisierend', 'aufspaltend']
    b = []
    for k in range(3):
        x0 = 60 + k * 245; W, H = 190, 100; y0 = 220
        X = lambda u: x0 + u * W; Y = lambda v: y0 - v * H
        b += [b_tech_arr(x0, y0, x0 + W + 14, y0, INK, 2), b_tech_arr(x0, y0, x0, y0 - 168, INK, 2),
              txt(x0 + W / 2, 40, titles[k], 'middle', 16, True), txt(x0 + W / 2, y0 + 24, 'Merkmal (z. B. Größe)', 'middle', 13),
              b_tech_rot(x0 - 14, y0 - 80, 'Häufigkeit', 14, False),
              curve([(X(i / 100), Y(G(i / 100, .5, .14))) for i in range(101)], GR, 3.5),
              curve([(X(i / 100), Y(after[k](i / 100))) for i in range(101)], BL, 3.5)]
        for u in bad[k]:
            yy = Y(G(u, .5, .14))
            b.append(b_tech_arr(X(u), yy - 34, X(u), yy - 8, RD, 2.5, 9))
    b += [line(200, 282, 230, 282, GR, 3.5), txt(238, 287, 'vorher', 'start', 14), line(320, 282, 350, 282, BL, 3.5), txt(358, 287, 'nachher', 'start', 14),
          b_tech_arr(460, 272, 460, 292, RD, 2.5, 9), txt(472, 287, 'benachteiligt', 'start', 14)]
    save('b-selektionsformen', 760, 300, b)
b_tech_forms()

# b-gendrift-flaschenhals: bottle with 4 allele colours, 4 random survivors in the neck (no yellow), regrown population without yellow
def b_tech_bottle():
    C = {'r': '#e03131', 'b': '#1c7ed6', 'g': '#2f9e44', 'y': '#fcc419'}
    def fill(cx, cy, colours, seed):
        r = b_tech_rand(seed); pts = []
        for i in range(-5, 6):
            for j in range(-5, 6):
                x = cx + i * 23 + (j % 2) * 11.5; y = cy + j * 20
                if (x - cx) ** 2 + (y - cy) ** 2 < 92 ** 2: pts.append((x, y))
        pts.sort(key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        pts = pts[:len(colours)]
        order = sorted(range(len(colours)), key=lambda k: r())
        return ''.join(ring(pts[i][0], pts[i][1], 9, INK, 1.2, C[colours[order[i]]]) for i in range(len(colours)))
    b = [f'<path d="M255.8 150 L384.2 150 A110 110 0 1 1 384.2 210 L255.8 210 A110 110 0 1 1 255.8 150 Z" fill="#f1f3f5" stroke="{INK}" stroke-width="3"/>',
         fill(150, 180, 'r' * 10 + 'b' * 10 + 'g' * 10 + 'y' * 10, 3),
         ''.join(ring(x, 180, 9, INK, 1.2, C[c]) for x, c in zip((278, 306, 334, 362), 'bgbr')),
         fill(490, 180, 'b' * 22 + 'g' * 10 + 'r' * 8, 5),
         txt(150, 46, 'Ausgangspopulation:', 'middle', 14, True), txt(150, 64, '4 Allele', 'middle', 14, True),
         txt(320, 98, 'zufällig', 'middle', 14, True), txt(320, 116, 'überleben wenige', 'middle', 14, True),
         txt(490, 46, 'neue Population:', 'middle', 14, True), txt(490, 64, 'gelb verloren, blau häufig', 'middle', 14, True),
         b_tech_arr(270, 232, 370, 232, INK, 2.2, 9),
         txt(320, 336, 'Zufall, nicht Anpassung', 'middle', 15, True, b_tech_RNA)]
    save('b-gendrift-flaschenhals', 640, 360, b)
b_tech_bottle()

# b-endosymbiose: host takes up an aerobic bacterium (-> mitochondria); later such a cell takes up a cyanobacterium (-> chloroplasts)
def b_tech_endo():
    HOST, MIT, CHL = '#fff3bf', '#d0bfff', '#b2f2bb'
    def host(cx, cy, r=60):
        return ring(cx, cy, r, INK, 3, HOST) + ring(cx - 18, cy - 14, 18, INK, 2, '#e5dbff', '5 3')
    def dnaring(x, y, col): return ring(x, y, 4, col, 1.8)
    def bact(x, y, fill, col, rot=0, inner=None, outer=False, s=1.0):
        """Bacterium or organelle (20 x 11 base half-axes, scaled by s); outer = second (host-derived) membrane;
        inner 'mit' = cristae zigzag, 'chl' = thylakoid lines; the DNA ring always lies inside the inner membrane."""
        rx, ry = 20, 11
        g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
        if outer: g += f'<ellipse rx="{rx + 4}" ry="{ry + 4}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        g += f'<ellipse rx="{rx}" ry="{ry}" fill="{fill}" stroke="{col}" stroke-width="2"/>'
        if inner == 'mit': g += f'<path d="M{-rx + 4} 0 l4 -6 l4 12 l4 -12 l4 12 l4 -12 l4 6" fill="none" stroke="{col}" stroke-width="1.6"/>'
        if inner == 'chl': g += ''.join(f'<line x1="{-rx + 7}" y1="{d}" x2="{rx - 13}" y2="{d}" stroke="{col}" stroke-width="2"/>' for d in (-4, 0, 4))
        g += f'<circle cx="{13 if inner else 14}" cy="{-3 if inner else 0}" r="3" fill="none" stroke="{col}" stroke-width="1.6"/></g>'
        return g
    S = 0.85                                   # organelles inside a host: small enough to leave cytoplasm around them
    PU, GN = PUR, b_tech_DNA2
    b = []
    # row 1
    b += [host(80, 120), bact(184, 120, MIT, PU), txt(80, 206, 'Wirtszelle', 'middle', 14, True), txt(184, 92, 'aerobes', 'middle', 14, True, PU), txt(184, 150, 'Bakterium', 'middle', 14, True, PU),
          badge(26, 52, '1'),
          b_tech_arr(212, 120, 242, 120), badge(250, 52, '2'),
          host(310, 120), bact(332, 142, MIT, PU, 0, None, True, S), txt(310, 206, 'Aufnahme, nicht verdaut', 'middle', 14, True),
          txt(310, 226, 'vor ca. 1,5–2 Mrd. Jahren', 'middle', 14, False, b_tech_GRY),
          b_tech_arr(378, 120, 410, 120), badge(422, 52, '3'),
          host(480, 120), bact(464, 146, MIT, PU, -40, 'mit', True, S), bact(511, 105, MIT, PU, 60, 'mit', True, S), bact(503, 148, MIT, PU, -40, 'mit', True, S),
          txt(480, 206, 'Mitochondrien', 'middle', 14, True, PU),
          b_tech_arr(548, 120, 590, 120), txt(600, 114, 'Tiere, Pilze:', 'start', 14, True), txt(600, 134, 'nur Mitochondrien', 'start', 14)]
    # row 2
    b += [b_tech_arr(470, 236, 390, 282), badge(284, 262, '4'),
          host(340, 330), bact(359, 298, MIT, PU, 0, 'mit', True, S), bact(309, 354, MIT, PU, 30, 'mit', True, S), bact(456, 330, CHL, GN, 0, 'chl', False, 1.2),
          txt(462, 366, 'Cyanobakterium', 'middle', 14, True, GN), txt(340, 412, 'später', 'middle', 14, False, b_tech_GRY),
          b_tech_arr(490, 330, 532, 330), badge(540, 262, '5'),
          host(600, 330), bact(619, 298, MIT, PU, 0, 'mit', True, S), bact(569, 354, MIT, PU, 30, 'mit', True, S),
          bact(606, 352, CHL, GN, 60, 'chl', True, S), bact(638, 336, CHL, GN, -90, 'chl', True, S),
          txt(600, 404, 'Chloroplasten', 'middle', 14, True, GN), txt(600, 422, '(Pflanzen, Algen)', 'middle', 13)]
    # legend: one organelle enlarged
    b += [txt(30, 284, 'jedes Organell:', 'start', 14, False, b_tech_GRY), bact(80, 340, MIT, PU, 0, 'mit', True, 1.7),
          lab(86, 315, 140, 306, 'Doppelmembran'), line(90, 322, 134, 301, INK, 1.4), dots([(90, 322)], 3.2, INK),
          lab(107, 335, 140, 356, 'eigene Ring-DNA')]
    save('b-endosymbiose', 760, 440, b)
b_tech_endo()

# b-mitochondriale-vererbung: affected mother -> all children affected; affected son -> no child; affected daughter -> all children
def b_tech_mtped():
    K, H = 'krank', 'gesund'
    b = [f'<path d="M281 80 H339 M310 80 V130 M130 130 H510 M130 130 V150 M330 130 V150 M510 130 V150" fill="none" stroke="{INK}" stroke-width="2.5"/>',
         f'<path d="M150 172 H189 M170 172 V232 M130 232 H210 M130 232 V250 M210 232 V250" fill="none" stroke="{INK}" stroke-width="2.5"/>',
         f'<path d="M351 172 H390 M370 172 V232 M330 232 H410 M330 232 V250 M410 232 V250" fill="none" stroke="{INK}" stroke-width="2.5"/>',
         person(260, 80, False, K), person(360, 80, True, H),
         person(130, 172, True, K), person(210, 172, False, H), person(330, 172, False, K), person(410, 172, True, H), person(510, 172, True, K),
         person(130, 272, True, H), person(210, 272, False, H), person(330, 272, True, K), person(410, 272, False, K),
         txt(40, 86, 'I', 'middle', 16, True), txt(40, 178, 'II', 'middle', 16, True), txt(40, 278, 'III', 'middle', 16, True),
         txt(40, 332, 'Mutter → mtDNA an alle Kinder', 'start', 14, True), txt(40, 354, 'Vater → an kein Kind', 'start', 14, True)]
    def sm(x, y, mann, typ): return f'<g transform="translate({x} {y}) scale(.6) translate({-x} {-y})">{person(x, y, mann, typ)}</g>'
    b += [sm(360, 340, True, K), sm(392, 340, False, K), txt(410, 345, 'betroffen', 'start', 14),
          sm(500, 340, True, H), sm(532, 340, False, H), txt(550, 345, 'gesund', 'start', 14)]
    save('b-mitochondriale-vererbung', 640, 400, b)
b_tech_mtped()
# ---- end Biologie ----

# ---- Diagramme (d-*): own figures of the lessons ----

# dt, axes
# Diagramme, group axes (DT1, DT1B): shared helpers
d_axes_BLU, d_axes_ORA, d_axes_GRN, d_axes_GRY, d_axes_GRID = '#1c4e9c', '#f76707', '#0ca678', '#868e96', '#e9ecef'
def d_axes_num(v):
    """Zahl deutsch: Dezimalkomma, echtes Minuszeichen."""
    s = f'{v:g}'.replace('.', ',')
    return s.replace('-', '−')
def d_axes_yticks(x0, x1, Y, vals, col=INK, side='left', grid=True):
    """Waagerechte Hilfslinien und Beschriftungen an der linken (oder rechten) Achse."""
    b = []
    for v in vals:
        if grid: b.append(line(x0, Y(v), x1, Y(v), d_axes_GRID, 1))
        b.append(line(x0 - 5, Y(v), x0, Y(v), col, 1.6) if side == 'left' else line(x1, Y(v), x1 + 5, Y(v), col, 1.6))
        b.append(txt(x0 - 9, Y(v) + 5, d_axes_num(v), 'end', 13, False, col) if side == 'left' else txt(x1 + 9, Y(v) + 5, d_axes_num(v), 'start', 13, False, col))
    return b
def d_axes_xticks(y0, X, vals, labels=None):
    return [line(X(v), y0, X(v), y0 + 5, INK, 1.6) for v in vals] + [txt(X(v), y0 + 21, (labels or {}).get(v, d_axes_num(v)), 'middle', 13) for v in vals]
def d_axes_ylab(x, ymid, text, col=INK, size=14):
    return f'<text x="{x}" y="{ymid}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{col}" transform="rotate(-90 {x} {ymid})">{text}</text>'
def d_axes_arr(x1, y1, x2, y2, col, w=2.5, dash=''):
    """Farbiger Pfeil, Linie optional gestrichelt."""
    ang = math.atan2(y2 - y1, x2 - x1); L = 11
    p = [(x2, y2), (x2 - L*math.cos(ang - .45), y2 - L*math.sin(ang - .45)), (x2 - L*math.cos(ang + .45), y2 - L*math.sin(ang + .45))]
    return line(x1, y1, x2 - 7*math.cos(ang), y2 - 7*math.sin(ang), col, w, dash) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def d_axes_sq(pts, r, col):
    return ''.join(f'<rect x="{x - r}" y="{y - r}" width="{2*r}" height="{2*r}" fill="{col}"/>' for x, y in pts)

# d-abgeschnittene-achse: same bars 50 and 55 on an axis from 0 and on an axis from 48 (scale break)
d_axes_b = []
d_axes_Y0 = lambda v: 290 - v / 60 * 210
d_axes_Y1 = lambda v: 290 - (v - 48) / 8 * 210
for d_axes_x0, d_axes_Y, d_axes_ticks, d_axes_title in ((90, d_axes_Y0, range(0, 61, 10), 'Achse ab 0'), (390, d_axes_Y1, range(48, 57, 2), 'Achse ab 48')):
    d_axes_x1 = d_axes_x0 + 190
    d_axes_b += d_axes_yticks(d_axes_x0, d_axes_x1, d_axes_Y, d_axes_ticks)
    d_axes_b += [axes(d_axes_x0, 290, d_axes_x1, 80, '', 'Wert', 46), txt(d_axes_x0 + 95, 28, d_axes_title, 'middle', 15, True)]
    for d_axes_k, (d_axes_v, d_axes_n) in enumerate(((50, 'vorher'), (55, 'nachher'))):
        d_axes_cx = d_axes_x0 + 48 + d_axes_k * 80
        d_axes_b += [rect(d_axes_cx - 27, d_axes_Y(d_axes_v), 54, 290 - d_axes_Y(d_axes_v), d_axes_BLU, d_axes_BLU, 1, 0),
                     txt(d_axes_cx, 311, d_axes_n, 'middle', 13), txt(d_axes_cx, d_axes_Y(d_axes_v) - 7, str(d_axes_v), 'middle', 14, True)]
# scale break: white gap with two slanted strokes just above the bottom of the right y axis
d_axes_b += [rect(382, 268, 16, 9, '#ffffff', '#ffffff', 0, 0), line(381, 272, 399, 264, INK, 2), line(381, 281, 399, 273, INK, 2)]
d_axes_b += [txt(438, d_axes_Y1(50) - 26, 'sichtbar 2', 'middle', 13, False, '#495057'),
             txt(552, d_axes_Y1(51.5) + 5, 'sichtbar 7', 'start', 13, False, '#495057'),
             txt(485, 52, 'wirkt 3,5-mal so hoch', 'middle', 14, True, d_axes_ORA),
             txt(185, 342, 'Wert nur +10 %', 'middle', 14, True, INK)]
save('d-abgeschnittene-achse', 640, 360, d_axes_b)

# d-zwei-y-achsen: flu cases (left axis) and temperature (right axis) over a year, crossing in October read on both axes
d_axes_X = lambda i: 118 + i * 38
d_axes_YF = lambda f: 300 - f / 2000 * 220
d_axes_YT = lambda t: 300 - (t + 5) / 30 * 220
d_axes_F = (1800, 1600, 1100, 600, 300, 200, 150, 150, 250, 500, 1000, 1500)
d_axes_T = (-3, -1, 4, 9, 14, 18, 21, 20, 12, 2.5, 0, -2)
d_axes_b = d_axes_yticks(95, 555, d_axes_YF, range(0, 2001, 500), d_axes_BLU)
d_axes_b += d_axes_yticks(95, 555, d_axes_YT, range(-5, 26, 5), d_axes_ORA, 'right', False)
d_axes_b += [line(95, 300, 555, 300, INK, 2.2), line(95, 300, 95, 66, d_axes_BLU, 2.2), line(555, 300, 555, 66, d_axes_ORA, 2.2),
             d_axes_ylab(34, 190, 'Grippefälle', d_axes_BLU), d_axes_ylab(612, 190, 'Temperatur (°C)', d_axes_ORA)]
d_axes_b += [txt(d_axes_X(i), 321, m, 'middle', 13) for i, m in enumerate('JFMAMJJASOND')] + [txt(325, 346, 'Monat', 'middle', 14, True)]
d_axes_pf = [(d_axes_X(i), d_axes_YF(f)) for i, f in enumerate(d_axes_F)]
d_axes_pt = [(d_axes_X(i), d_axes_YT(t)) for i, t in enumerate(d_axes_T)]
d_axes_cx, d_axes_cy = d_axes_X(9), d_axes_YF(500)
d_axes_b += [line(95, d_axes_cy, d_axes_cx - 11, d_axes_cy, d_axes_BLU, 1.6, '5 4'), line(d_axes_cx + 11, d_axes_cy, 555, d_axes_cy, d_axes_ORA, 1.6, '5 4'),
             curve(d_axes_pf, d_axes_BLU, 3), dots(d_axes_pf, 5, d_axes_BLU), curve(d_axes_pt, d_axes_ORA, 3, '8 5'), d_axes_sq(d_axes_pt, 4.5, d_axes_ORA),
             ring(d_axes_cx, d_axes_cy, 11, INK, 2.5),
             txt(103, d_axes_cy - 8, '500 Fälle', 'start', 14, True, d_axes_BLU), txt(549, d_axes_cy - 8, '2,5 °C', 'end', 14, True, d_axes_ORA)]
d_axes_b += [line(150, 30, 180, 30, d_axes_BLU, 3), dots([(165, 30)], 5, d_axes_BLU), txt(188, 35, 'Fälle (links)', 'start', 14),
             line(330, 30, 360, 30, d_axes_ORA, 3, '8 5'), d_axes_sq([(345, 30)], 4.5, d_axes_ORA), txt(368, 35, 'Temperatur (rechts)', 'start', 14)]
save('d-zwei-y-achsen', 640, 360, d_axes_b)

# d-mehrteilig-verketten: panel A concentration over time, panel B inhibition over concentration; 8 h -> 6 mg/l -> 60 %
d_axes_XA = lambda t: 80 + t * 22
d_axes_YA = lambda c: 250 - c / 14 * 180
d_axes_XB = lambda c: 395 + c * 16
d_axes_YB = lambda h: 250 - h / 100 * 180
d_axes_b = d_axes_yticks(80, 256, d_axes_YA, range(0, 15, 2)) + d_axes_xticks(250, d_axes_XA, range(0, 9, 2))
d_axes_b += d_axes_yticks(395, 587, d_axes_YB, range(0, 101, 20)) + d_axes_xticks(250, d_axes_XB, range(0, 13, 2))
d_axes_b += [axes(80, 250, 256, 70, 'Zeit (h)', 'Konzentration (mg/l)', 46), axes(395, 250, 587, 70, 'Konzentration (mg/l)', 'Hemmung (%)', 48),
             txt(168, 34, 'A: Konzentration', 'middle', 15, True), txt(491, 34, 'B: Hemmung', 'middle', 15, True)]
d_axes_pa = [(d_axes_XA(t), d_axes_YA(c)) for t, c in ((0, 0), (1, 8), (2, 12), (4, 10), (8, 6))]
d_axes_pb = [(d_axes_XB(c), d_axes_YB(h)) for c, h in ((0, 0), (2, 30), (4, 50), (6, 60), (8, 70), (10, 75), (12, 80))]
d_axes_b += [line(d_axes_XA(8), 250, d_axes_XA(8), d_axes_YA(6), d_axes_ORA, 2.2, '6 4'), line(d_axes_XA(8), d_axes_YA(6), 80, d_axes_YA(6), d_axes_ORA, 2.2, '6 4'),
             line(d_axes_XB(6), 250, d_axes_XB(6), d_axes_YB(60), d_axes_ORA, 2.2, '6 4'), line(d_axes_XB(6), d_axes_YB(60), 395, d_axes_YB(60), d_axes_ORA, 2.2, '6 4'),
             curve(d_axes_pa, d_axes_BLU, 3), dots(d_axes_pa, 5, d_axes_BLU), curve(d_axes_pb, d_axes_BLU, 3), dots(d_axes_pb, 5, d_axes_BLU),
             ring(d_axes_XA(8), d_axes_YA(6), 9, d_axes_ORA, 2.5), ring(d_axes_XB(6), d_axes_YB(60), 9, d_axes_ORA, 2.5),
             txt(d_axes_XA(4.2), d_axes_YA(6) - 8, '6 mg/l', 'middle', 14, True, d_axes_ORA),
             txt(403, d_axes_YB(60) - 8, '60 %', 'start', 14, True, d_axes_ORA),
             d_axes_arr(276, 160, 330, 160, d_axes_ORA, 3), txt(303, 150, '6 mg/l', 'middle', 13, True, d_axes_ORA)]
save('d-mehrteilig-verketten', 640, 320, d_axes_b)

# d-phasendiagramm-wege: invented substance X, triple point (20 °C, 4 bar), three paths with their crossings
d_axes_X = lambda T: 90 + (T + 40) / 120 * 500
d_axes_Y = lambda p: 340 - p * 28
d_axes_b = d_axes_yticks(90, 590, d_axes_Y, range(0, 11, 2)) + d_axes_xticks(340, d_axes_X, range(-40, 81, 20))
d_axes_b += [axes(90, 340, 590, 60, 'Temperatur (°C)', 'Druck (bar)', 48)]
d_axes_b += [curve([(d_axes_X(T), d_axes_Y(p)) for T, p in ((-40, .5), (-20, 1), (0, 2), (20, 4))], INK, 3),
             curve([(d_axes_X(20), d_axes_Y(4)), (d_axes_X(80), d_axes_Y(10))], INK, 3),
             curve([(d_axes_X(20), d_axes_Y(4)), (d_axes_X(26), d_axes_Y(10))], INK, 3)]
d_axes_b += [txt(d_axes_X(-20), d_axes_Y(6) + 5, 'fest', 'middle', 16, True, d_axes_GRY), txt(d_axes_X(48), d_axes_Y(9) + 5, 'flüssig', 'middle', 16, True, d_axes_GRY),
             txt(d_axes_X(55), d_axes_Y(3) + 5, 'gasförmig', 'middle', 16, True, d_axes_GRY)]
d_axes_b += [d_axes_arr(d_axes_X(-30), d_axes_Y(2), d_axes_X(60), d_axes_Y(2), c_BLU, 2.5, '7 5'),
             d_axes_arr(d_axes_X(0), d_axes_Y(6), d_axes_X(80), d_axes_Y(6), d_axes_ORA, 2.5, '7 5'),
             d_axes_arr(d_axes_X(30), d_axes_Y(1), d_axes_X(30), d_axes_Y(10), d_axes_GRN, 2.5, '7 5')]
d_axes_b += [dots([(d_axes_X(0), d_axes_Y(2))], 6, c_BLU), txt(d_axes_X(0) + 10, d_axes_Y(2) + 21, 'sublimiert', 'start', 14, True, c_BLU),
             dots([(d_axes_X(22), d_axes_Y(6))], 6, d_axes_ORA), txt(d_axes_X(22) - 10, d_axes_Y(6) - 9, 'schmilzt', 'end', 14, True, d_axes_ORA),
             dots([(d_axes_X(40), d_axes_Y(6))], 6, d_axes_ORA), txt(d_axes_X(40) + 10, d_axes_Y(6) + 21, 'siedet', 'start', 14, True, d_axes_ORA),
             dots([(d_axes_X(30), d_axes_Y(5))], 6, d_axes_GRN), txt(d_axes_X(30) + 10, d_axes_Y(5) + 26, 'kondensiert', 'start', 14, True, d_axes_GRN),
             dots([(d_axes_X(20), d_axes_Y(4))], 6.5, INK), txt(d_axes_X(20) - 10, d_axes_Y(4) - 8, 'T', 'end', 16, True)]
save('d-phasendiagramm-wege', 640, 400, d_axes_b)

# d-fehlerbalken-boxplot: SD and SEM bars of the same data (300 ms, SD 40, n = 16); labelled boxplot of DT1B Beispiel 1
d_axes_Y = lambda ms: 300 - (ms - 200) / 200 * 230
d_axes_b = d_axes_yticks(90, 260, d_axes_Y, range(200, 401, 50)) + [axes(90, 300, 260, 60, '', 'Reaktionszeit (ms)', 52)]
for d_axes_cx, d_axes_e, d_axes_n in ((140, 40, 'SD'), (215, 10, 'SEM')):
    d_axes_b += [line(d_axes_cx, d_axes_Y(300 - d_axes_e), d_axes_cx, d_axes_Y(300 + d_axes_e), d_axes_BLU, 2.5),
                 line(d_axes_cx - 9, d_axes_Y(300 - d_axes_e), d_axes_cx + 9, d_axes_Y(300 - d_axes_e), d_axes_BLU, 2.5),
                 line(d_axes_cx - 9, d_axes_Y(300 + d_axes_e), d_axes_cx + 9, d_axes_Y(300 + d_axes_e), d_axes_BLU, 2.5),
                 dots([(d_axes_cx, d_axes_Y(300))], 6, d_axes_BLU), txt(d_axes_cx + 14, d_axes_Y(300) + 5, f'± {d_axes_e}', 'start', 13),
                 txt(d_axes_cx, 321, d_axes_n, 'middle', 14, True)]
d_axes_b += [txt(175, 345, 'n = 16', 'middle', 13)]
d_axes_Y = lambda d: 300 - d * 7.6
d_axes_b += d_axes_yticks(360, 520, d_axes_Y, range(0, 31, 5)) + [axes(360, 300, 520, 60, '', 'Liegedauer (Tage)', 44)]
d_axes_cx = 478
d_axes_b += [line(d_axes_cx, d_axes_Y(2), d_axes_cx, d_axes_Y(4), INK, 2), line(d_axes_cx - 10, d_axes_Y(2), d_axes_cx + 10, d_axes_Y(2), INK, 2),
             line(d_axes_cx, d_axes_Y(10), d_axes_cx, d_axes_Y(16), INK, 2), line(d_axes_cx - 10, d_axes_Y(16), d_axes_cx + 10, d_axes_Y(16), INK, 2),
             rect(d_axes_cx - 24, d_axes_Y(10), 48, d_axes_Y(4) - d_axes_Y(10), '#d0ebff', INK, 2, 0),
             line(d_axes_cx - 24, d_axes_Y(6), d_axes_cx + 24, d_axes_Y(6), d_axes_BLU, 4),
             ring(d_axes_cx, d_axes_Y(25), 5.5, INK, 2, '#ffffff')]
d_axes_b += [f'<path d="M{d_axes_cx - 32} {d_axes_Y(10)} h-7 v{d_axes_Y(4) - d_axes_Y(10)} h7" fill="none" stroke="{INK}" stroke-width="2"/>',
             txt(d_axes_cx - 45, d_axes_Y(7) - 4, 'Quartils-', 'end', 13), txt(d_axes_cx - 45, d_axes_Y(7) + 12, 'abstand 6', 'end', 13)]
d_axes_b += [lab(d_axes_cx + 1, d_axes_Y(13), 530, d_axes_Y(13) - 22, 'Whisker'), lab(d_axes_cx + 24, d_axes_Y(10), 530, d_axes_Y(10) - 3, 'Q₃ = 10'),
             lab(d_axes_cx + 24, d_axes_Y(6), 530, d_axes_Y(6) - 6, 'Median = 6'), lab(d_axes_cx + 24, d_axes_Y(4), 530, d_axes_Y(4) + 5, 'Q₁ = 4'),
             lab(d_axes_cx + 6, d_axes_Y(25), 530, d_axes_Y(25) + 5, 'Ausreißer')]
save('d-fehlerbalken-boxplot', 640, 360, d_axes_b)

# dt, curves
# ---------------------------------------------------------------- Diagramme: curves and tables (DT2, DT3)
d_curves_BLU, d_curves_LBL, d_curves_GRN, d_curves_RED = '#1864ab', '#d0ebff', '#2f9e44', '#e03131'
d_curves_GRID, d_curves_GRY, d_curves_LGR = '#e9ecef', '#868e96', '#dee2e6'
def d_curves_tri(x, y, s, fill, stroke=INK, dash=''):
    """Triangle pointing up with its tip at (x, y), height s."""
    return (f'<polygon points="{x},{y} {x - s * 0.6:.1f},{y + s} {x + s * 0.6:.1f},{y + s}" fill="{fill}" stroke="{stroke}" stroke-width="2"'
            f'{" stroke-dasharray=\"" + dash + "\"" if dash else ""}/>')

# d-steigung-ungleiche-abschnitte: walking distance after 0, 1, 3, 6, 10 weeks; step triangles give rates 60, 45, 30, 15 m per week
d_curves_X = lambda w: 90 + w * 50
d_curves_Y = lambda m: 320 - (m - 150) * 0.7
d_curves_b = [axes(90, 320, 590, 40, 'Woche', 'Gehstrecke (m)', 56)]
for d_curves_m in range(150, 551, 50):
    d_curves_b += [line(90, d_curves_Y(d_curves_m), 590, d_curves_Y(d_curves_m), d_curves_GRID, 1) if d_curves_m > 150 else '',
                   line(84, d_curves_Y(d_curves_m), 90, d_curves_Y(d_curves_m), INK, 2), txt(80, d_curves_Y(d_curves_m) + 5, str(d_curves_m), 'end', 13)]
for d_curves_w in range(0, 11):
    d_curves_b += [line(d_curves_X(d_curves_w), 320, d_curves_X(d_curves_w), 326, INK, 2)]
    if d_curves_w % 2 == 0: d_curves_b += [txt(d_curves_X(d_curves_w), 344, str(d_curves_w), 'middle', 13)]
d_curves_pts = [(0, 200), (1, 260), (3, 350), (6, 440), (10, 500)]
d_curves_lbl = ['60 m in 1 Woche = 60', '90 m in 2 Wochen = 45', '90 m in 3 Wochen = 30', '60 m in 4 Wochen = 15']
for d_curves_i, ((d_curves_w0, d_curves_m0), (d_curves_w1, d_curves_m1)) in enumerate(zip(d_curves_pts, d_curves_pts[1:])):
    d_curves_x0, d_curves_x1 = d_curves_X(d_curves_w0), d_curves_X(d_curves_w1)
    d_curves_y0, d_curves_y1 = d_curves_Y(d_curves_m0), d_curves_Y(d_curves_m1)
    d_curves_hi = d_curves_m1 - d_curves_m0 == 90
    d_curves_b += [f'<polygon points="{d_curves_x0},{d_curves_y0} {d_curves_x1},{d_curves_y0} {d_curves_x1},{d_curves_y1}" fill="#f1f3f5"/>',
                   line(d_curves_x0, d_curves_y0, d_curves_x1, d_curves_y0, d_curves_GRY, 2),
                   line(d_curves_x1, d_curves_y0, d_curves_x1, d_curves_y1, ORA if d_curves_hi else d_curves_GRY, 4 if d_curves_hi else 2),
                   txt(d_curves_x0 + 4, d_curves_y0 + 19, d_curves_lbl[d_curves_i], 'start', 13, d_curves_hi, ORA if d_curves_hi else INK)]
d_curves_b += [curve([(d_curves_X(w), d_curves_Y(m)) for w, m in d_curves_pts], d_curves_BLU, 3.5),
               dots([(d_curves_X(w), d_curves_Y(m)) for w, m in d_curves_pts], 6, d_curves_BLU),
               txt(586, 272, 'Zahl nach „=“: Steigung,', 'end', 13, False, '#495057'),
               txt(586, 290, 'also Rate in m pro Woche', 'end', 13, False, '#495057')]
save('d-steigung-ungleiche-abschnitte', 640, 380, d_curves_b)

# d-proportional-achsenabschnitt: A y = 2x through the origin, B y = x + 10 with intercept 10; doubling test at 20 and 40 kg
d_curves_X = lambda kg: 100 + kg * 5.6
d_curves_Y = lambda mg: 330 - mg * 1.7
d_curves_b = [axes(100, 330, 548, 41, 'Körpermasse (kg)', 'Dosis (mg)', 58)]
for d_curves_m in range(20, 161, 20):
    d_curves_b += [line(100, d_curves_Y(d_curves_m), 548, d_curves_Y(d_curves_m), d_curves_GRID, 1), line(94, d_curves_Y(d_curves_m), 100, d_curves_Y(d_curves_m), INK, 2)]
    if d_curves_m % 40 == 0: d_curves_b += [txt(90, d_curves_Y(d_curves_m) + 5, str(d_curves_m), 'end', 13)]
for d_curves_k in range(0, 81, 10):
    d_curves_b += [line(d_curves_X(d_curves_k), 330, d_curves_X(d_curves_k), 336, INK, 2), txt(d_curves_X(d_curves_k), 354, str(d_curves_k), 'middle', 13)]
for d_curves_k in (20, 40):
    d_curves_b += [line(d_curves_X(d_curves_k), 330, d_curves_X(d_curves_k), d_curves_Y(2 * d_curves_k) - 8, d_curves_GRY, 1.6, '6 4')]
d_curves_b += [curve([(d_curves_X(0), d_curves_Y(0)), (d_curves_X(80), d_curves_Y(160))], d_curves_BLU, 3.5),
               curve([(d_curves_X(0), d_curves_Y(10)), (d_curves_X(80), d_curves_Y(90))], ORA, 3.5),
               dots([(d_curves_X(k), d_curves_Y(2 * k)) for k in (10, 20, 40, 80)], 6, d_curves_BLU),
               dots([(d_curves_X(k), d_curves_Y(k + 10)) for k in (20, 40, 80)], 6, ORA),
               ring(d_curves_X(10), d_curves_Y(20), 7, INK, 2, ORA),   # both schemes give 20 mg at 10 kg
               txt(d_curves_X(64), d_curves_Y(150), 'A: y = 2 · x', 'end', 15, True, d_curves_BLU),
               txt(d_curves_X(80), d_curves_Y(90) - 22, 'B: y = x + 10', 'end', 15, True, ORA),
               txt(d_curves_X(20) - 10, d_curves_Y(40) - 4, '40', 'end', 14, True, d_curves_BLU),
               txt(d_curves_X(40) - 10, d_curves_Y(80) - 4, '80 (doppelt)', 'end', 14, True, d_curves_BLU),
               txt(d_curves_X(20) + 10, d_curves_Y(30) + 20, '30', 'start', 14, True, ORA),
               txt(d_curves_X(40) + 10, d_curves_Y(50) + 20, '50 (nicht 60)', 'start', 14, True, ORA),
               ring(d_curves_X(0), d_curves_Y(0), 7, INK, 2, '#ffffff'),
               txt(100, 376, 'Ursprung', 'middle', 13, True),
               f'<path d="M94 {d_curves_Y(0) - 1} h-6 v{-(d_curves_Y(0) - d_curves_Y(10)) + 2} h6" fill="none" stroke="{ORA}" stroke-width="2"/>',
               ring(d_curves_X(0), d_curves_Y(10), 5, ORA, 2, ORA),
               txt(82, d_curves_Y(5) + 5, 'b = 10 mg', 'end', 13, True, ORA)]
save('d-proportional-achsenabschnitt', 640, 400, d_curves_b)

# d-bestand-aus-zuwaechsen: daily change (admissions minus discharges) as bars, running sum from 20 beds as a line; maximum on Wednesday
d_curves_days = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa']
d_curves_chg = [5, 3, 1, -3, -4, 0]
d_curves_X = lambda i: 140 + i * 86
d_curves_Yu = lambda v: 108 - v * 11          # upper panel: -5 .. +6
d_curves_Yl = lambda v: 372 - (v - 18) * 12.5  # lower panel: 18 .. 30
d_curves_b = [txt(30, 26, 'Änderung je Tag (Betten)', 'start', 14, True), txt(30, 196, 'belegte Betten am Tagesende', 'start', 14, True)]
for d_curves_i in range(6):
    d_curves_b += [line(d_curves_X(d_curves_i), 36, d_curves_X(d_curves_i), 372, d_curves_GRID, 1)]
for d_curves_v in range(-4, 7, 2):
    d_curves_b += [line(84, d_curves_Yu(d_curves_v), 90, d_curves_Yu(d_curves_v), INK, 2),
                   txt(80, d_curves_Yu(d_curves_v) + 5, ('+' if d_curves_v > 0 else '−' if d_curves_v < 0 else '') + str(abs(d_curves_v)), 'end', 13)]
d_curves_b += [line(90, d_curves_Yu(6) - 6, 90, d_curves_Yu(-5), INK, 2), line(90, d_curves_Yu(0), 640 - 30, d_curves_Yu(0), INK, 3)]
for d_curves_i, d_curves_v in enumerate(d_curves_chg):
    d_curves_x = d_curves_X(d_curves_i)
    if d_curves_v:
        d_curves_b += [rect(d_curves_x - 24, min(d_curves_Yu(d_curves_v), d_curves_Yu(0)), 48, abs(d_curves_v) * 11,
                            d_curves_GRN if d_curves_v > 0 else d_curves_RED, INK, 1.5, 2)]
    d_curves_ty = d_curves_Yu(d_curves_v) - 7 if d_curves_v >= 0 else d_curves_Yu(d_curves_v) + 19
    d_curves_b += [txt(d_curves_x, d_curves_ty, ('+' if d_curves_v > 0 else '−' if d_curves_v < 0 else '') + str(abs(d_curves_v)), 'middle', 14, True)]
d_curves_b += [txt(d_curves_X(0) + 46, 40, 'größter Zuwachs', 'start', 13, True), arrow(d_curves_X(0) + 42, 36, d_curves_X(0) + 27, d_curves_Yu(5) + 6, 2)]
for d_curves_v in range(18, 31, 2):
    d_curves_b += [line(84, d_curves_Yl(d_curves_v), 90, d_curves_Yl(d_curves_v), INK, 2), txt(80, d_curves_Yl(d_curves_v) + 5, str(d_curves_v), 'end', 13)]
d_curves_b += [line(90, d_curves_Yl(30) - 6, 90, d_curves_Yl(18), INK, 2), line(90, d_curves_Yl(18), 640 - 30, d_curves_Yl(18), INK, 2),
               line(90, d_curves_Yl(20), 640 - 30, d_curves_Yl(20), d_curves_GRY, 2, '3 4'), txt(96, d_curves_Yl(20) - 7, 'Start 20', 'start', 13, True, '#495057')]
d_curves_run, d_curves_s = [], 20
for d_curves_v in d_curves_chg:
    d_curves_s += d_curves_v; d_curves_run.append(d_curves_s)   # 25, 28, 29, 26, 22, 22
d_curves_b += [curve([(d_curves_X(i), d_curves_Yl(v)) for i, v in enumerate(d_curves_run)], d_curves_BLU, 3.5),
               dots([(d_curves_X(i), d_curves_Yl(v)) for i, v in enumerate(d_curves_run)], 6, d_curves_BLU),
               ring(d_curves_X(2), d_curves_Yl(29), 10, INK, 2.5, d_curves_BLU),
               txt(d_curves_X(2) + 18, d_curves_Yl(29) - 4, 'höchster Bestand 29', 'start', 14, True, d_curves_BLU)]
for d_curves_i, d_curves_v in enumerate(d_curves_run):
    if d_curves_i == 2: continue
    d_curves_b += [txt(d_curves_X(d_curves_i) - (14 if d_curves_i < 2 else 0), d_curves_Yl(d_curves_v) + (-12 if d_curves_i < 2 else 26), str(d_curves_v), 'end' if d_curves_i < 2 else 'middle', 14, True)]
for d_curves_i, d_curves_d in enumerate(d_curves_days):
    d_curves_b += [txt(d_curves_X(d_curves_i), 396, d_curves_d, 'middle', 14, True)]
save('d-bestand-aus-zuwaechsen', 640, 420, d_curves_b)

# d-tabelle-je-einheit: falls and care days of three wards; computed column falls per 1000 care days (4, 6, 3)
d_curves_cols = [(30, 90), (120, 150), (270, 120), (390, 180)]   # x, width
d_curves_rows = [('1', '12', '3000', '4'), ('2', '9', '1500', '6'), ('3', '15', '5000', '3')]
d_curves_T, d_curves_H, d_curves_R = 62, 54, 44
d_curves_b = [rect(390, d_curves_T, 180, d_curves_H + 3 * d_curves_R, d_curves_LBL, 'none', 0, 0),
              txt(570, 46, '= Stürze : (Pflegetage : 1000)', 'end', 14, True, d_curves_BLU),
              rect(120, d_curves_T + d_curves_H + 2 * d_curves_R, 150, d_curves_R, '#ced4da', 'none', 0, 0),
              rect(390, d_curves_T + d_curves_H + d_curves_R, 180, d_curves_R, '#ffc078', 'none', 0, 0)]
for (d_curves_x, d_curves_w), d_curves_h in zip(d_curves_cols, [('Station',), ('Stürze',), ('Pflegetage',), ('Stürze je', '1000 Pflegetage')]):
    d_curves_b += [txt(d_curves_x + d_curves_w / 2, d_curves_T + (33 if len(d_curves_h) == 1 else 23) + 20 * k, t, 'middle', 14, True) for k, t in enumerate(d_curves_h)]
for d_curves_r, d_curves_row in enumerate(d_curves_rows):
    d_curves_y = d_curves_T + d_curves_H + d_curves_r * d_curves_R + 28
    for d_curves_c, ((d_curves_x, d_curves_w), d_curves_v) in enumerate(zip(d_curves_cols, d_curves_row)):
        d_curves_note = (d_curves_r, d_curves_c) in ((2, 1), (1, 3))
        d_curves_b += [txt(d_curves_x + (36 if d_curves_note else d_curves_w / 2), d_curves_y, d_curves_v, 'middle', 16, d_curves_note)]
d_curves_b += [txt(120 + 54, d_curves_T + d_curves_H + 2 * d_curves_R + 27, 'größte Zahl', 'start', 13, True),
               txt(390 + 62, d_curves_T + d_curves_H + d_curves_R + 27, 'höchste Rate', 'start', 13, True)]
for d_curves_k in range(5):
    d_curves_y = d_curves_T + (0 if d_curves_k == 0 else d_curves_H + (d_curves_k - 1) * d_curves_R)
    d_curves_b += [line(30, d_curves_y, 570, d_curves_y, INK, 2.5 if d_curves_k in (0, 1, 4) else 1.2)]
for d_curves_x in (30, 120, 270, 390, 570):
    d_curves_b += [line(d_curves_x, d_curves_T, d_curves_x, d_curves_T + d_curves_H + 3 * d_curves_R, INK, 2.5 if d_curves_x in (30, 570) else 1.2)]
d_curves_b += [txt(d_curves_x, 284, d_curves_t, 'middle', 14, False, d_curves_BLU) for d_curves_x, d_curves_t in ((150, '12 : 3 = 4'), (300, '9 : 1,5 = 6'), (450, '15 : 5 = 3'))]
save('d-tabelle-je-einheit', 600, 300, d_curves_b)

# d-gewichtetes-mittel: three shifts as circles (area 3 : 2 : 1) at 40, 70, 100 min; balance point 60 (weighted), dashed 70 (unweighted)
d_curves_X = lambda m: 60 + (m - 30) * 6.5
d_curves_L = 150
d_curves_b = [txt(20, 28, 'mittlere Wartezeit (min)', 'start', 14, True), txt(620, 28, 'Kreisfläche: Zahl der Patienten', 'end', 13, False, '#495057'),
              line(d_curves_X(30), d_curves_L, d_curves_X(110), d_curves_L, INK, 3)]
for d_curves_m in range(30, 111, 10):
    d_curves_b += [line(d_curves_X(d_curves_m), d_curves_L - 6, d_curves_X(d_curves_m), d_curves_L + 6, INK, 2),
                   txt(d_curves_X(d_curves_m), 194, str(d_curves_m), 'middle', 13)]
for d_curves_m, d_curves_n, d_curves_t in ((40, 30, 'Früh, 30'), (70, 20, 'Spät, 20'), (100, 10, 'Nacht, 10')):
    d_curves_r = 38 * math.sqrt(d_curves_n / 30)
    d_curves_b += [ring(d_curves_X(d_curves_m), d_curves_L - 2 - d_curves_r, d_curves_r, INK, 2, '#74c0fc'),
                   txt(d_curves_X(d_curves_m), d_curves_L - 2 - 2 * d_curves_r - 10, d_curves_t, 'middle', 14, True)]
d_curves_b += [d_curves_tri(d_curves_X(70), d_curves_L + 2, 22, 'none', d_curves_GRY, '4 3'), d_curves_tri(d_curves_X(60), d_curves_L + 2, 22, INK),
               txt(d_curves_X(60) + 8, 218, 'gewichtet: 60 min', 'end', 14, True),
               txt(d_curves_X(70) - 8, 218, 'ungewichtet: 70 min', 'start', 14, True, '#495057'),
               txt(320, 246, '(30 · 40 + 20 · 70 + 10 · 100) : 60 = 3600 : 60 = 60', 'middle', 14)]
save('d-gewichtetes-mittel', 640, 260, d_curves_b)

# d-zeilen-spaltenanteil: the same 2x2 table twice; row share 64 : 160 = 40 % (orange), column share 64 : 112 = 57 % (blue)
def d_curves_table(x0, mode):
    """2x2 table with margins at x0; mode 'row' outlines the shift-work row, 'col' the sleep-problem column."""
    cw = [116, 80, 62, 66]; hh, rh, top = 50, 38, 54
    xs = [x0]
    for w in cw: xs.append(xs[-1] + w)
    col = ORA if mode == 'row' else d_curves_BLU
    o = []
    hdr = [('',), ('Schlaf-', 'störungen'), ('keine',), ('Summe',)]
    for k, h in enumerate(hdr):
        o += [txt((xs[k] + xs[k + 1]) / 2, top + (31 if len(h) == 1 else 21) + 18 * j, t, 'middle', 13, True) for j, t in enumerate(h)]
    rows = [('Schichtdienst', '64', '96', '160'), ('andere', '48', '192', '240'), ('Summe', '112', '288', '400')]
    for r, row in enumerate(rows):
        y = top + hh + r * rh + 25
        for k, v in enumerate(row):
            bold = k == 0 or (r, k) == (0, 1)
            fill = col if (mode == 'row' and (r, k) == (0, 3)) or (mode == 'col' and (r, k) == (2, 1)) else INK
            bold = bold or fill != INK
            o += [txt(xs[k] + 8 if k == 0 else (xs[k] + xs[k + 1]) / 2, y, v, 'start' if k == 0 else 'middle', 13 if k == 0 else 15, bold, fill)]
    bottom = top + hh + 3 * rh
    for y, w in ((top, 2), (top + hh, 2), (top + hh + rh, 1.2), (top + hh + 2 * rh, 2), (bottom, 2)):
        o.append(line(x0, y, xs[-1], y, INK, w))
    for k, x in enumerate(xs):
        o.append(line(x, top, x, bottom, INK, 2 if k in (0, 1, 3, 4) else 1.2))
    if mode == 'row':
        o.append(rect(x0 - 3, top + hh - 3, xs[-1] - x0 + 6, rh + 6, 'none', ORA, 4, 6))
        o += [txt((x0 + xs[-1]) / 2, 34, 'Von allen im Schichtdienst …', 'middle', 14, True, ORA),
              txt((x0 + xs[-1]) / 2, bottom + 36, 'Zeilenanteil: 64 : 160 = 40 %', 'middle', 15, True, ORA)]
    else:
        o.append(rect(xs[1] - 3, top - 3, cw[1] + 6, hh + 3 * rh + 6, 'none', d_curves_BLU, 4, 6))
        o += [txt((x0 + xs[-1]) / 2, 34, 'Von allen mit Schlafstörungen …', 'middle', 14, True, d_curves_BLU),
              txt((x0 + xs[-1]) / 2, bottom + 36, 'Spaltenanteil: 64 : 112 ≈ 57 %', 'middle', 15, True, d_curves_BLU)]
    return ''.join(o)
save('d-zeilen-spaltenanteil', 700, 320, [d_curves_table(20, 'row'), d_curves_table(360, 'col'),
                                          txt(350, 300, 'gleicher Zähler (64), verschiedene Nenner', 'middle', 14, True)])

# dt, risk
# ---------------------------------------------------------------- Diagramme, group risk (DT4, DT4R, DT5)
d_risk_BLU, d_risk_ORA, d_risk_RED, d_risk_GRY, d_risk_DGR = '#4dabf7', '#f76707', '#e03131', '#ced4da', '#495057'
def d_risk_rot(x, y, text, size=14, bold=True, col=INK):
    """Vertical axis title, read from bottom to top."""
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{col}"{" font-weight=\"800\"" if bold else ""} transform="rotate(-90 {x} {y})">{text}</text>'
def d_risk_arr(x1, y1, x2, y2, col=INK, w=2, head=9):
    """Straight arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 5*math.cos(ang), y2 - 5*math.sin(ang), col, w)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def d_risk_carr(x1, y1, cx, cy, x2, y2, col=INK, w=2, head=9):
    """Curved arrow (quadratic Bézier through the control point cx, cy)."""
    ang = math.atan2(y2 - cy, x2 - cx)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (f'<path d="M{x1} {y1} Q{cx} {cy} {x2 - 5*math.cos(ang):.1f} {y2 - 5*math.sin(ang):.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def d_risk_brace(x, y1, y2, side, col=INK, w=2):
    """Square bracket from y1 to y2 at x, the ticks pointing to side (+1 right, -1 left)."""
    return f'<path d="M{x + 7*side} {y1} H{x} V{y2} H{x + 7*side}" fill="none" stroke="{col}" stroke-width="{w}"/>'

# d-prozentpunkte-prozent: share 10 % -> 15 %; +5 percentage points on the bar, related to the 10 % base = +50 %
d_risk_Y = lambda v: 300 - v * 12
d_risk_b = [line(64, 300, 440, 300, INK, 2.2), arrow(64, 300, 64, 46, 2.2), d_risk_rot(22, 180, 'Anteil (%)')]
for d_risk_v in range(0, 21, 5):
    d_risk_b += [line(58, d_risk_Y(d_risk_v), 64, d_risk_Y(d_risk_v), INK, 2), txt(52, d_risk_Y(d_risk_v) + 5, str(d_risk_v), 'end', 14)]
d_risk_b += [rect(178, d_risk_Y(10), 70, d_risk_Y(0) - d_risk_Y(10), d_risk_BLU, INK, 2, 0),
             rect(290, d_risk_Y(10), 70, d_risk_Y(0) - d_risk_Y(10), d_risk_BLU, INK, 2, 0),
             rect(290, d_risk_Y(15), 70, d_risk_Y(10) - d_risk_Y(15), '#ffa94d', INK, 2, 0),
             line(248, d_risk_Y(10), 360, d_risk_Y(10), INK, 2, '6 4'),
             txt(213, 322, 'vorher', 'middle', 15, True), txt(325, 322, 'nachher', 'middle', 15, True),
             d_risk_brace(168, d_risk_Y(0), d_risk_Y(10), 1, d_risk_DGR),
             txt(116, d_risk_Y(5) - 4, 'Ausgangs-', 'middle', 14, True, d_risk_DGR), txt(116, d_risk_Y(5) + 14, 'wert 10 %', 'middle', 14, True, d_risk_DGR),
             d_risk_brace(370, d_risk_Y(10), d_risk_Y(15), -1, d_risk_ORA, 2.5),
             txt(380, d_risk_Y(12.5) + 5, '+5 Prozentpunkte', 'start', 15, True, '#d9480f'),
             txt(224, 104, '5 von 10 = +50 %', 'middle', 15, True, '#d9480f'),
             d_risk_carr(286, d_risk_Y(12.5), 222, 124, 172, d_risk_Y(10) - 4, '#d9480f', 2)]
save('d-prozentpunkte-prozent', 560, 360, d_risk_b)

# d-gestapelt-hundert: emergency rooms P (300 cases) and Q (900) as stacked counts (left) and as 100 % columns (right)
d_risk_COL = (('leicht', '#8ce99a'), ('mittel', '#fcc419'), ('schwer', '#c92a2a'))
d_risk_data = (('P', (180, 90, 30), (60, 30, 10)), ('Q', (630, 198, 72), (70, 22, 8)))
d_risk_b = []
for d_risk_ax, d_risk_top, d_risk_step, d_risk_k, d_risk_title, d_risk_unit in ((80, 1000, 200, 0.22, 'Anzahl der Fälle', ''), (390, 100, 20, 2.2, 'Anteil der Fälle (%)', ' %')):
    d_risk_Y = lambda v, k=d_risk_k: 290 - v * k
    d_risk_b += [line(d_risk_ax, 290, d_risk_ax + 210, 290, INK, 2.2), arrow(d_risk_ax, 290, d_risk_ax, 52, 2.2), txt(d_risk_ax + 95, 32, d_risk_title, 'middle', 15, True)]
    for d_risk_v in range(0, d_risk_top + 1, d_risk_step):
        d_risk_b += [line(d_risk_ax - 6, d_risk_Y(d_risk_v), d_risk_ax, d_risk_Y(d_risk_v), INK, 2), txt(d_risk_ax - 10, d_risk_Y(d_risk_v) + 5, str(d_risk_v), 'end', 13)]
        if d_risk_v: d_risk_b.append(line(d_risk_ax + 2, d_risk_Y(d_risk_v), d_risk_ax + 206, d_risk_Y(d_risk_v), '#e9ecef', 1.2))
    for d_risk_i, (d_risk_name, d_risk_n, d_risk_p) in enumerate(d_risk_data):
        d_risk_vals = d_risk_n if d_risk_ax == 80 else d_risk_p
        d_risk_x = d_risk_ax + 30 + d_risk_i * 95; d_risk_s = 0
        for (d_risk_lbl, d_risk_c), d_risk_v in zip(d_risk_COL, d_risk_vals):
            d_risk_b.append(rect(d_risk_x, d_risk_Y(d_risk_s + d_risk_v), 50, d_risk_Y(d_risk_s) - d_risk_Y(d_risk_s + d_risk_v), d_risk_c, INK, 1.6, 0))
            d_risk_s += d_risk_v
        d_risk_b += [txt(d_risk_x + 56, d_risk_Y(d_risk_s - d_risk_vals[2] / 2) + 5, f'{d_risk_vals[2]}{d_risk_unit}', 'start', 14, True, '#c92a2a'),
                     txt(d_risk_x + 25, 310, d_risk_name, 'middle', 15, True)]
d_risk_x = 170
for d_risk_lbl, d_risk_c in d_risk_COL:
    d_risk_b += [rect(d_risk_x, 330, 18, 18, d_risk_c, INK, 1.4, 3), txt(d_risk_x + 26, 345, d_risk_lbl, 'start', 14)]
    d_risk_x += 110
save('d-gestapelt-hundert', 640, 360, d_risk_b)

# d-risiko-absolut-relativ: 100 people each without/with treatment; 4 vs 2 ill, 2 prevented; relative -50 %, absolute 2 pp
d_risk_b = []
for d_risk_gx, d_risk_title, d_risk_ill in ((30, 'ohne Behandlung', 4), (270, 'mit Behandlung', 2)):
    d_risk_b.append(txt(d_risk_gx + 100, 32, d_risk_title, 'middle', 16, True))
    for d_risk_k in range(100):
        d_risk_cx = d_risk_gx + 10 + (d_risk_k % 10) * 20; d_risk_cy = 58 + (d_risk_k // 10) * 20
        if d_risk_k < d_risk_ill: d_risk_b.append(ring(d_risk_cx, d_risk_cy, 7.5, d_risk_RED, 1.5, d_risk_RED))
        elif d_risk_k < 4: d_risk_b.append(ring(d_risk_cx, d_risk_cy, 6.5, d_risk_RED, 2.5, '#ffffff', '3 2'))
        else: d_risk_b.append(ring(d_risk_cx, d_risk_cy, 7, d_risk_GRY, 1, d_risk_GRY))
    d_risk_b.append(txt(d_risk_gx + 100, 268, f'{d_risk_ill} von 100 erkrankt = {d_risk_ill} %', 'middle', 14, True, '#c92a2a'))
d_risk_b += [ring(510, 64, 7.5, d_risk_RED, 1.5, d_risk_RED), txt(524, 69, 'erkrankt', 'start', 13),
             ring(510, 94, 6.5, d_risk_RED, 2.5, '#ffffff', '3 2'), txt(524, 99, 'verhindert', 'start', 13),
             ring(510, 124, 7, d_risk_GRY, 1, d_risk_GRY), txt(524, 129, 'nicht erkrankt', 'start', 13),
             txt(30, 302, 'relativ: 2 von 4 weniger = −50 %', 'start', 15, True), txt(30, 326, 'absolut: 4 % − 2 % = 2 Prozentpunkte', 'start', 15, True)]
save('d-risiko-absolut-relativ', 640, 340, d_risk_b)

# d-badewanne-inzidenz: bathtub picture; inflow = incidence, water level = prevalence, drain = recovery or death
d_risk_W = '#74c0fc'
d_risk_b = ['<g transform="translate(-40 0)">', f'<path d="M150 215 V240 A50 50 0 0 0 200 290 H400 A50 50 0 0 0 450 240 V215 Z" fill="#d0ebff"/>',
            line(150, 215, 450, 215, '#1c7ed6', 2.5),
            rect(181, 92, 14, 123, d_risk_W, d_risk_W, 0, 2),
            f'<path d="M150 150 V240 A50 50 0 0 0 200 290 H400 A50 50 0 0 0 450 240 V150" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>',
            line(140, 150, 160, 150, INK, 5), line(440, 150, 460, 150, INK, 5),
            line(200, 290, 192, 314, INK, 5), line(400, 290, 408, 314, INK, 5),
            f'<path d="M80 76 H198 V92" fill="none" stroke="#868e96" stroke-width="14" stroke-linejoin="round"/>',
            rect(110, 58, 14, 18, '#868e96', '#868e96', 0, 3), rect(98, 52, 38, 8, '#868e96', '#868e96', 0, 3),
            txt(220, 104, 'Inzidenz', 'start', 15, True, '#1c7ed6'), txt(220, 124, 'neue Fälle je Jahr (Zufluss)', 'start', 14, False, '#1c7ed6'),
            f'<path d="M424 290 V328 H520" fill="none" stroke="#868e96" stroke-width="12" stroke-linejoin="round"/>',
            d_risk_arr(522, 328, 570, 328, '#1c7ed6', 3, 12),
            txt(470, 270, 'Heilung oder Tod', 'start', 14, True), txt(470, 289, '(Abfluss)', 'start', 14),
            f'<path d="M427 220 L421 230 H433 Z M427 285 L421 275 H433 Z" fill="{INK}"/>', line(427, 228, 427, 277, INK, 2),
            txt(292, 242, 'Prävalenz', 'middle', 15, True, '#1864ab'), txt(292, 264, 'alle Erkrankten jetzt (Wasserstand)', 'middle', 14, False, '#1864ab'), '</g>',
            txt(300, 366, 'Längere Krankheitsdauer = kleinerer Abfluss = höherer Wasserstand', 'middle', 14, True, d_risk_DGR)]
save('d-badewanne-inzidenz', 600, 380, d_risk_b)

# d-teilgruppen-gesamt: Simpson; B lower in both subgroups (1 vs 2 %, 15 vs 20 %), higher in total (12,2 vs 5,6 %)
d_risk_Y = lambda v: 300 - v * 9.6
d_risk_A, d_risk_B = '#1c7ed6', d_risk_ORA
d_risk_b = [line(80, 300, 610, 300, INK, 2.2), arrow(80, 300, 80, 46, 2.2), d_risk_rot(30, 180, 'Sterberate (%)')]
for d_risk_v in range(0, 26, 5):
    d_risk_b += [line(74, d_risk_Y(d_risk_v), 80, d_risk_Y(d_risk_v), INK, 2), txt(68, d_risk_Y(d_risk_v) + 5, str(d_risk_v), 'end', 14)]
    if d_risk_v: d_risk_b.append(line(82, d_risk_Y(d_risk_v), 606, d_risk_Y(d_risk_v), '#e9ecef', 1.2))
for d_risk_cx, d_risk_name, d_risk_a, d_risk_bv, d_risk_n in ((190, 'leichte Fälle', 2, 1, 'A 400, B 100'), (350, 'schwere Fälle', 20, 15, 'A 100, B 400'), (530, 'insgesamt', 5.6, 12.2, 'A 500, B 500')):
    for d_risk_x, d_risk_v, d_risk_c in ((d_risk_cx - 50, d_risk_a, d_risk_A), (d_risk_cx + 4, d_risk_bv, d_risk_B)):
        d_risk_b += [rect(d_risk_x, d_risk_Y(d_risk_v), 46, d_risk_Y(0) - d_risk_Y(d_risk_v), d_risk_c, INK, 1.6, 0),
                     txt(d_risk_x + 23, d_risk_Y(d_risk_v) - 7, f'{d_risk_v:g} %'.replace('.', ','), 'middle', 14, True, d_risk_c)]
    d_risk_b += [txt(d_risk_cx, 322, d_risk_name, 'middle', 15, True), txt(d_risk_cx, 342, d_risk_n, 'middle', 13, False, d_risk_DGR)]
d_risk_b += [line(440, 70, 440, 340, '#adb5bd', 1.5, '5 4'),
             rect(100, 30, 18, 18, d_risk_A, INK, 1.4, 3), txt(126, 45, 'Klinik A', 'start', 14, True),
             rect(220, 30, 18, 18, d_risk_B, INK, 1.4, 3), txt(246, 45, 'Klinik B', 'start', 14, True)]
save('d-teilgruppen-gesamt', 640, 360, d_risk_b)

# d-diagonale-streu: resting pulse before (x) and after (y), same scale, diagonal y = x; 7 points below, (70, 72) above
d_risk_S = 380 / 35
d_risk_X = lambda v: 90 + (v - 55) * d_risk_S; d_risk_Y = lambda v: 430 - (v - 55) * d_risk_S
d_risk_b = [f'<polygon points="{d_risk_X(55)},{d_risk_Y(55)} {d_risk_X(90)},{d_risk_Y(90)} {d_risk_X(55)},{d_risk_Y(90)}" fill="#fff4e6"/>',
            f'<polygon points="{d_risk_X(55)},{d_risk_Y(55)} {d_risk_X(90)},{d_risk_Y(90)} {d_risk_X(90)},{d_risk_Y(55)}" fill="#e7f5ff"/>']
for d_risk_v in range(55, 91, 5):
    d_risk_b += [line(d_risk_X(d_risk_v), 430, d_risk_X(d_risk_v), 436, INK, 2), txt(d_risk_X(d_risk_v), 452, str(d_risk_v), 'middle', 14),
                 line(84, d_risk_Y(d_risk_v), 90, d_risk_Y(d_risk_v), INK, 2), txt(78, d_risk_Y(d_risk_v) + 5, str(d_risk_v), 'end', 14)]
d_risk_b += [line(90, 430, 470, 430, INK, 2.2), line(90, 430, 90, 50, INK, 2.2),
             txt(280, 482, 'Ruhepuls vorher (1/min)', 'middle', 15, True), d_risk_rot(28, 240, 'Ruhepuls nachher (1/min)', 15),
             line(d_risk_X(55), d_risk_Y(55), d_risk_X(90), d_risk_Y(90), '#868e96', 2.2, '8 5'),
             f'<text x="{d_risk_X(78.5)}" y="{d_risk_Y(78.5) - 10}" text-anchor="middle" font-size="14" font-weight="800" fill="{d_risk_DGR}" transform="rotate(-45 {d_risk_X(78.5)} {d_risk_Y(78.5) - 10})">y = x (unverändert)</text>',
             txt(d_risk_X(63), d_risk_Y(84), 'nachher höher', 'middle', 15, True, '#d9480f'),
             txt(d_risk_X(81), d_risk_Y(59), 'nachher niedriger', 'middle', 15, True, '#1864ab'),
             line(d_risk_X(72), d_risk_Y(72), d_risk_X(72), d_risk_Y(65), INK, 2, '2 3'),
             txt(d_risk_X(72) - 8, d_risk_Y(68.5) + 5, '−7', 'end', 15, True)]
for d_risk_px, d_risk_py in ((60, 56), (64, 60), (68, 66), (70, 72), (72, 65), (76, 70), (80, 74), (84, 78)):
    d_risk_b.append(ring(d_risk_X(d_risk_px), d_risk_Y(d_risk_py), 6.5, '#ffffff', 1.8, d_risk_ORA if d_risk_py > d_risk_px else '#1c7ed6'))
save('d-diagonale-streu', 520, 520, d_risk_b)
# ---- end Diagramme (d-*) ----

# ---- Übrige Fächer: own figures of the lessons ----

# fig, math
# Figures for the Mathematik lessons MG1-MG4, M1, M2, M4K, M4A, M4S (slug prefix m-).
fig_math_P, fig_math_O, fig_math_G, fig_math_B, fig_math_R = '#7048e8', '#f76707', '#0ca678', '#1c7ed6', '#e03131'
fig_math_LP, fig_math_LO, fig_math_LG, fig_math_LB, fig_math_LR = '#e5dbff', '#ffe8cc', '#d3f9d8', '#d0ebff', '#ffe3e3'


def fig_math_brace(x1, x2, y, text, up=True, size=14, bold=True, col=INK):
    """Square bracket from x1 to x2 at height y with its label above (up) or below."""
    d = -8 if up else 8
    return (f'<path d="M{x1} {y - d} V{y} H{x2} V{y - d}" fill="none" stroke="{col}" stroke-width="2"/>'
            + txt((x1 + x2) / 2, y - 8 if up else y + 20, text, 'middle', size, bold, col))


# m-zahlenstrahl-temperatur: MG1 Beispiel 1, 4 °C and −18 °C on the number line, difference 22, −18 + 5 = −13
fig_math_X = lambda v: 50 + (v + 20) * 23
b = [txt(350, 30, 'Temperaturen auf dem Zahlenstrahl', size=15, bold=True),
     arrow(fig_math_X(-21), 150, fig_math_X(7.2), 150, 2.2)]
for v in range(-20, 7):
    t = 9 if v % 5 == 0 else 5
    b.append(line(fig_math_X(v), 150 - t, fig_math_X(v), 150 + t, INK, 2 if v % 5 == 0 else 1.2))
for v in (-20, -18, -15, -13, -10, -5, 0, 4):
    b.append(txt(fig_math_X(v), 180, str(v).replace('-', '−'), size=14, bold=v in (-18, -13, 4, 0)))
b += [fig_math_brace(fig_math_X(-18), fig_math_X(4), 76, 'Unterschied: 4 − (−18) = 4 + 18 = 22 Grad', True, 14),
      ring(fig_math_X(-18), 150, 7, INK, 2, fig_math_B), ring(fig_math_X(4), 150, 7, INK, 2, fig_math_R),
      txt(fig_math_X(-18), 122, 'Gefrierfach −18 °C', size=14), txt(fig_math_X(4), 122, 'Kühlschrank 4 °C', size=14),
      f'<path d="M{fig_math_X(-18)} 196 Q{(fig_math_X(-18) + fig_math_X(-13)) / 2} 222 {fig_math_X(-13) - 4} 200" fill="none" stroke="{fig_math_O}" stroke-width="2.5"/>',
      f'<polygon points="{fig_math_X(-13)},193 {fig_math_X(-13) - 11},199 {fig_math_X(-13) - 3},207" fill="{fig_math_O}"/>',
      ring(fig_math_X(-13), 150, 7, INK, 2, fig_math_O),
      txt(fig_math_X(-13) + 18, 232, '5 Grad wärmer heißt nach rechts: −18 + 5 = −13 °C', 'start', 14, True, fig_math_O)]
save('m-zahlenstrahl-temperatur', 700, 256, b)

# m-distributiv-rechteck: MG1 Beispiel 3, rectangle 17 high, 36 + 64 wide: 17 · 36 + 17 · 64 = 17 · 100
b = [txt(320, 32, 'Distributivgesetz als Rechteck: a · (b + c) = a · b + a · c', size=15, bold=True),
     rect(80, 80, 180, 85, fig_math_LP, INK, 2.2, 0), rect(260, 80, 320, 85, fig_math_LO, INK, 2.2, 0),
     txt(170, 128, '17 · 36', size=16, bold=True), txt(420, 128, '17 · 64', size=16, bold=True),
     txt(170, 70, '36', size=15, bold=True), txt(420, 70, '64', size=15, bold=True), txt(62, 128, '17', 'end', 15, True),
     fig_math_brace(80, 580, 180, '36 + 64 = 100', False, 15),
     txt(330, 240, '17 · 36 + 17 · 64 = 17 · (36 + 64) = 17 · 100 = 1700', size=15, bold=True),
     txt(330, 266, 'zwei Teilflächen = Höhe mal ganze Breite', size=14)]
save('m-distributiv-rechteck', 640, 290, b)

# m-bruch-hauptnenner: MG2, 1/2 + 1/3: both into sixths, 3/6 + 2/6 = 5/6
def fig_math_bar(y, parts, fills, sixths=True, x0=210, w=360, h=40):
    out = []
    for i in range(parts):
        out.append(rect(x0 + i * w / parts, y, w / parts, h, fills[i] if i < len(fills) else '#ffffff', INK, 2.2, 0))
    if sixths:
        for k in range(1, 6):
            out.append(line(x0 + k * w / 6, y + 3, x0 + k * w / 6, y + h - 3, '#868e96', 1.4, '4 3'))
    return ''.join(out)
b = [txt(340, 30, 'Erst gleich große Stücke, dann zusammenzählen', size=15, bold=True),
     txt(190, 86, '½', 'end', 22, True), fig_math_bar(60, 2, [fig_math_LP]), txt(590, 86, '= 3/6', 'start', 16, True, fig_math_P),
     txt(190, 156, '⅓', 'end', 22, True), fig_math_bar(130, 3, [fig_math_LO]), txt(590, 156, '= 2/6', 'start', 16, True, fig_math_O),
     line(150, 192, 660, 192, INK, 1.5),
     txt(190, 236, '½ + ⅓', 'end', 18, True), fig_math_bar(210, 6, [fig_math_LP] * 3 + [fig_math_LO] * 2, False),
     txt(590, 236, '= 5/6', 'start', 16, True),
     txt(340, 286, 'Sechstel passen in Halbe und Drittel: 3/6 + 2/6 = 5/6, nicht 2/5', size=14)]
save('m-bruch-hauptnenner', 680, 306, b)

# m-bruch-teilen: MG2 Beispiel 2, 3/4 l filled into portions of 3/20 l: 5 portions
fig_math_u = 28
b = [txt(340, 30, 'Wie oft passt 3/20 Liter in 3/4 Liter?', size=15, bold=True)]
for k in range(20):
    b.append(rect(60 + k * fig_math_u, 90, fig_math_u, 50, fig_math_LB if k < 15 else '#ffffff', INK, 1.4, 0))
for p in range(5):
    x = 60 + p * 3 * fig_math_u
    b += [rect(x, 90, 3 * fig_math_u, 50, 'none', fig_math_B, 3.5, 0), txt(x + 1.5 * fig_math_u, 121, str(p + 1), size=17, bold=True, fill=fig_math_B)]
b += [fig_math_brace(60, 620, 76, '1 Liter = 20/20 Liter', True, 14),
      fig_math_brace(60, 480, 156, '3/4 Liter = 15/20 Liter', False, 14),
      fig_math_brace(60, 144, 196, 'eine Portion 3/20 Liter', False, 14),
      txt(340, 250, '3/4 : 3/20 = 3/4 · 20/3 = 5 Portionen', size=15, bold=True)]
save('m-bruch-teilen', 680, 272, b)

# m-waage-gleichung: MG3, 3x + 5 = 20: take 5 from both pans, then 3x = 15, x = 5
def fig_math_units(cx, y, n, per=8):
    out = []
    for k in range(n):
        r, c = divmod(k, per)
        m = min(per, n - r * per)
        out.append(ring(cx - (m - 1) * 7.5 + c * 15, y - r * 15, 6.5, INK, 1.6, fig_math_LO))
    return ''.join(out)
def fig_math_xbox(x, y):
    return rect(x, y, 28, 28, fig_math_LP, INK, 2, 4) + txt(x + 14, y + 20, 'x', size=16, bold=True)
def fig_math_waage(cx, xs, left_units, right_units):
    out = [line(cx - 95, 110, cx + 95, 110, INK, 5), line(cx, 110, cx, 262, INK, 4),
           f'<polygon points="{cx},96 {cx - 9},110 {cx + 9},110" fill="{INK}"/>', rect(cx - 40, 258, 80, 10, '#adb5bd', INK, 2, 3)]
    for px in (cx - 95, cx + 95):
        out += [line(px, 110, px - 60, 210, INK, 1.4), line(px, 110, px + 60, 210, INK, 1.4),
                f'<path d="M{px - 66} 210 H{px + 66} l-10 10 H{px - 56} z" fill="#ced4da" stroke="{INK}" stroke-width="2"/>']
    lx = cx - 95
    for i in range(xs):
        out.append(fig_math_xbox(lx - xs * 17 + i * 34 + 3, 180))
    if left_units:
        out.append(fig_math_units(lx, 168, left_units))
    out.append(fig_math_units(cx + 95, 202, right_units))
    return ''.join(out)
b = [txt(360, 30, 'Eine Gleichung ist eine Waage: auf beiden Seiten dasselbe tun', size=15, bold=True),
     fig_math_waage(185, 3, 5, 20), fig_math_waage(535, 3, 0, 15),
     arrow(322, 76, 398, 76, 2.5), txt(360, 62, '−5 auf beiden Seiten', size=14, bold=True, fill=fig_math_R),
     txt(185, 296, '3x + 5 = 20', size=16, bold=True), txt(535, 296, '3x = 15', size=16, bold=True),
     txt(360, 330, 'dann durch 3: x = 5 · Probe: 3 · 5 + 5 = 20', size=15, bold=True),
     ring(30, 362, 6.5, INK, 1.6, fig_math_LO), txt(44, 367, '= 1', 'start', 14), fig_math_xbox(96, 349), txt(132, 367, '= x (unbekannt)', 'start', 14)]
save('m-waage-gleichung', 720, 386, b)

# m-binom-quadrat: MG3, square of side a + b = a² + 2ab + b²
fig_math_a, fig_math_b = 180, 80
b = [rect(70, 60, fig_math_a, fig_math_a, fig_math_LP, INK, 2.2, 0), rect(70 + fig_math_a, 60, fig_math_b, fig_math_a, fig_math_LO, INK, 2.2, 0),
     rect(70, 60 + fig_math_a, fig_math_a, fig_math_b, fig_math_LO, INK, 2.2, 0), rect(70 + fig_math_a, 60 + fig_math_a, fig_math_b, fig_math_b, fig_math_LG, INK, 2.2, 0),
     txt(160, 156, 'a²', size=22, bold=True), txt(290, 156, 'a · b', size=16, bold=True), txt(160, 286, 'a · b', size=16, bold=True), txt(290, 286, 'b²', size=18, bold=True),
     txt(160, 48, 'a', size=16, bold=True), txt(290, 48, 'b', size=16, bold=True), txt(52, 156, 'a', 'end', 16, True), txt(52, 286, 'b', 'end', 16, True),
     txt(370, 110, '(a + b)² = a² + 2ab + b²', 'start', 16, True),
     txt(370, 140, 'zwei Rechtecke a · b, nicht nur a² + b²', 'start', 14),
     txt(370, 200, 'Beispiel 31² mit a = 30, b = 1:', 'start', 14, True),
     txt(370, 226, '900 + 60 + 1 = 961', 'start', 14)]
save('m-binom-quadrat', 680, 340, b)

# m-wurzel-einschachteln: MG4, √55 between 7 and 8: 55 is 6 of the 15 steps from 49 to 64, so about 7,4
fig_math_A = lambda a: 130 + (a - 49) * 32
fig_math_W = lambda v: 130 + (v - 7) * 480
b = [txt(340, 30, '√55 einschachteln zwischen √49 = 7 und √64 = 8', size=15, bold=True),
     txt(20, 105, 'Zahl', 'start', 15, True), line(fig_math_A(49), 100, fig_math_A(64), 100, INK, 3),
     txt(20, 225, 'Wurzel', 'start', 15, True), line(fig_math_W(7), 220, fig_math_W(8), 220, INK, 3)]
for a, v, s, sv in ((49, 7, '49 = 7²', '7'), (55, 7.4, '55', '≈ 7,4'), (64, 8, '64 = 8²', '8')):
    col = fig_math_O if a == 55 else INK
    b += [line(fig_math_A(a), 92, fig_math_A(a), 108, col, 3), line(fig_math_W(v), 212, fig_math_W(v), 228, col, 3),
          line(fig_math_A(a), 112, fig_math_W(v), 208, '#868e96', 1.4, '5 4'),
          txt(fig_math_A(a), 82, s, size=15, bold=True, fill=col), txt(fig_math_W(v), 250, sv, size=15, bold=True, fill=col)]
b += [fig_math_brace(fig_math_A(49), fig_math_A(55), 122, '6', False, 14, True, fig_math_O),
      fig_math_brace(fig_math_A(49), fig_math_A(64), 150, '15', False, 14, True),
      txt(fig_math_A(55) + 20, 198, 'Anteil des Weges: 6/15 = 0,4', 'start', 14, True),
      txt(340, 286, 'Probe: 7,4² = 54,76, sehr nah an 55', size=14)]
save('m-wurzel-einschachteln', 680, 306, b)

# m-kleine-aenderung: MG4, 1,03² = 1 + 2 · 0,03 + 0,0009 as a square (strip width drawn enlarged)
fig_math_s, fig_math_e = 220, 26
b = [rect(60, 60, fig_math_s, fig_math_s, fig_math_LB, INK, 2.2, 0), rect(60 + fig_math_s, 60, fig_math_e, fig_math_s, fig_math_LO, INK, 2, 0),
     rect(60, 60 + fig_math_s, fig_math_s, fig_math_e, fig_math_LO, INK, 2, 0), rect(60 + fig_math_s, 60 + fig_math_s, fig_math_e, fig_math_e, fig_math_R, INK, 2, 0),
     txt(170, 176, '1 · 1 = 1', size=17, bold=True),
     txt(170, 48, '1', size=15, bold=True), txt(293, 48, '0,03', size=14, bold=True),
     txt(360, 100, '1,03² = 1 + 0,03 + 0,03 + 0,0009', 'start', 15, True),
     txt(360, 126, '= 1,0609, also +6,09 %', 'start', 14),
     rect(360, 150, 18, 18, fig_math_LO, INK, 1.6, 0), txt(386, 165, 'zwei Streifen: 2 · 0,03 = 0,06', 'start', 14),
     rect(360, 184, 18, 18, fig_math_R, INK, 1.6, 0), txt(386, 199, 'Ecke: 0,03² = 0,0009, winzig', 'start', 14),
     txt(360, 246, 'Näherung: 1,03² ≈ 1 + 2 · 0,03 = 1,06', 'start', 15, True, fig_math_B),
     txt(360, 272, '(Streifen breiter gezeichnet als 0,03)', 'start', 13, False, '#495057')]
save('m-kleine-aenderung', 690, 330, b)

# m-zehnerpotenz-treppe: M1, pattern 10³ = 1000 down to 10⁻² = 0,01: each step down in the exponent divides by 10
b = [txt(300, 30, 'Jeder Schritt nach unten in der Hochzahl teilt durch 10', size=15, bold=True),
     rect(60, 182, 480, 132, fig_math_LO, 'none', 0, 10), txt(530, 300, 'Muster fortgesetzt', 'end', 14, True, fig_math_O)]
for i, (p, v) in enumerate((('10³', '1000'), ('10²', '100'), ('10¹', '10'), ('10⁰', '1'), ('10⁻¹', '1/10 = 0,1'), ('10⁻²', '1/100 = 0,01'))):
    y = 76 + i * 44
    b += [txt(170, y, p, 'end', 18, True), txt(190, y, '=', 'middle', 16), txt(210, y, v, 'start', 16, i == 3)]
    if i < 5:
        b += [f'<path d="M346 {y - 2} q24 16 6 30" fill="none" stroke="{fig_math_P}" stroke-width="2.2"/>',
              f'<polygon points="346,{y + 33} 352,{y + 23} 357,{y + 31}" fill="{fig_math_P}"/>', txt(374, y + 19, ': 10', 'start', 14, True, fig_math_P)]
b += [txt(300, 342, 'Eine negative Hochzahl ergibt den Kehrwert, keine negative Zahl.', size=14)]
save('m-zehnerpotenz-treppe', 600, 360, b)

# m-vorzahl-hochzahl: M1 Beispiel 4, (2 · 10⁻³)² · 5 · 10⁴ : (8 · 10⁻⁶): Vorzahlen and Hochzahlen separately
b = [txt(340, 34, '(2 · 10⁻³)² · 5 · 10⁴ : (8 · 10⁻⁶)', size=17, bold=True),
     txt(340, 58, 'Klammer zuerst: (2 · 10⁻³)² = 4 · 10⁻⁶', size=14),
     arrow(290, 70, 190, 106), arrow(390, 70, 490, 106),
     rect(40, 110, 280, 96, fig_math_LP, INK, 2.2, 12), txt(180, 136, 'Vorzahlen für sich', size=15, bold=True),
     txt(180, 164, '4 · 5 : 8', size=15), txt(180, 190, '= 20 : 8 = 2,5', size=15, bold=True),
     rect(360, 110, 280, 96, fig_math_LO, INK, 2.2, 12), txt(500, 136, 'Hochzahlen für sich', size=15, bold=True),
     txt(500, 164, '−6 + 4 − (−6)', size=15), txt(500, 190, '= −2 + 6 = +4', size=15, bold=True),
     arrow(180, 210, 290, 244), arrow(500, 210, 390, 244),
     rect(220, 248, 240, 44, fig_math_LG, INK, 2.2, 12), txt(340, 276, '2,5 · 10⁴ = 25 000', size=16, bold=True)]
save('m-vorzahl-hochzahl', 680, 306, b)

# m-prozent-grundwert: M2 Beispiel 1b, 9 h are 18 % of the training time: 1 % = 0,5 h, 100 % = 50 h
fig_math_x0, fig_math_w = 60, 560
b = [txt(340, 30, '9 Stunden sind 18 % der Trainingszeit: wie lang ist das Ganze?', size=15, bold=True),
     rect(fig_math_x0, 90, fig_math_w, 50, '#ffffff', INK, 2.2, 0), rect(fig_math_x0, 90, fig_math_w * 0.18, 50, fig_math_LO, INK, 2.2, 0),
     txt(fig_math_x0 + fig_math_w * 0.18 / 2, 121, '9 h', size=16, bold=True), txt(fig_math_x0 + fig_math_w * 0.59, 121, '82 %', size=15, fill='#495057')]
for f, top, bot in ((0, '0 %', '0 h'), (0.18, '18 %', '9 h'), (1, '100 %', '50 h')):
    x = fig_math_x0 + fig_math_w * f
    b += [line(x, 80, x, 150, INK, 2), txt(x, 72, top, size=15, bold=True, fill=fig_math_O if f == 0.18 else INK), txt(x, 170, bot, size=15, bold=True, fill=fig_math_B if f == 1 else INK)]
b += [fig_math_brace(fig_math_x0, fig_math_x0 + fig_math_w, 184, 'Grundwert G = ? (der ganze Streifen, 100 %)', False, 15, True, fig_math_B),
      txt(340, 240, '18 % ≙ 9 h  →  1 % ≙ 0,5 h  →  100 % ≙ 50 h', size=15, bold=True),
      txt(340, 268, 'in einem Schritt: G = 9 h : 0,18 = 50 h', size=14)]
save('m-prozent-grundwert', 680, 290, b)

# m-faktor-rueckrechnen: M2 Beispiel 3, Hb falls by 15 %: old · 0,85 = 11,9, back: 11,9 : 0,85 = 14
b = [txt(320, 30, 'Änderung als Faktor, Rückrechnen mit demselben Faktor', size=15, bold=True),
     rect(40, 90, 170, 70, fig_math_LB, INK, 2.2, 12), txt(125, 120, '14 g/dl', size=17, bold=True), txt(125, 144, 'vorher (gesucht)', size=13),
     rect(430, 90, 170, 70, fig_math_LO, INK, 2.2, 12), txt(515, 120, '11,9 g/dl', size=17, bold=True), txt(515, 144, 'nach der Blutung', size=13),
     arrow(214, 108, 426, 108, 2.5), txt(320, 96, '· 0,85 (−15 %)', size=15, bold=True),
     f'<path d="M426 144 H220" fill="none" stroke="{fig_math_P}" stroke-width="2.5" stroke-dasharray="7 4"/>',
     f'<polygon points="214,144 225,138 225,150" fill="{fig_math_P}"/>', txt(320, 172, ': 0,85', size=15, bold=True, fill=fig_math_P),
     txt(320, 216, '11,9 : 0,85 = 1190 : 85 = 14', size=15, bold=True),
     txt(320, 242, 'Die 15 % beziehen sich auf den alten Wert, darum durch 0,85 teilen.', size=14),
     txt(320, 266, 'Probe: 15 % von 14 sind 2,1; 14 − 2,1 = 11,9', size=14)]
save('m-faktor-rueckrechnen', 640, 286, b)

# m-baum-zaehlprinzip: M4K, 3 T-Shirts and 2 Hosen: tree with 3 · 2 = 6 leaves
b = [txt(320, 30, 'Zählprinzip: 3 T-Shirts und 2 Hosen', size=15, bold=True),
     ring(60, 200, 27, INK, 2.2, '#f1f3f5'), txt(60, 205, 'Start', size=13, bold=True)]
fig_math_shirts = ((90, fig_math_LP), (200, fig_math_LO), (310, fig_math_LG))
for i, (y, col) in enumerate(fig_math_shirts):
    b += [line(87, 200 + (y - 200) * 0.12, 196, y, INK, 2), rect(200, y - 18, 110, 36, col, INK, 2, 8), txt(255, y + 5, f'T-Shirt {i + 1}', size=14, bold=True)]
    for j, dy in enumerate((-27, 27)):
        yy = y + dy
        b += [line(310, y, 386, yy, INK, 1.8), rect(390, yy - 15, 90, 30, '#ffffff', INK, 1.8, 8), txt(435, yy + 5, f'Hose {j + 1}', size=14),
              txt(500, yy + 5, f'T{i + 1} + H{j + 1}', 'start', 14, True)]
b += [txt(255, 372, '3 Äste', size=14, bold=True, fill=fig_math_P), txt(435, 372, 'je 2 Äste', size=14, bold=True, fill=fig_math_P),
      txt(320, 404, '3 · 2 = 6 Kombinationen', size=16, bold=True)]
save('m-baum-zaehlprinzip', 640, 424, b)

# m-paare-durch-k: M4A, 2 of 5 (A–E): 20 ordered choices, each pair twice: 20 : 2 = 10 pairs
fig_math_names = 'ABCDE'
fig_math_pc = ['#e5dbff', '#ffe8cc', '#d3f9d8', '#d0ebff', '#ffe3e3', '#fff3bf', '#c5f6fa', '#f3d9fa', '#e9fac8', '#ffdeeb']
b = [txt(340, 30, '2 aus 5: geordnet zählen, dann durch 2! teilen', size=15, bold=True),
     txt(185, 62, 'zweite Person', size=14, bold=True),
     f'<text x="38" y="185" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 38 185)">erste Person</text>']
fig_math_k = 0; fig_math_pid = {}
for r in range(5):
    for c in range(r + 1, 5):
        fig_math_pid[(r, c)] = fig_math_pid[(c, r)] = fig_math_k; fig_math_k += 1
for i in range(5):
    b += [txt(97 + i * 44 + 22, 86, fig_math_names[i], size=15, bold=True), txt(84, 92 + i * 44 + 27, fig_math_names[i], 'end', 15, True)]
for r in range(5):
    for c in range(5):
        x, y = 97 + c * 44, 92 + r * 44
        if r == c:
            b.append(rect(x, y, 44, 44, '#dee2e6', INK, 1.5, 0) + line(x + 8, y + 8, x + 36, y + 36, '#868e96', 1.5))
        else:
            b += [rect(x, y, 44, 44, fig_math_pc[fig_math_pid[(r, c)]], INK, 1.5, 0), txt(x + 22, y + 27, fig_math_names[r] + fig_math_names[c], size=14, bold=(r, c) in ((0, 1), (1, 0)))]
b += [rect(97 + 44, 92, 44, 44, 'none', fig_math_R, 3.5, 0), rect(97, 92 + 44, 44, 44, 'none', fig_math_R, 3.5, 0),
      txt(360, 120, '5 · 4 = 20 geordnete Auswahlen', 'start', 15, True),
      txt(360, 146, '(Diagonale: dieselbe Person, entfällt)', 'start', 13),
      txt(360, 190, 'Jedes Paar steht zweimal da:', 'start', 15, True), txt(360, 214, 'AB und BA (rot) sind dasselbe Paar.', 'start', 14, False, fig_math_R),
      txt(360, 262, '20 : 2! = 10 Paare', 'start', 16, True)]
save('m-paare-durch-k', 680, 330, b)

# m-bernoulli-drei-kinder: M4A Beispiel 4, Aa × Aa, 3 children, exactly one ill: 3 sequences of 9/64 each
def fig_math_kid(x, y, ill):
    return rect(x - 35, y - 20, 70, 40, fig_math_LR if ill else fig_math_LG, INK, 2.2, 12) + txt(x, y + 5, 'krank' if ill else 'gesund', size=13, bold=True)
b = [txt(330, 30, 'Genau ein Kind von dreien krank (Eltern Aa × Aa)', size=15, bold=True),
     txt(80, 62, "Kind 1", size=14, bold=True), txt(158, 62, "Kind 2", size=14, bold=True), txt(236, 62, "Kind 3", size=14, bold=True)]
for r in range(3):
    y = 100 + r * 62
    b += [fig_math_kid(80 + c * 78, y, c == r) for c in range(3)]
    f = ['¾'] * 3; f[r] = '¼'
    b.append(txt(304, y + 6, f'{f[0]} · {f[1]} · {f[2]} = 9/64', 'start', 16, True))
b += [fig_math_brace(530, 530, 0, '', True) if False else '',
      f'<path d="M520 76 h12 V248 h-12" fill="none" stroke="{INK}" stroke-width="2"/>', txt(546, 168, '3 Folgen', 'start', 15, True, fig_math_P),
      txt(330, 296, 'P(genau 1 krank) = 3 · 9/64 = 27/64 ≈ 42 %', size=16, bold=True),
      txt(330, 322, 'Der Faktor 3 ist die Zahl der Plätze für das kranke Kind.', size=14)]
save('m-bernoulli-drei-kinder', 660, 342, b)

# m-boxplot-sprint: M4S Beispiel 4, eleven sprint times, Q1 12,1, Median 12,6, Q3 13,2, fence 14,85, outlier 15,0
fig_math_S = lambda v: 60 + (v - 11.5) * 150
fig_math_times = (11.8, 12.0, 12.1, 12.3, 12.4, 12.6, 12.7, 12.9, 13.2, 13.5, 15.0)
fig_math_c = lambda v: f'{v:.2f}'.rstrip('0').replace('.', ',') if v != int(v) else str(int(v))
b = [txt(350, 30, 'Elf Sprintzeiten als Boxplot', size=15, bold=True),
     arrow(fig_math_S(11.5), 250, fig_math_S(15.45) + 14, 250, 2), txt(fig_math_S(15.45) + 20, 276, 's', 'end', 14, True)]
for v in (12, 13, 14, 15):
    b += [line(fig_math_S(v), 244, fig_math_S(v), 256, INK, 2), txt(fig_math_S(v), 276, str(v), size=14)]
b += [ring(fig_math_S(v), 226, 6, INK, 1.6, fig_math_LR if v == 15.0 else fig_math_LB) for v in fig_math_times]
b += [line(fig_math_S(11.8), 140, fig_math_S(12.1), 140, INK, 2.2), line(fig_math_S(11.8), 128, fig_math_S(11.8), 152, INK, 2.2),
      rect(fig_math_S(12.1), 116, fig_math_S(13.2) - fig_math_S(12.1), 48, fig_math_LP, INK, 2.2, 0),
      line(fig_math_S(12.6), 116, fig_math_S(12.6), 164, INK, 3.5),
      line(fig_math_S(13.2), 140, fig_math_S(13.5), 140, INK, 2.2), line(fig_math_S(13.5), 128, fig_math_S(13.5), 152, INK, 2.2),
      ring(fig_math_S(15.0), 140, 7, fig_math_R, 2.5, fig_math_LR),
      line(fig_math_S(14.85), 90, fig_math_S(14.85), 200, '#868e96', 1.6, '6 4'),
      txt(fig_math_S(14.85) - 8, 84, 'Grenze 13,2 + 1,5 · 1,1 = 14,85', 'end', 13, False, '#495057'),
      txt(fig_math_S(15.0) + 2, 186, 'Ausreißer', 'end', 14, True, fig_math_R),
      txt(fig_math_S(12.1), 108, 'Q1 12,1', size=14, bold=True), txt(fig_math_S(13.2), 108, 'Q3 13,2', size=14, bold=True),
      txt(fig_math_S(12.6), 184, 'Median 12,6', size=14, bold=True),
      txt(fig_math_S(11.8), 174, '11,8', size=13), txt(fig_math_S(13.5), 174, '13,5', size=13),
      fig_math_brace(fig_math_S(12.1), fig_math_S(13.2), 74, 'Quartilsabstand 1,1 s', True, 14),
      txt(350, 314, 'Die Box umfasst die mittleren 50 %; der Ausreißer 15,0 ändert sie nicht.', size=14)]
save('m-boxplot-sprint', 700, 334, b)

# m-normalverteilung-blutzucker: M4S Beispiel 3, μ = 90, σ = 8: 68 % in 82–98, 95 % in 74–106, 2,5 % above 106
fig_math_N = lambda v: 70 + (v - 62) * 10
fig_math_Y = lambda v: 250 - 190 * math.exp(-((v - 90) / 8) ** 2 / 2)
def fig_math_area(a, c):
    pts = [(fig_math_N(a + (c - a) * k / 60), fig_math_Y(a + (c - a) * k / 60)) for k in range(61)]
    return 'M' + f'{fig_math_N(a)} 250 ' + ' '.join(f'L{x:.1f} {y:.1f}' for x, y in pts) + f' L{fig_math_N(c)} 250 z'
b = [txt(350, 28, 'Nüchternblutzucker: μ = 90 mg/dl, σ = 8 mg/dl', size=15, bold=True),
     f'<path d="{fig_math_area(74, 106)}" fill="{fig_math_LB}"/>', f'<path d="{fig_math_area(82, 98)}" fill="#a5d8ff"/>',
     f'<path d="{fig_math_area(106, 118)}" fill="{fig_math_LR}"/>',
     curve([(fig_math_N(v / 4), fig_math_Y(v / 4)) for v in range(62 * 4, 118 * 4 + 1)], INK, 3),
     arrow(fig_math_N(62), 250, fig_math_N(118) + 10, 250, 2), txt(fig_math_N(118) + 10, 300, 'mg/dl', 'end', 14, True)]
for v in (74, 82, 90, 98, 106):
    b += [line(fig_math_N(v), 244, fig_math_N(v), 256, INK, 2), txt(fig_math_N(v), 276, str(v), size=14, bold=v in (90, 106))]
b += [txt(fig_math_N(74), 296, 'μ − 2σ', size=13), txt(fig_math_N(82), 296, 'μ − σ', size=13), txt(fig_math_N(90), 296, 'μ', size=13),
      txt(fig_math_N(98), 296, 'μ + σ', size=13), txt(fig_math_N(106), 296, 'μ + 2σ', size=13),
      txt(fig_math_N(90), 190, '68 %', size=16, bold=True), txt(fig_math_N(90), 210, '82 bis 98', size=13),
      fig_math_brace(fig_math_N(74), fig_math_N(106), 326, '95 % zwischen 74 und 106', False, 14),
      line(fig_math_N(108), 242, 558, 196, INK, 1.4), ring(fig_math_N(108), 242, 3.2, INK, 0, INK),
      txt(562, 174, 'über 106:', 'start', 14, True), txt(562, 194, 'etwa 2,5 %', 'start', 14, True)]
save('m-normalverteilung-blutzucker', 700, 360, b)

# fig, arith
# ---------------------------------------------------------------- Arithmetisches Problemlösen, group arith (AP1, AP2, AP2D, AP2Z, AP4F, AP4, AP5)
fig_arith_BLU, fig_arith_ORA, fig_arith_GRN, fig_arith_PUR, fig_arith_GRY = '#a5d8ff', '#ffc078', '#b2f2bb', '#d0bfff', '#e9ecef'
fig_arith_DBLU, fig_arith_DORA, fig_arith_DGR = '#1971c2', '#e8590c', '#495057'
def fig_arith_seg(x, y, w, h, fill, text='', size=15, bold=True, col=INK):
    """A bar segment with its label centred inside."""
    return rect(x, y, w, h, fill, INK, 2, 4) + (txt(x + w / 2, y + h / 2 + size * 0.35, text, 'middle', size, bold, col) if text else '')
def fig_arith_brace(x1, x2, y, text, size=14, col=INK, up=False):
    """Horizontal bracket from x1 to x2 at y with a label below (or above if up)."""
    d = -8 if up else 8
    return (f'<path d="M{x1} {y} v{d} H{x2} v{-d}" fill="none" stroke="{col}" stroke-width="1.8"/>'
            + txt((x1 + x2) / 2, y + (d - 8 if up else d + 18), text, 'middle', size, True, col))

# a-altersaufgabe-balken: AP1 Beispiel 1 as bar model; x = 80 px, 6 Jahre = 40 px; the 4th x of the mother lines up with two 6-blocks
fig_arith_U, fig_arith_S, fig_arith_X0 = 70, 35, 230
fig_arith_b = [txt(20, 30, 'Heute', 'start', 15, True), txt(20, 168, 'In 6 Jahren', 'start', 15, True)]
fig_arith_rows = [(44, 'Tochter', 'x'), (88, 'Mutter', 'xxxx'), (182, 'Tochter', 'x6'), (226, 'Mutter', 'xxxx6'),
                  (270, '3 · Tochter (sortiert)', 'xxx666')]
for fig_arith_y, fig_arith_name, fig_arith_parts in fig_arith_rows:
    fig_arith_b.append(txt(fig_arith_X0 - 12, fig_arith_y + 22, fig_arith_name, 'end', 14, True))
    fig_arith_x = fig_arith_X0
    for fig_arith_k, fig_arith_p in enumerate(fig_arith_parts):
        fig_arith_w = fig_arith_U if fig_arith_p == 'x' else fig_arith_S
        fig_arith_hi = (fig_arith_y == 226 and fig_arith_k == 3) or (fig_arith_y == 270 and fig_arith_k in (3, 4))
        fig_arith_fill = (fig_arith_ORA if fig_arith_hi else fig_arith_BLU) if fig_arith_p == 'x' else (fig_arith_ORA if fig_arith_hi else fig_arith_GRN)
        fig_arith_b.append(fig_arith_seg(fig_arith_x, fig_arith_y, fig_arith_w, 32, fig_arith_fill, fig_arith_p, 15))
        fig_arith_x += fig_arith_w
fig_arith_E = fig_arith_X0 + 4 * fig_arith_U + fig_arith_S
fig_arith_b += [line(fig_arith_E, 214, fig_arith_E, 314, INK, 1.6, '5 4'),
                txt(fig_arith_E + 12, 254, 'gleich lang:', 'start', 14, True),
                txt(fig_arith_E + 12, 272, '4x + 6 = 3x + 18', 'start', 14),
                fig_arith_brace(fig_arith_X0 + 3 * fig_arith_U, fig_arith_X0 + 4 * fig_arith_U, 306, 'x = 6 + 6 = 12', 14, fig_arith_DORA),
                txt(20, 366, 'Tochter 12, Mutter 4 · 12 = 48. Probe: 54 = 3 · 18.', 'start', 15, True)]
save('a-altersaufgabe-balken', 700, 384, fig_arith_b)

# a-koepfe-beine: AP1 Beispiel 4, "alles von einer Sorte": 20 Tiere als Hühner (40 Beine), 8 bekommen je 2 Beine dazu (56)
def fig_arith_animal(cx, cy, legs, extra):
    """A head (circle) with 2 legs; extra adds two orange legs."""
    o = [ring(cx, cy, 9, INK, 2, '#fff3bf')]
    for dx in (-4, 4):
        o.append(line(cx + dx * 0.6, cy + 9, cx + dx, cy + 30, INK, 2.5))
    if extra:
        for dx in (-12, 12):
            o.append(line(cx + dx * 0.45, cy + 7, cx + dx, cy + 30, fig_arith_DORA, 3.5))
    return ''.join(o)
fig_arith_b = [txt(20, 30, 'Annahme: alle 20 sind Hühner', 'start', 15, True), txt(620, 30, '20 · 2 = 40 Beine', 'end', 15, True)]
fig_arith_b += [fig_arith_animal(44 + 29 * k, 56, 2, False) for k in range(20)]
fig_arith_b += [txt(20, 136, 'Es fehlen 56 − 40 = 16 Beine; jedes Kaninchen hat 2 mehr', 'start', 15, True),
                rect(30, 154, 8 * 29 + 2, 52, '#fff4e6', fig_arith_DORA, 2, 8)]
fig_arith_b += [fig_arith_animal(44 + 29 * k, 162, 4, k < 8) for k in range(20)]
fig_arith_b += [fig_arith_brace(30, 30 + 8 * 29 + 2, 214, '16 : 2 = 8 Kaninchen', 14, fig_arith_DORA),
                fig_arith_brace(44 + 29 * 8 - 12, 44 + 29 * 19 + 12, 214, '12 Hühner', 14),
                txt(320, 278, 'Probe: 8 · 4 + 12 · 2 = 32 + 24 = 56 Beine', 'middle', 15, True)]
save('a-koepfe-beine', 640, 300, fig_arith_b)

# a-verhaeltnis-aufteilen: AP2 Beispiel 1, 360 € im Verhältnis 4 : 3 : 2 = 9 Teile zu je 40 €
fig_arith_b = [txt(320, 28, '360 € im Verhältnis 4 : 3 : 2', 'middle', 16, True),
               fig_arith_brace(50, 590, 82, '9 Teile, ein Teil = 360 € : 9 = 40 €', 14, INK, True)]
for fig_arith_k in range(9):
    fig_arith_fill = fig_arith_BLU if fig_arith_k < 4 else fig_arith_GRN if fig_arith_k < 7 else fig_arith_ORA
    fig_arith_b.append(fig_arith_seg(50 + 60 * fig_arith_k, 90, 60, 44, fig_arith_fill, '40 €', 14))
fig_arith_b += [fig_arith_brace(50, 290, 144, 'Platz 1: 4 · 40 = 160 €'),
                fig_arith_brace(290, 470, 144, 'Platz 2: 120 €'),
                fig_arith_brace(470, 590, 144, 'Platz 3: 80 €'),
                txt(320, 220, 'Anteile am Ganzen: 4/9, 3/9 und 2/9', 'middle', 15, False, fig_arith_DGR)]
save('a-verhaeltnis-aufteilen', 640, 244, fig_arith_b)

# a-verhaeltnis-verketten: AP2 Beispiel 2, A : F = 3 : 2 erweitert zu 6 : 4, F : P = 4 : 5, zusammen 6 : 4 : 5 = 15 Teile zu je 5
fig_arith_U, fig_arith_X0 = 34, 180
fig_arith_x = lambda k: fig_arith_X0 + fig_arith_U * k
fig_arith_b = [txt(20, 44, 'Anfänger :', 'start', 14, True), txt(20, 62, 'Fortgeschrittene', 'start', 14, True), txt(20, 80, '3 : 2 = 6 : 4', 'start', 14),
               txt(20, 142, 'Fortgeschrittene :', 'start', 14, True), txt(20, 160, 'Profis', 'start', 14, True), txt(20, 178, '4 : 5', 'start', 14)]
for fig_arith_k in range(3):
    fig_arith_b.append(fig_arith_seg(fig_arith_x(2 * fig_arith_k), 36, 2 * fig_arith_U, 40, fig_arith_BLU))
for fig_arith_k in range(2):
    fig_arith_b.append(fig_arith_seg(fig_arith_x(6 + 2 * fig_arith_k), 36, 2 * fig_arith_U, 40, fig_arith_GRN))
fig_arith_b += [line(fig_arith_x(k), 40, fig_arith_x(k), 72, INK, 1.4, '4 3') for k in (1, 3, 5, 7, 9)]
fig_arith_b += [txt(fig_arith_x(3), 30, '3 Teile, je geteilt: 6', 'middle', 14, False, INK),
                txt(fig_arith_x(10) + 10, 61, '2 Teile, je geteilt: 4', 'start', 14, False, INK)]
fig_arith_b += [fig_arith_seg(fig_arith_x(6 + k), 134, fig_arith_U, 40, fig_arith_GRN) for k in range(4)]
fig_arith_b += [fig_arith_seg(fig_arith_x(10 + k), 134, fig_arith_U, 40, fig_arith_ORA) for k in range(5)]
fig_arith_b += [line(fig_arith_x(6), 80, fig_arith_x(6), 130, fig_arith_DBLU, 1.6, '5 4'), line(fig_arith_x(10), 80, fig_arith_x(10), 130, fig_arith_DBLU, 1.6, '5 4'),
                txt(fig_arith_x(8), 110, 'je 4 Teile', 'middle', 13, True, fig_arith_DBLU),
                txt(20, 246, 'zusammen', 'start', 14, True), txt(20, 264, '6 : 4 : 5', 'start', 14)]
for fig_arith_k in range(15):
    fig_arith_fill = fig_arith_BLU if fig_arith_k < 6 else fig_arith_GRN if fig_arith_k < 10 else fig_arith_ORA
    fig_arith_b.append(fig_arith_seg(fig_arith_x(fig_arith_k), 232, fig_arith_U, 40, fig_arith_fill, '5', 14))
fig_arith_b += [fig_arith_brace(fig_arith_x(0), fig_arith_x(15), 224, '15 Teile, ein Teil = 75 : 15 = 5', 14, INK, True),
                fig_arith_brace(fig_arith_x(0), fig_arith_x(6), 282, '30 Anfänger'),
                fig_arith_brace(fig_arith_x(6), fig_arith_x(10), 282, '20 Fortgeschrittene'),
                fig_arith_brace(fig_arith_x(10), fig_arith_x(15), 282, '25 Profis')]
save('a-verhaeltnis-verketten', 700, 330, fig_arith_b)

# a-durchschnitt-ausgleich: AP2D Beispiel 1, acht Werte 15, ein neunter 24; er gibt jedem der 9 Werte 1 ab, alle stehen dann auf 16
fig_arith_P, fig_arith_B0 = 9, 340
fig_arith_y = lambda v: fig_arith_B0 - v * fig_arith_P
fig_arith_b = [line(40, fig_arith_B0, 600, fig_arith_B0, INK, 2.5)]
for fig_arith_k in range(9):
    fig_arith_x = 56 + 52 * fig_arith_k
    if fig_arith_k < 8:
        fig_arith_b += [rect(fig_arith_x, fig_arith_y(15), 38, 15 * fig_arith_P, fig_arith_BLU, INK, 2, 2),
                        rect(fig_arith_x, fig_arith_y(16), 38, fig_arith_P, fig_arith_ORA, INK, 1.5, 0),
                        txt(fig_arith_x + 19, fig_arith_y(15) + 26, '15', 'middle', 14, True)]
    else:
        fig_arith_b += [rect(fig_arith_x, fig_arith_y(16), 38, 16 * fig_arith_P, fig_arith_PUR, INK, 2, 2),
                        rect(fig_arith_x, fig_arith_y(24), 38, 8 * fig_arith_P, '#fff4e6', fig_arith_DORA, 2, 0),
                        txt(fig_arith_x + 19, fig_arith_y(24) - 8, '24', 'middle', 14, True),
                        txt(fig_arith_x + 19, fig_arith_y(16) + 26, '16', 'middle', 14, True)]
    fig_arith_b.append(txt(fig_arith_x + 19, fig_arith_B0 + 22, str(fig_arith_k + 1), 'middle', 13, False, fig_arith_DGR))
fig_arith_b += [line(40, fig_arith_y(16), 600, fig_arith_y(16), fig_arith_DORA, 1.8, '6 4'),
                txt(600, fig_arith_y(16) - 8, 'Schnitt 16', 'end', 14, True, fig_arith_DORA),
                txt(20, fig_arith_y(24) - 32, 'Der neunte Wert hat 8 Punkte über 16; die gibt er ab, je 1 an die acht anderen.', 'start', 14, False, fig_arith_DGR),
                arrow(472, fig_arith_y(21), 432, fig_arith_y(16) - 26, 2),
                txt(20, 30, 'Alte Summe 8 · 15 = 120, neue Summe 9 · 16 = 144', 'start', 14, True), txt(20, 52, 'Neunter Wert: 144 − 120 = 24', 'start', 14, True),
                txt(20, fig_arith_B0 + 50, 'Abgabe-Regel: 15 + 9 · 1 = 24 (Schnitt 15, steigt um 1, 9 Werte)', 'start', 14, True)]
save('a-durchschnitt-ausgleich', 640, 410, fig_arith_b)

# a-gewichtet-hebel: AP2D Beispiel 2, Kurs A (18 Personen, 12 Punkte) und B (12 Personen, 17 Punkte) auf einem Hebel; Drehpunkt bei 14
fig_arith_X = lambda v: 80 + (v - 10) * 60
fig_arith_L = 150
fig_arith_b = [txt(20, 30, 'Punkte (Durchschnitt)', 'start', 14, True), line(fig_arith_X(10), fig_arith_L, fig_arith_X(19), fig_arith_L, INK, 3)]
for fig_arith_v in range(10, 20):
    fig_arith_b += [line(fig_arith_X(fig_arith_v), fig_arith_L - 5, fig_arith_X(fig_arith_v), fig_arith_L + 5, INK, 2),
                    txt(fig_arith_X(fig_arith_v), fig_arith_L + 50, str(fig_arith_v), 'middle', 14, fig_arith_v in (12, 14, 17))]
for fig_arith_v, fig_arith_n, fig_arith_t, fig_arith_c in ((12, 18, 'Kurs A: 18 Personen', fig_arith_BLU), (17, 12, 'Kurs B: 12 Personen', fig_arith_GRN)):
    fig_arith_r = 34 * math.sqrt(fig_arith_n / 18)
    fig_arith_b += [ring(fig_arith_X(fig_arith_v), fig_arith_L - 2 - fig_arith_r, fig_arith_r, INK, 2, fig_arith_c),
                    txt(fig_arith_X(fig_arith_v), fig_arith_L - 2 - fig_arith_r + 6, f'×{fig_arith_n}', 'middle', 16, True),
                    txt(fig_arith_X(fig_arith_v), fig_arith_L - 2 - 2 * fig_arith_r - 10, fig_arith_t, 'middle', 14, True)]
fig_arith_b += [f'<polygon points="{fig_arith_X(14)},{fig_arith_L + 2} {fig_arith_X(14) - 13},{fig_arith_L + 26} {fig_arith_X(14) + 13},{fig_arith_L + 26}" fill="{fig_arith_DORA}"/>',
                fig_arith_brace(fig_arith_X(12), fig_arith_X(14), fig_arith_L + 62, 'Abstand 2', 14, fig_arith_DBLU),
                fig_arith_brace(fig_arith_X(14), fig_arith_X(17), fig_arith_L + 62, 'Abstand 3', 14, fig_arith_DBLU),
                txt(fig_arith_X(14), 34, 'Gesamtschnitt 14', 'middle', 15, True, fig_arith_DORA),
                line(fig_arith_X(14), 44, fig_arith_X(14), fig_arith_L - 4, fig_arith_DORA, 1.8, '5 4'),
                txt(320, 268, '(18 · 12 + 12 · 17) : 30 = 420 : 30 = 14;   Abstände 2 : 3 = 12 : 18', 'middle', 14, True)]
save('a-gewichtet-hebel', 640, 290, fig_arith_b)

# a-steuer-faktor: AP2Z Beispiel 2, Nettopreis 140 € = 100 %, Steuer 7 % = 9,80 €, Bruttopreis 149,80 € = 107 %; Fehler: 7 % vom Brutto
fig_arith_K = 3.2
fig_arith_b = [txt(20, 30, 'Die 7 % beziehen sich auf den Nettopreis', 'start', 15, True),
               fig_arith_seg(40, 64, 100 * fig_arith_K, 46, fig_arith_BLU, 'Nettopreis 140 € = 100 %', 15),
               fig_arith_seg(40 + 100 * fig_arith_K, 64, 7 * fig_arith_K, 46, fig_arith_ORA),
               lab(40 + 103.5 * fig_arith_K, 64, 40 + 112 * fig_arith_K, 52, 'Steuer 7 % = 9,80 €', 'start', True),
               fig_arith_brace(40, 40 + 107 * fig_arith_K, 120, 'Bruttopreis 149,80 € = 107 %'),
               txt(40, 196, 'Rückwärts durch den Faktor teilen:', 'start', 14, True),
               txt(40, 218, '149,80 : 1,07 = 140 €;  Steuer 149,80 − 140 = 9,80 € (= 7/107 des Bruttopreises)', 'start', 14),
               txt(40, 250, 'Falsch: 7 % von 149,80 € ≈ 10,49 € (Grundwert verwechselt)', 'start', 14, True, '#c92a2a')]
save('a-steuer-faktor', 640, 274, fig_arith_b)

# a-zinseszins-einfach: AP2Z Beispiel 4, Zinsen pro Jahr bei 10 % auf 2 000 €: einfach 200 jedes Jahr, Zinseszins 200, 220, 242 (Zinsen auf Zinsen orange, zusammen 62 €)
fig_arith_B0, fig_arith_K = 330, 0.8
fig_arith_b = [txt(20, 30, 'Zinseszins: 2 000 → 2 200 → 2 420 → 2 662 € (jedes Jahr · 1,1)', 'start', 14, True),
               txt(20, 52, 'Einfache Zinsen: 2 000 → 2 200 → 2 400 → 2 600 €', 'start', 14, True, fig_arith_DGR),
               line(80, fig_arith_B0, 620, fig_arith_B0, INK, 2.5), line(80, fig_arith_B0, 80, fig_arith_B0 - 250 * fig_arith_K, INK, 2)]
for fig_arith_v in (0, 100, 200):
    fig_arith_b += [line(74, fig_arith_B0 - fig_arith_v * fig_arith_K, 80, fig_arith_B0 - fig_arith_v * fig_arith_K, INK, 2),
                    txt(68, fig_arith_B0 - fig_arith_v * fig_arith_K + 5, str(fig_arith_v), 'end', 13)]
fig_arith_b.append(f'<text x="24" y="{fig_arith_B0 - 100 * fig_arith_K}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 24 {fig_arith_B0 - 100 * fig_arith_K})">Zinsen im Jahr (€)</text>')
for fig_arith_j, fig_arith_extra in enumerate((0, 20, 42)):
    fig_arith_x = 130 + 160 * fig_arith_j
    fig_arith_b += [rect(fig_arith_x, fig_arith_B0 - 200 * fig_arith_K, 50, 200 * fig_arith_K, fig_arith_GRY, INK, 2, 2),
                    txt(fig_arith_x + 25, fig_arith_B0 - 200 * fig_arith_K - 10, '200', 'middle', 14, True, fig_arith_DGR),
                    rect(fig_arith_x + 60, fig_arith_B0 - 200 * fig_arith_K, 50, 200 * fig_arith_K, fig_arith_BLU, INK, 2, 2),
                    txt(fig_arith_x + 55, fig_arith_B0 + 22, f'Jahr {fig_arith_j + 1}', 'middle', 14, True)]
    if fig_arith_extra:
        fig_arith_b += [rect(fig_arith_x + 60, fig_arith_B0 - (200 + fig_arith_extra) * fig_arith_K, 50, fig_arith_extra * fig_arith_K, fig_arith_ORA, INK, 2, 0),
                        txt(fig_arith_x + 85, fig_arith_B0 - (200 + fig_arith_extra) * fig_arith_K - 10, f'{200 + fig_arith_extra} (+{fig_arith_extra})', 'middle', 14, True, fig_arith_DORA)]
    else:
        fig_arith_b.append(txt(fig_arith_x + 85, fig_arith_B0 - 200 * fig_arith_K - 10, '200', 'middle', 14, True))
fig_arith_b += [rect(90, 76, 16, 16, fig_arith_GRY, INK, 1.5, 2), txt(112, 89, 'einfach', 'start', 14),
                rect(190, 76, 16, 16, fig_arith_BLU, INK, 1.5, 2), txt(212, 89, 'Zinseszins', 'start', 14),
                rect(310, 76, 16, 16, fig_arith_ORA, INK, 1.5, 2), txt(332, 89, 'Zinsen auf Zinsen: 20 + 42 = 62 €', 'start', 14, True)]
save('a-zinseszins-einfach', 640, 364, fig_arith_b)

# a-differenzen-tabelle: AP4F Beispiel 2, 1, 4, 10, 19, 31 mit Differenzen 3, 6, 9, 12 und zweiten Differenzen 3; von unten fortgesetzt: 15, 46
fig_arith_X = lambda k: 200 + 76 * k
fig_arith_rows = [(60, 'Folge', [1, 4, 10, 19, 31, 46], 0), (130, '1. Differenzen', [3, 6, 9, 12, 15], 0.5), (200, '2. Differenzen', [3, 3, 3, 3], 1)]
fig_arith_b = []
for fig_arith_r, (fig_arith_y, fig_arith_name, fig_arith_vals, fig_arith_off) in enumerate(fig_arith_rows):
    fig_arith_b.append(txt(20, fig_arith_y + 5, fig_arith_name, 'start', 14, True))
    for fig_arith_k, fig_arith_v in enumerate(fig_arith_vals):
        fig_arith_new = fig_arith_k == len(fig_arith_vals) - 1
        fig_arith_cx = fig_arith_X(fig_arith_k + fig_arith_off)
        fig_arith_b += [ring(fig_arith_cx, fig_arith_y, 21, fig_arith_DORA if fig_arith_new else INK, 2.5 if fig_arith_new else 2, '#fff4e6' if fig_arith_new else (fig_arith_BLU, fig_arith_GRN, fig_arith_PUR)[fig_arith_r]),
                        txt(fig_arith_cx, fig_arith_y + 6, str(fig_arith_v), 'middle', 16, True, fig_arith_DORA if fig_arith_new else INK)]
        if fig_arith_r:
            fig_arith_up = fig_arith_rows[fig_arith_r - 1]
            for fig_arith_s in (0, 1):
                fig_arith_px = fig_arith_X(fig_arith_k + fig_arith_s + fig_arith_up[3])
                fig_arith_b.append(line(fig_arith_px + (8 if fig_arith_s == 0 else -8), fig_arith_up[0] + 21, fig_arith_cx + (-8 if fig_arith_s == 0 else 8), fig_arith_y - 21,
                                        fig_arith_DORA if fig_arith_new else '#adb5bd', 2 if fig_arith_new else 1.5, '4 3' if fig_arith_new else ''))
fig_arith_b += [txt(20, 262, 'Zweite Differenzen gleich (3): quadratisches Muster. Von unten nach oben', 'start', 14, True, fig_arith_DORA),
                txt(20, 282, 'fortsetzen: 12 + 3 = 15, dann 31 + 15 = 46.', 'start', 14, True, fig_arith_DORA)]
save('a-differenzen-tabelle', 640, 300, fig_arith_b)

# a-teiler-gitter: AP4, 72 = 2³ · 3²: jeder Teiler ist 2 hoch 0 bis 3 mal 3 hoch 0 bis 2, also 4 · 3 = 12 Teiler in einem Gitter
fig_arith_C, fig_arith_R, fig_arith_x0, fig_arith_y0 = 84, 52, 140, 74
fig_arith_b = [txt(20, 30, '72 = 2³ · 3²: 12 Teiler = 3 Zeilen · 4 Spalten', 'start', 16, True)]
for fig_arith_i, fig_arith_h in enumerate(('1 = 2⁰', '2 = 2¹', '4 = 2²', '8 = 2³')):
    fig_arith_b.append(txt(fig_arith_x0 + fig_arith_C * fig_arith_i + fig_arith_C / 2, fig_arith_y0 - 12, fig_arith_h, 'middle', 14, True, fig_arith_DBLU))
for fig_arith_j, fig_arith_h in enumerate(('1', '3', '9')):
    fig_arith_b.append(txt(fig_arith_x0 - 14, fig_arith_y0 + fig_arith_R * fig_arith_j + fig_arith_R / 2 + 5, fig_arith_h + ' = 3' + '⁰¹²'[fig_arith_j], 'end', 14, True, fig_arith_DORA))
    for fig_arith_i, fig_arith_p in enumerate((1, 2, 4, 8)):
        fig_arith_b.append(fig_arith_seg(fig_arith_x0 + fig_arith_C * fig_arith_i, fig_arith_y0 + fig_arith_R * fig_arith_j, fig_arith_C, fig_arith_R,
                                         (fig_arith_BLU, fig_arith_GRN, fig_arith_PUR)[fig_arith_j], str(int(fig_arith_h) * fig_arith_p), 16))
fig_arith_b += [txt(fig_arith_x0 + 4 * fig_arith_C + 18, fig_arith_y0 + 20, '4 Spalten:', 'start', 14, True, fig_arith_DBLU),
                txt(fig_arith_x0 + 4 * fig_arith_C + 18, fig_arith_y0 + 40, 'die 2 null- bis', 'start', 14, False, fig_arith_DBLU),
                txt(fig_arith_x0 + 4 * fig_arith_C + 18, fig_arith_y0 + 58, 'dreimal', 'start', 14, False, fig_arith_DBLU),
                txt(fig_arith_x0 + 4 * fig_arith_C + 18, fig_arith_y0 + 96, '3 Zeilen:', 'start', 14, True, fig_arith_DORA),
                txt(fig_arith_x0 + 4 * fig_arith_C + 18, fig_arith_y0 + 116, 'die 3 null- bis', 'start', 14, False, fig_arith_DORA),
                txt(fig_arith_x0 + 4 * fig_arith_C + 18, fig_arith_y0 + 134, 'zweimal', 'start', 14, False, fig_arith_DORA),
                txt(320, fig_arith_y0 + 3 * fig_arith_R + 40, '(3 + 1) · (2 + 1) = 4 · 3 = 12 Teiler, 1 und 72 mitgezählt', 'middle', 15, True)]
save('a-teiler-gitter', 640, 280, fig_arith_b)

# a-wochentag-rest: AP4 Beispiel 4, 30. Training alle 4 Tage ab Montag: 29 Abstände · 4 = 116 Tage = 16 · 7 + 4, auf dem Wochenring Montag + 4 = Freitag
fig_arith_cx, fig_arith_cy, fig_arith_r = 470, 168, 104
fig_arith_days = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']
fig_arith_pts = on_ring(fig_arith_cx, fig_arith_cy, fig_arith_r, 7)
fig_arith_b = [ring(fig_arith_cx, fig_arith_cy, fig_arith_r, '#adb5bd', 2)]
for fig_arith_k in range(1, 5):
    fig_arith_a0, fig_arith_a1 = -90 + 360 * (fig_arith_k - 1) / 7 + 9, -90 + 360 * fig_arith_k / 7 - 9
    fig_arith_rr = fig_arith_r + 34
    fig_arith_p0 = (fig_arith_cx + fig_arith_rr * math.cos(math.radians(fig_arith_a0)), fig_arith_cy + fig_arith_rr * math.sin(math.radians(fig_arith_a0)))
    fig_arith_p1 = (fig_arith_cx + fig_arith_rr * math.cos(math.radians(fig_arith_a1)), fig_arith_cy + fig_arith_rr * math.sin(math.radians(fig_arith_a1)))
    fig_arith_b.append(f'<path d="M{fig_arith_p0[0]:.1f} {fig_arith_p0[1]:.1f} A{fig_arith_rr} {fig_arith_rr} 0 0 1 {fig_arith_p1[0]:.1f} {fig_arith_p1[1]:.1f}" fill="none" stroke="{fig_arith_DORA}" stroke-width="3"/>')
    fig_arith_ang = math.radians(fig_arith_a1); fig_arith_t = (-math.sin(fig_arith_ang), math.cos(fig_arith_ang))
    fig_arith_b.append(arrow(fig_arith_p1[0] - 6 * fig_arith_t[0], fig_arith_p1[1] - 6 * fig_arith_t[1], fig_arith_p1[0] + 4 * fig_arith_t[0], fig_arith_p1[1] + 4 * fig_arith_t[1], 3)
                       .replace(f'fill="{INK}"', f'fill="{fig_arith_DORA}"').replace(f'stroke="{INK}"', f'stroke="{fig_arith_DORA}"'))
    fig_arith_am = math.radians(-90 + 360 * (fig_arith_k - 0.5) / 7)
    fig_arith_b.append(txt(fig_arith_cx + (fig_arith_rr + 16) * math.cos(fig_arith_am), fig_arith_cy + (fig_arith_rr + 16) * math.sin(fig_arith_am) + 5, f'+{fig_arith_k}', 'middle', 14, True, fig_arith_DORA))
for fig_arith_k, ((fig_arith_x, fig_arith_y), fig_arith_d) in enumerate(zip(fig_arith_pts, fig_arith_days)):
    fig_arith_fill = fig_arith_BLU if fig_arith_k == 0 else fig_arith_ORA if fig_arith_k == 4 else '#f8f9fa'
    fig_arith_b += [ring(fig_arith_x, fig_arith_y, 22, INK, 2, fig_arith_fill), txt(fig_arith_x, fig_arith_y + 5, fig_arith_d, 'middle', 15, True)]
fig_arith_b += [txt(fig_arith_cx, fig_arith_cy - 4, '16 Wochen = 112 Tage', 'middle', 14, False, fig_arith_DGR),
                txt(fig_arith_cx, fig_arith_cy + 16, 'wieder Montag', 'middle', 14, False, fig_arith_DGR),
                txt(20, 60, '30. Training, alle 4 Tage:', 'start', 15, True),
                txt(20, 90, '30 − 1 = 29 Abstände', 'start', 14),
                txt(20, 114, '29 · 4 = 116 Tage', 'start', 14),
                txt(20, 138, '116 = 16 · 7 + 4', 'start', 14, True),
                txt(20, 170, 'Es zählt nur der Rest 4:', 'start', 14),
                txt(20, 194, 'Montag + 4 = Freitag', 'start', 15, True, fig_arith_DORA),
                txt(20, 250, 'Falsch: 30 · 4 = 120 Tage', 'start', 14, False, '#c92a2a'),
                txt(20, 272, '(ein Abstand zu viel) → Dienstag', 'start', 14, False, '#c92a2a')]
save('a-wochentag-rest', 640, 340, fig_arith_b)

# a-zerlegen-flaeche: AP5 Zerlegen als Flächenmodell, 17 · 6 = 10 · 6 + 7 · 6 = 60 + 42 und 49 · 8 = 50 · 8 − 1 · 8 = 400 − 8
fig_arith_u = 18
fig_arith_b = [txt(20, 30, 'Zerlegen: 17 · 6 = (10 + 7) · 6', 'start', 15, True),
               fig_arith_seg(60, 74, 10 * fig_arith_u, 6 * fig_arith_u, fig_arith_BLU, '10 · 6 = 60', 15),
               fig_arith_seg(60 + 10 * fig_arith_u, 74, 7 * fig_arith_u, 6 * fig_arith_u, fig_arith_GRN, '7 · 6 = 42', 15),
               fig_arith_brace(60, 60 + 10 * fig_arith_u, 74, '10', 14, INK, True), fig_arith_brace(60 + 10 * fig_arith_u, 60 + 17 * fig_arith_u, 74, '7', 14, INK, True),
               txt(48, 74 + 3 * fig_arith_u + 5, '6', 'end', 14, True),
               txt(60 + 17 * fig_arith_u + 22, 74 + 3 * fig_arith_u + 5, '= 60 + 42 = 102', 'start', 15, True)]
fig_arith_u2, fig_arith_Y2 = 9, 262
fig_arith_SW = 20; fig_arith_SX = 60 + 50 * fig_arith_u2 - fig_arith_SW  # strip drawn wider than 1 unit
fig_arith_b += [txt(20, 214, 'Ergänzen: 49 · 8 = (50 − 1) · 8   (anderer Maßstab, Streifen breiter)', 'start', 15, True),
                fig_arith_seg(60, fig_arith_Y2, 50 * fig_arith_u2, 8 * fig_arith_u2, fig_arith_BLU, '50 · 8 = 400', 15),
                rect(fig_arith_SX, fig_arith_Y2, fig_arith_SW, 8 * fig_arith_u2, '#fff4e6', fig_arith_DORA, 2, 0),
                line(fig_arith_SX, fig_arith_Y2, fig_arith_SX + fig_arith_SW, fig_arith_Y2 + 8 * fig_arith_u2, fig_arith_DORA, 2),
                line(fig_arith_SX + fig_arith_SW, fig_arith_Y2, fig_arith_SX, fig_arith_Y2 + 8 * fig_arith_u2, fig_arith_DORA, 2),
                lab(fig_arith_SX + fig_arith_SW / 2, fig_arith_Y2 + 8 * fig_arith_u2, fig_arith_SX + fig_arith_SW + 14, fig_arith_Y2 + 8 * fig_arith_u2 + 28, '− 1 · 8 = −8', 'start', True),
                fig_arith_brace(60, fig_arith_SX, fig_arith_Y2 + 8 * fig_arith_u2, '49', 14),
                fig_arith_brace(60, 60 + 50 * fig_arith_u2, fig_arith_Y2, '50', 14, INK, True),
                txt(48, fig_arith_Y2 + 4 * fig_arith_u2 + 5, '8', 'end', 14, True),
                txt(60 + 50 * fig_arith_u2 + 14, fig_arith_Y2 + 4 * fig_arith_u2 + 5, '= 400 − 8 = 392', 'start', 15, True)]
save('a-zerlegen-flaeche', 680, 384, fig_arith_b)

# a-zaehlen-einschraenkungen: AP4W, the lesson's central idea: three questions first, then the two ways
# to count with a restriction: the restricted place first (Beispiel 2: 5 · 8 · 7 · 6 = 1 680) or all minus
# the forbidden ones (Beispiel 3: 8 · 7 = 56 Besetzungen als Raster, die 2 verbotenen markiert: 54)
fig_arith_b = [txt(20, 32, 'Erst klären: zählen oder Wahrscheinlichkeit? Reihenfolge ja oder nein? Welche Einschränkung?', 'start', 13, True),
               txt(20, 74, 'Weg 1: eingeschränkte Stelle zuerst', 'start', 15, True, fig_arith_DBLU),
               txt(20, 96, 'Code aus 1 bis 9, keine Ziffer doppelt, erste ≥ 5', 'start', 13)]
for fig_arith_i, (fig_arith_n, fig_arith_h) in enumerate(((5, '5 bis 9'), (8, 'übrig'), (7, 'übrig'), (6, 'übrig'))):
    fig_arith_x = 30 + fig_arith_i * 74
    fig_arith_b += [fig_arith_seg(fig_arith_x, 116, 56, 56, fig_arith_ORA if fig_arith_i == 0 else fig_arith_BLU, str(fig_arith_n), 22),
                    txt(fig_arith_x + 28, 192, fig_arith_h, 'middle', 12, fig_arith_i == 0, fig_arith_DORA if fig_arith_i == 0 else fig_arith_DGR)]
    if fig_arith_i: fig_arith_b.append(txt(fig_arith_x - 9, 150, '·', 'middle', 20, True))
fig_arith_b += [txt(30, 226, '5 · 8 · 7 · 6 = 1 680', 'start', 16, True),
                txt(30, 252, 'Die Stelle mit den wenigsten Möglichkeiten', 'start', 13, False, fig_arith_DGR),
                txt(30, 270, 'wird zuerst besetzt, dann die freien.', 'start', 13, False, fig_arith_DGR)]
# Weg 2: 8 x 8 grid, rows = Chef, columns = Co; the diagonal (one person, both posts) is impossible
fig_arith_c, fig_arith_x0, fig_arith_y0 = 24, 452, 120
fig_arith_b += [txt(372, 74, 'Weg 2: alle minus die verbotenen', 'start', 15, True, fig_arith_DORA),
                txt(372, 96, '8 Trainer, Chef und Co; A und B nicht zusammen', 'start', 13),
                txt(fig_arith_x0 + 4 * fig_arith_c, fig_arith_y0 - 6, 'Co-Trainer', 'middle', 12, True),
                f'<text x="{fig_arith_x0 - 30}" y="{fig_arith_y0 + 4 * fig_arith_c}" text-anchor="middle" font-size="12" font-weight="800" fill="{INK}" transform="rotate(-90 {fig_arith_x0 - 30} {fig_arith_y0 + 4 * fig_arith_c})">Cheftrainer</text>']
for fig_arith_r in range(8):
    fig_arith_b.append(txt(fig_arith_x0 - 8, fig_arith_y0 + fig_arith_r * fig_arith_c + 16, 'ABCDEFGH'[fig_arith_r], 'middle', 11, True, fig_arith_DGR))
    for fig_arith_k in range(8):
        fig_arith_fill = fig_arith_GRY if fig_arith_r == fig_arith_k else '#ff8787' if {fig_arith_r, fig_arith_k} == {0, 1} else fig_arith_GRN
        fig_arith_b.append(rect(fig_arith_x0 + fig_arith_k * fig_arith_c, fig_arith_y0 + fig_arith_r * fig_arith_c, fig_arith_c, fig_arith_c, fig_arith_fill, '#ffffff', 1.5, 2))
for fig_arith_k in range(8):
    fig_arith_b.append(txt(fig_arith_x0 + fig_arith_k * fig_arith_c + 12, fig_arith_y0 + 8 * fig_arith_c + 14, 'ABCDEFGH'[fig_arith_k], 'middle', 11, True, fig_arith_DGR))
fig_arith_lx = fig_arith_x0 + 8 * fig_arith_c + 18
fig_arith_b += [rect(fig_arith_lx, 128, 16, 16, fig_arith_GRN, INK, 1.2, 2), txt(fig_arith_lx + 22, 141, 'erlaubt', 'start', 12),
                rect(fig_arith_lx, 154, 16, 16, '#ff8787', INK, 1.2, 2), txt(fig_arith_lx + 22, 167, 'verboten: AB, BA', 'start', 12),
                rect(fig_arith_lx, 180, 16, 16, fig_arith_GRY, INK, 1.2, 2), txt(fig_arith_lx + 22, 193, 'unmöglich', 'start', 12),
                txt(fig_arith_lx + 22, 209, '(eine Person,', 'start', 12), txt(fig_arith_lx + 22, 225, 'zwei Ämter)', 'start', 12),
                txt(372, fig_arith_y0 + 8 * fig_arith_c + 46, '8 · 7 = 56 Besetzungen, 2 verboten: 56 − 2 = 54', 'start', 15, True),
                txt(372, fig_arith_y0 + 8 * fig_arith_c + 68, 'Falsch: 56 − 1 (nur eine Reihenfolge abgezogen)', 'start', 13, False, '#c92a2a')]
save('a-zaehlen-einschraenkungen', 800, 420, fig_arith_b)

# fig, rest
# ---------------------------------------------------------------- Quanti, Fakten lernen, Strategie, group rest (QF2, QF3, FL1, FL2, FL3, ST2, ST3, ST4)
fig_rest_BLU, fig_rest_ORA, fig_rest_GRN, fig_rest_PUR, fig_rest_GRY = '#a5d8ff', '#ffc078', '#b2f2bb', '#d0bfff', '#e9ecef'
fig_rest_RED, fig_rest_DORA, fig_rest_DGRN, fig_rest_DRED = '#ffc9c9', '#e8590c', '#2b8a3e', '#c92a2a'
def fig_rest_card(x, y, w, h, lines, fill='#f3f0ff', sw=2.2):
    """A rounded box with lines (text, size, bold) centred in it, top to bottom."""
    tot = sum(s * 1.35 for _, s, _ in lines)
    o = [rect(x, y, w, h, fill, INK, sw, 12)]
    ty = y + (h - tot) / 2
    for t, s, bo in lines:
        ty += s * 1.35
        o.append(txt(x + w / 2, ty - s * 0.32, t, 'middle', s, bo))
    return ''.join(o)
def fig_rest_brace(x1, x2, y, text, size=14, col=INK, up=False):
    """Horizontal bracket from x1 to x2 at y with a label below (or above if up)."""
    d = -8 if up else 8
    return (f'<path d="M{x1} {y} v{d} H{x2} v{-d}" fill="none" stroke="{col}" stroke-width="1.8"/>'
            + txt((x1 + x2) / 2, y + (d - 8 if up else d + 18), text, 'middle', size, True, col))
def fig_rest_arc(x1, x2, y, lift, text, col=INK):
    """Curved arrow from x1 to x2 at height y, bulging up by lift, with a label over its top."""
    cx, cy = (x1 + x2) / 2, y - 2 * lift
    ex, ey = x2, y
    px, py = ex - 0.12 * (ex - cx), ey - 0.12 * (ey - cy)
    return (f'<path d="M{x1} {y} Q{cx} {cy} {px:.1f} {py:.1f}" fill="none" stroke="{col}" stroke-width="2"/>'
            + arrow(px, py, ex, ey, 2) + txt(cx, y - lift - 8, text, 'middle', 14, True, col))

# q-vorsilben-leiter: QF2 Vorsilben on an exponent line; Tausenderreihe k, –, m, µ, n one step × 1000 apart; d, c in between; Volumen and Masse rows
def fig_rest_ex(e): return 60 + (3 - e) * 48
fig_rest_b = [txt(350, 28, 'Vorsilben: zwischen zwei Stufen der Tausenderreihe liegt der Faktor 1000', 'middle', 15, True)]
fig_rest_tau = [(3, 'k'), (0, '–'), (-3, 'm'), (-6, 'µ'), (-9, 'n')]
for (fig_rest_e1, _), (fig_rest_e2, _) in zip(fig_rest_tau, fig_rest_tau[1:]):
    fig_rest_b.append(fig_rest_arc(fig_rest_ex(fig_rest_e1) + 6, fig_rest_ex(fig_rest_e2) - 6, 100, 16, '× 1000', fig_rest_DORA))
fig_rest_b.append(txt(350, 52, 'Bögen: Zahlenwert × 1000 je Stufe; der Wert der Vorsilbe sinkt je Stufe : 1000', 'middle', 14, True, fig_rest_DORA))
fig_rest_b.append(line(fig_rest_ex(3) - 20, 160, fig_rest_ex(-9) + 20, 160, INK, 2.2))
for fig_rest_e in range(3, -10, -1):
    fig_rest_x = fig_rest_ex(fig_rest_e)
    fig_rest_b.append(line(fig_rest_x, 154, fig_rest_x, 166, INK, 2))
    fig_rest_sup = str(fig_rest_e).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
    fig_rest_b.append(txt(fig_rest_x, 186, '10' + fig_rest_sup, 'middle', 14))
for fig_rest_e, fig_rest_p in fig_rest_tau + [(-1, 'd'), (-2, 'c')]:
    fig_rest_big = fig_rest_e % 3 == 0
    fig_rest_x = fig_rest_ex(fig_rest_e)
    fig_rest_b.append(ring(fig_rest_x, 128, 19 if fig_rest_big else 14, INK, 2, fig_rest_ORA if fig_rest_big else fig_rest_GRY))
    fig_rest_b.append(txt(fig_rest_x, 135, fig_rest_p, 'middle', 19 if fig_rest_big else 15, True))
fig_rest_b += [txt(16, 230, 'Volumen', 'start', 15, True), txt(16, 266, 'Masse', 'start', 15, True)]
for fig_rest_e, fig_rest_v in [(0, '1 l'), (-1, '10 dl'), (-3, '1000 ml'), (-6, '10⁶ µl')]:
    fig_rest_b.append(txt(fig_rest_ex(fig_rest_e), 230, fig_rest_v, 'middle', 15, True, '#1971c2'))
for fig_rest_e, fig_rest_v in [(0, '1 g'), (-3, '1000 mg'), (-6, '10⁶ µg')]:
    fig_rest_b.append(txt(fig_rest_ex(fig_rest_e), 266, fig_rest_v, 'middle', 15, True, fig_rest_DGRN))
fig_rest_b += [txt(350, 310, 'Nach rechts zur kleineren Einheit: je Stufe Zahlenwert mal 1000; nach links durch 1000.', 'middle', 14)]
save('q-vorsilben-leiter', 700, 330, fig_rest_b)

# q-natrium-umrechnung: QF2 Beispiel 1, 322 mg/dl × 10 = 3220 mg/l, : 23 mg/mmol = 140 mmol/l
fig_rest_b = [txt(350, 28, 'Serum-Natrium von mg/dl in mmol/l (Beispiel 1)', 'middle', 16, True),
              fig_rest_card(20, 50, 170, 56, [('322 mg/dl', 18, True)], fig_rest_BLU),
              fig_rest_card(265, 50, 170, 56, [('3220 mg/l', 18, True)], fig_rest_BLU),
              fig_rest_card(510, 50, 170, 56, [('140 mmol/l', 18, True)], fig_rest_GRN),
              arrow(194, 78, 261, 78), txt(228, 68, '× 10', 'middle', 15, True, fig_rest_DORA),
              arrow(439, 78, 506, 78), txt(473, 68, ': 23', 'middle', 15, True, fig_rest_DORA),
              txt(20, 150, '1 l = 10 dl, in jedem Deziliter 322 mg:', 'start', 14, True)]
for fig_rest_k in range(10):
    fig_rest_b.append(rect(20 + 40 * fig_rest_k, 162, 40, 40, fig_rest_BLU if fig_rest_k % 2 == 0 else '#d0ebff', INK, 1.6, 3))
    fig_rest_b.append(txt(40 + 40 * fig_rest_k, 187, '322', 'middle', 14, True))
fig_rest_b += [fig_rest_brace(20, 420, 210, '10 · 322 mg = 3220 mg in einem Liter', 14),
               txt(470, 150, 'durch die molare Masse:', 'start', 14, True),
               txt(470, 176, 'M(Na) = 23 g/mol', 'start', 15),
               txt(470, 200, '= 23 mg/mmol', 'start', 15),
               txt(470, 232, '3220 : 23 = 140', 'start', 15, True),
               txt(350, 286, 'Probe: 140 mmol/l ist der normale Natriumwert im Plasma.', 'middle', 15, True, fig_rest_DGRN)]
save('q-natrium-umrechnung', 700, 310, fig_rest_b)

# q-faktoren-durchfluss: QF3 Beispiel 3, Q ~ Δp · r⁴ / l; Δp × 1,2, r × 1, l × 2 im Nenner → × ½; zusammen 0,6
fig_rest_b = [txt(350, 30, 'Q ~ Δp · r⁴ / l: jeden Faktor für sich, dann multiplizieren', 'middle', 16, True)]
for fig_rest_x, fig_rest_hd, fig_rest_ch, fig_rest_f, fig_rest_fill in [
        (20, 'Δp (im Zähler)', 'steigt um 20 %', '× 1,2', fig_rest_ORA),
        (245, 'r (im Zähler, hoch 4)', 'bleibt gleich', '× 1⁴ = × 1', fig_rest_GRY),
        (470, 'l (im Nenner)', 'verdoppelt sich', '× ½', fig_rest_BLU)]:
    fig_rest_b.append(fig_rest_card(fig_rest_x, 52, 210, 112, [(fig_rest_hd, 15, True), (fig_rest_ch, 14, False), (fig_rest_f, 22, True)], fig_rest_fill))
fig_rest_b += [arrow(125, 166, 260, 222), arrow(350, 166, 350, 222), arrow(575, 166, 440, 222),
               fig_rest_card(200, 224, 300, 72, [('Q: 1,2 · 1 · ½ = 0,6', 18, True), ('Q sinkt um 40 %', 15, True)], fig_rest_GRN),
               line(530, 310, 690, 310, INK, 2),
               rect(550, 210, 46, 100, fig_rest_GRY, INK, 2, 3), rect(625, 250, 46, 60, fig_rest_GRN, INK, 2, 3),
               txt(573, 202, '1', 'middle', 15, True), txt(648, 242, '0,6', 'middle', 15, True),
               txt(573, 332, 'vorher', 'middle', 14), txt(648, 332, 'nachher', 'middle', 14),
               txt(20, 330, 'Nennergröße umgekehrt: doppelte Länge halbiert Q.', 'start', 14)]
save('q-faktoren-durchfluss', 700, 350, fig_rest_b)

# f-ablauf-merkspanne: FL1 Ablauf, 6 min Einprägen, 50 min Textverständnis, 7 min Abfrage; 10 px pro Minute from x 30
fig_rest_b = [txt(350, 30, 'Fakten lernen am Testtag: 6 min einprägen, 50 min anderes, 7 min Abfrage', 'middle', 15, True),
              rect(30, 100, 60, 44, fig_rest_ORA, INK, 2, 4), rect(90, 100, 500, 44, fig_rest_GRY, INK, 2, 4), rect(590, 100, 70, 44, fig_rest_GRN, INK, 2, 4),
              txt(60, 128, '6 min', 'middle', 14, True), txt(340, 128, 'Textverständnis, 50 min', 'middle', 15, True), txt(625, 128, '7 min', 'middle', 14, True),
              txt(60, 86, 'Einprägen', 'middle', 15, True), txt(625, 86, 'Abfrage', 'middle', 15, True),
              txt(60, 168, '15 Patienten', 'middle', 14), txt(60, 186, 'je 24 s', 'middle', 14),
              txt(625, 168, '20 Fragen', 'middle', 14), txt(625, 186, 'gut 20 s je Frage', 'middle', 14),
              txt(340, 168, 'volle Aufmerksamkeit auf den Text,', 'middle', 14), txt(340, 186, 'die Liste nicht im Kopf wiederholen', 'middle', 14),
              fig_rest_brace(90, 590, 206, 'Die Merkbilder müssen die ganze Aufgabengruppe überstehen', 14, fig_rest_DORA),
              rect(30, 254, 560, 30, '#fff5f5', fig_rest_DRED, 1.8, 4), rect(590, 254, 70, 30, '#ebfbee', fig_rest_DGRN, 1.8, 4),
              txt(310, 274, 'Notizen zur Liste verboten', 'middle', 14, True, fig_rest_DRED), txt(625, 274, 'erlaubt', 'middle', 14, True, fig_rest_DGRN)]
save('f-ablauf-merkspanne', 700, 300, fig_rest_b)

# f-eintrag-fragen: FL1 Beispiel 1, five Angaben around one Merkbild; each can be the given one or the asked one
fig_rest_b = [txt(350, 30, 'Ein Eintrag, fünf Angaben: jede kann Einstieg oder Antwort sein', 'middle', 16, True)]
fig_rest_cx, fig_rest_cy = 350, 200
fig_rest_items = [(350, 82, 'Name', 'Bergmann'), (575, 165, 'Alter', 'ca. 25 Jahre'), (500, 318, 'Diagnose', 'Schlüsselbeinbruch'),
                  (200, 318, 'Merkmal', 'lebt allein'), (125, 165, 'Beruf', 'Dachdeckerin (Frau)')]
for fig_rest_x, fig_rest_y, _, _ in fig_rest_items:
    fig_rest_d = math.hypot(fig_rest_x - fig_rest_cx, fig_rest_y - fig_rest_cy)
    fig_rest_ux, fig_rest_uy = (fig_rest_x - fig_rest_cx) / fig_rest_d, (fig_rest_y - fig_rest_cy) / fig_rest_d
    fig_rest_b.append(line(fig_rest_cx + 52 * fig_rest_ux, fig_rest_cy + 52 * fig_rest_uy, fig_rest_x - 40 * fig_rest_ux, fig_rest_y - 34 * fig_rest_uy, INK, 2.5))
fig_rest_b += [ring(fig_rest_cx, fig_rest_cy, 52, INK, 2.5, fig_rest_ORA), txt(fig_rest_cx, fig_rest_cy - 4, 'ein', 'middle', 15, True), txt(fig_rest_cx, fig_rest_cy + 16, 'Merkbild', 'middle', 15, True)]
for fig_rest_x, fig_rest_y, fig_rest_k, fig_rest_v in fig_rest_items:
    fig_rest_b.append(fig_rest_card(fig_rest_x - 100, fig_rest_y - 28, 200, 56, [(fig_rest_k, 13, False), (fig_rest_v, 15, True)], fig_rest_BLU))
fig_rest_b.append(txt(350, 378, 'Gefragt wird in vielen Richtungen, z. B. Diagnose → Alter oder Merkmal → Name.', 'middle', 14))
save('f-eintrag-fragen', 700, 396, fig_rest_b)

# f-orte-altersgruppen: FL2 five fixed places for the age groups; Beispiel 1 (Sommer, ca. 50, Kapitän, Hund, Gicht) in the Schrebergarten
def fig_rest_icon(k, cx, cy):
    """Small line icon for place k (0 Universität, 1 erste Wohnung, 2 Büro, 3 Einfamilienhaus, 4 Schrebergarten)."""
    s = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"'
    if k == 0:
        return (f'<path d="M{cx-34} {cy-8} L{cx} {cy-26} L{cx+34} {cy-8} Z" fill="#fff" {s}/>'
                + ''.join(f'<rect x="{cx-28+14*i}" y="{cy-6}" width="6" height="26" fill="#fff" {s}/>' for i in range(5))
                + f'<rect x="{cx-36}" y="{cy+20}" width="72" height="6" fill="#fff" {s}/>')
    if k == 1:
        return (f'<rect x="{cx-30}" y="{cy-26}" width="60" height="52" fill="#fff" {s}/>'
                + ''.join(f'<rect x="{cx-22+(i%2)*28}" y="{cy-20+(i//2)*18}" width="16" height="12" fill="{fig_rest_BLU}" {s}/>' for i in range(4))
                + f'<circle cx="{cx+16}" cy="{cy-14}" r="4" fill="{fig_rest_DORA}"/>')
    if k == 2:
        return (f'<rect x="{cx-34}" y="{cy}" width="68" height="6" fill="#fff" {s}/><line x1="{cx-28}" y1="{cy+6}" x2="{cx-28}" y2="{cy+26}" {s}/><line x1="{cx+28}" y1="{cy+6}" x2="{cx+28}" y2="{cy+26}" {s}/>'
                + f'<rect x="{cx-14}" y="{cy-26}" width="28" height="20" fill="{fig_rest_BLU}" {s}/><line x1="{cx}" y1="{cy-6}" x2="{cx}" y2="{cy}" {s}/>')
    if k == 3:
        return (f'<path d="M{cx-32} {cy-4} L{cx} {cy-28} L{cx+32} {cy-4}" fill="none" {s}/><rect x="{cx-26}" y="{cy-6}" width="52" height="32" fill="#fff" {s}/>'
                + f'<rect x="{cx-6}" y="{cy+8}" width="12" height="18" fill="{fig_rest_ORA}" {s}/><rect x="{cx-20}" y="{cy}" width="10" height="10" fill="{fig_rest_BLU}" {s}/>')
    return (''.join(f'<line x1="{cx-32+i*12}" y1="{cy+2}" x2="{cx-32+i*12}" y2="{cy+26}" {s}/>' for i in range(6))
            + f'<line x1="{cx-36}" y1="{cy+10}" x2="{cx+32}" y2="{cy+10}" {s}/>'
            + f'<path d="M{cx+2} {cy-6} q 16 -26 30 0 z" fill="{fig_rest_ORA}" {s}/><line x1="{cx+17}" y1="{cy-12}" x2="{cx+17}" y2="{cy+26}" {s}/>'
            + f'<circle cx="{cx-14}" cy="{cy-14}" r="7" fill="#ffd43b" {s}/>')
fig_rest_b = [txt(350, 30, 'Jede Altersgruppe hat einen festen Ort, und das Merkbild spielt dort', 'middle', 16, True)]
for fig_rest_k, (fig_rest_a, fig_rest_o) in enumerate([('ca. 20', 'Universität'), ('ca. 25', 'erste Wohnung'), ('ca. 35', 'Büro'), ('ca. 45', 'Einfamilienhaus'), ('ca. 50', 'Schrebergarten')]):
    fig_rest_x = 16 + fig_rest_k * 136
    fig_rest_b.append(rect(fig_rest_x, 48, 124, 128, fig_rest_ORA if fig_rest_k == 4 else '#f8f9fa', INK, 2.5 if fig_rest_k == 4 else 2, 12))
    fig_rest_b += [txt(fig_rest_x + 62, 74, fig_rest_a, 'middle', 16, True), fig_rest_icon(fig_rest_k, fig_rest_x + 62, 114), txt(fig_rest_x + 62, 164, fig_rest_o, 'middle', 13)]
fig_rest_b += [arrow(622, 178, 622, 214),
               rect(16, 216, 668, 192, '#fff4e6', INK, 2, 12),
               txt(32, 244, 'Beispiel: „Sommer, ca. 50 Jahre, Kapitän, hat einen Hund, Gicht“', 'start', 15, True)]
for fig_rest_k, (fig_rest_l, fig_rest_v) in enumerate([('Alter → Ort', 'ca. 50 → Schrebergarten'),
                                                         ('Name', 'Sommer → Sonnenschirm'),
                                                         ('Beruf, Geschlecht', 'ein Kapitän in Uniform unter dem Schirm im Beet (ein Mann)'),
                                                         ('Merkmal, Diagnose', 'sein Hund beißt ihn in den dick geschwollenen großen Zeh (Gicht)')]):
    fig_rest_y = 276 + 28 * fig_rest_k
    fig_rest_b += [txt(32, fig_rest_y, fig_rest_l, 'start', 13, True), txt(184, fig_rest_y, fig_rest_v, 'start', 14)]
fig_rest_b.append(txt(350, 394, 'Ein Bild, eine Bewegung, alle fünf Angaben, in etwa 20 Sekunden', 'middle', 15, True, fig_rest_DORA))
save('f-orte-altersgruppen', 700, 424, fig_rest_b)

# f-abruf-ausschluss: FL3 Abfrage, first the picture, then the options; Beispiel 2 (Dietz): strike three sure ones, 1 zu 2 statt 1 zu 5
fig_rest_b = [txt(350, 30, 'In der Abfrage: erst das Bild, dann die Optionen', 'middle', 16, True),
              fig_rest_card(16, 50, 210, 60, [('gegebene Angabe', 15, True), ('als Hinweisreiz: Bild abrufen', 13, False)], fig_rest_BLU),
              fig_rest_card(276, 56, 140, 48, [('Bild kommt?', 15, True)], '#fff3bf'),
              fig_rest_card(484, 50, 200, 60, [('Antwort aus dem Bild', 15, True), ('ankreuzen', 13, False)], fig_rest_GRN),
              arrow(226, 80, 274, 80), arrow(416, 80, 482, 80), txt(449, 70, 'ja', 'middle', 14, True, fig_rest_DGRN),
              arrow(346, 104, 346, 150), txt(357, 132, 'nein', 'start', 14, True, fig_rest_DRED),
              fig_rest_card(226, 152, 240, 60, [('Optionen ansehen,', 15, True), ('sicher fremde streichen', 13, False)], fig_rest_ORA),
              fig_rest_card(504, 152, 180, 60, [('aus dem Rest wählen,', 13, True), ('markieren', 13, False)], fig_rest_GRY),
              arrow(466, 182, 502, 182),
              rect(16, 236, 668, 232, '#f8f9fa', INK, 2, 12),
              txt(32, 262, 'Beispiel 2: „Welche Diagnose wurde bei Dietz gestellt?“', 'start', 15, True),
              txt(32, 282, 'Zu Dietz kommt kein Bild.', 'start', 14)]
for fig_rest_k, (fig_rest_o, fig_rest_why, fig_rest_out) in enumerate([
        ('A Gicht', 'gehört zum Kapitän Sommer, nur einmal', True),
        ('B Asthma', 'gehört zur Richterin Kessler, nur einmal', True),
        ('C Grauer Star', 'bleibt: ankreuzen und markieren', False),
        ('D Tennisarm', 'gehört zur Notarin Keil, nur einmal', True),
        ('E Gürtelrose', 'bleibt, aber eher nicht: Bild an anderem Ort, anderer Name', False)]):
    fig_rest_y = 314 + 28 * fig_rest_k
    fig_rest_col = '#868e96' if fig_rest_out else INK
    fig_rest_b.append(txt(40, fig_rest_y, fig_rest_o, 'start', 15, True, fig_rest_col))
    if fig_rest_out:
        fig_rest_b.append(line(36, fig_rest_y - 5, 168, fig_rest_y - 5, fig_rest_DRED, 2.5))
    if fig_rest_k == 2:
        fig_rest_b.append(rect(30, fig_rest_y - 20, 146, 27, 'none', fig_rest_DGRN, 2.5, 6))
    fig_rest_b.append(txt(192, fig_rest_y, ('gestrichen: ' if fig_rest_out else '') + fig_rest_why, 'start', 14, False, '#495057' if fig_rest_out else INK))
fig_rest_b.append(txt(350, 454, 'Nach dem Streichen: Trefferchance 1 zu 2 statt 1 zu 5', 'middle', 15, True, fig_rest_DGRN))
save('f-abruf-ausschluss', 700, 482, fig_rest_b)

# s-raten-ausschluss: ST2 Raten mit System, 5 Optionen, 0 to 3 excluded: 20, 25, 33, 50 %; Beispiel 1 (10 offene Aufgaben)
fig_rest_b = [txt(20, 30, 'Optionen (✕ = gestrichen)', 'start', 14, True), txt(260, 30, 'Trefferquote beim Raten', 'start', 14, True)]
for fig_rest_k, (fig_rest_n, fig_rest_p) in enumerate([(5, '20 %'), (4, '25 %'), (3, '33 %'), (2, '50 %')]):
    fig_rest_y = 48 + 52 * fig_rest_k
    for fig_rest_j, fig_rest_l in enumerate('ABCDE'):
        fig_rest_x = 20 + 40 * fig_rest_j
        fig_rest_out = fig_rest_j >= fig_rest_n
        fig_rest_b.append(rect(fig_rest_x, fig_rest_y, 32, 32, fig_rest_GRY if fig_rest_out else fig_rest_BLU, INK, 2, 5))
        fig_rest_b.append(txt(fig_rest_x + 16, fig_rest_y + 22, fig_rest_l, 'middle', 15, True, '#868e96' if fig_rest_out else INK))
        if fig_rest_out:
            fig_rest_b.append(f'<path d="M{fig_rest_x+5} {fig_rest_y+5} L{fig_rest_x+27} {fig_rest_y+27} M{fig_rest_x+27} {fig_rest_y+5} L{fig_rest_x+5} {fig_rest_y+27}" stroke="{fig_rest_DRED}" stroke-width="2.5"/>')
    fig_rest_w = 560 / fig_rest_n
    fig_rest_b.append(rect(260, fig_rest_y + 2, fig_rest_w, 28, fig_rest_GRN if fig_rest_n < 5 else fig_rest_ORA, INK, 2, 4))
    fig_rest_b.append(txt(260 + fig_rest_w + 10, fig_rest_y + 22, f'1 von {fig_rest_n} = {fig_rest_p}', 'start', 15, True))
fig_rest_b += [line(260, 40, 260, 260, INK, 2),
               txt(20, 290, 'Beispiel 1, zehn offene Aufgaben: leer lassen 0 Punkte, blind raten 10 · 1/5 = 2,', 'start', 14),
               txt(20, 310, 'mit je zwei ausgeschlossenen Optionen 10 · 1/3 ≈ 3,3 Punkte im Mittel.', 'start', 14)]
save('s-raten-ausschluss', 700, 330, fig_rest_b)

# s-antwortbogen-verrutschen: ST2 Beispiel 3, Zeile 9 übersprungen, Antworten 9 bis 12 in den Zeilen 10 bis 13; korrigiert
fig_rest_ans = {8: 4, 9: 1, 10: 3, 11: 0, 12: 2}
def fig_rest_sheet(x0, shift):
    """Answer sheet rows 8 to 13 with bubbles A to E; shift=1 puts each answer of task 9..12 one row lower."""
    o = [txt(x0 + 18, 82, 'Zeile', 'middle', 13, True)] + [txt(x0 + 58 + 30 * j, 82, c, 'middle', 14, True) for j, c in enumerate('ABCDE')]
    for i, row in enumerate(range(8, 14)):
        y = 106 + 36 * i
        task = row if row == 8 or not shift else row - 1
        mark = fig_rest_ans.get(task) if not (shift and row == 9) else None
        o.append(txt(x0 + 18, y + 5, str(row), 'middle', 15, True))
        for j in range(5):
            o.append(f'<ellipse cx="{x0 + 58 + 30 * j}" cy="{y}" rx="11" ry="8.5" fill="{INK if mark == j else "#fff"}" stroke="{INK}" stroke-width="1.6"/>')
        if shift and row == 9:
            o.append(txt(x0 + 196, y + 5, 'leer', 'start', 14, True, fig_rest_DRED))
        elif shift and row >= 10:
            o.append(txt(x0 + 196, y + 5, f'Antwort zu {row - 1}', 'start', 14, True, fig_rest_DRED))
        elif not shift and 9 <= row <= 12:
            o.append(txt(x0 + 196, y + 5, f'Aufgabe {row}', 'start', 14, False, fig_rest_DGRN))
    return ''.join(o)
fig_rest_b = [txt(173, 34, 'Verrutscht: eine Zeile zu tief', 'middle', 15, True, fig_rest_DRED),
              txt(518, 34, 'Korrigiert: Nummer = Zeile', 'middle', 15, True, fig_rest_DGRN),
              rect(10, 60, 326, 240, '#fff5f5', fig_rest_DRED, 1.8, 10), rect(356, 60, 324, 240, '#ebfbee', fig_rest_DGRN, 1.8, 10),
              fig_rest_sheet(16, True), fig_rest_sheet(362, False),
              txt(345, 330, 'Sofort ausradieren und neu setzen; danach je Doppelseite Nummer und Zeile vergleichen.', 'middle', 14)]
save('s-antwortbogen-verrutschen', 700, 350, fig_rest_b)

# s-phasen-rueckwaerts: ST3 Beispiel 1, from the test (6./7. 11. 2027) back 4, 6 and 10 weeks; 30 px per week from 19. 6.; Anmeldung 3.-31. 8.
def fig_rest_wk(days): return 50 + 28 * days / 7
fig_rest_b = [txt(350, 28, 'Rückwärts planen vom Testtermin im November 2027', 'middle', 16, True),
              fig_rest_arc(fig_rest_wk(140) - 4, fig_rest_wk(112) + 4, 96, 12, '4 Wochen', fig_rest_DORA),
              fig_rest_arc(fig_rest_wk(112) - 4, fig_rest_wk(70) + 4, 96, 12, '6 Wochen', fig_rest_DORA),
              fig_rest_arc(fig_rest_wk(70) - 4, fig_rest_wk(0) + 4, 96, 12, '10 Wochen', fig_rest_DORA)]
for fig_rest_a, fig_rest_e, fig_rest_n, fig_rest_t, fig_rest_fill in [(0, 70, 'Phase 1', 'Grundlagen', fig_rest_BLU), (70, 112, 'Phase 2', 'Aufgabentypen', fig_rest_GRN), (112, 140, 'Phase 3', 'Simulation', fig_rest_ORA)]:
    fig_rest_b.append(fig_rest_card(fig_rest_wk(fig_rest_a), 104, fig_rest_wk(fig_rest_e) - fig_rest_wk(fig_rest_a), 52, [(fig_rest_n, 15, True), (fig_rest_t, 14, False)], fig_rest_fill, 2))
for fig_rest_d, fig_rest_l in [(0, '19. 6.'), (70, '28. 8.'), (112, '9. 10.'), (140, '6./7. 11.')]:
    fig_rest_b += [line(fig_rest_wk(fig_rest_d), 156, fig_rest_wk(fig_rest_d), 168, INK, 2), txt(fig_rest_wk(fig_rest_d), 186, fig_rest_l, 'middle', 14, True)]
fig_rest_b += [txt(fig_rest_wk(140) + 2, 206, 'Test', 'middle', 14, True, fig_rest_DRED),
               rect(fig_rest_wk(45), 216, fig_rest_wk(73) - fig_rest_wk(45), 26, '#fff3bf', INK, 2, 4),
               txt(fig_rest_wk(59), 234, '3.–31. 8.', 'middle', 13, True),
               txt(fig_rest_wk(73) + 12, 226, 'Anmeldung: am Ende von Phase 1', 'start', 14), txt(fig_rest_wk(73) + 12, 244, 'bis in die ersten Tage von Phase 2', 'start', 14)]
save('s-phasen-rueckwaerts', 700, 262, fig_rest_b)

# s-lernwoche: ST3 Beispiel 2, six days of 75 min (15 Fakten/Arithmetik + 45 Aufgabentypen + 15 Tagessitzung), one day free; 2,4 px per minute
fig_rest_b = [txt(350, 30, 'Eine Lernwoche in Phase 2: 6 × 75 min = 450 min = 7,5 Stunden', 'middle', 16, True),
              f'<path d="M48 70 h-8 V250 h8" fill="none" stroke="{INK}" stroke-width="1.8"/>',
              f'<text x="28" y="160" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 28 160)">75 min</text>']
for fig_rest_k in range(7):
    fig_rest_x = 60 + 58 * fig_rest_k
    if fig_rest_k == 6:
        fig_rest_b += [rect(fig_rest_x, 70, 46, 180, '#fff', '#868e96', 2, 4).replace('/>', ' stroke-dasharray="6 4"/>'), txt(fig_rest_x + 23, 165, 'frei', 'middle', 15, True, '#868e96')]
    else:
        fig_rest_y = 70
        for fig_rest_m, fig_rest_fill in [(15, fig_rest_ORA), (45, fig_rest_BLU), (15, fig_rest_GRN)]:
            fig_rest_b.append(rect(fig_rest_x, fig_rest_y, 46, fig_rest_m * 2.4, fig_rest_fill, INK, 1.8, 3))
            fig_rest_b.append(txt(fig_rest_x + 23, fig_rest_y + fig_rest_m * 1.2 + 5, str(fig_rest_m), 'middle', 14, True))
            fig_rest_y += fig_rest_m * 2.4
    fig_rest_b.append(txt(fig_rest_x + 23, 274, f'Tag {fig_rest_k + 1}', 'middle', 13, True))
for fig_rest_k, (fig_rest_fill, fig_rest_l1, fig_rest_l2) in enumerate([(fig_rest_ORA, '15 min Fakten lernen', 'oder Arithmetik'),
                                                                         (fig_rest_BLU, '45 min MedNat,', 'Quanti, Text, Diagramme'),
                                                                         (fig_rest_GRN, '15 min Tagessitzung', 'der App')]):
    fig_rest_y = 84 + 62 * fig_rest_k
    fig_rest_b += [rect(476, fig_rest_y, 24, 24, fig_rest_fill, INK, 1.8, 3), txt(508, fig_rest_y + 10, fig_rest_l1, 'start', 14, True), txt(508, fig_rest_y + 28, fig_rest_l2, 'start', 14)]
save('s-lernwoche', 700, 296, fig_rest_b)

# s-termine-november: ST4 Beispiel 3, Aug-Dec 2027 at 4 px per day from 1. 8.: Anmeldung 3.-31. 8., Woche davor, Test 6./7. 11., Ergebnis 20. 12.
def fig_rest_dx(d): return 24 + 4 * d
fig_rest_b = [txt(350, 28, 'Termine für den Novembertest 2027', 'middle', 16, True)]
for fig_rest_k, (fig_rest_m, fig_rest_a, fig_rest_e) in enumerate([('August', 0, 31), ('September', 31, 61), ('Oktober', 61, 92), ('November', 92, 122), ('Dezember', 122, 153)]):
    fig_rest_b += [rect(fig_rest_dx(fig_rest_a), 48, 4 * (fig_rest_e - fig_rest_a), 30, '#f1f3f5' if fig_rest_k % 2 else '#e9ecef', INK, 1.4, 0),
                   txt(fig_rest_dx((fig_rest_a + fig_rest_e) / 2), 69, fig_rest_m, 'middle', 14, True)]
fig_rest_b += [line(fig_rest_dx(0), 130, fig_rest_dx(153), 130, '#adb5bd', 2),
               rect(fig_rest_dx(2), 114, fig_rest_dx(31) - fig_rest_dx(2), 32, fig_rest_ORA, INK, 2, 4), txt(fig_rest_dx(16.5), 135, 'Anmeldung', 'middle', 14, True),
               txt(fig_rest_dx(2), 168, '3.–31. 8.: Ort und Tag reservieren,', 'start', 14), txt(fig_rest_dx(2), 186, 'gleich 100 € zahlen (Ausschlussfrist)', 'start', 14),
               rect(fig_rest_dx(90), 114, fig_rest_dx(97) - fig_rest_dx(90), 32, fig_rest_BLU, INK, 2, 3),
               line(fig_rest_dx(93.5), 146, fig_rest_dx(93.5), 206, INK, 1.4),
               txt(fig_rest_dx(93.5) - 6, 222, 'Woche davor: Anfahrt, Sektor,', 'end', 14), txt(fig_rest_dx(93.5) - 6, 240, 'Ausweis, erlaubte Gegenstände', 'end', 14),
               rect(fig_rest_dx(97), 108, 8, 44, fig_rest_DRED, INK, 1.4, 2), txt(fig_rest_dx(99), 168, 'Test 6. oder 7. 11.', 'start', 14, True, fig_rest_DRED),
               ring(fig_rest_dx(141), 130, 10, INK, 2, fig_rest_GRN), txt(fig_rest_dx(141), 222, 'Ergebnis 20. 12.', 'middle', 14, True, fig_rest_DGRN),
               line(fig_rest_dx(141), 140, fig_rest_dx(141), 206, INK, 1.4),
               arrow(fig_rest_dx(141) + 12, 130, 690, 130, 2), txt(688, 112, 'gilt 26 Monate', 'end', 14, True)]
save('s-termine-november', 700, 262, fig_rest_b)
# ---- end Übrige Fächer ----

# ---- Textverständnis (t-*): own figures of the lessons ----

# tv, tv
# ---- Textverständnis (t-*), group tv: TV1, TV2, TV3 ----
t_tv_PUR, t_tv_BLU, t_tv_RED, t_tv_GRN, t_tv_GRY, t_tv_ORA = '#7048e8', '#1c7ed6', '#e03131', '#2f9e44', '#868e96', '#f76707'
t_tv_LPUR, t_tv_LBLU, t_tv_LRED, t_tv_LGRN, t_tv_LGRY = '#e5dbff', '#d0ebff', '#ffe3e3', '#d3f9d8', '#f1f3f5'
t_tv_YEL = '#ffd43b'
def t_tv_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10, dash=''):
    """Straight arrow in any colour, its tip at (x2, y2)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w, dash)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def t_tv_t(x, y, text, anchor='middle', size=14, bold=False, fill=INK):
    """Text with a white halo, readable on top of lines."""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" stroke="#ffffff" stroke-width="4" paint-order="stroke"'
            + (' font-weight="800"' if bold else '') + f'>{text}</text>')
def t_tv_lines(x, y, rows, anchor='middle', size=14, bold=False, fill=INK, lh=18):
    """Several lines of text, the first baseline at y."""
    return ''.join(txt(x, y + k * lh, r, anchor, size, bold, fill) for k, r in enumerate(rows))
def t_tv_num(x, y, n, fill=t_tv_YEL, r=12, size=13):
    """Step number in a filled circle, centred at (x, y)."""
    return ring(x, y, r, INK, 2, fill) + txt(x, y + 5, n, 'middle', size, True)
def t_tv_card(x, y, w, h, title, sub=None, fill=t_tv_LGRY, stroke=INK, tcol=INK, size=14, rx=10, sw=2.2):
    """Rounded box with a bold title line and an optional second line, both centred."""
    if sub:
        return rect(x, y, w, h, fill, stroke, sw, rx) + txt(x + w/2, y + h/2 - 3, title, 'middle', size, True, tcol) + txt(x + w/2, y + h/2 + 14, sub, 'middle', 13, False, tcol)
    return rect(x, y, w, h, fill, stroke, sw, rx) + txt(x + w/2, y + h/2 + 5, title, 'middle', size, True, tcol)

# t-textlandkarte: margin tags give each paragraph its role; three questions point to their paragraph; our marking legend
t_tv_b = [txt(220, 30, 'Text', 'middle', 15, True), rect(168, 40, 104, 414, '#f8f9fa', '#adb5bd', 2, 8)]
t_tv_roles = [('1 Einleitung', 'Überblick', t_tv_GRY, t_tv_LGRY), ('2 Bau', 'Normalfall', t_tv_GRY, t_tv_LGRY),
              ('3 Mechanismus', 'Ablauf', t_tv_PUR, t_tv_LPUR), ('4 Regulation', 'Hormon', t_tv_BLU, t_tv_LBLU),
              ('5 Störung', 'Krankheit', t_tv_RED, t_tv_LRED), ('6 Behandlung', 'Medikament', t_tv_GRN, t_tv_LGRN)]
for t_tv_i, (t_tv_r, t_tv_k, t_tv_c, t_tv_f) in enumerate(t_tv_roles):
    t_tv_y = 54 + t_tv_i * 66
    for t_tv_j, t_tv_len in enumerate((76, 70, 78, 46)):
        t_tv_b.append(line(180, t_tv_y + 8 + t_tv_j * 12, 180 + t_tv_len, t_tv_y + 8 + t_tv_j * 12, '#ced4da', 5).replace('/>', ' stroke-linecap="round"/>'))
    t_tv_b.append(rect(10, t_tv_y, 148, 50, t_tv_f, t_tv_c, 2.2, 10))
    t_tv_b.append(txt(84, t_tv_y + 21, t_tv_r, 'middle', 14, True, INK) + txt(84, t_tv_y + 40, t_tv_k, 'middle', 13))
for t_tv_i, t_tv_q in ((2, ['Ablauf?']), (3, ['Was', 'steuert?']), (4, ['Folge der', 'Krankheit?'])):
    t_tv_y = 54 + t_tv_i * 66 + 25
    t_tv_h = 30 if len(t_tv_q) == 1 else 46
    t_tv_b += [rect(298, t_tv_y - t_tv_h/2, 92, t_tv_h, '#ffffff', t_tv_GRY, 1.8, 14), t_tv_arr(298, t_tv_y, 276, t_tv_y, t_tv_GRY, 2, 9),
               t_tv_lines(344, t_tv_y + (5 if len(t_tv_q) == 1 else -3), t_tv_q, 'middle', 13, False, INK, 16)]
t_tv_b.append(txt(412, 34, 'Markierungslegende', 'start', 15, True))
t_tv_leg = [('Kreis: Akteur', 'Stoff, Zelle, Organ'), ('Unterstreichung:', 'Zahl mit Einheit'), ('Pfeil: Wirkung', 'fördert (+), hemmt (−)'),
            ('Kasten: Signalwort', 'nur, jedoch, erst wenn'), ('Ziffern: Schritte', 'eines Ablaufs')]
for t_tv_i, (t_tv_l1, t_tv_l2) in enumerate(t_tv_leg):
    t_tv_y = 62 + t_tv_i * 70
    t_tv_b.append(txt(512, t_tv_y + 18, t_tv_l1, 'start', 14, True) + txt(512, t_tv_y + 36, t_tv_l2, 'start', 13))
t_tv_b += [f'<ellipse cx="456" cy="86" rx="40" ry="16" fill="none" stroke="{t_tv_PUR}" stroke-width="2.5"/>', txt(456, 91, 'Insulin', 'middle', 13),
           txt(456, 158, '120 ml', 'middle', 15, True), line(426, 165, 486, 165, '#fab005', 5).replace('/>', ' stroke-linecap="round"/>'),
           txt(424, 216, 'A', 'middle', 14, True), t_tv_arr(434, 211, 474, 211, t_tv_GRN, 2.2, 9), txt(454, 205, '+', 'middle', 15, True, t_tv_GRN), txt(486, 216, 'B', 'middle', 14, True),
           txt(424, 242, 'C', 'middle', 14, True), t_tv_arr(434, 237, 474, 237, t_tv_RED, 2.2, 9), txt(454, 231, '−', 'middle', 15, True, t_tv_RED), txt(486, 242, 'D', 'middle', 14, True),
           rect(436, 280, 40, 26, 'none', INK, 2, 3), txt(456, 298, 'nur', 'middle', 14),
           t_tv_num(426, 362, '1', '#ffffff', 11), t_tv_num(456, 362, '2', '#ffffff', 11), t_tv_num(486, 362, '3', '#ffffff', 11),
           rect(412, 404, 278, 50, '#fff9db', '#fab005', 1.8, 10), t_tv_lines(551, 424, ['höchstens 3–5 Markierungen', 'pro Absatz'], 'middle', 14, True, INK, 18)]
save('t-textlandkarte', 700, 468, t_tv_b)

# t-ablaufskizze: three margin sketches: stations in space with a dashed branch, steps in time with 3a/3b and a gate, a control loop with − on the feedback
t_tv_b = [txt(16, 28, 'Stationen im Raum', 'start', 15, True, '#495057')]
t_tv_st = [('Magen', None, 76), ('Dünndarm', None, 100), ('Pfortader', None, 100), ('Leber', None, 72), ('untere', 'Hohlvene', 96), ('Herz', None, 72)]
t_tv_x = 12
for t_tv_i, (t_tv_a, t_tv_c, t_tv_w) in enumerate(t_tv_st):
    if t_tv_c:
        t_tv_b.append(rect(t_tv_x, 104, t_tv_w, 48, t_tv_LBLU, INK, 2.2, 10) + t_tv_lines(t_tv_x + t_tv_w/2, 124, [t_tv_a, t_tv_c], 'middle', 14, True, INK, 17))
    else:
        t_tv_b.append(t_tv_card(t_tv_x, 104, t_tv_w, 48, t_tv_a, None, t_tv_LBLU))
    if t_tv_i < 5:
        t_tv_b.append(t_tv_arr(t_tv_x + t_tv_w + 2, 128, t_tv_x + t_tv_w + 26, 128, INK, 2.5, 10))
    t_tv_x += t_tv_w + 28
t_tv_hx = t_tv_x - 28 - 72 / 2   # centre of the Herz box
t_tv_dash = ' stroke-dasharray="6 4"/>'
t_tv_b += [rect(12, 44, 160, 34, '#ffffff', t_tv_GRY, 2, 10).replace('/>', t_tv_dash), txt(92, 66, 'Mundschleimhaut', 'middle', 14, True, '#495057'),
           rect(446, 44, 134, 34, '#ffffff', t_tv_GRY, 2, 10).replace('/>', t_tv_dash), txt(513, 66, 'obere Hohlvene', 'middle', 14, True, '#495057'),
           line(174, 61, 434, 61, t_tv_GRY, 2.5, '7 5'), t_tv_arr(424, 61, 444, 61, t_tv_GRY, 2.5, 10),
           f'<path d="M580 61 H{t_tv_hx} V96" fill="none" stroke="{t_tv_GRY}" stroke-width="2.5" stroke-dasharray="7 5"/>', t_tv_arr(t_tv_hx, 90, t_tv_hx, 104, t_tv_GRY, 2.5, 10),
           rect(234, 50, 142, 22, '#ffffff', 'none', 0, 0), txt(305, 66, 'Abzweig: ohne Leber', 'middle', 14, True, '#495057')]
# steps in time
t_tv_b.append(txt(16, 182, 'Schritte in der Zeit', 'start', 15, True, '#495057'))
t_tv_Y = 235   # top of the single boxes, height 38; their middle at y 254
t_tv_steps = [('1', ['Reiz'], 60), ('2', ['Einatmen'], 84), ('3', None, 96), ('4', ['Druck', 'steigt'], 72), ('5', ['Stimmritze', 'auf'], 96), ('6', ['Luft', 'strömt aus'], 96)]
t_tv_x = 20; t_tv_prev = None
for t_tv_n, t_tv_lab, t_tv_w in t_tv_steps:
    if t_tv_n == '6':   # the gate: only once ⑤ has happened, ⑥ follows
        t_tv_b += [line(t_tv_x + 2, 226, t_tv_x + 2, 284, t_tv_RED, 5), txt(t_tv_x + 2, 216, 'erst wenn 5', 'middle', 13, True, t_tv_RED)]
        t_tv_x += 26
    if t_tv_lab:
        if t_tv_prev and t_tv_n == '4':   # from 3a and 3b
            t_tv_b += [t_tv_arr(t_tv_prev + 2, 234, t_tv_x - 2, 251, INK, 2, 8), t_tv_arr(t_tv_prev + 2, 274, t_tv_x - 2, 262, INK, 2, 8)]
        elif t_tv_prev:
            t_tv_b.append(t_tv_arr(t_tv_prev + 2, 254, t_tv_x - 2, 254, INK, 2, 8))
        t_tv_b.append(rect(t_tv_x, t_tv_Y, t_tv_w, 38, t_tv_LPUR, INK, 2, 9))
        t_tv_b.append(t_tv_lines(t_tv_x + t_tv_w/2 + (0 if len(t_tv_lab) == 1 else 6), t_tv_Y + (25 if len(t_tv_lab) == 1 else 17), t_tv_lab, 'middle', 13, False, INK, 15))
        t_tv_b.append(t_tv_num(t_tv_x + 2, t_tv_Y + 2, t_tv_n, t_tv_YEL, 11))
    else:   # 3a and 3b at the same place in time
        t_tv_b += [t_tv_arr(t_tv_prev + 2, 250, t_tv_x - 2, 234, INK, 2, 8), t_tv_arr(t_tv_prev + 2, 262, t_tv_x - 2, 274, INK, 2, 8)]
        t_tv_b.append(rect(t_tv_x - 5, 196, t_tv_w + 10, 146, '#f8f9fa', t_tv_PUR, 1.5, 10).replace('/>', ' stroke-dasharray="5 4"/>'))
        t_tv_b.append(txt(t_tv_x + t_tv_w/2, 333, 'gleichzeitig', 'middle', 13, True, t_tv_PUR))
        for t_tv_y, t_tv_nn, t_tv_ll in ((206, '3a', ['Stimmritze', 'zu']), (262, '3b', ['Muskeln', 'spannen'])):
            t_tv_b.append(rect(t_tv_x, t_tv_y, t_tv_w, 40, t_tv_LPUR, INK, 2, 9) + t_tv_lines(t_tv_x + t_tv_w/2 + 6, t_tv_y + 17, t_tv_ll, 'middle', 13, False, INK, 15))
            t_tv_b.append(t_tv_num(t_tv_x + 2, t_tv_y + 2, t_tv_nn, t_tv_YEL, 14, 13))
    t_tv_prev = t_tv_x + t_tv_w
    t_tv_x += t_tv_w + 22
t_tv_b += [t_tv_arr(20, 356, 664, 356, INK, 2.2, 11), txt(664, 378, 'Zeit', 'end', 14, True),
           txt(20, 378, 'Reihenfolge der Zeitwörter, nicht der Sätze', 'start', 13, False, '#495057')]
# control loop
t_tv_b.append(txt(16, 420, 'Regelkreis', 'start', 15, True, '#495057'))
t_tv_b.append('<g transform="translate(0 18)">')
t_tv_b += [t_tv_card(190, 414, 170, 50, 'Fühler', 'misst den Wert', t_tv_LBLU), t_tv_card(470, 414, 196, 50, 'Zentrale', 'vergleicht mit Sollwert', t_tv_LBLU),
           t_tv_card(470, 540, 196, 50, 'Signal', 'Hormon oder Nerv', t_tv_LBLU), t_tv_card(190, 540, 170, 50, 'Erfolgsorgan', 'reagiert', t_tv_LBLU),
           f'<ellipse cx="92" cy="502" rx="74" ry="30" fill="#fff3bf" stroke="{INK}" stroke-width="2.2"/>', t_tv_lines(92, 498, ['geregelter', 'Wert'], 'middle', 14, True, INK, 17),
           t_tv_arr(362, 439, 468, 439), t_tv_arr(568, 466, 568, 538), t_tv_arr(468, 565, 362, 565), t_tv_arr(188, 565, 108, 534),
           t_tv_arr(104, 470, 188, 441), ring(148, 549, 13, t_tv_RED, 2.5, '#ffffff'), txt(148, 555, '−', 'middle', 18, True, t_tv_RED),
           t_tv_lines(98, 584, ['Rückmeldung (−):', 'wirkt der', 'Abweichung entgegen'], 'middle', 13, True, t_tv_RED, 16),
           txt(418, 508, 'negative Rückkopplung', 'middle', 14, True, t_tv_RED), '</g>']
save('t-ablaufskizze', 680, 652, t_tv_b)

# t-frage-zur-textstelle: four steps per question, three verdicts, paraphrase versus distortion checklist
t_tv_b = []
t_tv_W, t_tv_G = 146, 26
t_tv_xs = [14 + k * (t_tv_W + t_tv_G) for k in range(4)]
for t_tv_k, (t_tv_x, t_tv_hd) in enumerate(zip(t_tv_xs, (['Frage', 'lesen'], ['Schlüssel-', 'begriff'], ['Randnotiz', '→ Absatz'], ['Wort für Wort', 'vergleichen']))):
    t_tv_b.append(rect(t_tv_x, 16, t_tv_W, 146, '#f8f9fa', t_tv_PUR, 2.2, 12) + t_tv_lines(t_tv_x + t_tv_W/2, 42, t_tv_hd, 'middle', 14, True, INK, 18))
    t_tv_b.append(t_tv_num(t_tv_x + 4, 20, str(t_tv_k + 1), t_tv_YEL, 12))
    if t_tv_k < 3:
        t_tv_b.append(t_tv_arr(t_tv_x + t_tv_W + 2, 89, t_tv_x + t_tv_W + t_tv_G - 1, 89, t_tv_PUR, 4, 12))
t_tv_x = t_tv_xs[0] + t_tv_W/2
t_tv_b += [txt(t_tv_x - 42, 100, '…', 'middle', 15), txt(t_tv_x, 100, 'NICHT', 'middle', 15), txt(t_tv_x + 42, 100, '…', 'middle', 15), rect(t_tv_x - 31, 84, 62, 22, 'none', t_tv_RED, 2.2, 3),
           t_tv_lines(t_tv_x, 130, ['Signalwort', 'markieren'], 'middle', 13, False, '#495057', 16)]
t_tv_x = t_tv_xs[1] + t_tv_W/2
t_tv_b += [txt(t_tv_x, 86, 'der seltenste', 'middle', 13, False, '#495057'), txt(t_tv_x, 116, 'Fluorapatit ✓', 'middle', 14, True, t_tv_GRN), txt(t_tv_x, 142, 'Zahn ✗', 'middle', 14, True, '#495057')]
t_tv_x = t_tv_xs[2]
t_tv_b += [rect(t_tv_x + 58, 76, 52, 74, '#ffffff', '#adb5bd', 1.8, 4), rect(t_tv_x + 63, 104, 42, 20, '#fff3bf', 'none', 0, 3), rect(t_tv_x + 24, 104, 28, 20, t_tv_LPUR, t_tv_PUR, 1.8, 5),
           t_tv_arr(t_tv_x + 52, 114, t_tv_x + 62, 114, t_tv_PUR, 2, 7)]
for t_tv_yy in (86, 96, 110, 118, 132, 140):
    t_tv_b.append(line(t_tv_x + 66, t_tv_yy, t_tv_x + 102, t_tv_yy, '#adb5bd', 3))
t_tv_x = t_tv_xs[3] + 12
t_tv_b += [rect(t_tv_x + 37, 90, 76, 22, '#fff3bf', 'none', 0, 3), txt(t_tv_x, 106, 'Text:', 'start', 13), txt(t_tv_x + 40, 106, 'A-Zellen', 'start', 13, True),
           rect(t_tv_x + 56, 124, 76, 22, '#fff3bf', 'none', 0, 3), txt(t_tv_x, 140, 'Option:', 'start', 13), txt(t_tv_x + 59, 140, 'B-Zellen', 'start', 13, True)]
# three verdicts
t_tv_bins = [(14, 'belegt', None, t_tv_GRN, t_tv_LGRN), (237, 'widerlegt', '(Gegenteil)', t_tv_RED, t_tv_LRED), (460, 'steht nicht', 'im Text', '#495057', t_tv_LGRY)]
t_tv_cx = t_tv_xs[3] + t_tv_W/2
t_tv_b.append(line(t_tv_cx, 162, t_tv_cx, 180, INK, 2.2) + line(117, 180, t_tv_cx, 180, INK, 2.2))
for t_tv_x, t_tv_a, t_tv_c, t_tv_s, t_tv_f in t_tv_bins:
    t_tv_b.append(t_tv_arr(t_tv_x + 103, 180, t_tv_x + 103, 202, INK, 2.2, 9))
    if t_tv_c:
        t_tv_b.append(rect(t_tv_x, 204, 206, 50, t_tv_f, t_tv_s, 2.5, 10) + t_tv_lines(t_tv_x + 103, 225, [t_tv_a, t_tv_c], 'middle', 15, True, t_tv_s, 18))
    else:
        t_tv_b.append(t_tv_card(t_tv_x, 204, 206, 50, t_tv_a, None, t_tv_f, t_tv_s, t_tv_s, 16, 10, 2.5))
t_tv_b += [t_tv_lines(117, 276, ['nur dieses Fach', 'ist „trifft zu“'], 'middle', 13, True, t_tv_GRN, 17),
           f'<path d="M243 262 v6 H660 v-6" fill="none" stroke="{INK}" stroke-width="1.6"/>',
           t_tv_lines(451, 288, ['beide falsch bei', '„Welche Aussage trifft zu?“'], 'middle', 13, True, t_tv_RED, 17),
           f'<text x="340" y="334" text-anchor="middle" font-size="13" fill="{INK}"><tspan font-weight="800">NICHT-Frage:</tspan> gesucht ist die eine Option, die nicht belegt ist</text>']
# checklist
t_tv_b += [rect(14, 350, 310, 30, t_tv_GRN, t_tv_GRN, 0, 8), txt(169, 370, 'Paraphrase = gleicher Inhalt', 'middle', 14, True, '#ffffff'),
           rect(340, 350, 326, 30, t_tv_RED, t_tv_RED, 0, 8), txt(503, 370, 'Verzerrung = anderer Inhalt', 'middle', 14, True, '#ffffff')]
for t_tv_k, t_tv_r in enumerate(['Aktiv ↔ Passiv', 'Begriff ↔ Definition', 'senkt ↔ ohne ihn höher']):
    t_tv_b.append(txt(26, 404 + t_tv_k * 24, t_tv_r, 'start', 13))
for t_tv_k, (t_tv_a, t_tv_r) in enumerate([('Richtung:', 'steigt ↔ sinkt'), ('Akteur:', 'A-Zellen ↔ B-Zellen'), ('Menge:', 'meist ↔ immer'),
                                           ('Bedingung:', '„nur, solange“ fehlt'), ('Reihenfolge:', 'zuerst ↔ danach'), ('Ursache ↔ Folge', 'vertauscht')]):
    t_tv_b.append(f'<text x="352" y="{404 + t_tv_k * 24}" font-size="13"><tspan font-weight="800">{t_tv_a}</tspan> {t_tv_r}</text>')
save('t-frage-zur-textstelle', 680, 536, t_tv_b)

# t-zwei-stellen-verbinden: A → B (Absatz 2) and B → C (Absatz 4) joined by the same B give A → C; a chain with one failed step and a store
t_tv_b = [rect(20, 16, 110, 196, '#f8f9fa', '#adb5bd', 2, 8)]
for t_tv_k in range(5):
    t_tv_y = 26 + t_tv_k * 36
    if t_tv_k == 1:
        t_tv_b.append(rect(28, t_tv_y, 94, 30, t_tv_LPUR, t_tv_PUR, 2, 5) + txt(75, t_tv_y + 20, 'Absatz 2', 'middle', 13, True))
    elif t_tv_k == 3:
        t_tv_b.append(rect(28, t_tv_y, 94, 30, t_tv_LBLU, t_tv_BLU, 2, 5) + txt(75, t_tv_y + 20, 'Absatz 4', 'middle', 13, True))
    else:
        for t_tv_j in range(2):
            t_tv_b.append(line(34, t_tv_y + 9 + t_tv_j * 12, 112 - t_tv_j * 22, t_tv_y + 9 + t_tv_j * 12, '#ced4da', 5).replace('/>', ' stroke-linecap="round"/>'))
t_tv_b += [t_tv_arr(124, 77, 186, 54, t_tv_PUR, 2.2, 9), t_tv_arr(124, 149, 266, 168, t_tv_BLU, 2.2, 9),
           rect(188, 30, 124, 44, t_tv_LPUR, t_tv_PUR, 2.2, 10), rect(268, 146, 124, 44, t_tv_LBLU, t_tv_BLU, 2.2, 10),
           line(290, 67, 290, 153, t_tv_ORA, 3),
           txt(212, 58, 'A', 'middle', 17, True), t_tv_arr(226, 52, 268, 52, INK, 2.2, 9), ring(290, 52, 15, t_tv_ORA, 3, '#fff4e6'), txt(290, 58, 'B', 'middle', 17, True),
           ring(290, 168, 15, t_tv_ORA, 3, '#fff4e6'), txt(290, 174, 'B', 'middle', 17, True), t_tv_arr(308, 168, 352, 168, INK, 2.2, 9), txt(368, 174, 'C', 'middle', 17, True),
           t_tv_lines(302, 104, ['Verbindungsglied:', 'in beiden dasselbe'], 'start', 13, True, '#d9480f', 17),
           t_tv_arr(316, 54, 506, 98, INK, 4.5, 14), t_tv_arr(396, 166, 506, 124, INK, 4.5, 14),
           rect(510, 84, 150, 54, t_tv_LGRN, t_tv_GRN, 2.5, 10), txt(585, 108, 'A → C', 'middle', 17, True), txt(585, 127, 'ableitbar', 'middle', 13, True, t_tv_GRN),
           rect(440, 152, 230, 82, '#ffffff', t_tv_GRY, 1.8, 14), f'<path d="M574 152 l11 -12 l5 12" fill="#ffffff" stroke="{t_tv_GRY}" stroke-width="1.8" stroke-linejoin="round"/>',
           line(576, 152, 589, 152, '#ffffff', 3),
           t_tv_lines(555, 172, ['Kann jemand, der beide Stellen', 'glaubt, das bestreiten?'], 'middle', 13, False, INK, 17),
           txt(555, 222, 'Nein → zwingend', 'middle', 14, True, t_tv_GRN)]
# chain with a failed step
t_tv_b.append(txt(20, 270, 'Ein Schritt fällt aus', 'start', 15, True, '#495057'))
t_tv_cx = [20, 150, 280, 440, 570]
for t_tv_k, t_tv_x in enumerate(t_tv_cx):
    t_tv_f, t_tv_s, t_tv_op = [(t_tv_LGRN, t_tv_GRN, 1), (t_tv_LGRN, t_tv_GRN, 1), ('#ffffff', t_tv_RED, 1), (t_tv_LGRY, '#adb5bd', .55), (t_tv_LGRY, '#adb5bd', .55)][t_tv_k]
    t_tv_b.append(f'<g opacity="{t_tv_op}">' + rect(t_tv_x, 318, 80, 48, t_tv_f, t_tv_s, 2.5, 10) + t_tv_num(t_tv_x + 40, 342, str(t_tv_k + 1), '#ffffff', 14, 15) + '</g>')
    if t_tv_k < 4:
        t_tv_nx = t_tv_cx[t_tv_k + 1]
        t_tv_b.append(t_tv_arr(t_tv_x + 82, 342, t_tv_nx - 2, 342, INK if t_tv_k < 2 else '#adb5bd', 2.5, 10))
t_tv_b += [line(288, 324, 352, 360, t_tv_RED, 4), line(352, 324, 288, 360, t_tv_RED, 4),
           txt(125, 392, 'läuft weiter', 'middle', 14, True, t_tv_GRN), txt(320, 392, 'fällt aus', 'middle', 14, True, t_tv_RED),
           txt(545, 392, 'fehlt oder geschwächt', 'middle', 14, True, '#495057')]
# store (barrel) delays the consequence
t_tv_b += [f'<path d="M376 270 v30 a18 6 0 0 0 36 0 v-30" fill="#ffe8cc" stroke="{t_tv_ORA}" stroke-width="2.2"/>',
           f'<ellipse cx="394" cy="270" rx="18" ry="6" fill="#fff4e6" stroke="{t_tv_ORA}" stroke-width="2.2"/>',
           line(376, 285, 412, 285, t_tv_ORA, 1.5),
           t_tv_arr(410, 306, 452, 318, t_tv_ORA, 2, 9, '5 4'),
           txt(422, 276, 'Vorrat: Folge', 'start', 13, True, '#d9480f'), txt(422, 293, 'kommt später', 'start', 13, True, '#d9480f')]
save('t-zwei-stellen-verbinden', 680, 410, t_tv_b)

# t-nicht-enthalten-oder-widerspricht: decision tree with three end colours: green belegt, red widerlegt, grey (no place / text says less)
def t_tv_q(cx, cy, w, h, rows):
    """Decision node: a flat hexagon (pointed left and right) with centred lines of text."""
    p = 26
    pts = f'{cx - w/2},{cy} {cx - w/2 + p},{cy - h/2} {cx + w/2 - p},{cy - h/2} {cx + w/2},{cy} {cx + w/2 - p},{cy + h/2} {cx - w/2 + p},{cy + h/2}'
    return (f'<polygon points="{pts}" fill="#fff9db" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
            + t_tv_lines(cx, cy - (len(rows) - 1) * 9 + 5, rows, 'middle', 14, True, INK, 18))
t_tv_b = [t_tv_card(280, 14, 120, 36, 'Option', None, t_tv_LPUR, t_tv_PUR), t_tv_arr(340, 50, 340, 68),
          t_tv_q(340, 100, 270, 60, ['Gibt es eine Textstelle', 'zum selben Gegenstand?']),
          t_tv_arr(477, 100, 514, 100, INK, 2.5, 10), rect(516, 74, 114, 52, t_tv_LGRY, '#495057', 2.5, 10), t_tv_lines(573, 96, ['steht nicht', 'im Text'], 'middle', 14, True, '#495057', 18),
          t_tv_arr(340, 130, 340, 168), t_tv_t(352, 156, 'ja', 'start', 14, True),
          t_tv_q(340, 212, 330, 84, ['Sagt sie dasselbe (auch mit', 'anderen Worten oder zwingend', 'aus zwei Stellen)?']),
          t_tv_arr(175, 212, 136, 212, INK, 2.5, 10), t_tv_card(14, 188, 120, 48, 'belegt', None, t_tv_LGRN, t_tv_GRN, t_tv_GRN, 16, 10, 2.5),
          t_tv_arr(340, 254, 340, 290), t_tv_t(352, 278, 'nein', 'start', 14, True),
          t_tv_q(340, 320, 300, 56, ['Sagt sie das Gegenteil?']),
          t_tv_arr(190, 320, 136, 320, INK, 2.5, 10), t_tv_card(14, 296, 120, 48, 'widerlegt', None, t_tv_LRED, t_tv_RED, t_tv_RED, 16, 10, 2.5),
          t_tv_arr(340, 348, 340, 382), t_tv_t(352, 370, 'nein', 'start', 14, True),
          rect(190, 384, 300, 74, t_tv_LGRY, '#495057', 2.5, 10), t_tv_lines(340, 406, ['nicht ableitbar:', 'Text sagt weniger'], 'middle', 14, True, '#495057', 18),
          txt(340, 446, '(auch „steht nicht im Text“)', 'middle', 13, False, '#495057'),
          t_tv_t(495, 91, 'nein', 'middle', 14, True), t_tv_t(155, 204, 'ja', 'middle', 14, True), t_tv_t(163, 312, 'ja', 'middle', 14, True)]
for t_tv_k, t_tv_r in enumerate(['Vermutung („wird diskutiert“)', '„meist“, „im Mittel“', 'andere Gruppe', 'nur notwendig, nicht hinreichend', 'Zusammenhang ≠ Ursache']):
    t_tv_x = 20 + (t_tv_k % 2) * 310 if t_tv_k < 4 else 175; t_tv_y = 478 + (t_tv_k // 2) * 36
    t_tv_b.append(rect(t_tv_x, t_tv_y, 290, 28, '#ffffff', '#adb5bd', 1.6, 14) + txt(t_tv_x + 145, t_tv_y + 19, t_tv_r, 'middle', 13))
t_tv_b += [line(340, 458, 340, 478, '#adb5bd', 1.6),
           txt(320, 614, 'Bei „Welche Aussage lässt sich ableiten?“', 'middle', 14, True),
           f'<text x="320" y="634" text-anchor="middle" font-size="14" font-weight="800">nur <tspan fill="{t_tv_GRN}">belegt</tspan> richtig, <tspan fill="{t_tv_RED}">rot</tspan> und <tspan fill="#495057">grau</tspan> falsch</text>']
save('t-nicht-enthalten-oder-widerspricht', 640, 652, t_tv_b)
# ---- end Textverständnis (t-*) ----

# ---- MedNat (n-*) und Hintergrund (h-*): own figures of the lessons ----

# mn, mna
# ---- MedNat (n-*), group mna: MN1, MN2, MN4 ----
n_mna_GRN, n_mna_RED, n_mna_GRY, n_mna_BLU = '#2f9e44', '#e03131', '#868e96', '#1c7ed6'
def n_mna_arr(x1, y1, x2, y2, col=INK, w=2, head=9, dash=''):
    """Straight arrow in any colour, optionally dashed."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 5*math.cos(ang), y2 - 5*math.sin(ang), col, w, dash)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def n_mna_bigarr(x, y, up, col):
    """Thick block arrow (up = higher, down = lower), centred on x, y."""
    s = -1 if up else 1
    return (f'<polygon points="{x-5},{y-11*s} {x+5},{y-11*s} {x+5},{y+1*s} {x+11},{y+1*s} {x},{y+13*s} {x-11},{y+1*s} {x-5},{y+1*s}" fill="{col}"/>')

# n-aufgabe-aufbau: text, question, five options A-E sorted into three bins (exactly C in "belegt")
n_mna_b = [rect(40, 18, 450, 104, '#f8f9fa', INK, 2.2, 12), txt(58, 44, 'Text (Stimulus)', 'start', 15, True)]
for n_mna_i, n_mna_w in enumerate((400, 380, 410, 250)):
    n_mna_b.append(rect(58, 56 + n_mna_i * 15, n_mna_w, 7, '#ced4da', '#ced4da', 0, 3))
n_mna_b += [ring(535, 58, 15, INK, 3, '#e7f5ff'), line(546, 69, 560, 83, INK, 5),
            txt(548, 108, 'Textstelle', 'middle', 13), txt(548, 124, 'suchen', 'middle', 13)]
n_mna_b += [rect(110, 138, 420, 38, '#f3f0ff', INK, 2, 10), txt(320, 163, 'Frage: Welche Aussage lässt sich ableiten?', 'middle', 14, True)]
n_mna_ox = {k: 160 + i * 80 for i, k in enumerate('ABCDE')}
for n_mna_k, n_mna_x in n_mna_ox.items():
    n_mna_b += [rect(n_mna_x - 24, 192, 48, 36, '#ffffff', INK, 2, 8), txt(n_mna_x, 216, n_mna_k, 'middle', 16, True)]
n_mna_bins = {'belegt': (130, n_mna_GRN, '#d3f9d8', 'folgt aus dem Text'), 'widerlegt': (320, n_mna_RED, '#ffe3e3', 'widerspricht dem Text'),
              'offen': (510, n_mna_GRY, '#f1f3f5', 'nicht ableitbar')}
for n_mna_k, (n_mna_x, n_mna_col, n_mna_fill, n_mna_sub) in n_mna_bins.items():
    n_mna_b += [f'<path d="M{n_mna_x-70} 296 V346 Q{n_mna_x-70} 352 {n_mna_x-64} 352 H{n_mna_x+64} Q{n_mna_x+70} 352 {n_mna_x+70} 346 V296" fill="{n_mna_fill}" stroke="{n_mna_col}" stroke-width="3.5"/>',
                txt(n_mna_x, 330, n_mna_k, 'middle', 16, True, n_mna_col), txt(n_mna_x, 376, n_mna_sub, 'middle', 13, False, n_mna_col)]
for n_mna_k, (n_mna_dx, n_mna_tgt) in {'A': (-12, 'offen'), 'B': (-12, 'widerlegt'), 'C': (0, 'belegt'), 'D': (12, 'widerlegt'), 'E': (12, 'offen')}.items():
    n_mna_b.append(n_mna_arr(n_mna_ox[n_mna_k], 230, n_mna_bins[n_mna_tgt][0] + n_mna_dx, 290, '#adb5bd', 2))
n_mna_b += [rect(24, 270, 84, 24, '#2f9e44', '#2f9e44', 0, 12), txt(66, 287, '= Antwort', 'middle', 13, True, '#ffffff')]
save('n-aufgabe-aufbau', 640, 400, n_mna_b)

# n-aussagen-i-iii: three steps of elimination; II false strikes B, E; I true strikes C; A and D differ only in III
n_mna_cards = ('A  nur I', 'B  nur II', 'C  nur III', 'D  nur I und III', 'E  I, II und III')
n_mna_steps = ((20, 'Schritt 1', 'II nicht ableitbar', n_mna_RED, {1, 4}, set()),
               (220, 'Schritt 2', 'I ableitbar', n_mna_GRN, {1, 2, 4}, {2}),
               (420, 'Schritt 3', 'III entscheidet', n_mna_BLU, {1, 2, 4}, set()))
n_mna_b = []
for n_mna_x, n_mna_t1, n_mna_t2, n_mna_col, n_mna_out, n_mna_new in n_mna_steps:
    n_mna_b += [txt(n_mna_x + 80, 28, n_mna_t1, 'middle', 14, False, '#495057'), txt(n_mna_x + 80, 50, n_mna_t2, 'middle', 15, True, n_mna_col)]
    for n_mna_i, n_mna_c in enumerate(n_mna_cards):
        n_mna_y = 66 + n_mna_i * 50
        n_mna_gone = n_mna_i in n_mna_out
        n_mna_left = n_mna_x == 420 and not n_mna_gone
        n_mna_b += [rect(n_mna_x, n_mna_y, 160, 38, '#f1f3f5' if n_mna_gone else ('#e7f5ff' if n_mna_left else '#ffffff'),
                         '#ced4da' if n_mna_gone else (n_mna_BLU if n_mna_left else INK), 3 if n_mna_left else 2, 8),
                    txt(n_mna_x + 14, n_mna_y + 25, n_mna_c, 'start', 14, not n_mna_gone, '#adb5bd' if n_mna_gone else INK)]
        if n_mna_x < 420 and (n_mna_i in n_mna_new or (n_mna_x == 20 and n_mna_gone)):
            n_mna_b.append(line(n_mna_x + 8, n_mna_y + 34, n_mna_x + 152, n_mna_y + 4, n_mna_RED, 3))
n_mna_b += [f'<path d="M588 85 H598 V235 H588" fill="none" stroke="{n_mna_BLU}" stroke-width="3"/>',
            txt(606, 156, 'nur noch', 'start', 14, True, n_mna_BLU), txt(606, 174, 'III prüfen', 'start', 14, True, n_mna_BLU),
            txt(350, 356, 'Mit der schnellsten Aussage beginnen', 'middle', 15, True, '#495057')]
save('n-aussagen-i-iii', 700, 372, n_mna_b)

# n-regelkreis-fuehler: negative feedback loop Regelgröße -> Fühler -> Regler (Sollwert) -> Stellglied -(−)-> Regelgröße
n_mna_LB = '#e7f5ff'
def n_mna_sbox(x, y, w, h, title, sub):
    """Light blue box with a bold title and a 14 px sub-label below it."""
    return rect(x, y, w, h, n_mna_LB, INK, 2.2, 12) + txt(x + w/2, y + h/2 - 3, title, 'middle', 15, True) + txt(x + w/2, y + h/2 + 17, sub, 'middle', 14)
n_mna_b = [n_mna_sbox(60, 110, 150, 58, 'Fühler', 'misst'), n_mna_sbox(330, 110, 150, 58, 'Regler', 'vergleicht'),
           n_mna_sbox(330, 250, 150, 58, 'Stellglied', 'greift ein'), n_mna_sbox(60, 250, 150, 58, 'Regelgröße', 'z. B. Blutdruck'),
           box(355, 22, 100, 40, 'Sollwert', '#fff3bf', 14), n_mna_arr(405, 62, 405, 108, INK, 2.2),
           n_mna_arr(135, 248, 135, 170, '#495057', 2.5), txt(125, 213, 'Messung', 'end', 14, True, '#495057'),
           n_mna_arr(212, 139, 328, 139, '#495057', 2.5), txt(270, 129, 'Signal', 'middle', 14, True, '#495057'),
           n_mna_arr(405, 170, 405, 248, '#495057', 2.5), txt(415, 213, 'Befehl', 'start', 14, True, '#495057'),
           n_mna_arr(328, 279, 212, 279, n_mna_RED, 3.5, 12), txt(270, 269, '−', 'middle', 30, True, n_mna_RED),
           txt(270, 336, 'wirkt der Abweichung entgegen', 'middle', 14, True, n_mna_RED),
           txt(468, 38, 'Fieber: Sollwert', 'start', 14, False, '#495057'), txt(468, 56, 'verstellt', 'start', 14, False, '#495057'),
           txt(40, 22, 'Fühler von außen gereizt:', 'start', 14, False, '#495057'),
           txt(40, 40, 'Regler reagiert, obwohl der', 'start', 14, False, '#495057'),
           txt(40, 58, 'Blutdruck normal ist', 'start', 14, False, '#495057'),
           line(110, 66, 120, 106, n_mna_GRY, 1.2, '3 3')]
save('n-regelkreis-fuehler', 640, 360, n_mna_b)

# n-hormonachse-ausfall: axis healthy / gland destroyed (control ↑, end ↓) / control failed (both ↓)
n_mna_b = ['<defs><pattern id="n_mna_hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           '<rect width="8" height="8" fill="#f1f3f5"/><line x1="0" y1="0" x2="0" y2="8" stroke="#ced4da" stroke-width="2.5"/></pattern></defs>']
for n_mna_k, (n_mna_title, n_mna_t2) in enumerate((('gesund', ''), ('Drüse zerstört', '(primär)'), ('Steuerung ausgefallen', '(sekundär)'))):
    n_mna_x0 = 6 + n_mna_k * 240; n_mna_cx = n_mna_x0 + 108
    if n_mna_k: n_mna_b.append(line(n_mna_x0 - 3, 14, n_mna_x0 - 3, 398, '#dee2e6', 1.5))
    n_mna_b += [txt(n_mna_cx, 26, n_mna_title, 'middle', 15, True), txt(n_mna_cx, 44, n_mna_t2, 'middle', 14)]
    for n_mna_j, (n_mna_y, n_mna_name) in enumerate(((54, 'Hypothalamus'), (144, 'Hirnanhangsdrüse'), (254, 'Drüse'))):
        n_mna_broken = (n_mna_k == 1 and n_mna_j == 2) or (n_mna_k == 2 and n_mna_j == 1)
        n_mna_b.append(rect(n_mna_cx - 82, n_mna_y, 164, 44, 'url(#n_mna_hatch)' if n_mna_broken else '#f3f0ff', '#868e96' if n_mna_broken else INK, 2.2, 10))
        if n_mna_broken:
            n_mna_b += [line(n_mna_cx - 76, n_mna_y + 4, n_mna_cx + 76, n_mna_y + 40, '#868e96', 2.5), line(n_mna_cx - 76, n_mna_y + 40, n_mna_cx + 76, n_mna_y + 4, '#868e96', 2.5),
                        rect(n_mna_cx - len(n_mna_name) * 4.9 - 6, n_mna_y + 11, len(n_mna_name) * 9.8 + 12, 23, '#f8f9fa', '#f8f9fa', 0, 5),
                        txt(n_mna_cx, n_mna_y + 28, n_mna_name, 'middle', 15, True)]
        else:
            n_mna_b.append(txt(n_mna_cx, n_mna_y + 28, n_mna_name, 'middle', 15, True))
    # + arrows down the axis (weak, dashed, when the control hormone is missing)
    n_mna_weak = n_mna_k == 2
    n_mna_b += [n_mna_arr(n_mna_cx, 100, n_mna_cx, 142, n_mna_GRN, 2.5), txt(n_mna_cx + 9, 128, '+', 'start', 18, True, n_mna_GRN),
                n_mna_arr(n_mna_cx, 190, n_mna_cx, 252, n_mna_GRN, 1.5 if n_mna_weak else 2.5, 9, '5 4' if n_mna_weak else ''),
                txt(n_mna_cx - 9, 230, '+', 'end', 18, True, n_mna_GRN),
                txt(n_mna_cx + 8, 212, 'Steuerhormon', 'start', 14, True),
                line(n_mna_cx, 300, n_mna_cx, 316, INK, 2.5), txt(n_mna_cx, 334, 'Endhormon', 'middle', 14, True)]
    # − feedback from the end hormone up to hypothalamus and pituitary (thin and dashed = weak brake)
    n_mna_fw, n_mna_fd = (2.5, '') if n_mna_k == 0 else (1.4, '5 4')
    n_mna_b += [f'<path d="M{n_mna_cx - 40} 329 H{n_mna_x0 + 12} V76 H{n_mna_cx - 86}" fill="none" stroke="{n_mna_RED}" stroke-width="{n_mna_fw}"{" stroke-dasharray=\"5 4\"" if n_mna_fd else ""}/>',
                n_mna_arr(n_mna_cx - 94, 76, n_mna_cx - 81, 76, n_mna_RED, n_mna_fw),
                n_mna_arr(n_mna_x0 + 12, 166, n_mna_cx - 81, 166, n_mna_RED, n_mna_fw, 9, n_mna_fd),
                ''.join(ring(n_mna_x0 + 12, n_mna_y, 9, n_mna_RED, 2, '#ffffff') + line(n_mna_x0 + 7, n_mna_y, n_mna_x0 + 17, n_mna_y, n_mna_RED, 2.5)
                        for n_mna_y in (121, 248))]
    if n_mna_k == 0:
        n_mna_b += [txt(n_mna_cx + 8, 232, 'normal', 'start', 14, False, n_mna_GRY), txt(n_mna_cx, 352, 'normal', 'middle', 14, False, n_mna_GRY)]
    else:
        n_mna_b += [n_mna_bigarr(n_mna_cx + 58, 236, n_mna_k == 1, n_mna_RED if n_mna_k == 1 else n_mna_BLU),
                    n_mna_bigarr(n_mna_cx + 64, 328, False, n_mna_BLU)]
n_mna_b += [txt(354, 372, 'mehr Anregung hilft nicht:', 'middle', 14, False, '#495057'), txt(354, 389, 'Gewebe fehlt', 'middle', 14, False, '#495057'),
            txt(594, 372, 'beide niedrig', 'middle', 14, False, '#495057'),
            line(20, 408, 700, 408, '#dee2e6', 1.5),
            txt(360, 436, 'gegenläufig → Drüse, gleichläufig niedrig → Steuerung', 'middle', 15, True)]
save('n-hormonachse-ausfall', 720, 460, n_mna_b)

# n-distraktor-typen: one text sentence on top; below, the lesson's four families (vertauscht, übertrieben, hinzugefügt,
# verrechnet) with one or more distractors each, every one changed in one point (underlined)
def n_mna_card(x, y, w, title, lines):
    """Red-bordered distractor card: bold type label and up to two example lines whose changed words (marked by *) are underlined."""
    out = rect(x, y, w, 24 + 21 * len(lines) + 8, '#fff5f5', n_mna_RED, 2.2, 10) + txt(x + 12, y + 23, title, 'start', 15, True, '#c92a2a')
    for i, parts in enumerate(lines):
        spans = ''.join(f'<tspan text-decoration="underline" fill="{n_mna_RED}" font-weight="800">{p[1:]}</tspan>' if p.startswith('*') else p for p in parts)
        out += f'<text x="{x + 12}" y="{y + 46 + 21 * i}" font-size="15">{spans}</text>'
    return out
n_mna_b = [rect(130, 10, 560, 66, '#ebfbee', n_mna_GRN, 3, 12),
           f'<text x="410" y="36" text-anchor="middle" font-size="15"><tspan font-weight="800" fill="{n_mna_GRN}">Text:</tspan>&#160;Hormon H aus der Leber fördert die Aufnahme</text>',
           txt(410, 60, 'von Stoff S in den Muskel, von 2 auf 6 mg pro Minute.', 'middle', 15)]
n_mna_fam = (('vertauscht', (('Richtung vertauscht', (('*Die Aufnahme von S',), (' fördert ', '*H', '.'))),
                             ('Richtungsfehler', (('H ', '*hemmt', ' die'), ('Aufnahme von S.',))),
                             ('Ort vertauscht', (('H ', '*aus der Niere',), ('fördert …',))))),
             ('übertrieben', (('Übertreibung', (('*Nur', ' H fördert die'), ('Aufnahme, ', '*immer', '.'))),)),
             ('hinzugefügt', (('Fremdwissen', (('H ', '*ist ein Eiweiß', '.'),)),
                              ('Grund erfunden', (('H fördert sie,',), ('*weil S knapp ist', '.'))))),
             ('verrechnet', (('Falsch gerechnet', (('H ', '*verdoppelt', ' die'), ('Aufnahme.',))),)))
for n_mna_k, (n_mna_f, n_mna_cs) in enumerate(n_mna_fam):
    n_mna_x, n_mna_w = (8, 230) if n_mna_k == 0 else (8 + 238 + (n_mna_k - 1) * 188, 180)
    n_mna_b += [line(410, 76, n_mna_x + n_mna_w / 2, 98, '#ced4da', 2),
                rect(n_mna_x, 98, n_mna_w, 290, '#f8f9fa', '#dee2e6', 1.5, 12),
                txt(n_mna_x + n_mna_w / 2, 122, n_mna_f, 'middle', 16, True)]
    n_mna_y = 134
    for n_mna_t, n_mna_l in n_mna_cs:
        n_mna_b.append(n_mna_card(n_mna_x + 6, n_mna_y, n_mna_w - 12, n_mna_t, n_mna_l))
        n_mna_y += 24 + 21 * len(n_mna_l) + 8 + 10
save('n-distraktor-typen', 820, 398, n_mna_b)

# mn, mnb
# ---- MedNat (n-*), group mnb: MN3, MN3B ----
n_mnb_GRN, n_mnb_RED, n_mnb_GRY, n_mnb_BLU, n_mnb_ORA = '#2f9e44', '#e03131', '#868e96', '#1c7ed6', '#f08c00'
def n_mnb_arr(x1, y1, x2, y2, col=INK, w=2, head=9):
    """Straight arrow in any colour."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 5*math.cos(ang), y2 - 5*math.sin(ang), col, w)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def n_mnb_check(x, y, col=n_mnb_GRN):
    """Check mark, about 16 px wide, its lower tip near (x, y)."""
    return f'<path d="M{x-7} {y-7} L{x} {y} L{x+11} {y-13}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
def n_mnb_cross(x, y, col=n_mnb_GRY):
    """Cross, about 14 px wide, centred on (x, y)."""
    return line(x - 6, y - 6, x + 6, y + 6, col, 3.5) + line(x - 6, y + 6, x + 6, y - 6, col, 3.5)
def n_mnb_zig(x, y, h, col=n_mnb_RED, w=4):
    """Vertical lesion zigzag of height h centred on (x, y)."""
    pts = ' '.join(f'{x + (7 if k % 2 else -7)},{y - h/2 + k * h/6:.1f}' for k in range(7))
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def n_mnb_zigh(x, y, w_, col=n_mnb_RED, w=4):
    """Horizontal lesion zigzag of width w_ centred on (x, y)."""
    pts = ' '.join(f'{x - w_/2 + k * w_/6:.1f},{y + (6 if k % 2 else -6)}' for k in range(7))
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'

# n-notwendig-hinreichend: circle A wholly inside circle B; dots in A, in B outside A, outside both
n_mnb_b = [ring(230, 210, 165, n_mnb_BLU, 3, '#e7f5ff'), txt(230, 78, 'B (Folge)', 'middle', 16, True, '#1864ab'),
           ring(195, 240, 72, '#1864ab', 3, '#a5d8ff'), txt(195, 215, 'A (Bedingung)', 'middle', 14, True, '#1864ab'),
           ring(195, 252, 7, INK, 2, n_mnb_GRN), n_mnb_check(213, 258), txt(195, 282, 'A und B', 'middle', 14, True, '#2b8a3e'),
           ring(318, 150, 7, INK, 2, n_mnb_ORA), line(325, 154, 408, 204, INK, 1.4),
           txt(414, 206, 'B ohne A:', 'start', 14, True, '#d9480f'), txt(414, 224, 'Umkehrschluss scheitert', 'start', 14, True, '#d9480f'),
           ring(462, 330, 7, INK, 2, n_mnb_GRN), txt(478, 336, 'nicht B → nicht A', 'start', 14, True, '#2b8a3e'),
           rect(416, 26, 212, 132, '#f8f9fa', '#ced4da', 1.5, 10),
           txt(430, 52, 'A hinreichend für B:', 'start', 14, True), txt(430, 72, 'wenn A, dann B', 'start', 14),
           txt(430, 110, 'B notwendig für A:', 'start', 14, True), txt(430, 130, 'ohne B kein A', 'start', 14)]
save('n-notwendig-hinreichend', 640, 400, n_mnb_b)

# n-engstelle-umweg: chain A -> B -> C -> D, block between B and C, pile-up before it, bypass B -> D skipping C
n_mnb_b = ['<defs><pattern id="n_mnb_hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           '<rect width="8" height="8" fill="#f1f3f5"/><line x1="0" y1="0" x2="0" y2="8" stroke="#74c0fc" stroke-width="4"/></pattern></defs>']
for n_mnb_k, (n_mnb_x, n_mnb_n) in enumerate(((40, 'A'), (210, 'B'), (420, 'C'), (590, 'D'))):
    n_mnb_ok = n_mnb_k < 2
    n_mnb_fill = '#ebfbee' if n_mnb_ok else ('url(#n_mnb_hatch)' if n_mnb_n == 'D' else '#f1f3f5')
    n_mnb_b += [rect(n_mnb_x, 140, 90, 56, n_mnb_fill, n_mnb_GRN if n_mnb_ok else n_mnb_GRY, 3, 12),
                txt(n_mnb_x + 45, 176, n_mnb_n, 'middle', 22, True, INK if n_mnb_ok or n_mnb_n == 'D' else '#868e96')]
n_mnb_b += [n_mnb_arr(130, 168, 208, 168, INK, 2.5), line(300, 168, 362, 168, INK, 2.5),
            n_mnb_arr(378, 168, 418, 168, '#adb5bd', 2.5), n_mnb_arr(510, 168, 588, 168, '#adb5bd', 2.5),
            rect(363, 140, 12, 56, n_mnb_RED, n_mnb_RED, 0, 3),
            dots([(318 + 10 * i, 156 - 10 * j + (5 if i % 2 else 0)) for i in range(4) for j in range(3) if not (j == 2 and i % 2)], 4.5, '#5c940d'),
            txt(340, 116, 'staut sich', 'middle', 14, True, '#5c940d'),
            txt(130, 228, 'läuft weiter', 'middle', 14, True, '#2b8a3e'), line(40, 210, 300, 210, n_mnb_GRN, 2),
            txt(369, 228, 'Engstelle', 'middle', 14, True, n_mnb_RED),
            txt(465, 228, 'fehlt', 'middle', 14, True, '#868e96'),
            txt(465, 250, 'vom Umweg', 'middle', 14, False, '#868e96'), txt(465, 267, 'übersprungen', 'middle', 14, False, '#868e96'),
            txt(635, 228, 'über den Umweg', 'middle', 14, True, n_mnb_BLU), txt(635, 245, 'versorgt', 'middle', 14, True, n_mnb_BLU),
            f'<path d="M255 138 C290 20 580 20 628 128" fill="none" stroke="{n_mnb_BLU}" stroke-width="3" stroke-dasharray="9 6"/>',
            f'<polygon points="635,138 620,126 634,122" fill="{n_mnb_BLU}"/>',
            txt(440, 34, 'Umweg', 'middle', 15, True, n_mnb_BLU)]
save('n-engstelle-umweg', 720, 290, n_mnb_b)

# n-nerv-aeste-laesion: nerve with branches 1-4, branches 1 and 2 work, 3 and 4 fail; lesion between 2 and 3
n_mnb_b = [rect(8, 104, 112, 34, '#f3f0ff', INK, 2, 8), txt(64, 127, 'Rückenmark', 'middle', 14, True),
           line(118, 121, 388, 121, n_mnb_GRN, 9), line(388, 121, 640, 121, '#adb5bd', 9),
           txt(650, 126, 'Hand', 'start', 15, True),
           n_mnb_arr(130, 96, 196, 96, INK, 2), txt(130, 86, 'Befehle', 'start', 14, True),
           f'<path d="M326 96 V86 H450 V96" fill="none" stroke="{n_mnb_RED}" stroke-width="2"/>',
           txt(388, 52, 'hinter dem letzten intakten,', 'middle', 14, False, '#c92a2a'), txt(388, 72, 'vor dem ersten ausgefallenen Ast', 'middle', 14, False, '#c92a2a'),
           n_mnb_zig(388, 121, 40), txt(388, 176, 'Läsion', 'middle', 15, True, n_mnb_RED)]
for n_mnb_i, n_mnb_x in enumerate((206, 326, 450, 570)):
    n_mnb_ok = n_mnb_i < 2; n_mnb_c = n_mnb_GRN if n_mnb_ok else '#adb5bd'
    n_mnb_b += [line(n_mnb_x, 121, n_mnb_x + 26, 196, n_mnb_c, 4), rect(n_mnb_x + 6, 196, 40, 24, '#ffc9c9' if n_mnb_ok else '#f1f3f5', n_mnb_c, 2, 5),
                txt(n_mnb_x + 26, 244, f'Ast {n_mnb_i + 1}', 'middle', 15, True)]
    if n_mnb_ok: n_mnb_b += [n_mnb_check(n_mnb_x - 2, 272), txt(n_mnb_x + 14, 270, 'arbeitet', 'start', 14, False, '#2b8a3e')]
    else: n_mnb_b += [n_mnb_cross(n_mnb_x - 2, 265), txt(n_mnb_x + 12, 270, 'fällt aus', 'start', 14, False, '#868e96')]
save('n-nerv-aeste-laesion', 720, 300, n_mnb_b)

# n-sehbahn-laesionen: visual pathway from above (patient's left = picture left); nasal fibres (blue) cross in the chiasm,
# temporal fibres (orange) stay; lesions 1 left optic nerve, 2 middle of the chiasm, 3 right optic tract; fields as the patient sees
n_mnb_N, n_mnb_T, n_mnb_V = n_mnb_BLU, n_mnb_ORA, '#7048e8'
def n_mnb_eye(cx, cy, nasal_right):
    """Eye from above, cornea up; the back half (retina) split into nasal (blue) and temporal (orange)."""
    r = 46
    nasal = f'M{cx} {cy + r} A{r} {r} 0 0 {0 if nasal_right else 1} {cx + (r if nasal_right else -r)} {cy}'
    temp = f'M{cx} {cy + r} A{r} {r} 0 0 {1 if nasal_right else 0} {cx + (-r if nasal_right else r)} {cy}'
    return (ring(cx, cy, r, INK, 2.5, '#f8f9fa') + f'<path d="M{cx-18} {cy-r+6} Q{cx} {cy-r-10} {cx+18} {cy-r+6}" fill="none" stroke="{INK}" stroke-width="2"/>'
            + f'<path d="{nasal}" fill="none" stroke="{n_mnb_N}" stroke-width="7"/>' + f'<path d="{temp}" fill="none" stroke="{n_mnb_T}" stroke-width="7"/>')
def n_mnb_field(cx, cy, half):
    """Visual field circle of one eye; half = 'all', 'left', 'right' or '' for the black (lost) part."""
    r = 26
    s = ring(cx, cy, r, INK, 2, '#ffffff')
    if half == 'all': s = ring(cx, cy, r, INK, 2, '#212529')
    elif half: s += f'<path d="M{cx} {cy - r} A{r} {r} 0 0 {0 if half == "left" else 1} {cx} {cy + r} Z" fill="#212529"/>' + ring(cx, cy, r, INK, 2)
    return s
n_mnb_b = [line(270, 30, 270, 520, '#dee2e6', 1.5, '6 6'), n_mnb_eye(150, 80, True), n_mnb_eye(390, 80, False),
           txt(150, 20, 'linkes Auge', 'middle', 15, True), txt(390, 20, 'rechtes Auge', 'middle', 15, True),
           txt(97, 140, 'temporal', 'end', 14, True, '#d9480f'), txt(200, 140, 'nasal', 'start', 14, True, '#1864ab')]
# fibres: (points, colour); chiasm between y 212 and 248
n_mnb_fib = ((((138, 126), (246, 212), (246, 248), (186, 330)), n_mnb_T),   # left eye, temporal: stays left
             (((162, 126), (258, 212), (286, 248), (346, 330)), n_mnb_N),   # left eye, nasal: crosses to the right
             (((378, 126), (282, 212), (254, 248), (194, 330)), n_mnb_N),   # right eye, nasal: crosses to the left
             (((402, 126), (294, 212), (294, 248), (354, 330)), n_mnb_T))   # right eye, temporal: stays right
for n_mnb_pts, n_mnb_c in n_mnb_fib:
    n_mnb_b.append(curve(n_mnb_pts, n_mnb_c, 5))
n_mnb_b += [rect(124, 330, 132, 32, '#f3f0ff', INK, 2, 8), txt(190, 351, 'Umschaltstelle', 'middle', 14, True),
            rect(284, 330, 132, 32, '#f3f0ff', INK, 2, 8), txt(350, 351, 'Umschaltstelle', 'middle', 14, True)]
for n_mnb_sx, n_mnb_ends in ((190, (110, 160, 210)), (350, (330, 380, 430))):
    for n_mnb_ex in n_mnb_ends:
        n_mnb_b.append(f'<path d="M{n_mnb_sx} 362 Q{(n_mnb_sx + n_mnb_ex) / 2 + (n_mnb_ex - n_mnb_sx) * 0.3} 400 {n_mnb_ex} 452" fill="none" stroke="{n_mnb_V}" stroke-width="3"/>')
n_mnb_b += [f'<path d="M90 452 Q160 476 230 452 V500 Q160 524 90 500 Z" fill="#e5dbff" stroke="{INK}" stroke-width="2"/>',
            f'<path d="M310 452 Q380 476 450 452 V500 Q380 524 310 500 Z" fill="#e5dbff" stroke="{INK}" stroke-width="2"/>',
            txt(270, 544, 'Sehrinde (Hinterkopf)', 'middle', 15, True), f'<text x="270" y="410" text-anchor="middle" font-size="14" font-weight="800" fill="{n_mnb_V}" stroke="#ffffff" stroke-width="5" paint-order="stroke">Sehstrahlung</text>',
            txt(178, 244, 'Kreuzung', 'end', 14, True), txt(178, 261, '(Chiasma)', 'end', 14, True),
            txt(176, 186, 'Sehnerv', 'end', 14, True),
            txt(196, 300, 'Sehtrakt links', 'end', 14, True), txt(344, 300, 'Sehtrakt rechts', 'start', 14, True)]
# lesions: 1 across the left optic nerve, 2 on the crossing fibres only, 3 across the right tract
n_mnb_b += [line(186, 184, 214, 150, n_mnb_RED, 6), badge(226, 158, '1'),
            line(270, 222, 270, 238, n_mnb_RED, 6), badge(270, 196, '2'),
            line(310, 300, 340, 274, n_mnb_RED, 6), badge(326, 258, '3')]
# visual fields column (as the patient sees: left = left)
n_mnb_b += [txt(610, 44, 'Gesichtsfeld', 'middle', 15, True), txt(570, 70, 'linkes', 'middle', 14), txt(570, 86, 'Auge', 'middle', 14), txt(650, 70, 'rechtes', 'middle', 14), txt(650, 86, 'Auge', 'middle', 14),
            line(480, 30, 480, 520, '#dee2e6', 1.5)]
for n_mnb_y, n_mnb_n, n_mnb_l, n_mnb_r, n_mnb_t in ((122, '1', 'all', '', 'linkes Auge blind'), (242, '2', 'left', 'right', 'beide außen'),
                                                   (362, '3', 'left', 'left', 'beide links')):
    n_mnb_b += [badge(512, n_mnb_y, n_mnb_n), n_mnb_field(570, n_mnb_y, n_mnb_l), n_mnb_field(650, n_mnb_y, n_mnb_r),
                txt(610, n_mnb_y + 50, n_mnb_t, 'middle', 14, True, '#495057')]
n_mnb_b += [rect(554, 452, 14, 14, '#212529', INK, 1, 2), txt(574, 464, '= Ausfall', 'start', 14, True),
            txt(600, 492, 'Felder so, wie der', 'middle', 14, False, '#495057'), txt(600, 509, 'Patient sie sieht', 'middle', 14, False, '#495057')]
save('n-sehbahn-laesionen', 720, 560, n_mnb_b)

# n-bewegungsbahn-kreuzung: back view; left motor cortex -> crossing in the lowest brainstem -> right half of the cord -> right muscles
n_mnb_b = [txt(540, 30, 'Ansicht von hinten', 'end', 14, False, '#495057'),
           f'<ellipse cx="280" cy="140" rx="210" ry="96" fill="#fff0f6" stroke="{INK}" stroke-width="3"/>',
           line(280, 46, 280, 234, INK, 2),
           txt(170, 198, 'linke', 'middle', 14, True), txt(170, 215, 'Hirnhälfte', 'middle', 14, True),
           txt(380, 196, 'rechte', 'middle', 14, True), txt(380, 213, 'Hirnhälfte', 'middle', 14, True),
           f'<path d="M248 228 V330 Q248 346 256 352 H304 Q312 346 312 330 V228" fill="#fff0f6" stroke="{INK}" stroke-width="3"/>',
           rect(256, 352, 48, 260, '#fff9db', INK, 3, 14), line(280, 236, 280, 606, '#adb5bd', 1.5, '5 5'),
           txt(236, 290, 'Hirnstamm', 'end', 14, True), txt(244, 480, 'Rückenmark', 'end', 14, True),
           txt(20, 622, 'links', 'start', 14, True, '#495057'), txt(540, 622, 'rechts', 'end', 14, True, '#495057'),
           # motor pathway
           f'<path d="M160 78 Q220 150 266 236 V318 L294 346 V540 H370" fill="none" stroke="{n_mnb_RED}" stroke-width="5" stroke-linejoin="round"/>',
           n_mnb_arr(366, 540, 400, 540, n_mnb_RED, 5, 13), rect(404, 518, 140, 44, '#ffe3e3', INK, 2, 10), txt(474, 546, 'Muskeln rechts', 'middle', 14, True),
           ring(160, 78, 7, n_mnb_RED, 2, n_mnb_RED), txt(100, 40, 'Bewegungsrinde', 'middle', 14, True), line(120, 46, 155, 72, INK, 1.4),
           txt(324, 334, 'Kreuzung', 'start', 14, True, '#c92a2a'), line(296, 330, 320, 330, '#c92a2a', 1.4),
           # lesions
           n_mnb_zigh(222, 150, 34), badge(191, 150, '1'),
           txt(175, 134, 'Folge:', 'end', 14, True, '#c92a2a'), txt(175, 151, 'rechte Seite', 'end', 14, True, '#c92a2a'),
           txt(175, 168, 'gelähmt', 'end', 14, True, '#c92a2a'),
           n_mnb_zigh(294, 440, 30), badge(330, 440, '2'),
           txt(350, 436, 'Folge: rechte Seite', 'start', 14, True, '#c92a2a'), txt(350, 454, 'unterhalb gelähmt', 'start', 14, True, '#c92a2a')]
save('n-bewegungsbahn-kreuzung', 560, 640, n_mnb_b)

# n-kollaterale-endarterie: left, collateral joining artery 1 behind its occlusion (flow 2 -> 1, tissue red);
# right, end artery: occluded middle branch, its wedge (tip towards the artery) grey
n_mnb_AR, n_mnb_DR, n_mnb_TI = '#e03131', '#862e2e', '#ffc9c9'
n_mnb_b = [txt(190, 30, 'Kollaterale', 'middle', 16, True), txt(570, 30, 'Endarterie', 'middle', 16, True), line(380, 16, 380, 344, '#dee2e6', 1.5),
           rect(50, 244, 290, 92, n_mnb_TI, '#c92a2a', 2, 14), txt(195, 318, 'Gewebe durchblutet', 'middle', 14, True, '#c92a2a'),
           txt(130, 56, 'Arterie 1', 'middle', 14, True), txt(260, 56, 'Arterie 2', 'middle', 14, True),
           line(130, 66, 130, 270, n_mnb_AR, 12), line(260, 66, 260, 270, n_mnb_AR, 12), line(130, 176, 260, 176, n_mnb_AR, 8),
           rect(112, 104, 36, 12, '#212529', '#212529', 0, 2), txt(104, 115, 'Verschluss', 'end', 14, True),
           txt(195, 166, 'Kollaterale', 'middle', 14, True),
           n_mnb_arr(278, 80, 278, 120, n_mnb_DR, 2.5), n_mnb_arr(230, 194, 170, 194, n_mnb_DR, 2.5),
           n_mnb_arr(112, 196, 112, 236, n_mnb_DR, 2.5), n_mnb_arr(278, 196, 278, 236, n_mnb_DR, 2.5)]
n_mnb_ox, n_mnb_oy = 570, 110
for n_mnb_k, (n_mnb_a0, n_mnb_a1) in enumerate(((50, 76), (78, 102), (104, 130))):
    n_mnb_p = lambda a, r: (n_mnb_ox + r * math.cos(math.radians(a)), n_mnb_oy + r * math.sin(math.radians(a)))
    (n_mnb_x1, n_mnb_y1), (n_mnb_x2, n_mnb_y2), (n_mnb_x3, n_mnb_y3), (n_mnb_x4, n_mnb_y4) = n_mnb_p(n_mnb_a0, 40), n_mnb_p(n_mnb_a0, 225), n_mnb_p(n_mnb_a1, 225), n_mnb_p(n_mnb_a1, 40)
    n_mnb_dead = n_mnb_k == 1
    n_mnb_b.append(f'<path d="M{n_mnb_x1:.1f} {n_mnb_y1:.1f} L{n_mnb_x2:.1f} {n_mnb_y2:.1f} A225 225 0 0 1 {n_mnb_x3:.1f} {n_mnb_y3:.1f} L{n_mnb_x4:.1f} {n_mnb_y4:.1f} A40 40 0 0 0 {n_mnb_x1:.1f} {n_mnb_y1:.1f} Z" '
                   f'fill="{"#ced4da" if n_mnb_dead else n_mnb_TI}" stroke="{"#868e96" if n_mnb_dead else "#c92a2a"}" stroke-width="2"/>')
    n_mnb_am = (n_mnb_a0 + n_mnb_a1) / 2; n_mnb_ex, n_mnb_ey = n_mnb_p(n_mnb_am, 150)
    n_mnb_b.append(f'<path d="M{n_mnb_ox} {n_mnb_oy} L{n_mnb_ex:.1f} {n_mnb_ey:.1f}" stroke="{"#adb5bd" if n_mnb_dead else n_mnb_AR}" stroke-width="6" stroke-linecap="round"/>')
n_mnb_b += [line(n_mnb_ox, 46, n_mnb_ox, n_mnb_oy, n_mnb_AR, 12), txt(n_mnb_ox + 14, 58, 'Arterie', 'start', 14, True),
            line(n_mnb_ox, n_mnb_oy, n_mnb_ox, 150, n_mnb_AR, 6), rect(n_mnb_ox - 16, 150, 32, 11, '#212529', '#212529', 0, 2), txt(n_mnb_ox - 30, 126, 'Verschluss', 'end', 14, True), line(n_mnb_ox - 28, 128, n_mnb_ox - 14, 150, INK, 1.4),
            f'<text x="{n_mnb_ox}" y="290" text-anchor="middle" font-size="15" font-weight="800" fill="#495057" stroke="#ced4da" stroke-width="4" paint-order="stroke">Infarkt</text>',
            line(n_mnb_ox + 170 * math.cos(math.radians(77)), n_mnb_oy + 170 * math.sin(math.radians(77)), 694, 204, INK, 1.4),
            txt(706, 178, 'keine', 'middle', 14, True), txt(706, 195, 'Verbindung', 'middle', 14, True)]
save('n-kollaterale-endarterie', 760, 360, n_mnb_b)

# mn, hga
# ---- Hintergrund (h-*), group hga: HG6, HG7, HG8, HG1 ----
h_hga_BLU, h_hga_RED, h_hga_GRY, h_hga_YEL, h_hga_ORA, h_hga_GRN = '#1c7ed6', '#e03131', '#868e96', '#f59f00', '#f76707', '#2f9e44'
h_hga_CNS, h_hga_PNS = '#74c0fc', '#fab005'
def h_hga_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Straight arrow in any colour, its tip at (x2, y2)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def h_hga_head(x, y, ang_deg, col=INK, head=11, spread=.38):
    """Arrowhead alone, tip at (x, y), pointing in direction ang_deg (0 = right, 90 = down)."""
    a = math.radians(ang_deg)
    p = [(x, y), (x - head*math.cos(a - spread), y - head*math.sin(a - spread)), (x - head*math.cos(a + spread), y - head*math.sin(a + spread))]
    return f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in p)}" fill="{col}"/>'
def h_hga_path(d, col, w, fill='none', dash='', cap='round'):
    return (f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def h_hga_t(x, y, text, anchor='start', size=14, bold=False, fill=INK):
    """Text with a white halo, readable on top of lines."""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" stroke="#ffffff" stroke-width="4" paint-order="stroke"'
            + (' font-weight="800"' if bold else '') + f'>{text}</text>')
def h_hga_lab(px, py, tx, ty, text, anchor='start', col=INK, bold=True, size=14):
    """Label at (tx, ty) with a pointer line to (px, py), text in any colour."""
    ex = tx - 5 if anchor == 'start' else tx + 5 if anchor == 'end' else tx
    ey = ty - 5 if anchor != 'middle' else (ty - 16 if py < ty else ty + 5)
    return (line(px, py, ex, ey, INK, 1.3) + f'<circle cx="{px}" cy="{py}" r="3" fill="{INK}"/>' + h_hga_t(tx, ty, text, anchor, size, bold, col))
def h_hga_butterfly(cx, cy, s, fill='#868e96'):
    """Grey matter of the spinal cord in cross-section, back (dorsal) side up: narrow rear horns, broad front horns."""
    half = [(0, -7), (6, -9), (12, -26), (17, -44), (24, -47), (25, -38), (20, -18), (30, -4), (40, 12), (39, 30), (28, 39), (14, 33), (7, 14), (0, 11)]
    pts = half + [(-x, y) for x, y in reversed(half)]
    return f'<polygon points="{" ".join(f"{cx + x*s:.1f},{cy + y*s:.1f}" for x, y in pts)}" fill="{fill}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
def h_hga_cord(cx, cy, s, white='#d0ebff', grey='#868e96'):
    """Spinal cord cross-section: white matter oval with the grey butterfly and the central canal."""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{64*s}" ry="{54*s}" fill="{white}" stroke="{INK}" stroke-width="2.5"/>'
            + h_hga_butterfly(cx, cy, s, grey) + ring(cx, cy + 2*s, 2.5*s, INK, 1, '#ffffff'))

# h-nervensystem-gliederung: body with CNS (blue) and PNS nerves (yellow); spinal cord cross-section with dorsal root in, ventral root out
h_hga_b = []
h_hga_limbs = [(150, 120, 150, 240, 92), (108, 118, 78, 246, 26), (192, 118, 222, 246, 26), (130, 236, 122, 396, 34), (170, 236, 178, 396, 34)]
for h_hga_x1, h_hga_y1, h_hga_x2, h_hga_y2, h_hga_w in h_hga_limbs:   # grey outline first, fill on top, so the parts merge
    h_hga_b.append(line(h_hga_x1, h_hga_y1, h_hga_x2, h_hga_y2, '#adb5bd', h_hga_w + 5).replace('/>', ' stroke-linecap="round"/>'))
h_hga_b.append(ring(150, 68, 36, '#adb5bd', 5, '#f1f3f5'))
for h_hga_x1, h_hga_y1, h_hga_x2, h_hga_y2, h_hga_w in h_hga_limbs:
    h_hga_b.append(line(h_hga_x1, h_hga_y1, h_hga_x2, h_hga_y2, '#f1f3f5', h_hga_w).replace('/>', ' stroke-linecap="round"/>'))
h_hga_b += [line(150, 100, 150, 112, '#f1f3f5', 26), ring(150, 68, 33.5, 'none', 0, '#f1f3f5')]
# nerves (yellow) from the cord to arms and legs
h_hga_b += [h_hga_path('M150 128 L112 124 L80 236', h_hga_PNS, 4), h_hga_path('M150 128 L188 124 L220 236', h_hga_PNS, 4),
            h_hga_path('M150 222 L128 244 L122 384', h_hga_PNS, 4), h_hga_path('M150 222 L172 244 L178 384', h_hga_PNS, 4),
            h_hga_path('M150 160 L124 170 M150 160 L176 170 M150 192 L124 202 M150 192 L176 202', h_hga_PNS, 3)]
# CNS (blue): brain and spinal cord down to about the waist
h_hga_b += [f'<ellipse cx="150" cy="62" rx="25" ry="20" fill="{h_hga_CNS}" stroke="#1864ab" stroke-width="2"/>',
            line(150, 80, 150, 226, '#1864ab', 9).replace('/>', ' stroke-linecap="round"/>'), line(150, 80, 150, 226, h_hga_CNS, 5).replace('/>', ' stroke-linecap="round"/>'),
            h_hga_lab(170, 56, 214, 40, 'ZNS: Gehirn + Rückenmark', 'start', '#1864ab'), h_hga_lab(179, 330, 214, 340, 'PNS: Nerven', 'start', '#e67700')]
# cross-section of the spinal cord, back side up; roots of one side drawn, arrowheads on the roots show the direction
h_hga_cx, h_hga_cy = 350, 232
h_hga_b += [rect(146, 170, 8, 10, 'none', INK, 1.5, 1), line(156, 175, h_hga_cx - 74, h_hga_cy, '#adb5bd', 1.5, '5 4')]
h_hga_b += [h_hga_path(f'M{h_hga_cx + 18} {h_hga_cy - 44} C{h_hga_cx + 44} {h_hga_cy - 72}, {h_hga_cx + 80} {h_hga_cy - 72}, {h_hga_cx + 100} {h_hga_cy - 58} C{h_hga_cx + 122} {h_hga_cy - 40}, {h_hga_cx + 134} {h_hga_cy - 6}, {h_hga_cx + 142} {h_hga_cy + 4}', h_hga_PNS, 6),
            h_hga_path(f'M{h_hga_cx + 28} {h_hga_cy + 34} C{h_hga_cx + 56} {h_hga_cy + 58}, {h_hga_cx + 110} {h_hga_cy + 46}, {h_hga_cx + 142} {h_hga_cy + 4}', h_hga_PNS, 6),
            line(h_hga_cx + 142, h_hga_cy + 4, 620, h_hga_cy + 4, h_hga_PNS, 8),
            f'<ellipse cx="{h_hga_cx + 98}" cy="{h_hga_cy - 60}" rx="16" ry="10" transform="rotate(25 {h_hga_cx + 98} {h_hga_cy - 60})" fill="#ffe066" stroke="{INK}" stroke-width="1.8"/>',
            h_hga_head(h_hga_cx + 48, h_hga_cy - 64, 170, h_hga_BLU, 24, .3), h_hga_head(h_hga_cx + 116, h_hga_cy + 32, -35, h_hga_RED, 24, .3),
            h_hga_cord(h_hga_cx, h_hga_cy, 1.15),
            h_hga_t(h_hga_cx, h_hga_cy + 9, 'grau', 'middle', 13, True), h_hga_lab(h_hga_cx - 58, h_hga_cy + 22, h_hga_cx - 88, h_hga_cy + 58, 'weiß', 'end', INK, True, 13),
            txt(h_hga_cx - 34, h_hga_cy - 74, 'hinten (Rücken)', 'middle', 13, False, '#495057'), txt(h_hga_cx - 34, h_hga_cy + 84, 'vorn (Bauch)', 'middle', 13, False, '#495057')]
h_hga_b += [h_hga_lab(h_hga_cx + 112, h_hga_cy - 62, h_hga_cx + 132, h_hga_cy - 66, 'Spinalganglion', 'start', INK, False),
            h_hga_t(h_hga_cx + 40, h_hga_cy - 112, 'Hinterwurzel', 'start', 14, True),
            h_hga_t(h_hga_cx + 40, h_hga_cy - 94, 'Meldungen (afferent) hinein', 'start', 14, True, h_hga_BLU),
            h_hga_t(h_hga_cx + 48, h_hga_cy + 96, 'Vorderwurzel', 'start', 14, True),
            h_hga_t(h_hga_cx + 48, h_hga_cy + 114, 'Befehle (efferent) hinaus', 'start', 14, True, h_hga_RED),
            h_hga_t(560, h_hga_cy + 28, 'Spinalnerv', 'middle', 14, True), h_hga_t(560, h_hga_cy + 46, '(gemischt)', 'middle', 13, False)]
save('h-nervensystem-gliederung', 640, 420, h_hga_b)

# h-rueckenmark-reflexbogen: cross-section (back up); muscle spindle -> dorsal root (ganglion) -> one synapse on the motoneuron
# in the front horn -> ventral root -> same muscle; side branch over an inhibitory interneuron to the antagonist's motoneuron
h_hga_cx, h_hga_cy, h_hga_s = 168, 210, 1.9
def h_hga_P(x, y): return (h_hga_cx + x * h_hga_s, h_hga_cy + y * h_hga_s)
def h_hga_D(*pts):
    """Path through local cord coordinates (or absolute ones given as ('a', x, y))."""
    out = []
    for k, p in enumerate(pts):
        x, y = (p[1], p[2]) if p[0] == 'a' else h_hga_P(*p)
        out.append(f'{"M" if k == 0 else "L"}{x:.1f} {y:.1f}')
    return ' '.join(out)
h_hga_b = [h_hga_cord(h_hga_cx, h_hga_cy, h_hga_s, '#e7f5ff', '#ced4da')]
# muscles and leg (right side)
h_hga_b += [h_hga_path('M556 206 L534 356', '#dee2e6', 24), h_hga_path('M556 206 L534 356', '#f1f3f5', 19),
            ring(556, 196, 17, '#adb5bd', 2, '#f1f3f5'),
            f'<ellipse cx="452" cy="176" rx="104" ry="27" fill="#e599a8" stroke="#a61e4d" stroke-width="2.5"/>',
            f'<ellipse cx="462" cy="234" rx="86" ry="15" fill="#e9ecef" stroke="#868e96" stroke-width="2"/>',
            h_hga_path('M548 170 Q578 178 574 204 L566 236', '#fff9db', 6), h_hga_path('M548 170 Q578 178 574 204 L566 236', '#868e96', 1.2),
            f'<g transform="rotate(-35 598 236)"><rect x="590" y="226" width="34" height="20" rx="6" fill="#f08c00" stroke="{INK}" stroke-width="1.8"/><line x1="607" y1="246" x2="607" y2="292" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>']
h_hga_b.append(f'<ellipse cx="470" cy="174" rx="24" ry="8" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
               + ''.join(line(458 + 6*k, 167, 458 + 6*k, 181, INK, 1.2) for k in range(5)))
# afferent (blue): spindle -> ganglion -> dorsal horn -> straight down to the motoneuron
h_hga_gx, h_hga_gy = 318, 104
h_hga_b += [h_hga_path(f'M446 172 C400 166, 372 128, {h_hga_gx} {h_hga_gy} C290 92, 262 100, {h_hga_P(40, -42)[0]:.0f} {h_hga_P(40, -42)[1]:.0f} '
                       + h_hga_D((24, -40), (20, -18), (20, 6), (24, 12))[h_hga_D((24, -40), (20, -18), (20, 6), (24, 12)).index('M') + 1:].join(['L', '']), h_hga_BLU, 4),
            f'<ellipse cx="{h_hga_gx}" cy="{h_hga_gy}" rx="17" ry="11" transform="rotate(15 {h_hga_gx} {h_hga_gy})" fill="#a5d8ff" stroke="{INK}" stroke-width="1.8"/>',
            ring(h_hga_gx + 2, h_hga_gy, 4, INK, 1.2, h_hga_BLU)]
# inhibitory side branch: blue -> interneuron (black) -> minus on the antagonist motoneuron (grey) -> antagonist
h_hga_b += [h_hga_path(h_hga_D((20, -2), (12, 18), (13, 25)), h_hga_BLU, 2.5),
            h_hga_path(h_hga_D((13, 25), (26, 34)), INK, 2.5),
            h_hga_path(h_hga_D((30, 34), (50, 42)) + ' C300 352, 350 330, 378 242', '#868e96', 3),
            ring(*h_hga_P(13, 25), 4.5, INK, 1, INK), ring(*h_hga_P(31, 35), 6, INK, 1.5, '#adb5bd'),
            h_hga_t(h_hga_P(22, 37)[0] - 4, h_hga_P(22, 37)[1] + 22, '−', 'middle', 26, True, INK)]
# efferent (red): motoneuron -> ventral root -> same muscle
h_hga_b += [h_hga_path(h_hga_D((27, 16), (46, 30)) + ' C296 318, 330 300, 352 194', h_hga_RED, 4),
            ring(*h_hga_P(26, 15), 8.5, INK, 1.8, h_hga_RED),
            f'<polygon points="{" ".join(f"{h_hga_P(22, 9)[0] + 7*math.cos(math.radians(a)):.1f},{h_hga_P(22, 9)[1] + 7*math.sin(math.radians(a)):.1f}" for a in range(-90, 270, 36))}" fill="#ffd43b" stroke="{INK}" stroke-width="1"/>']
# brain arrow (dashed, optional for the reflex)
h_hga_b += [h_hga_path(h_hga_D((2, -30), ('a', h_hga_cx + 4, 54)), '#868e96', 2, dash='6 5'), h_hga_head(h_hga_cx + 4, 44, -90, '#868e96', 12),
            h_hga_t(h_hga_cx + 14, 40, 'Info ans Gehirn', 'start', 13, True, '#495057'), h_hga_t(h_hga_cx + 14, 57, '(nicht nötig für den Reflex)', 'start', 13, False, '#495057')]
# labels
h_hga_b += [h_hga_lab(*h_hga_P(-22, -38), 112, 104, 'Hinterhorn', 'end', INK, True),
            h_hga_lab(*h_hga_P(-34, 24), 102, 352, 'Vorderhorn', 'end', INK, True),
            h_hga_lab(*h_hga_P(-54, -14), 92, 70, 'weiße Substanz (Bahnen)', 'middle', INK, False, 13),
            h_hga_lab(h_hga_gx + 6, h_hga_gy - 10, h_hga_gx + 20, 78, 'Spinalganglion', 'start', INK, False),
            h_hga_t(392, 122, '1 Meldung: Dehnung', 'start', 14, True, h_hga_BLU),
            h_hga_lab(476, 168, 488, 140, 'Muskelspindel', 'start', INK, False),
            h_hga_t(452, 207, 'Strecker', 'middle', 13, True, '#a61e4d'),
            h_hga_lab(h_hga_P(22, 9)[0] + 5, h_hga_P(22, 9)[1] - 3, 278, 178, '1 Synapse', 'start', INK, False),
            h_hga_lab(*h_hga_P(30, 17), 278, 232, 'Motoneuron', 'start', INK, True),
            h_hga_t(262, 356, '2 Befehl: zusammenziehen', 'start', 14, True, h_hga_RED),
            h_hga_t(462, 272, 'Gegenspieler gehemmt', 'middle', 13, True, '#495057'),
            h_hga_lab(*h_hga_P(13, 25), 150, 386, 'Hemmzelle', 'start', INK, False),
            h_hga_t(636, 392, 'Schlag auf die Sehne', 'end', 13, True)]
save('h-rueckenmark-reflexbogen', 640, 400, h_hga_b)

# h-sympathikus-parasympathikus: origins (T1-L2 vs brainstem + S2-S4), ganglia (chain near the spine vs next to the organ),
# opposite effects on five organs, transmitters in the legend
h_hga_SY, h_hga_PA, h_hga_SYd, h_hga_PAd = '#f76707', '#2f9e44', '#d9480f', '#2b8a3e'
h_hga_rows = [(104, 'Auge (Pupille)', 'weit', 'eng'), (176, 'Herz', 'schneller', 'langsamer'), (248, 'Bronchien', 'weit', 'eng'),
              (320, 'Magen-Darm', 'gebremst', 'aktiv'), (392, 'Blase', 'halten', 'entleeren')]
h_hga_ox = 380
def h_hga_organ(k, x, y):
    """Small organ icon centred on (x, y)."""
    if k == 0:
        return f'<ellipse cx="{x}" cy="{y}" rx="19" ry="11" fill="#fff" stroke="{INK}" stroke-width="2"/>' + ring(x, y, 7, INK, 1, '#74c0fc') + ring(x, y, 3, 'none', 0, INK)
    if k == 1:
        return f'<path d="M{x} {y+14} C{x-22} {y}, {x-18} {y-16}, {x-8} {y-14} C{x-3} {y-13}, {x} {y-9}, {x} {y-7} C{x} {y-9}, {x+3} {y-13}, {x+8} {y-14} C{x+18} {y-16}, {x+22} {y}, {x} {y+14} Z" fill="#ff8787" stroke="{INK}" stroke-width="2"/>'
    if k == 2:
        return h_hga_path(f'M{x} {y-16} V{y-2} M{x} {y-2} L{x-12} {y+12} M{x} {y-2} L{x+12} {y+12} M{x-7} {y+6} L{x-3} {y+14} M{x+7} {y+6} L{x+3} {y+14}', '#4dabf7', 5)
    if k == 3:
        return h_hga_path(f'M{x-18} {y-8} q6 -8 12 0 t12 0 t12 0 M{x-18} {y+6} q6 8 12 0 t12 0 t12 0 M{x+18} {y-8} q6 7 0 14', '#e599a8', 6) 
    return f'<path d="M{x-14} {y-8} Q{x} {y-18} {x+14} {y-8} Q{x+18} {y+8} {x+4} {y+14} L{x-4} {y+14} Q{x-18} {y+8} {x-14} {y-8} Z" fill="#ffe066" stroke="{INK}" stroke-width="2"/>'
def h_hga_tag(x, y, text, col, fill):
    w = 9 * len(text) + 16
    return rect(x - w/2, y - 15, w, 22, fill, col, 1.5, 8) + txt(x, y + 1, text, 'middle', 13, True, col)
h_hga_b = []
# green routes (parasympathetic): brainstem -> eye (cranial nerve), brainstem -> vagus -> heart, bronchi, gut; sacral -> bladder
h_hga_b += [h_hga_path('M150 42 V26 H596 V320', h_hga_PA, 3.5, cap='butt'), h_hga_path('M164 66 H560 V104 H428', h_hga_PA, 3.5, cap='butt'),
            h_hga_path('M150 420 V446 H596 V392 H428', h_hga_PA, 3.5, cap='butt')]
for h_hga_y, *_ in h_hga_rows[1:4]:
    h_hga_b.append(line(596, h_hga_y, 428, h_hga_y, h_hga_PA, 3.5))
for h_hga_y, *_ in h_hga_rows:
    h_hga_b += [line(428, h_hga_y, h_hga_ox + 20, h_hga_y, h_hga_PA, 2), ring(428, h_hga_y, 6, h_hga_PAd, 1.5, h_hga_PA)]
h_hga_b += [h_hga_t(380, 21, 'Vagus (Hirnnerv X)', 'middle', 13, True, h_hga_PAd), h_hga_t(470, 61, 'Hirnnerv III', 'middle', 13, True, h_hga_PAd),
            h_hga_t(470, 441, 'Beckennerven', 'middle', 13, True, h_hga_PAd)]
# orange (sympathetic): T1-L2 -> chain (Grenzstrang) -> long fibres to the organs; one fibre straight to the adrenal medulla
for h_hga_y in (160, 190, 220, 250, 280):
    h_hga_b.append(line(150, h_hga_y, 200, h_hga_y, h_hga_SY, 2.5))
h_hga_b.append(line(200, h_hga_rows[0][0], 200, h_hga_rows[-1][0], h_hga_SY, 2.5))
for h_hga_y, *_ in h_hga_rows:
    h_hga_b += [line(200, h_hga_y, h_hga_ox - 22, h_hga_y, h_hga_SY, 3)]
h_hga_b.append(dots([(200, y) for y in range(104, 393, 24)], 6, h_hga_SY))
h_hga_b += [h_hga_path('M150 272 Q130 286 118 300', h_hga_SY, 2.5), rect(4, 300, 124, 58, '#fff4e6', h_hga_SY, 1.8, 8),
            txt(66, 318, 'Nebennieren-', 'middle', 13, True, h_hga_SYd), txt(66, 334, 'mark → Adrenalin', 'middle', 13, False, h_hga_SYd), txt(66, 350, 'ins Blut', 'middle', 13, False, h_hga_SYd)]
# brain stem and spinal cord (blue), region labels
h_hga_b += [f'<path d="M136 46 Q136 34 150 34 Q164 34 164 46 L162 122 L157 132 L157 420 Q150 428 143 420 L143 132 L138 122 Z" fill="{h_hga_CNS}" stroke="#1864ab" stroke-width="2"/>',
            txt(128, 84, 'Hirnstamm', 'end', 13, True, '#1864ab'),
            line(134, 152, 134, 288, h_hga_SY, 4), txt(126, 206, 'Brust + Lende', 'end', 13, True, h_hga_SYd), txt(126, 222, '(T1–L2)', 'end', 13, True, h_hga_SYd),
            line(134, 380, 134, 418, h_hga_PA, 4), txt(126, 396, 'Kreuzbein', 'end', 13, True, h_hga_PAd), txt(126, 412, '(S2–S4)', 'end', 13, True, h_hga_PAd),
            h_hga_t(208, 437, 'Grenzstrang (Ganglien)', 'start', 13, False, h_hga_SYd)]
for h_hga_k, (h_hga_y, h_hga_n, h_hga_s1, h_hga_p1) in enumerate(h_hga_rows):
    h_hga_b += [h_hga_organ(h_hga_k, h_hga_ox, h_hga_y), txt(h_hga_ox, h_hga_y + 34, h_hga_n, 'middle', 13, True),
                h_hga_tag(290, h_hga_y - 14, h_hga_s1, h_hga_SYd, '#fff4e6'), h_hga_tag(490, h_hga_y - 14, h_hga_p1, h_hga_PAd, '#ebfbee')]
h_hga_b += [line(24, 480, 64, 480, h_hga_SY, 4), txt(74, 485, 'Sympathikus: im Ganglion ACh, am Organ Noradrenalin', 'start', 14, False),
            line(24, 504, 64, 504, h_hga_PA, 4), txt(74, 509, 'Parasympathikus: im Ganglion ACh, am Organ ACh', 'start', 14, False)]
save('h-sympathikus-parasympathikus', 640, 520, h_hga_b)

# h-atemwege-alveole: airway tree trachea -> main bronchi -> bronchi -> bronchioles -> alveoli (dead space = the tubes);
# zoom on one alveolus with capillary, thin wall and surfactant
h_hga_b = []
def h_hga_tube(x1, y1, x2, y2, w, col='#495057', fill='#fff5f5'):
    return line(x1, y1, x2, y2, col, w + 4).replace('/>', ' stroke-linecap="round"/>') + line(x1, y1, x2, y2, fill, w).replace('/>', ' stroke-linecap="round"/>')
h_hga_tx = 216
h_hga_br = [((h_hga_tx, 128), (h_hga_tx - 64, 182), 15), ((h_hga_tx, 128), (h_hga_tx + 64, 182), 15)]
h_hga_lv2, h_hga_lv3 = [], []
for (h_hga_a, h_hga_e, h_hga_u) in h_hga_br:
    for h_hga_dx in (-30, 30):
        h_hga_lv2.append((h_hga_e, (h_hga_e[0] + h_hga_dx, h_hga_e[1] + 56), 10))
for (h_hga_a, h_hga_e, h_hga_u) in h_hga_lv2:
    for h_hga_dx in (-12, 12):
        h_hga_lv3.append((h_hga_e, (h_hga_e[0] + h_hga_dx, h_hga_e[1] + 50), 4))
for h_hga_a, h_hga_e, h_hga_w in h_hga_br + h_hga_lv2 + h_hga_lv3:
    h_hga_b.append(h_hga_tube(*h_hga_a, *h_hga_e, h_hga_w))
h_hga_b.append(h_hga_tube(h_hga_tx, 30, h_hga_tx, 130, 22))
h_hga_b.append(''.join(line(h_hga_tx - 12, y, h_hga_tx + 12, y, '#868e96', 3) for y in range(38, 124, 10)))   # cartilage rings
def h_hga_rings(a, e, w, ts, sw):
    """Short cartilage rings across the tube from a to e (inner width w) at the fractions ts of its length."""
    dx, dy = e[0] - a[0], e[1] - a[1]
    n = math.hypot(dx, dy); nx, ny, h = -dy / n, dx / n, w / 2 - 0.5
    return ''.join(line(a[0] + t*dx - nx*h, a[1] + t*dy - ny*h, a[0] + t*dx + nx*h, a[1] + t*dy + ny*h, '#868e96', sw) for t in ts)
h_hga_b += [h_hga_rings(h_hga_a, h_hga_e, 15, (0.3, 0.5, 0.7, 0.88), 2.5) for h_hga_a, h_hga_e, h_hga_w in h_hga_br]   # main bronchi
h_hga_b += [h_hga_rings(h_hga_a, h_hga_e, 10, (0.25, 0.55, 0.8), 2) for h_hga_a, h_hga_e, h_hga_w in h_hga_lv2]       # bronchi; none on the bronchioles
for h_hga_u, (h_hga_x, h_hga_y), h_hga_u2 in h_hga_lv3:   # grape-like alveoli at the end of each bronchiole
    h_hga_b.append(''.join(ring(h_hga_x + dx, h_hga_y + dy, 6.5, '#1864ab', 1.6, '#d0ebff') for dx, dy in ((-6, 4), (6, 4), (0, 12), (-7, 15), (7, 15), (0, 1))))
h_hga_b += [line(358, 30, 358, 280, '#adb5bd', 3), line(350, 30, 358, 30, '#adb5bd', 3), line(350, 280, 358, 280, '#adb5bd', 3),
            txt(366, 52, 'Totraum', 'start', 14, True, '#495057'), txt(366, 70, '(ca. 150 ml):', 'start', 13, False, '#495057'),
            txt(366, 88, 'kein Gas-', 'start', 13, False, '#495057'), txt(366, 104, 'austausch', 'start', 13, False, '#495057')]
h_hga_b += [h_hga_lab(h_hga_tx - 13, 60, 150, 52, 'Luftröhre', 'end'), h_hga_lab(h_hga_tx - 36, 152, 140, 118, 'Hauptbronchus', 'end', INK, True, 13),
            h_hga_lab(h_hga_tx - 76, 204, 96, 172, 'Bronchien', 'end', INK, True, 13), h_hga_lab(h_hga_tx - 102, 260, 90, 238, 'Bronchiolen', 'end', INK, True, 13),
            h_hga_lab(h_hga_tx - 108, 302, 130, 352, 'Lungenbläschen', 'middle', INK, True, 13),
            txt(216, 386, 'Knorpel nur in Luftröhre und Bronchien', 'middle', 13, False, '#495057')]
# magnifier from the right-most cluster to the big alveolus
h_hga_mx, h_hga_my = h_hga_lv3[-1][1][0], h_hga_lv3[-1][1][1] + 8
h_hga_b += [ring(h_hga_mx, h_hga_my, 20, '#495057', 2, dash='4 3'), line(h_hga_mx + 14, h_hga_my - 14, 452, 160, '#adb5bd', 1.5, '4 3'),
            line(h_hga_mx + 14, h_hga_my + 14, 470, 286, '#adb5bd', 1.5, '4 3')]
h_hga_ax, h_hga_ay = 540, 222
h_hga_b += [f'<path d="M{h_hga_ax - 74} {h_hga_ay + 56} A92 92 0 1 1 {h_hga_ax + 74} {h_hga_ay + 56}" fill="none" stroke="#e03131" stroke-width="14" stroke-linecap="round"/>',
            ring(h_hga_ax, h_hga_ay, 80, '#1864ab', 2.5, '#d0ebff'),
            f'<path d="M{h_hga_ax - 56} {h_hga_ay + 50} A75 75 0 1 1 {h_hga_ax + 56} {h_hga_ay + 50}" fill="none" stroke="#ffd43b" stroke-width="5"/>',
            txt(h_hga_ax, h_hga_ay + 6, 'Luft', 'middle', 16, True, '#1864ab'),
            h_hga_lab(h_hga_ax - 80, h_hga_ay + 44, 520, 362, 'Kapillare', 'middle', '#c92a2a', True),
            h_hga_lab(h_hga_ax + 36, h_hga_ay - 64, h_hga_ax + 4, h_hga_ay - 28, 'Surfactant', 'middle', '#e67700', True, 13),
            h_hga_lab(h_hga_ax + 66, h_hga_ay - 46, 632, 70, 'Wand &lt; 1 µm', 'end', INK, True, 13)]
save('h-atemwege-alveole', 640, 400, h_hga_b)

# h-gasaustausch-partialdruck: alveolar air O2 100 / CO2 40 mmHg above, capillary below (in: O2 40 / CO2 46, out: about alveolar values)
h_hga_b = ['<defs><linearGradient id="h_hga_blood" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#7d2a2a"/><stop offset=".55" stop-color="#e03131"/><stop offset="1" stop-color="#ff6b6b"/></linearGradient></defs>',
           rect(30, 30, 580, 100, '#d0ebff', '#1864ab', 2, 14), txt(320, 58, 'Lungenbläschen (Luft)', 'middle', 16, True, '#1864ab'),
           txt(150, 100, 'O₂: 100 mmHg', 'middle', 16, True), txt(500, 100, 'CO₂: 40 mmHg', 'middle', 16, True),
           line(30, 150, 610, 150, INK, 2.5), h_hga_t(604, 145, 'dünne Wand', 'end', 13, False, '#495057'),
           rect(30, 174, 580, 50, 'url(#h_hga_blood)', '#7d2a2a', 2, 25),
           h_hga_arr(70, 199, 170, 199, '#ffffff', 3), h_hga_arr(470, 199, 570, 199, '#ffffff', 3),
           h_hga_arr(270, 92, 270, 206, h_hga_BLU, 9, 22), h_hga_t(286, 170, 'O₂', 'start', 17, True, h_hga_BLU),
           h_hga_arr(360, 206, 360, 92, '#495057', 9, 22), h_hga_t(376, 170, 'CO₂', 'start', 17, True, '#495057'),
           txt(30, 254, 'Blut aus dem Körper:', 'start', 14, True, '#7d2a2a'), txt(30, 274, 'O₂ 40, CO₂ 46 mmHg', 'start', 14, False, '#7d2a2a'),
           txt(610, 254, 'Blut zum Herzen:', 'end', 14, True, '#e03131'), txt(610, 274, 'O₂ ≈ 100, CO₂ ≈ 40 mmHg', 'end', 14, False, '#e03131'),
           txt(320, 332, 'Gase wandern vom höheren zum niedrigeren Partialdruck', 'middle', 14, False, '#495057')]
save('h-gasaustausch-partialdruck', 640, 360, h_hga_b)

# h-verdauungstrakt: front view (the person's right = picture left: liver left, stomach right); bile + pancreatic duct into the
# duodenum, portal vein from stomach and intestines into the liver, hepatic veins on to the heart
def h_hga_gut(d, col, w, edge):
    """Tube drawn as a dark edge with a lighter core."""
    return h_hga_path(d, edge, w + 4) + h_hga_path(d, col, w)
h_hga_PV = '#9c36b5'
h_hga_b = [h_hga_path('M272 88 V102 Q172 106 150 150 V512 H450 V150 Q428 106 328 102 V88', '#ced4da', 2.5, '#f8f9fa'),
           ring(300, 50, 38, '#ced4da', 2.5, '#f8f9fa'), h_hga_path('M288 66 Q300 76 312 66', '#c2255c', 3)]
h_hga_b.append(h_hga_gut('M300 76 L302 120 L318 190', '#fcc2d7', 8, '#a61e4d'))   # oesophagus
# small intestine (behind the colon), duodenum, pancreas, stomach, liver, gallbladder
h_hga_b.append(h_hga_gut('M324 318 C330 344 340 372 356 378 H394 q12 0 12 12 t-12 12 H214 q-12 0 -12 12 t12 12 H394 q12 0 12 12 t-12 12 H196', '#fcc2d7', 9, '#a61e4d'))
h_hga_b.append(h_hga_gut('M190 474 V352 H414 V448 C414 480 330 466 306 486 V508', '#e8b07a', 18, '#8b5a2b'))
h_hga_b.append(h_hga_path('M270 296 C268 314 292 318 302 308 C330 300 370 302 394 290 C398 282 388 278 380 280 C350 288 320 290 300 288 C288 286 272 286 270 296 Z', '#e67700', 1.8, '#fff3bf'))
h_hga_b.append(h_hga_gut('M298 274 C268 272 250 286 252 306 C254 330 290 340 324 318', '#fcc2d7', 12, '#a61e4d'))
h_hga_b.append(h_hga_path('M316 190 C322 160 384 156 390 200 C396 244 372 284 330 284 L300 280 L298 266 L326 264 C344 258 346 226 334 204 Z', '#a61e4d', 2.5, '#f783ac'))
h_hga_b.append(h_hga_path('M170 168 C200 148 290 148 330 170 C318 190 300 206 276 216 C240 230 196 234 172 224 C160 208 160 182 170 168 Z', '#5c2018', 2.5, '#a5503e'))
h_hga_b.append(f'<ellipse cx="230" cy="238" rx="10" ry="16" transform="rotate(-20 230 238)" fill="#8ce99a" stroke="#2b8a3e" stroke-width="2"/>')
# ducts: bile (green) from liver and gallbladder, pancreatic duct (orange), joining at the papilla in the duodenum
h_hga_b += [h_hga_path('M252 218 L256 250 L262 302', '#2b8a3e', 3.5), h_hga_path('M236 250 Q244 256 256 252', '#2b8a3e', 3.5),
            h_hga_path('M384 286 C350 294 310 296 264 303', '#e67700', 3), ring(262, 303, 4, INK, 1.5, '#ffd43b')]
# portal vein (purple) from stomach, small intestine and colon into the liver; hepatic veins (blue) up to the heart
h_hga_b += [h_hga_path('M318 366 L262 214', h_hga_PV, 7), h_hga_path('M364 250 Q320 262 284 272', h_hga_PV, 3),
            h_hga_path('M300 426 Q312 396 318 366', h_hga_PV, 3), h_hga_path('M404 372 Q360 372 318 366', h_hga_PV, 3),
            h_hga_path('M236 166 V112', h_hga_BLU, 6), h_hga_head(236, 104, -90, h_hga_BLU, 16, .45)]
# labels: left side (person's right), right side
h_hga_b += [h_hga_t(226, 118, 'Lebervenen → Hohlvene', 'end', 13, True, '#1864ab'), h_hga_t(226, 134, '→ Herz', 'end', 13, True, '#1864ab'),
            h_hga_lab(184, 196, 140, 196, 'Leber', 'end'),
            h_hga_lab(224, 246, 140, 252, 'Gallenblase', 'end'),
            h_hga_lab(250, 318, 140, 304, 'Zwölffingerdarm', 'end'), txt(140, 322, 'Galle + Pankreas-', 'end', 13, False, '#495057'), txt(140, 338, 'enzyme', 'end', 13, False, '#495057'),
            h_hga_lab(186, 420, 140, 412, 'Dickdarm', 'end'), txt(140, 430, 'Wasser', 'end', 13, False, '#495057'),
            h_hga_t(250, 282, 'Galle', 'end', 13, True, '#2b8a3e'),
            h_hga_lab(312, 64, 360, 60, 'Mund'), txt(360, 78, 'Amylase', 'start', 13, False, '#495057'),
            h_hga_lab(310, 150, 466, 140, 'Speiseröhre'), txt(466, 158, 'nur Transport', 'start', 13, False, '#495057'),
            h_hga_lab(390, 214, 466, 210, 'Magen'), txt(466, 228, 'Säure, Pepsin', 'start', 13, False, '#495057'),
            h_hga_lab(392, 288, 466, 278, 'Bauchspeicheldrüse'), txt(466, 296, 'Pankreassaft', 'start', 13, True, '#e67700'),
            h_hga_lab(308, 340, 466, 328, 'Pfortader', 'start', h_hga_PV), txt(466, 346, 'Blut aus Magen und', 'start', 13, False, '#495057'), txt(466, 362, 'Darm zur Leber', 'start', 13, False, '#495057'),
            h_hga_lab(404, 420, 466, 418, 'Dünndarm'), txt(466, 436, 'Aufnahme', 'start', 13, False, '#495057'),
            h_hga_lab(308, 498, 466, 498, 'Mastdarm')]
save('h-verdauungstrakt', 640, 520, h_hga_b)

# h-darmzotte: one villus with brush border, capillary loop (red up, blue down) and central lymph vessel; sugar and amino acids
# into the capillary -> portal vein, fat as chylomicrons into the lymph vessel -> lymph -> blood at the neck
h_hga_b = []
h_hga_b += [h_hga_path('M40 350 H236 V330', h_hga_RED, 6, cap='butt'), h_hga_path('M294 330 V356 H540', h_hga_PV, 6, cap='butt'),
            h_hga_path('M265 330 V400 H540', '#e67700', 13, cap='butt'), h_hga_path('M265 330 V400 H540', '#fff3bf', 9, cap='butt')]
# brush border: short lines standing on the surface
h_hga_mv = []
for h_hga_y in range(326, 170, -7):
    h_hga_mv += [line(200, h_hga_y, 193, h_hga_y, '#c2255c', 1.6), line(330, h_hga_y, 337, h_hga_y, '#c2255c', 1.6)]
for h_hga_a in range(180, 361, 7):
    h_hga_r = math.radians(h_hga_a)
    h_hga_mv.append(line(265 + 65*math.cos(h_hga_r), 170 + 65*math.sin(h_hga_r), 265 + 72*math.cos(h_hga_r), 170 + 72*math.sin(h_hga_r), '#c2255c', 1.6))
h_hga_b += h_hga_mv
h_hga_b += [h_hga_path('M200 330 V170 A65 65 0 0 1 330 170 V330', '#a61e4d', 2.5, '#ffc9c9'),
            h_hga_path('M214 330 V170 A51 51 0 0 1 316 170 V330', '#e599a8', 1.2, '#fff5f5')]
for h_hga_y in range(310, 170, -26):   # cell borders in the epithelium
    h_hga_b += [line(200, h_hga_y, 214, h_hga_y, '#e599a8', 1.2), line(316, h_hga_y, 330, h_hga_y, '#e599a8', 1.2)]
for h_hga_a in range(200, 345, 24):
    h_hga_r = math.radians(h_hga_a)
    h_hga_b.append(line(265 + 51*math.cos(h_hga_r), 170 + 51*math.sin(h_hga_r), 265 + 65*math.cos(h_hga_r), 170 + 65*math.sin(h_hga_r), '#e599a8', 1.2))
h_hga_b += [line(186, 330, 344, 330, INK, 2),
            h_hga_path('M265 330 V190', '#e67700', 15), h_hga_path('M265 330 V190', '#fff3bf', 11),
            h_hga_path('M236 330 V172 A29 29 0 0 1 265 143', h_hga_RED, 6), h_hga_path('M265 143 A29 29 0 0 1 294 172 V330', h_hga_BLU, 6),
            h_hga_head(236, 236, -90, '#ffffff', 9, .5), h_hga_head(294, 270, 90, '#ffffff', 9, .5)]
# nutrients
h_hga_hex = lambda x, y: f'<polygon points="{" ".join(f"{x + 9*math.cos(math.radians(a)):.1f},{y + 9*math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))}" fill="#b2f2bb" stroke="#2b8a3e" stroke-width="1.6"/>'
h_hga_b += [h_hga_hex(56, 120), h_hga_hex(80, 108), h_hga_hex(80, 132), txt(68, 160, 'Zucker', 'middle', 14, True, '#2b8a3e'),
            dots([(52, 214), (68, 206), (84, 214), (68, 224), (100, 206)], 5.5, '#7048e8'), txt(76, 250, 'Aminosäuren', 'middle', 14, True, '#7048e8'),
            h_hga_arr(104, 124, 230, 196, INK, 2.5), h_hga_arr(112, 216, 230, 232, INK, 2.5),
            dots([(430, 134), (448, 124), (448, 146), (466, 136)], 8, '#ffd43b'), ''.join(ring(x, y, 8, '#e67700', 1.5) for x, y in ((430, 134), (448, 124), (448, 146), (466, 136))),
            txt(448, 176, 'Fett', 'middle', 14, True, '#e67700'), txt(448, 193, '(Chylomikronen)', 'middle', 14, True, '#e67700'),
            h_hga_arr(420, 142, 266, 214, INK, 2.5)]
h_hga_b += [rect(302, 12, 252, 52, '#f8f9fa', '#ced4da', 1.5, 10), txt(428, 33, 'Falten × Zotten × Mikrovilli', 'middle', 13, True),
            txt(428, 53, '= 3 × 10 × 20 ≈ 600-fache Fläche', 'middle', 13, False)]
h_hga_b += [h_hga_lab(337, 250, 356, 262, 'Mikrovilli (Bürstensaum)', 'start', INK, True, 13),
            h_hga_lab(270, 300, 356, 304, 'Lymphgefäß', 'start', '#e67700', True, 13),
            h_hga_lab(236, 290, 150, 296, 'Kapillare', 'end', h_hga_RED, True, 13),
            txt(40, 340, 'Arteriole', 'start', 13, True, h_hga_RED),
            h_hga_t(540, 347, '→ Pfortader → Leber', 'end', 13, True, h_hga_PV), h_hga_t(540, 389, '→ Lymphe → Blut am Hals', 'end', 13, True, '#e67700')]
save('h-darmzotte', 560, 420, h_hga_b)

# h-immunantwort-zeitachse: when each defence line starts (bars) and antibody curves of the first and second contact
# (IgM before IgG in the first response; second response faster, about 5-fold higher, mainly IgG); no absolute units
def h_hga_X(t): return 90 + t * 62
def h_hga_Y(v): return 330 - v * 25
def h_hga_bump(t, t0, tp, A, k=3):
    if t <= t0: return 0.0
    u = (t - t0) / tp
    return A * u**k * math.exp(k * (1 - u))
def h_hga_igm(t): return h_hga_bump(t, 0.6, 0.9, 1.0) + h_hga_bump(t, 5.2, 0.6, 0.45)
def h_hga_igg(t):
    first = h_hga_bump(t, 1.0, 1.6, 1.4) if t < 2.6 else 0.8 + 0.6 * math.exp(-(t - 2.6) / 0.8)
    second = (h_hga_bump(t, 5.15, 0.85, 7.0) if t < 6.0 else 7.0 * math.exp(-(t - 6.0) / 2.5)) if t > 5.15 else 0.0
    return first + second
h_hga_ts = [i / 50 for i in range(0, 401)]
h_hga_b = [rect(h_hga_X(0), 22, h_hga_X(8) - h_hga_X(0), 22, '#dee2e6', '#868e96', 1.5, 6), txt(h_hga_X(0) + 10, 38, 'Barrieren (sofort)', 'start', 13, True),
           rect(h_hga_X(0) + 7, 50, h_hga_X(8) - h_hga_X(0) - 7, 22, '#ffd8a8', '#f76707', 1.5, 6), txt(h_hga_X(0) + 17, 66, 'angeborene Abwehr (Minuten bis Stunden)', 'start', 13, True, '#d9480f'),
           '<defs><linearGradient id="h_hga_adapt" x1="0" x2="1"><stop offset="0" stop-color="#e7f5ff"/><stop offset=".15" stop-color="#a5d8ff"/><stop offset="1" stop-color="#a5d8ff"/></linearGradient></defs>',
           rect(h_hga_X(1), 78, h_hga_X(8) - h_hga_X(1), 22, 'url(#h_hga_adapt)', '#1c7ed6', 1.5, 6), txt(h_hga_X(1) + 30, 94, 'erworbene Abwehr (1. Kontakt: nach 1–2 Wochen)', 'start', 13, True, '#1864ab')]
h_hga_b += [h_hga_arr(h_hga_X(0), 330, h_hga_X(8) + 18, 330, INK, 2.2), h_hga_arr(h_hga_X(0), 330, h_hga_X(0), 116, INK, 2.2)]
for h_hga_w in range(0, 9):
    h_hga_b += [line(h_hga_X(h_hga_w), 330, h_hga_X(h_hga_w), 336, INK, 2), txt(h_hga_X(h_hga_w), 352, str(h_hga_w), 'middle', 13)]
h_hga_b += [txt((h_hga_X(0) + h_hga_X(8)) / 2, 374, 'Zeit (Wochen)', 'middle', 14, True),
            f'<text x="62" y="{h_hga_Y(4.2)}" text-anchor="middle" font-size="14" font-weight="800" transform="rotate(-90 62 {h_hga_Y(4.2)})">Antikörper im Blut</text>',
            line(h_hga_X(5), 120, h_hga_X(5), 330, '#adb5bd', 1.5, '5 4'), h_hga_t(h_hga_X(5) - 6, 132, '2. Kontakt', 'end', 13, True),
            h_hga_t(h_hga_X(0) + 8, 132, '1. Kontakt', 'start', 13, True),
            curve([(h_hga_X(t), h_hga_Y(h_hga_igm(t))) for t in h_hga_ts], '#2f9e44', 3.5),
            curve([(h_hga_X(t), h_hga_Y(h_hga_igg(t))) for t in h_hga_ts], '#7048e8', 3.5),
            h_hga_t(h_hga_X(1.5) - 4, h_hga_Y(1.0) - 8, 'IgM', 'end', 14, True, '#2f9e44'),
            h_hga_t(h_hga_X(2.8), h_hga_Y(1.35) - 10, 'IgG', 'start', 14, True, '#7048e8'),
            h_hga_t(h_hga_X(6) + 30, 274, 'Gedächtniszellen:', 'start', 13, True, '#7048e8'),
            h_hga_t(h_hga_X(6) + 30, 291, 'schneller, stärker', 'start', 13, True, '#7048e8'),
            h_hga_t(h_hga_X(5.5) + 26, h_hga_Y(0.45) - 6, 'IgM', 'start', 13, True, '#2f9e44')]
save('h-immunantwort-zeitachse', 640, 380, h_hga_b)

# mn, hgb
# ---- Hintergrund (h-*), group hgb: HG9, HG10, HG2, HG4 ----
h_hgb_RED, h_hgb_BLU, h_hgb_GRN, h_hgb_ORA, h_hgb_GRY = '#e03131', '#1c7ed6', '#2f9e44', '#f76707', '#868e96'
def h_hgb_arr(x1, y1, x2, y2, col=INK, w=2.5, head=10):
    """Straight arrow in any colour, its tip at (x2, y2)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - head*math.cos(ang - .45), y2 - head*math.sin(ang - .45)), (x2 - head*math.cos(ang + .45), y2 - head*math.sin(ang + .45))]
    return (line(x1, y1, x2 - 0.6*head*math.cos(ang), y2 - 0.6*head*math.sin(ang), col, w)
            + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>')
def h_hgb_head(x, y, ang_deg, col=INK, head=12, spread=.42):
    """Arrowhead alone, tip at (x, y), pointing in direction ang_deg (0 = right, 90 = down)."""
    a = math.radians(ang_deg)
    p = [(x, y), (x - head*math.cos(a - spread), y - head*math.sin(a - spread)), (x - head*math.cos(a + spread), y - head*math.sin(a + spread))]
    return f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in p)}" fill="{col}"/>'
def h_hgb_path(d, col, w, fill='none', dash='', cap='round'):
    return (f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"'
            + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def h_hgb_t(x, y, text, anchor='start', size=14, bold=False, fill=INK):
    """Text with a white halo, readable on top of lines."""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" stroke="#ffffff" stroke-width="4" paint-order="stroke"'
            + (' font-weight="800"' if bold else '') + f'>{text}</text>')
def h_hgb_lab(px, py, tx, ty, text, anchor='start', col=INK, bold=True, size=14):
    """Label at (tx, ty) with a pointer line to (px, py), text in any colour."""
    ex = tx - 5 if anchor == 'start' else tx + 5 if anchor == 'end' else tx
    ey = ty - 5 if anchor != 'middle' else (ty - 16 if py < ty else ty + 5)
    return (line(px, py, ex, ey, INK, 1.3) + f'<circle cx="{px}" cy="{py}" r="3" fill="{INK}"/>' + h_hgb_t(tx, ty, text, anchor, size, bold, col))
def h_hgb_brace(x, y1, y2, col=INK, left=True):
    """Square bracket from y1 to y2 at x, open to the left (left=True: ticks point left) or to the right."""
    d = -8 if left else 8
    return h_hgb_path(f'M{x + d} {y1} H{x} V{y2} H{x + d}', col, 2, cap='butt')

# h-blut-haematokrit: centrifuged tube, red cells 45 % at the bottom, thin white band (under 1 %), plasma 55 % on top
h_hgb_top, h_hgb_bot = 110, 430
h_hgb_H = h_hgb_bot - h_hgb_top
h_hgb_red = h_hgb_bot - 0.45 * h_hgb_H
h_hgb_wbc = h_hgb_red - 4
h_hgb_b = ['<defs><clipPath id="h_hgb_tube"><path d="M172 60 V418 Q172 430 184 430 H216 Q228 430 228 418 V60 Z"/></clipPath></defs>',
           f'<g clip-path="url(#h_hgb_tube)"><rect x="160" y="{h_hgb_top}" width="80" height="{h_hgb_wbc - h_hgb_top}" fill="#ffec99"/>'
           f'<rect x="160" y="{h_hgb_wbc}" width="80" height="4" fill="#f8f9fa"/><rect x="160" y="{h_hgb_red}" width="80" height="{h_hgb_bot - h_hgb_red + 2}" fill="#a61e2d"/></g>',
           line(172, h_hgb_wbc, 228, h_hgb_wbc, '#adb5bd', 1), line(172, h_hgb_red, 228, h_hgb_red, '#adb5bd', 1),
           h_hgb_path('M172 56 V418 Q172 430 184 430 H216 Q228 430 228 418 V56', INK, 3), line(166, 56, 178, 56, INK, 3), line(222, 56, 234, 56, INK, 3),
           h_hgb_path('M150 40 Q200 6 250 40', INK, 2.5), h_hgb_head(254, 44, 50, INK, 12), txt(200, 22, 'zentrifugiert', 'middle', 14, True),
           h_hgb_brace(156, h_hgb_red, h_hgb_bot), txt(140, (h_hgb_red + h_hgb_bot) / 2 - 2, 'Hämatokrit', 'end', 14, True, '#a61e2d'),
           txt(140, (h_hgb_red + h_hgb_bot) / 2 + 16, '≈ 45 %', 'end', 14, True, '#a61e2d'),
           h_hgb_brace(156, h_hgb_top, h_hgb_wbc - 1), txt(140, (h_hgb_top + h_hgb_wbc) / 2 + 5, '≈ 55 %', 'end', 14, True, '#e67700'),
           h_hgb_lab(222, 360, 250, 356, 'rote Blutkörperchen', 'start', '#a61e2d', True), txt(250, 374, '(Erythrozyten)', 'start', 14, False, '#a61e2d'),
           h_hgb_lab(224, h_hgb_wbc + 2, 250, h_hgb_wbc + 4, 'weiße Blutkörperchen', 'start', INK, True, 13), txt(250, h_hgb_wbc + 21, 'und Blutplättchen (unter 1 %)', 'start', 13, False),
           h_hgb_lab(222, 170, 250, 150, 'Plasma:', 'start', '#e67700', True)]
for h_hgb_k, h_hgb_s in enumerate(['Wasser, Eiweiße (Albumin,', 'Gerinnungsfaktoren,', 'Antikörper), Salze,', 'Nährstoffe']):
    h_hgb_b.append(txt(250, 170 + 18 * h_hgb_k, h_hgb_s, 'start', 14, False))
save('h-blut-haematokrit', 480, 480, h_hgb_b)

# h-blutstillung: four steps in vessels with a gap in the lower wall: 1 constriction, 2 platelet plug on exposed collagen,
# 3 cascade (amplifies) to thrombin, fibrinogen -> fibrin mesh with red cells, 4 plasmin dissolves the mesh
h_hgb_panels = [(12, 155, 'Gefäßverengung'), (177, 155, 'Plättchenpfropf'), (342, 200, 'Gerinnung'), (552, 155, 'Auflösung')]
h_hgb_WY1, h_hgb_WY2 = 76, 158     # inner edges of upper and lower wall
def h_hgb_vessel(x0, w, gx, pinch):
    """Longitudinal section of a small vessel, lumen between y 76 and 158, gap in the lower wall at gx; pinch narrows it at the gap."""
    p, x1 = pinch, x0 + w
    up = f'M{x0} 64 H{x1} V{h_hgb_WY1} C{gx + 46} {h_hgb_WY1}, {gx + 30} {h_hgb_WY1 + p}, {gx} {h_hgb_WY1 + p} C{gx - 30} {h_hgb_WY1 + p}, {gx - 46} {h_hgb_WY1}, {x0} {h_hgb_WY1} Z'
    lo_l = f'M{x0} 170 H{gx - 14} V{h_hgb_WY2 - p} C{gx - 34} {h_hgb_WY2 - p}, {gx - 46} {h_hgb_WY2}, {x0} {h_hgb_WY2} Z'
    lo_r = f'M{x1} 170 H{gx + 14} V{h_hgb_WY2 - p} C{gx + 34} {h_hgb_WY2 - p}, {gx + 46} {h_hgb_WY2}, {x1} {h_hgb_WY2} Z'
    return (rect(x0, h_hgb_WY1, w, h_hgb_WY2 - h_hgb_WY1, '#fff0f0', 'none', 0, 0)
            + ''.join(h_hgb_path(d, '#a61e4d', 1.8, '#f3a6b8') for d in (up, lo_l, lo_r)))
def h_hgb_plt(x, y, rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="6.5" ry="3.6" transform="rotate({rot} {x} {y})" fill="#d0bfff" stroke="#5f3dc4" stroke-width="1.2"/>'
def h_hgb_rbc(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#ff6b6b" stroke="#c92a2a" stroke-width="1.2"/>'
h_hgb_b = []
for h_hgb_k, (h_hgb_x0, h_hgb_w, h_hgb_n) in enumerate(h_hgb_panels):
    h_hgb_gx = h_hgb_x0 + h_hgb_w / 2 if h_hgb_k != 2 else h_hgb_x0 + 120
    h_hgb_b += [rect(h_hgb_x0 - 4, 8, h_hgb_w + 8, 378, '#f8f9fa', '#dee2e6', 1.2, 10), badge(h_hgb_x0 + 11, 28, str(h_hgb_k + 1)),
                txt(h_hgb_x0 + 25, 33, h_hgb_n, 'start', 14, True),
                h_hgb_vessel(h_hgb_x0, h_hgb_w, h_hgb_gx, 14 if h_hgb_k == 0 else 0)]
    h_hgb_g = h_hgb_gx
    if h_hgb_k == 0:   # constriction arrows and blood leaking
        h_hgb_b += [h_hgb_arr(h_hgb_g - 50, 52, h_hgb_g - 50, 70, INK, 2, 8), h_hgb_arr(h_hgb_g + 50, 52, h_hgb_g + 50, 70, INK, 2, 8),
                    h_hgb_arr(h_hgb_g - 50, 186, h_hgb_g - 50, 166, INK, 2, 8), h_hgb_arr(h_hgb_g + 50, 186, h_hgb_g + 50, 166, INK, 2, 8),
                    h_hgb_rbc(h_hgb_g, 178), h_hgb_rbc(h_hgb_g - 6, 194)]
    if h_hgb_k >= 1:   # exposed collagen on the cut faces and the bottom of the gap
        h_hgb_b += [rect(h_hgb_g - 17, h_hgb_WY2, 4, 12, '#e9c46a', '#b08900', 1, 1), rect(h_hgb_g + 13, h_hgb_WY2, 4, 12, '#e9c46a', '#b08900', 1, 1)]
    if h_hgb_k in (1, 2):   # platelets on the collagen and on each other (plug in the gap)
        h_hgb_b += [h_hgb_plt(h_hgb_g - 8, 166, 90), h_hgb_plt(h_hgb_g + 8, 166, 90), h_hgb_plt(h_hgb_g, 160), h_hgb_plt(h_hgb_g - 10, 152, 20),
                    h_hgb_plt(h_hgb_g + 10, 152, -20), h_hgb_plt(h_hgb_g, 145), h_hgb_plt(h_hgb_g - 20, 154, 0), h_hgb_plt(h_hgb_g + 20, 154, 0)]
    if h_hgb_k == 1:
        h_hgb_b += [h_hgb_plt(h_hgb_g - 34, 110, 30), h_hgb_arr(h_hgb_g - 30, 118, h_hgb_g - 14, 138, '#5f3dc4', 2, 8),
                    h_hgb_plt(h_hgb_g + 36, 104, -30), h_hgb_arr(h_hgb_g + 32, 112, h_hgb_g + 14, 136, '#5f3dc4', 2, 8)]
    if h_hgb_k == 2:   # fibrin mesh with caught red cells over the plug, closing the gap
        h_hgb_b.append(''.join(line(h_hgb_g + a, 124, h_hgb_g + b_, 168, '#343a40', 1.6) for a, b_ in ((-36, -6), (-18, 14), (0, 30), (18, -30), (36, -12), (-6, -34), (8, 22))))
        h_hgb_b.append(''.join(line(h_hgb_g - 38, y, h_hgb_g + 38, y + d, '#343a40', 1.6) for y, d in ((130, 6), (146, -4))))
        h_hgb_b += [h_hgb_rbc(h_hgb_g - 22, 136), h_hgb_rbc(h_hgb_g + 22, 140), h_hgb_rbc(h_hgb_g + 2, 128)]
    if h_hgb_k == 3:   # mesh in fragments, wall gap closed by repair tissue
        h_hgb_b += [rect(h_hgb_g - 13, h_hgb_WY2, 26, 12, '#f3a6b8', '#a61e4d', 1.2, 2)]
        h_hgb_b.append(''.join(line(h_hgb_g + x, y, h_hgb_g + x + dx, y + dy, '#868e96', 1.6) for x, y, dx, dy in
                               ((-34, 120, 10, 6), (-14, 108, 8, -6), (8, 124, 10, 4), (24, 104, 6, 8), (-26, 140, 8, -4), (14, 140, 10, -6), (-4, 96, 8, 6))))
# texts under the panels
h_hgb_lines = [['Der Gefäßmuskel', 'zieht sich', 'zusammen:', 'weniger Blut', 'fließt aus.'],
               ['Plättchen haften', 'am Kollagen (über', 'den von-', 'Willebrand-Faktor),', 'ADP und', 'Thromboxan locken', 'weitere an.'],
               [], ['Plasmin (aus', 'Plasminogen, durch', 't-PA aktiviert)', 'löst das', 'Fibrinnetz auf.']]
for h_hgb_k, h_hgb_ls in enumerate(h_hgb_lines):
    for h_hgb_i, h_hgb_s in enumerate(h_hgb_ls):
        h_hgb_b.append(txt(h_hgb_panels[h_hgb_k][0] + 2, 222 + 20 * h_hgb_i, h_hgb_s, 'start', 14, False))
# cascade (panel 3): tissue factor -> factors -> one arrow fans out into three (amplification) -> thrombin -> fibrinogen to fibrin
h_hgb_cx3 = 442
h_hgb_b += [txt(h_hgb_cx3, 212, 'Gewebefaktor', 'middle', 14, True), h_hgb_arr(h_hgb_cx3, 218, h_hgb_cx3, 232, INK, 2, 8),
            txt(h_hgb_cx3, 248, 'Faktoren aus der Leber', 'middle', 14, False), txt(h_hgb_cx3, 265, '(brauchen Vitamin K', 'middle', 14, False),
            txt(h_hgb_cx3, 282, 'und Ca²⁺)', 'middle', 14, False),
            h_hgb_arr(h_hgb_cx3, 288, h_hgb_cx3 - 26, 308, INK, 2, 8), h_hgb_arr(h_hgb_cx3, 288, h_hgb_cx3, 308, INK, 2, 8), h_hgb_arr(h_hgb_cx3, 288, h_hgb_cx3 + 26, 308, INK, 2, 8),
            txt(h_hgb_cx3 + 34, 304, 'verstärkt', 'start', 14, False, '#495057'),
            rect(h_hgb_cx3 - 42, 312, 84, 24, '#ffe3e3', '#c92a2a', 1.5, 6), txt(h_hgb_cx3, 329, 'Thrombin', 'middle', 14, True, '#c92a2a'),
            h_hgb_arr(h_hgb_cx3, 336, h_hgb_cx3, 350, INK, 2, 8), txt(h_hgb_cx3, 368, 'Fibrinogen → Fibrin', 'middle', 14, True)]
h_hgb_b += [rect(150, 394, 420, 28, '#e9ecef', '#adb5bd', 1.5, 8), txt(360, 413, 'Bremsen: Antithrombin, Protein C, intaktes Endothel', 'middle', 14, False, INK)]
save('h-blutstillung', 720, 432, h_hgb_b)

# h-lymphe-abfluss: more fluid filtered out of the capillary than comes back; the rest enters a blind lymph capillary, flows
# through vessels with valves and a lymph node to the left venous angle (inner jugular + subclavian vein) into the blood
h_hgb_LY = '#2b8a3e'
h_hgb_b = ['<defs><linearGradient id="h_hgb_cap" x1="0" x2="1"><stop offset="0" stop-color="#e03131"/><stop offset="1" stop-color="#1c7ed6"/></linearGradient></defs>',
           rect(30, 92, 408, 260, '#fffdf3', '#e9ecef', 1, 12)]
h_hgb_b.append(''.join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="14" fill="#fff3bf" stroke="#e8b100" stroke-width="1.4"/>' + ring(x + 4, y, 4, 'none', 0, '#e8b100')
                       for x, y in ((66, 194), (186, 200), (320, 194), (404, 196), (236, 272), (300, 276))))
# blood capillary
h_hgb_b += [rect(40, 300, 390, 36, 'url(#h_hgb_cap)', INK, 2, 18), dots([(x, 318 + (5 if x % 40 else -5)) for x in range(70, 410, 20)], 3, '#ffe066'),
            h_hgb_arr(170, 318, 300, 318, '#ffffff', 2.5, 9),
            txt(40, 356, 'Arteriole', 'start', 14, True, h_hgb_RED), txt(430, 356, 'Venole', 'end', 14, True, h_hgb_BLU),
            txt(235, 380, 'Eiweiße (gelb) bleiben im Blut und halten Wasser', 'middle', 14, False)]
for h_hgb_x in (80, 120, 160):
    h_hgb_b.append(h_hgb_arr(h_hgb_x, 298, h_hgb_x, 246, h_hgb_BLU, 6, 15))
h_hgb_b += [h_hgb_arr(360, 248, 360, 296, h_hgb_BLU, 2.5, 10), h_hgb_t(120, 240, 'Filtration (Blutdruck)', 'middle', 14, True, h_hgb_BLU),
            h_hgb_t(360, 240, 'wenig zurück', 'middle', 14, True, h_hgb_BLU)]
# lymph capillary: blind start, overlapping wall flaps (open inward), fluid enters; vessel with valves, node, up to the venous angle
h_hgb_b += [h_hgb_path('M440 136 H120 A16 16 0 0 0 120 168 H440', h_hgb_LY, 3, '#d3f9d8')]
for h_hgb_x in range(140, 430, 28):
    h_hgb_b.append(line(h_hgb_x, 168, h_hgb_x + 14, 160, h_hgb_LY, 2.5))
h_hgb_b += [h_hgb_arr(250, 214, 250, 162, h_hgb_GRN, 3, 10), h_hgb_arr(170, 152, 230, 152, h_hgb_LY, 2, 8),
            h_hgb_lab(130, 140, 120, 116, 'Lymphkapillare (blind)', 'start', h_hgb_LY, True, 13),
            h_hgb_path('M440 152 H596 V74 H634', h_hgb_LY, 12, cap='butt'), h_hgb_path('M440 152 H596 V74 H634', '#d3f9d8', 7, cap='butt')]
for h_hgb_x in (474, 512):   # valves as > marks in flow direction
    h_hgb_b.append(h_hgb_path(f'M{h_hgb_x - 5} 146 L{h_hgb_x + 3} 152 L{h_hgb_x - 5} 158', h_hgb_LY, 2))
h_hgb_b.append(h_hgb_path('M596 110 L590 118 M596 110 L602 118', h_hgb_LY, 2))
h_hgb_b += [f'<path d="M534 152 C534 132 584 130 584 150 C584 164 566 166 560 160 C552 166 534 168 534 152 Z" fill="#b2f2bb" stroke="{h_hgb_LY}" stroke-width="2"/>',
            txt(493, 136, 'Klappen', 'middle', 14, False, h_hgb_LY), txt(558, 176, 'Lymphknoten', 'middle', 14, True, h_hgb_LY)]
# venous angle: inner jugular vein from above, subclavian from the right, joined vein down towards the heart
h_hgb_b += [line(646, 14, 646, 74, '#1864ab', 14), line(712, 74, 646, 74, '#1864ab', 14), line(646, 74, 622, 112, '#1864ab', 16),
            line(646, 14, 646, 74, '#74c0fc', 9), line(712, 74, 646, 74, '#74c0fc', 9), line(646, 74, 622, 112, '#74c0fc', 11),
            h_hgb_head(612, 128, 122, '#1864ab', 15), txt(622, 146, 'zum Herzen', 'start', 14, True, '#1864ab'),
            h_hgb_t(656, 30, 'Halsvene', 'start', 14, False, '#1864ab'), line(694, 80, 694, 87, INK, 1.3), f'<circle cx="694" cy="74" r="3" fill="{INK}"/>',
            h_hgb_t(716, 101, 'Schlüssel-', 'end', 14, False, '#1864ab'), h_hgb_t(716, 117, 'beinvene', 'end', 14, False, '#1864ab'),
            ring(640, 74, 4, INK, 1.5, '#ffd43b'),
            h_hgb_t(632, 30, 'Venenwinkel (links):', 'end', 14, True), h_hgb_t(632, 47, 'Brustlymphgang mündet ins Blut', 'end', 14, False)]
h_hgb_b += [rect(452, 258, 260, 116, '#fff5f5', '#c92a2a', 1.5, 10), txt(464, 280, 'Ödem: Zufluss > Abfluss', 'start', 15, True, '#c92a2a'),
            txt(464, 301, 'Druck in der Kapillare ↑', 'start', 14, False), txt(464, 319, 'Eiweiß im Blut ↓', 'start', 14, False),
            txt(464, 337, 'Durchlässigkeit ↑', 'start', 14, False), txt(464, 355, 'Lymphabfluss ↓', 'start', 14, False)]
save('h-lymphe-abfluss', 720, 400, h_hgb_b)

# h-knochen-aufbau: long bone cut lengthwise (compact wall thick in the shaft, spongy bone in the ends, marrow cavity, periosteum
# outside but not on the joint cartilage, growth plate); zoom on the surface: osteoclast (many nuclei) removes, osteoblasts add
h_hgb_cx = 222
def h_hgb_bw(y):
    """Half width of the bone at height y (top end 30, bottom end 420)."""
    if y < 70: return 66 * max(0.0, 1 - ((70 - y) / 40) ** 4) ** 0.25
    if y < 110: return 66
    if y < 170: return 36 + 30 * (1 + math.cos(math.pi * (y - 110) / 60)) / 2
    if y < 320: return 36
    if y < 370: return 36 + 24 * (1 - math.cos(math.pi * (y - 320) / 50)) / 2
    if y < 392: return 60
    return 60 * max(0.0, 1 - ((y - 392) / 28) ** 4) ** 0.25
def h_hgb_bthick(y): return 16 if 160 < y < 330 else (16 * (y - 130) / 30 if 130 < y <= 160 else (16 * (360 - y) / 30 if 330 <= y < 360 else 5))
h_hgb_ys = [30 + 0.5 * i for i in range(0, 781)]
def h_hgb_outline(f, ys):
    return ' '.join(f'{h_hgb_cx - f(y):.1f},{y:.1f}' for y in ys) + ' ' + ' '.join(f'{h_hgb_cx + f(y):.1f},{y:.1f}' for y in reversed(ys))
h_hgb_inner = lambda y: max(0.0, h_hgb_bw(y) - h_hgb_bthick(y))
h_hgb_yi = [y for y in h_hgb_ys if 35 <= y <= 415]
h_hgb_b = ['<defs><pattern id="h_hgb_spong" width="11" height="11" patternUnits="userSpaceOnUse"><rect width="11" height="11" fill="#ffa8a8"/>'
           '<path d="M0 0 L11 11 M11 0 L0 11" stroke="#f1f3f5" stroke-width="2.6"/></pattern></defs>',
           f'<polygon points="{h_hgb_outline(h_hgb_bw, h_hgb_ys)}" fill="#dee2e6" stroke="{INK}" stroke-width="1.5"/>',
           f'<polygon points="{h_hgb_outline(h_hgb_inner, h_hgb_yi)}" fill="url(#h_hgb_spong)"/>',
           rect(h_hgb_cx - 20, 150, 40, 196, '#ffe8a1', 'none', 0, 18)]
# growth plate (blue wavy band below the upper end), joint cartilage caps, periosteum (only along the non-joint surface)
h_hgb_gw = h_hgb_bw(122) - 2
h_hgb_b.append(h_hgb_path(f'M{h_hgb_cx - h_hgb_gw:.1f} 122 ' + ' '.join(f'Q{h_hgb_cx - h_hgb_gw + 10 + 20*k:.1f} {116 if k % 2 else 128} {h_hgb_cx - h_hgb_gw + 20 + 20*k:.1f} 122' for k in range(int(2 * h_hgb_gw // 20))), '#4dabf7', 5))
for h_hgb_yr in ([y for y in h_hgb_ys if y <= 56], [y for y in h_hgb_ys if y >= 398]):
    h_hgb_yo = h_hgb_yr if h_hgb_yr[0] > 200 else list(reversed(h_hgb_yr))   # go round the end, never across the bone
    h_hgb_b.append(f'<polyline points="{" ".join(f"{h_hgb_cx - h_hgb_bw(y):.1f},{y:.1f}" for y in h_hgb_yo)} {" ".join(f"{h_hgb_cx + h_hgb_bw(y):.1f},{y:.1f}" for y in reversed(h_hgb_yo))}" fill="none" stroke="#74c0fc" stroke-width="9" stroke-linejoin="round"/>')
for h_hgb_sg in (-1, 1):
    h_hgb_b.append(f'<polyline points="{" ".join(f"{h_hgb_cx + h_hgb_sg * (h_hgb_bw(y) + 3):.1f},{y:.1f}" for y in h_hgb_ys if 64 <= y <= 388)}" fill="none" stroke="#862e9c" stroke-width="3"/>')
h_hgb_b += [h_hgb_lab(h_hgb_cx + 30, 40, 306, 30, 'Gelenkknorpel (ohne Gefäße)', 'start', '#1971c2', True, 14),
            h_hgb_lab(h_hgb_cx + 30, 86, 306, 74, 'Spongiosa', 'start', INK, True, 14), txt(306, 91, '(rotes Mark dazwischen)', 'start', 14, False),
            h_hgb_lab(h_hgb_cx + 44, 122, 306, 128, 'Wachstumsfuge', 'start', '#1971c2', True, 14), txt(306, 145, '(nur bei Kindern)', 'start', 14, False),
            h_hgb_lab(h_hgb_cx + 30, 220, 306, 214, 'Kompakta', 'start', INK, True, 14),
            h_hgb_lab(h_hgb_cx - 39, 200, 150, 186, 'Knochenhaut', 'end', '#862e9c', True, 14), txt(150, 203, '(Periost):', 'end', 14, False, '#862e9c'),
            txt(150, 220, 'Nerven, Gefäße', 'end', 14, False, '#862e9c'),
            h_hgb_lab(h_hgb_cx - 6, 290, 150, 290, 'Markhöhle', 'end', INK, True, 14), txt(150, 307, '(Fettmark)', 'end', 14, False)]
# zoom on the bone surface
h_hgb_b += [line(h_hgb_cx + 38, 270, 492, 262, '#adb5bd', 1.5, '4 3'), ring(h_hgb_cx + 36, 270, 8, '#495057', 1.5, dash='3 2'),
            txt(602, 132, 'Umbau an der', 'middle', 14, True), txt(602, 150, 'Oberfläche', 'middle', 14, True),
            h_hgb_path('M494 240 H504 C506 272, 582 272, 584 240 H710 V330 H494 Z', '#868e96', 1.5, '#dee2e6'),
            rect(598, 232, 112, 8, '#c3fae8', '#2b8a3e', 1, 2)]
h_hgb_b.append(f'<ellipse cx="544" cy="244" rx="32" ry="19" fill="#ffd8a8" stroke="#e8590c" stroke-width="2"/>' + dots([(530, 240), (544, 236), (558, 241), (538, 252), (552, 253)], 4, '#d9480f'))
for h_hgb_i in range(4):
    h_hgb_x = 600 + 27 * h_hgb_i
    h_hgb_b += [rect(h_hgb_x, 210, 25, 22, '#b2f2bb', '#2b8a3e', 1.6, 4), ring(h_hgb_x + 12.5, 220, 4, 'none', 0, '#2b8a3e')]
h_hgb_b += [f'<ellipse cx="648" cy="288" rx="10" ry="6" fill="#ced4da" stroke="{INK}" stroke-width="1.5"/>',
            h_hgb_path('M638 288 l-12 -6 M658 288 l12 -6 M644 282 l-4 -10 M652 294 l6 8 M644 294 l-6 8', '#495057', 1.2),
            h_hgb_t(604, 322, 'Osteozyt', 'end', 14, True), line(606, 318, 638, 292, INK, 1.2),
            txt(530, 184, 'Osteoklast:', 'middle', 14, True, '#d9480f'), txt(530, 200, 'baut ab −', 'middle', 14, True, '#d9480f'),
            txt(654, 184, 'Osteoblast:', 'middle', 14, True, '#2b8a3e'), txt(654, 200, 'baut auf +', 'middle', 14, True, '#2b8a3e'),
            txt(500, 356, 'Belastung, Östrogen', 'start', 14, True, '#2b8a3e'), txt(500, 373, '→ mehr Aufbau', 'start', 14, False, '#2b8a3e'),
            txt(500, 398, 'Bettruhe, Östrogenmangel', 'start', 14, True, '#d9480f'), txt(500, 415, '→ mehr Abbau', 'start', 14, False, '#d9480f')]
save('h-knochen-aufbau', 720, 440, h_hgb_b)

# h-haut-schichten: epidermis (with horny layer, no vessels), dermis (vessel loops up into the papillae, nerve with receptor,
# hair root with sebaceous gland, sweat gland coiled deep with its duct to a pore), subcutis of fat cells
h_hgb_X0, h_hgb_X1, h_hgb_S, h_hgb_EB, h_hgb_DB, h_hgb_SB = 120, 480, 86, 136, 300, 410
h_hgb_wave = f'M{h_hgb_X0} {h_hgb_EB} ' + ' '.join(f'Q{x + 20} 100 {x + 40} {h_hgb_EB}' for x in range(h_hgb_X0, h_hgb_X1, 40))
h_hgb_b = ['<defs><clipPath id="h_hgb_block"><rect x="120" y="86" width="360" height="324"/></clipPath></defs>',
           rect(h_hgb_X0, h_hgb_S, h_hgb_X1 - h_hgb_X0, h_hgb_SB - h_hgb_S, '#fff9db', 'none', 0, 0),
           rect(h_hgb_X0, h_hgb_S, h_hgb_X1 - h_hgb_X0, 60, '#f3d9c4', 'none', 0, 0),
           h_hgb_path(h_hgb_wave + f' V{h_hgb_DB} H{h_hgb_X0} Z', '#c2255c', 1.2, '#ffe3e3'),
           rect(h_hgb_X0, h_hgb_S, h_hgb_X1 - h_hgb_X0, 7, '#d4a373', 'none', 0, 0)]
h_hgb_b.append('<g clip-path="url(#h_hgb_block)">' + ''.join(h_hgb_path(f'M{h_hgb_X0} {y} q30 -6 60 0 t60 0 t60 0 t60 0 t60 0 t60 0', '#f3a6b8', 1.2) for y in (170, 210, 250, 285))
               + ''.join(ring(x + (10 if (y // 34) % 2 else 0), y, 17, '#e8b100', 1.4, '#ffec99') for y in range(318, 412, 34) for x in range(132, 480, 36)) + '</g>')
h_hgb_b.append(line(h_hgb_X0, h_hgb_DB, h_hgb_X1, h_hgb_DB, '#e8b100', 1.5))
# vessel loops (red up, blue down) reaching into two papillae, not into the epidermis
for h_hgb_px in (260, 380):
    h_hgb_b += [h_hgb_path(f'M{h_hgb_px - 7} {h_hgb_DB} V128 A7 7 0 0 1 {h_hgb_px} 121', h_hgb_RED, 4.5),
                h_hgb_path(f'M{h_hgb_px} 121 A7 7 0 0 1 {h_hgb_px + 7} 128 V{h_hgb_DB}', h_hgb_BLU, 4.5)]
# nerve with a small receptor in a papilla
h_hgb_b += [h_hgb_path(f'M332 {h_hgb_DB} C330 240, 344 180, 340 132', '#f59f00', 3.5),
            f'<ellipse cx="340" cy="126" rx="5" ry="8" fill="#ffe066" stroke="#e67700" stroke-width="1.6"/>']
# hair: follicle, bulb, shaft through the surface; sebaceous gland at its side
h_hgb_b += [h_hgb_path('M160 278 V96', '#d4a373', 16), h_hgb_path('M160 278 V96', '#f3d9c4', 10),
            f'<ellipse cx="160" cy="280" rx="11" ry="13" fill="#d4a373" stroke="#8b5a2b" stroke-width="1.6"/>',
            h_hgb_path('M160 276 Q158 160 152 40', '#5c3d2e', 4),
            f'<path d="M168 162 q18 -10 26 4 q10 14 -6 22 q-14 6 -20 -6 Z" fill="#ffe066" stroke="#e67700" stroke-width="1.6"/>']
# sweat gland: coil deep in the dermis, duct spiralling up to a pore
h_hgb_coil = 'M440 300 ' + ' '.join(f'a9 7 0 1 {1 if k % 2 else 0} {12 if k % 2 else -12} -2' for k in range(6))
h_hgb_b += [h_hgb_path('M446 272 C446 250 432 250 432 232 C432 214 446 210 446 190 C446 170 434 166 434 146 C434 128 448 122 440 108 C434 98 446 94 440 86', '#1971c2', 3),
            h_hgb_path('M424 290 q8 -14 16 -4 q10 12 -2 18 q-12 4 -16 -6 q-4 -12 10 -16 q14 -2 16 8 q2 12 -10 14 q-10 0 -10 -10 q2 -8 12 -8', '#1971c2', 3.5),
            h_hgb_path('M436 82 Q440 72 444 82', '#1971c2', 2)]
h_hgb_b.append(''.join(f'<path d="M{x} {y} q-4 6 0 9 q4 -3 0 -9 Z" fill="#74c0fc" stroke="#1971c2" stroke-width="1"/>' for x, y in ((432, 60), (446, 52), (440, 68))))
h_hgb_b += [rect(h_hgb_X0, h_hgb_S, h_hgb_X1 - h_hgb_X0, h_hgb_SB - h_hgb_S, 'none', INK, 2, 0)]
# labels: left, top, bottom; layer brackets right
h_hgb_b += [h_hgb_lab(154, 56, 108, 56, 'Haar', 'end', INK, True, 13),
            h_hgb_lab(188, 172, 108, 172, 'Talgdrüse', 'end', '#e67700', True, 13),
            h_hgb_lab(150, 282, 108, 276, 'Haarwurzel', 'end', INK, True, 13),
            h_hgb_lab(250, 89, 252, 52, 'Hornschicht', 'middle', '#8b5a2b', True, 13),
            h_hgb_t(440, 30, 'Schweiß verdunstet → kühlt', 'middle', 13, True, '#1971c2'),
            h_hgb_lab(253, 270, 236, 440, 'Blutgefäße', 'middle', INK, True, 13),
            h_hgb_lab(332, 280, 336, 440, 'Nerv', 'middle', '#e67700', True, 13),
            h_hgb_lab(432, 300, 440, 440, 'Schweißdrüse', 'middle', '#1971c2', True, 13)]
h_hgb_b += [h_hgb_brace(496, h_hgb_S, 128), h_hgb_brace(496, 132, h_hgb_DB - 2), h_hgb_brace(496, h_hgb_DB + 2, h_hgb_SB)]
h_hgb_b += [txt(506, 94, 'Oberhaut', 'start', 14, True), txt(506, 111, '(Epidermis):', 'start', 13, False), txt(506, 127, 'ohne Blutgefäße', 'start', 13, False, h_hgb_RED),
            txt(506, 212, 'Lederhaut', 'start', 14, True), txt(506, 229, '(Dermis)', 'start', 13, False),
            txt(506, 348, 'Unterhaut', 'start', 14, True), txt(506, 365, '(Subkutis):', 'start', 13, False), txt(506, 381, 'Fett', 'start', 13, False)]
save('h-haut-schichten', 640, 460, h_hgb_b)

# h-herz-kreislauf: front view (right heart on the drawing's left); RV -> pulmonary artery (blue) -> lung -> pulmonary veins (red)
# -> LA -> LV (thickest wall) -> aorta (red) -> body -> venae cavae (blue) -> RA; four valves; both circuits in series
h_hgb_V = 12   # vessel width
def h_hgb_vessel_path(d, col):
    return h_hgb_path(d, '#ffffff', h_hgb_V + 6, cap='butt') + h_hgb_path(d, col, h_hgb_V, cap='butt')
h_hgb_b = ['<defs><linearGradient id="h_hgb_lung" x1="0" x2="1"><stop offset="0" stop-color="#d0ebff"/><stop offset="1" stop-color="#ffc9c9"/></linearGradient>'
           '<linearGradient id="h_hgb_body" x1="0" x2="1"><stop offset="0" stop-color="#d0ebff"/><stop offset="1" stop-color="#ffc9c9"/></linearGradient></defs>',
           rect(190, 24, 270, 56, 'url(#h_hgb_lung)', INK, 2, 14), txt(325, 50, 'Lunge', 'middle', 15, True), txt(325, 68, '(Lungenkapillaren)', 'middle', 13),
           rect(190, 420, 270, 56, 'url(#h_hgb_body)', INK, 2, 14), txt(325, 446, 'Körper', 'middle', 15, True), txt(325, 464, '(Kapillaren der Organe)', 'middle', 13),
           h_hgb_arr(216, 44, 252, 44, '#495057', 2, 8), h_hgb_arr(434, 446, 398, 446, '#495057', 2, 8)]
# vessels (drawn first; the chambers cover their ends)
h_hgb_b += [h_hgb_vessel_path('M450 80 V180', h_hgb_RED),                                   # pulmonary veins: lung -> LA
            h_hgb_vessel_path('M304 270 V80', h_hgb_BLU),                                   # pulmonary artery: RV -> lung
            rect(441, 94, 18, 32, '#ffffff', 'none', 0, 0),                                # gap: the lung veins pass under the aorta
            h_hgb_vessel_path('M336 270 V128 Q336 110 354 110 H504 Q522 110 522 128 V446 H460', h_hgb_RED),   # aorta: LV -> body
            h_hgb_vessel_path('M190 446 H150 V216 H200', h_hgb_BLU)]                        # venae cavae: body -> RA
h_hgb_b += [h_hgb_head(304, 96, -90, '#ffffff', 10), h_hgb_head(450, 160, 90, '#ffffff', 10), h_hgb_head(522, 300, 90, '#ffffff', 10),
            h_hgb_head(150, 300, -90, '#ffffff', 10), h_hgb_head(186, 216, 0, '#ffffff', 10), h_hgb_head(474, 446, 180, '#ffffff', 10),
            h_hgb_head(336, 200, -90, '#ffffff', 10)]
# chambers: right side blue, left side red; the left ventricle with the thickest wall
h_hgb_MW = '#a61e4d'
h_hgb_b += [rect(198, 176, 90, 80, '#a5d8ff', h_hgb_MW, 4, 18), rect(352, 176, 108, 80, '#ffa8a8', h_hgb_MW, 4, 18),
            rect(200, 270, 114, 120, '#a5d8ff', h_hgb_MW, 7, 22), rect(332, 270, 120, 128, '#ffa8a8', h_hgb_MW, 15, 26)]
# atrioventricular valves (sail valves, leaflets pointing into the ventricle)
for h_hgb_x1, h_hgb_x2, h_hgb_f in ((222, 266, '#a5d8ff'), (378, 426, '#ffa8a8')):
    h_hgb_b += [rect(h_hgb_x1, 250, h_hgb_x2 - h_hgb_x1, 30, h_hgb_f, 'none', 0, 0),
                h_hgb_path(f'M{h_hgb_x1} 260 L{h_hgb_x1 + 12} 282', INK, 3), h_hgb_path(f'M{h_hgb_x2} 260 L{h_hgb_x2 - 12} 282', INK, 3)]
# semilunar valves at the roots of the pulmonary artery and the aorta
for h_hgb_x in (304, 336):
    h_hgb_b.append(h_hgb_path(f'M{h_hgb_x - 6} 176 Q{h_hgb_x - 6} 186 {h_hgb_x - 1} 186 M{h_hgb_x + 6} 176 Q{h_hgb_x + 6} 186 {h_hgb_x + 1} 186', INK, 2.5))
h_hgb_b += [txt(243, 212, 'rechter', 'middle', 13, True), txt(243, 228, 'Vorhof', 'middle', 13, True),
            txt(406, 212, 'linker', 'middle', 13, True), txt(406, 228, 'Vorhof', 'middle', 13, True),
            txt(257, 326, 'rechte', 'middle', 13, True), txt(257, 342, 'Kammer', 'middle', 13, True),
            txt(392, 330, 'linke', 'middle', 13, True), txt(392, 346, 'Kammer', 'middle', 13, True),
            h_hgb_lab(226, 266, 134, 266, 'Trikuspidal-', 'end', INK, False, 13), txt(134, 282, 'klappe', 'end', 13),
            h_hgb_lab(422, 266, 584, 262, 'Mitral-', 'start', INK, False, 13), txt(584, 278, 'klappe', 'start', 13),
            h_hgb_lab(298, 182, 286, 160, 'Pulmonalklappe', 'end', INK, False, 13),
            h_hgb_lab(342, 182, 354, 160, 'Aortenklappe', 'start', INK, False, 13),
            h_hgb_t(296, 120, 'Lungen-', 'end', 13, True, '#1864ab'), h_hgb_t(296, 136, 'arterie', 'end', 13, True, '#1864ab'),
            h_hgb_t(440, 98, 'Lungenvenen', 'end', 13, True, '#c92a2a'),
            h_hgb_t(532, 220, 'Aorta', 'start', 14, True, '#c92a2a'), h_hgb_t(140, 380, 'Hohl-', 'end', 14, True, '#1864ab'), h_hgb_t(140, 397, 'venen', 'end', 14, True, '#1864ab'),
            h_hgb_lab(452, 360, 584, 380, 'dickste', 'start', INK, False, 13), txt(584, 396, 'Wand', 'start', 13)]
h_hgb_b += [line(150, 502, 186, 502, h_hgb_RED, 8), txt(194, 507, 'sauerstoffreich', 'start', 13), line(330, 502, 366, 502, h_hgb_BLU, 8), txt(374, 507, 'sauerstoffarm', 'start', 13)]
save('h-herz-kreislauf', 640, 520, h_hgb_b)

# h-sarkomer: relaxed (2.5 µm) and contracted (2.0 µm) sarcomere at the same scale (200 px per µm); actin 0.95 µm from each
# Z-disc, myosin 1.6 µm in the middle; filaments keep their length, A band stays, I band and H zone shrink
h_hgb_um = 200
h_hgb_AL, h_hgb_ML = 0.95 * h_hgb_um, 1.6 * h_hgb_um
h_hgb_mid = 340
def h_hgb_sarc(y0, length_um, label, contracted):
    L = length_um * h_hgb_um
    zl, zr = h_hgb_mid - L / 2, h_hgb_mid + L / 2
    ml, mr = h_hgb_mid - h_hgb_ML / 2, h_hgb_mid + h_hgb_ML / 2
    al, ar = zl + h_hgb_AL, zr - h_hgb_AL
    out = [txt(16, y0 - 78, label, 'start', 16, True)]
    for yy in (y0 - 26, y0, y0 + 26):   # actin from each Z-disc inwards
        out += [line(zl, yy, al, yy, h_hgb_BLU, 3.5), line(ar, yy, zr, yy, h_hgb_BLU, 3.5)]
    for yy in (y0 - 13, y0 + 13):       # myosin in the middle, heads point towards the Z-discs, bare zone in the centre
        out.append(rect(ml, yy - 4.5, h_hgb_ML, 9, '#ff8787', '#c92a2a', 1.5, 4))
        for x in range(int(ml) + 8, int(mr) - 6, 14):
            if abs(x - h_hgb_mid) < 22: continue
            d = -1 if x < h_hgb_mid else 1
            out += [line(x, yy - 4.5, x + 6 * d, yy - 10, '#c92a2a', 2), line(x, yy + 4.5, x + 6 * d, yy + 10, '#c92a2a', 2)]
    out += [line(zl, y0 - 40, zl, y0 + 40, INK, 5), line(zr, y0 - 40, zr, y0 + 40, INK, 5), line(h_hgb_mid, y0 - 20, h_hgb_mid, y0 + 20, '#c92a2a', 1.5)]
    # bands above: A band (myosin length) on top, I bands and H zone below it
    out += [h_hgb_path(f'M{ml} {y0 - 68} V{y0 - 74} H{mr} V{y0 - 68}', '#c92a2a', 1.8, cap='butt'),
            txt(h_hgb_mid, y0 - 79, 'A-Band' + (' (gleich lang)' if contracted else ''), 'middle', 13, True, '#c92a2a'),
            h_hgb_path(f'M{zl} {y0 - 46} V{y0 - 52} H{ml} V{y0 - 46}', '#495057', 1.8, cap='butt'),
            h_hgb_path(f'M{mr} {y0 - 46} V{y0 - 52} H{zr} V{y0 - 46}', '#495057', 1.8, cap='butt'),
            txt((zl + ml) / 2, y0 - 57, 'I', 'middle', 13, True, '#495057'), txt((zr + mr) / 2, y0 - 57, 'I', 'middle', 13, True, '#495057')]
    if ar - al > 4:
        out += [h_hgb_path(f'M{al} {y0 - 46} V{y0 - 52} H{ar} V{y0 - 46}', '#495057', 1.8, cap='butt'),
                txt(h_hgb_mid, y0 - 57, 'H-Zone' if not contracted else '', 'middle', 13, True, '#495057')]
    out += [h_hgb_path(f'M{zl} {y0 + 50} V{y0 + 56} H{zr} V{y0 + 50}', INK, 1.8, cap='butt'),
            txt(h_hgb_mid, y0 + 74, 'ca. ' + f'{length_um:.1f}'.replace('.', ',') + ' µm', 'middle', 14, True)]
    if contracted:
        out += [h_hgb_arr(zl - 40, y0, zl - 8, y0, INK, 3, 11), h_hgb_arr(zr + 40, y0, zr + 8, y0, INK, 3, 11),
                txt(zl - 8, y0 - 57, 'I kürzer', 'end', 13, False, '#495057'), txt(h_hgb_mid + 30, y0 - 57, 'H fast weg', 'start', 13, False, '#495057')]
    else:
        out += [txt(zl, y0 + 74, 'Z-Scheibe', 'middle', 13, False), txt(zr, y0 + 74, 'Z-Scheibe', 'middle', 13, False),
                ]
    return out
h_hgb_b = h_hgb_sarc(120, 2.5, 'erschlafft', False) + h_hgb_sarc(300, 2.0, 'kontrahiert', True)
h_hgb_b += [line(150, 390, 190, 390, h_hgb_BLU, 3.5), txt(198, 395, 'Aktin (dünn, an der Z-Scheibe)', 'start', 13),
            rect(420, 386, 40, 9, '#ff8787', '#c92a2a', 1.5, 4), txt(468, 395, 'Myosin (dick, Mitte)', 'start', 13)]
save('h-sarkomer', 680, 410, h_hgb_b)
# ---- end MedNat (n-*) und Hintergrund (h-*) ----

print('OK ->', len(list(OUT.glob('*.svg'))), 'figures')
