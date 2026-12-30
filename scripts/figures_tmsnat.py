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

print('OK ->', len(list(OUT.glob('*.svg'))), 'figures')
