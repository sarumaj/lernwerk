#!/usr/bin/env python3
"""Reads every course under content/courses/<id>/, validates it and writes app/src/data.json.

Course content is plain text; the line tags are mnemonic letters of the (German) authoring format.

Question files (questions/<module>/*.txt), blocks separated by a blank line:
    #KEY            catalog key of the topic
    I id            the question's id, unique within the course and never changed (stored progress
                    refers to it); scripts/assign_ids.py gives new questions one
    Y labels        optional labels, space-separated: format:<x> for an answer format (format:i-iii),
                    tag:<x> for a sub-topic (tag:mesomerie); targets.tsv counts questions by them;
                    source:<x> for the provenance (source:ai-checked: written with AI help and
                    checked independently: key, ambiguity, distractors, level, typography)
    X text          optional stimulus paragraph shown above the question (repeatable)
    P id            optional reference to a shared reading passage
    G {json}        optional chart or table (see render_graphic)
    Q text          the question
    S text          a numbered statement of the "Aussagen I–III" format (format:i-iii), shown as
                    I, II, III below the question; such a question has exactly three S lines and
                    its options are combinations of them (I_III_OPTIONS)
    A..E text       the five options; the correct one is marked with * (e.g. "C* text")
    L text          worked solution
    K expr ~ value  optional arithmetic check, both sides are evaluated and must agree within 1 %
    a..e text       why the wrong option with that letter is wrong
    @id Title       starts a passage block instead of a question; every following line is a paragraph

Lesson files (lessons/*.txt):
    #KEY, Z goal, E introduction, = section title, - bullet, P paragraph (connected text in a section,
    shown as prose between its bullets), B file | caption, T term | definition, > example,
    ! key point, ? pitfall, U exercise | hint | worked solution (practice with a hint to reveal first;
    the hint holds no " | "), F self-test question | answer
    (Z, -, P, B, T, U and F repeat; E, >, ! and ? hold one text each, like a question's Q, L, K, P, Y and
    a..e: a second such line in a block fails the build with its file and line.)

Markup in every text field of questions, passages and lessons (rendered at build time by
scripts/markup/render.mjs, so data.json carries finished HTML; each formula is checked there and
kept as a placeholder with its TeX, rendered by KaTeX in the app, app/src/math.js, and for the
booklets by build_pdf.py):
    $…$ / $$…$$     LaTeX math, inline / displayed, with KaTeX; \\ce{…} (mhchem) for chemistry; a
                    decimal comma in math is {,} ($6{,}02 \\cdot 10^{23}$); \\$ is a dollar sign
    Markdown        **bold**, *italic*, `code`; raw HTML is shown as text, not interpreted
    + text          a line starting with "+ " continues the field above on a new line, so a field
                    can hold block Markdown: lists, tables, fenced code (```python … ```, highlighted)
Formulas, exponents, indices, roots and chemical formulas are always math: a formula KaTeX cannot
parse fails the build with its file and line. So does, outside math, a plain-text or Unicode sub-
or superscript (m_s, x^2, x², 10⁻³, m², H₂O: write $m_s$, $x^2$, $\\text{m}^2$, $\\ce{H2O}$), a root
sign (√2: $\\sqrt{2}$) or a number glued to a variable (3x: $3x$); see scripts/notation_rule.py.
Figures: every lesson of a subject with "figures": "required" in course.json needs at least one B line;
in the other subjects a lesson without one is listed as a warning.

Validation: a unique id, five distinct options, exactly one correct, an explanation for every distractor, arithmetic
checks, every catalog topic has a lesson and (unless its subject is "generated") at least one question;
a subject marked "background" (reading beyond the exam) must have none.
A subject's optional "tips" are short lines the mascot offers when tapped in that subject: a list of
non-empty strings.
A course with a targets.tsv also has to pass the coverage rule (scripts/coverage_rule.py); its report goes
to dist/coverage.md. So does the answer-length cue (scripts/cue_rule.py, ceilings in cues.tsv): per
subject, the correct option may be the longest no more often than chance explains. `--ratchet` raises
the coverage floors and lowers the cue ceilings to today's counts first.
An exam's formatShare in course.json ({"i-iii": 0.6}) caps the questions of an answer format per draw
(app/src/exam.js); the build checks that the pool can fill the exam within it. A question's format
label reaches the app as its `format` field.
With --inline-figures (make offline) external figures become data: URLs inside data.json.
Visibility (course.json "visibility"): "public", "signed-in" or {"groups": [...]}. Only public
courses are built into data.json, so only they reach the bundle; content/courses/ holds no other.
A protected course is built with --pack <course folder> <out.json> (scripts/packs.mjs pack, which
encrypts the result): the same validation, its figures inlined, nothing written into the app, the
README or dist/ (docs/DESIGN-protected-courses.md).
The counts in README.md (lessons, questions, figures per course) are written between marker lines by
the build (scripts/course_summary.py); with --check it fails instead when README.md is out of date.
"""
import ast, base64, collections, html, json, math, operator, pathlib, re, shutil, subprocess, sys, xml.etree.ElementTree

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))  # python -I leaves the script's folder out
import coverage_rule as coverage  # noqa: E402
import course_summary  # noqa: E402
import cue_rule  # noqa: E402
import notation_rule  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
# --inline-figures (make offline): external figures as data: URLs, so the single file needs no folder.
INLINE_FIGURES = '--inline-figures' in sys.argv[1:] or '--pack' in sys.argv[1:]
# Who may see a course: everyone, every signed-in person, or the members of some groups.
GROUP = re.compile(r'^[\w.-]{1,64}$')
# The options a format:i-iii question chooses five of, in this order: which statements follow.
I_III_OPTIONS = ['nur I', 'nur II', 'nur III', 'nur I und II', 'nur I und III', 'nur II und III', 'I, II und III', 'keine der drei']
# "+ " at the start of a line continues the field above; inside a field the break is kept as this
# character until the markup is rendered.
CONTINUATION, LINE_BREAK = re.compile(r'\n\+(?: |(?=\n)|$)'), '\x1f'
MARKUP = ROOT/'scripts/markup'
MIME = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml'}
LETTERS = 'ABCDE'
QUESTION_ID = re.compile(r'^[A-Za-z0-9]+-[0-9a-z]+$')
SERIES_COLORS = ['#1c4e9c', '#c2410c', '#15803d', '#7e22ce']
SERIES_DASH = ['', '7 4', '2 4', '10 3 2 3']
GRAPHICS = ('table', 'line', 'bar', 'stackedbar', 'log', 'scatter', 'phase', 'multi')  # the G types render_graphic draws
# Stacked segments alternate dark and light so neighbours stay apart in black and white too.
STACK_FILLS = ['#1c4e9c', '#a9c1ea', '#c2410c', '#f8c9a8']


OPERATORS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
             ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}


def arithmetic(expr):
    """Value of a K check side: numbers, + - * / ** and parentheses only, so content cannot run code."""
    def value(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float): return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS: return OPERATORS[type(node.op)](value(node.left), value(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS: return OPERATORS[type(node.op)](value(node.operand))
        raise ValueError(f'not plain arithmetic: {ast.unparse(node)}')
    return value(ast.parse(expr.strip(), mode='eval').body)


def nice_ticks(lo, hi):
    """Axis ticks covering lo..hi with a step of 1, 2 or 5 times a power of ten."""
    span = (hi - lo) or 1
    step = 10 ** len(str(int(span))) / 10
    for factor in (0.1, 0.2, 0.5, 1, 2, 5):
        if span / (step * factor) <= 8:
            step *= factor
            break
    first = int(lo // step) * step
    ticks = []
    while first <= hi + 1e-9:
        ticks.append(round(first, 6))
        first += step
    if ticks[-1] < hi: ticks.append(round(ticks[-1] + step, 6))
    return ticks


def fixed_ticks(lo, hi, step):
    """Ticks from lo in steps of step up to hi or just above it (the "ys" of a chart)."""
    if step <= 0 or (hi - lo) / step > 20: raise ValueError(f'"ys" {step} gives no readable grid for {lo}..{hi}')
    ticks = [lo]
    while ticks[-1] < hi - 1e-9: ticks.append(round(ticks[-1] + step, 6))
    return ticks


def fmt(v):
    """Number in German notation (decimal comma, minus sign −, a narrow space between the thousands of
    whole numbers from five digits on), without a trailing ,0; text stays as it is."""
    if not isinstance(v, (int, float)): return str(v)
    if isinstance(v, float) and not v.is_integer(): text = f'{v:g}'
    else: text = f'{int(v):,}'.replace(',', '\u202f') if abs(v) >= 10000 else str(int(v))
    return text.replace('.', ',').replace('-', '−')


def render_graphic(spec):
    """Turns a G line into markup. Every chart takes "xl"/"yl" (axis labels) and "ti" (a title);
    a linear y axis also "ys", its grid step (default: 1, 2 or 5 times a power of ten):
        {"t":"table","h":[..],"r":[[..]],"cap":..}      an HTML table
        {"t":"line"|"bar","x":[..],"s":{name:[..]},"y":[min,max]}
                                                        lines over the x values (numeric x are spaced
                                                        to scale; None leaves a gap), grouped bars
        {"t":"stackedbar","x":[..],"s":{name:[..]},"rel":true}
                                                        stacked bars, the first series at the bottom;
                                                        "rel" shows each column as shares of 100 %
        {"t":"log","x":[..],"s":{name:[..]},"y":[min,max]}
                                                        lines on a logarithmic y axis (decades)
        {"t":"scatter","s":{name:[[x,y],..]},"xr":[min,max],"y":[min,max],"ref":[..]}
                                                        points; "ref" lines [x0,y0,x1,y1,label]
        {"t":"phase","c":{name:[[x,y],..]},"r":[[x,y,text]],"pt":[[x,y,text]],"xr":..,"y":..,"ref":..}
                                                        curves without markers (phase boundaries),
                                                        region names and labelled points; the
                                                        question explains how to read it
        {"t":"multi","p":[spec,..]}                     two to four panels side by side, each with
                                                        its "ti" (charts) or "cap" (tables)
    Series differ in colour, dash pattern and marker so the chart also works in black and white.
    A malformed spec raises ValueError."""
    t = spec['t']
    if t == 'table':
        e = html.escape
        head = ''.join(f'<th>{e(str(h))}</th>' for h in spec['h'])
        rows = ''.join('<tr>' + ''.join(f'<td>{e(fmt(c))}</td>' for c in r) + '</tr>' for r in spec['r'])
        cap = f'<caption>{e(spec["cap"])}</caption>' if spec.get('cap') else ''
        return f'<table class="data">{cap}<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
    if t == 'multi':
        panels = spec['p']
        if not 2 <= len(panels) <= 4: raise ValueError('multi needs two to four panels')
        for panel in panels:
            if panel.get('t') not in GRAPHICS or panel['t'] == 'multi': raise ValueError(f'panel type {panel.get("t")!r}')
            if not panel.get('cap' if panel['t'] == 'table' else 'ti'): raise ValueError('every panel needs a title ("ti", or "cap" for a table)')
        return '<div class="multi">' + ''.join(f'<div class="panel">{render_graphic(p)}</div>' for p in panels) + '</div>'
    return render_chart(spec)


def legend_rows(names, x0, x1):
    """(x, row) of each legend entry, wrapping onto a new row when the next one would not fit."""
    places, x, row = [], x0, 0
    for name in names:
        width = 44 + 7.2 * len(name)
        if x > x0 and x + width - 12 > x1: x, row = x0, row + 1
        places.append((x, row))
        x += width
    return places


def log_ticks(lo, hi):
    """Decades covering lo..hi (both > 0) and the 2…9 multiples between them."""
    k0, k1 = math.floor(math.log10(lo) + 1e-9), math.ceil(math.log10(hi) - 1e-9)
    major = [10.0 ** k for k in range(k0, k1 + 1)]
    minor = [m * 10.0 ** k for k in range(k0, k1) for m in range(2, 10)]
    return major, minor


def log_label(v):
    """A decade as a number (0,01 … 100 000), else as a power of ten."""
    k = round(math.log10(v))
    if -3 <= k <= 5: return fmt(round(v, 3) if k < 0 else int(round(v)))
    return '10<tspan dy="-6" font-size="9">' + str(k).replace('-', '−') + '</tspan>'


def render_chart(spec):
    """The SVG of every G type but table and multi (see render_graphic)."""
    e = html.escape
    t = spec['t']
    W, H, L, R, B = 560, 320, 62, 16, 50
    if t in ('scatter', 'phase'):
        series = spec['s'] if t == 'scatter' else spec['c']
        for name, pts in series.items():
            if not pts or any(not isinstance(p, list) or len(p) != 2 for p in pts): raise ValueError(f'series {name!r}: points must be [x, y]')
        xs = [p[0] for pts in series.values() for p in pts] + [r[0] for r in spec.get('r', []) + spec.get('pt', [])]
        ys = [p[1] for pts in series.values() for p in pts] + [r[1] for r in spec.get('r', []) + spec.get('pt', [])]
        x_lo, x_hi = spec.get('xr', [min(xs), max(xs)])
        xticks = nice_ticks(x_lo, x_hi); x_lo, x_hi = xticks[0], xticks[-1]
    else:
        xs, series = spec['x'], spec['s']
        for name, vals in series.items():
            if len(vals) != len(xs): raise ValueError(f'series {name!r} has {len(vals)} values for {len(xs)} x values')
        if t == 'stackedbar' and spec.get('rel'):
            totals = [sum(col) for col in zip(*series.values())]
            series = {n: [100 * v / tot for v, tot in zip(vals, totals)] for n, vals in series.items()}
        ys = [v for vals in series.values() for v in vals if v is not None]
        if t == 'stackedbar':
            if any(v is None or v < 0 for v in ys): raise ValueError('stacked values must be numbers ≥ 0')
            ys = [sum(col) for col in zip(*series.values())] + [0]
    numeric = t in ('scatter', 'phase') or (t in ('line', 'log') and all(isinstance(x, (int, float)) for x in xs))
    if t == 'log':
        if any(v <= 0 for v in ys): raise ValueError('a logarithmic axis needs values > 0')
        lo, hi = spec.get('y', [min(ys), max(ys)])
        major, minor = log_ticks(lo, hi)
        lo, hi = major[0], major[-1]
        rel = lambda v: (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    else:
        lo, hi = spec.get('y', [0, 100] if t == 'stackedbar' and spec.get('rel') else [min(0, min(ys)), max(ys)])
        major, minor = (fixed_ticks(lo, hi, spec['ys']) if spec.get('ys') else nice_ticks(lo, hi)), []
        lo, hi = major[0], major[-1]
        rel = lambda v: (v - lo) / (hi - lo)
    labels = {v: log_label(v) if t == 'log' else fmt(v) for v in major}
    L = max(L, round(30 + 6.8 * max(len(re.sub('<[^>]+>', '', text)) for text in labels.values())))  # room for the tick labels left of the y title
    legend = [] if t == 'phase' else list(series) if len(series) > 1 or t == 'stackedbar' else []
    places = legend_rows(legend, L, W - R)
    title_h = 22 if spec.get('ti') else 0
    T = 16 + title_h + (18 * (places[-1][1] + 1) + 8 if places else 0)
    H += T - 16
    py = lambda v: T + (H - T - B) * (1 - rel(v))
    if numeric and t not in ('scatter', 'phase'):
        x_lo, x_hi = min(xs), max(xs)
    if numeric:
        px = lambda x: L + (W - L - R) * (x - x_lo) / ((x_hi - x_lo) or 1)
    else:
        slot = (W - L - R) / len(xs)
        px = lambda i: L + slot * (i + 0.5)
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" class="chart" font-family="sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>']
    if spec.get('ti'): o.append(f'<text x="{L}" y="18" fill="#222" font-weight="bold" font-size="13">{e(spec["ti"])}</text>')
    for v in minor:
        o.append(f'<line x1="{L}" x2="{W - R}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="#ececf1"/>')
    for v in major:
        o.append(f'<line x1="{L}" x2="{W - R}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="#d4d4d8"/><text x="{L - 7}" y="{py(v) + 4:.1f}" text-anchor="end" fill="#222">{labels[v]}</text>')
    x_labels = [(x, px(x)) for x in xticks] if t in ('scatter', 'phase') else [(x, px(x if numeric else i)) for i, x in enumerate(xs)]
    for x, at in x_labels:
        o.append(f'<text x="{at:.1f}" y="{H - B + 17}" text-anchor="middle" fill="#222">{e(fmt(x))}</text>')
        if numeric: o.append(f'<line x1="{at:.1f}" x2="{at:.1f}" y1="{H - B}" y2="{H - B + 4}" stroke="#222"/>')
    o.append(f'<path d="M{L} {T}V{H - B}H{W - R}" fill="none" stroke="#222" stroke-width="1.5"/>')
    o.append(f'<text x="{(L + W - R) / 2}" y="{H - 10}" text-anchor="middle" fill="#222" font-weight="bold">{e(spec.get("xl", ""))}</text>')
    o.append(f'<text transform="translate(15 {(T + H - B) / 2}) rotate(-90)" text-anchor="middle" fill="#222" font-weight="bold">{e(spec.get("yl", ""))}</text>')

    def marker(n, x, y, color):
        fill = '#fff' if n % 2 else color
        if n < 2: return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{fill}" stroke="{color}" stroke-width="2"/>'
        return f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{fill}" stroke="{color}" stroke-width="2"/>'

    base = [0.0] * len(xs) if t == 'stackedbar' else None
    for n, (name, vals) in enumerate(series.items()):
        color = SERIES_COLORS[n % 4]
        if t == 'bar':
            width = slot * 0.72 / len(series)
            for i, v in enumerate(vals):
                x = px(i) - slot * 0.36 + n * width
                o.append(f'<rect x="{x:.1f}" y="{py(v):.1f}" width="{width - 2:.1f}" height="{py(lo) - py(v):.1f}" fill="{color}" fill-opacity="{1 - 0.3 * (n % 2)}" stroke="#222"/>')
        elif t == 'stackedbar':
            color = STACK_FILLS[n % 4]
            for i, v in enumerate(vals):
                y0, y1 = py(base[i]), py(base[i] + v)
                o.append(f'<rect x="{px(i) - slot * 0.28:.1f}" y="{y1:.1f}" width="{slot * 0.56:.1f}" height="{y0 - y1:.1f}" fill="{color}" stroke="#222"/>')
                base[i] += v
        elif t == 'scatter':
            for x, y in vals: o.append(marker(n, px(x), py(y), color))
        elif t == 'phase':
            o.append(f'<polyline points="{" ".join(f"{px(x):.1f},{py(y):.1f}" for x, y in vals)}" fill="none" stroke="#222" stroke-width="2.4"/>')
        else:
            pts = [(px(xs[i] if numeric else i), py(v)) for i, v in enumerate(vals) if v is not None]
            o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{color}" stroke-width="2.4" stroke-dasharray="{SERIES_DASH[n % 4]}"/>')
            for x, y in pts: o.append(marker(n, x, y, color))
    for x0, y0, x1, y1, *label in spec.get('ref', []):
        o.append(f'<line x1="{px(x0):.1f}" y1="{py(y0):.1f}" x2="{px(x1):.1f}" y2="{py(y1):.1f}" stroke="#52525b" stroke-width="1.6" stroke-dasharray="6 4"/>')
        if label: o.append(f'<text x="{px(x1) - 4:.1f}" y="{py(y1) - 6:.1f}" text-anchor="end" fill="#52525b">{e(label[0])}</text>')
    for x, y, text in spec.get('r', []):
        o.append(f'<text x="{px(x):.1f}" y="{py(y):.1f}" text-anchor="middle" fill="#222" font-style="italic" font-size="13">{e(text)}</text>')
    for x, y, text in spec.get('pt', []):
        o.append(f'<circle cx="{px(x):.1f}" cy="{py(y):.1f}" r="4" fill="#222"/><text x="{px(x) + 7:.1f}" y="{py(y) - 7:.1f}" fill="#222">{e(text)}</text>')
    for n, ((x, row), name) in enumerate(zip(places, legend)):
        y = 16 + title_h + 18 * row
        if t == 'stackedbar':
            swatch = f'<rect x="{x}" y="{y - 6}" width="26" height="12" fill="{STACK_FILLS[n % 4]}" stroke="#222"/>'
        elif t == 'scatter':
            swatch = marker(n, x + 13, y, SERIES_COLORS[n % 4])
        else:
            swatch = (f'<line x1="{x}" x2="{x + 26}" y1="{y}" y2="{y}" stroke="{SERIES_COLORS[n % 4]}" stroke-width="{8 if t == "bar" else 2.4}" '
                      f'stroke-dasharray="{"" if t == "bar" else SERIES_DASH[n % 4]}"/>')
        o.append(f'{swatch}<text x="{x + 32}" y="{y + 4}" fill="#222">{e(name)}</text>')
    return ''.join(o) + '</svg>'


def read_questions(course_dir, catalog, errors):
    """Parses all question files. Returns (questions, passages)."""
    questions, passages, ids = [], {}, set()
    for path in sorted(course_dir.glob('questions/*/*.txt'), key=lambda p: (int(p.parent.name), p.name)):
        module = int(path.parent.name)
        for start, block in blocks(path):
            lines = CONTINUATION.sub(LINE_BREAK, block).split('\n')
            src = (path.relative_to(course_dir).as_posix(), start, block.split('\n'))
            if lines[0].startswith('@'):
                pid, _, title = lines[0][1:].partition(' ')
                passages[pid] = dict(title=title, text=lines[1:], _src=src)
                continue
            key = lines[0][1:].strip()
            given = [line[2:].strip() for line in lines[1:] if line.startswith('I ')]
            qid = given[0] if given else None
            if len(given) > 1: errors.append(f'{qid}: more than one id line')
            errors += repeated_fields(src[0], start, block, QUESTION_SINGLE)
            if qid is None:
                errors.append(f'{path.relative_to(course_dir).as_posix()}: question {key} without id (run scripts/assign_ids.py)')
                qid = f'{key}-?'
            elif not QUESTION_ID.match(qid): errors.append(f'{qid}: id must look like KEY-x (letters, digits, one hyphen)')
            elif qid in ids: errors.append(f'{qid}: duplicate id')
            ids.add(qid)
            q = dict(id=qid, module=module, cat=key, opts=[], why=[''] * 5, a=None, q='', sol='', _src=src)
            check = None
            for line in lines[1:]:
                tag, _, text = line.partition(' ')
                if tag == 'I': continue
                elif tag == 'Q': q['q'] = text
                elif tag == 'L': q['sol'] = text
                elif tag == 'K': check = text
                elif tag == 'X': q.setdefault('stem', []).append(text)
                elif tag == 'S': q.setdefault('claims', []).append(text)
                elif tag == 'P': q['passage'] = text.strip()
                elif tag == 'Y':
                    q['labels'] = text.split()
                    formats = [l[7:] for l in q['labels'] if l.startswith('format:')]
                    if formats: q['format'] = formats[0]
                    if len(formats) > 1: errors.append(f'{qid}: more than one format: label')
                    for label in q['labels']:
                        if not coverage.LABEL.match(label): errors.append(f'{qid}: label {label!r} is not format:<x>, tag:<x> or source:<x>')
                elif tag == 'G':
                    try:
                        spec = json.loads(text)
                        if spec['t'] not in GRAPHICS: raise ValueError(f'type {spec["t"]!r} is not one of {", ".join(GRAPHICS)}')
                        q['chart'], q['fig'] = spec['t'], render_graphic(spec)
                    except Exception as err: errors.append(f'{qid}: graphic: {err!r}')
                elif tag.rstrip('*') in list(LETTERS):
                    if tag.endswith('*'):
                        if q['a'] is not None: errors.append(f'{qid}: more than one correct option')
                        q['a'] = len(q['opts'])
                    q['opts'].append(text)
                elif tag in list('abcde'): q['why']['abcde'.index(tag)] = text
                else: errors.append(f'{qid}: unknown line {line[:30]!r}')
            if key not in catalog: errors.append(f'{qid}: key not in catalog')
            if len(q['opts']) != 5: errors.append(f'{qid}: {len(q["opts"])} options')
            if len(set(q['opts'])) != len(q['opts']): errors.append(f'{qid}: duplicate option')
            if q['a'] is None: errors.append(f'{qid}: no correct option')
            if not q['q'] or not q['sol']: errors.append(f'{qid}: question or solution missing')
            for i in range(5):
                if i != q['a'] and not q['why'][i]: errors.append(f'{qid}: explanation for {LETTERS[i]} missing')
                if i == q['a'] and q['why'][i]: errors.append(f'{qid}: explanation given for the correct option')
            errors += check_i_iii(q)
            if check:
                expr, _, want = check.partition('~')
                try: got, want = arithmetic(expr), arithmetic(want)
                except (SyntaxError, ValueError, ZeroDivisionError, OverflowError) as err: errors.append(f'{qid}: check {check.strip()!r}: {err}')
                else:
                    if abs(got - want) > 0.01 * abs(want) + 1e-12: errors.append(f'{qid}: check {expr.strip()} = {got}, expected {want}')
                    q['checked'] = True
            questions.append(q)
    for q in questions:
        if q.get('passage') and q['passage'] not in passages: errors.append(f'{q["id"]}: passage {q["passage"]} missing')
    return questions, passages


def render_markup(course_dir, questions, passages, lessons, errors):
    """Replaces every text field by its HTML (scripts/markup/render.mjs: Markdown, each formula checked
    by KaTeX and kept as a placeholder with its TeX), in one call to Node for the whole course, and
    writes the matching style sheet to app/src/markup.css."""
    fields, src = [], None
    def add(owner, *keys):
        for key in keys:
            if isinstance(owner.get(key) if isinstance(owner, dict) else owner[key], str): fields.append((owner, key, src))
    for q in questions:
        src = q.pop('_src', None)
        add(q, 'q', 'sol')
        for name in ('stem', 'claims', 'opts', 'why'):
            for i, text in enumerate(q.get(name, [])):
                if text: add(q[name], i)
    for p in passages.values():
        src = p.pop('_src', None)
        add(p, 'title'); add(p['text'], *range(len(p['text'])))
    for lesson in lessons.values():
        src = lesson.pop('_src', None)
        add(lesson, 'intro', 'example', 'remember', 'pitfall'); add(lesson['goals'], *range(len(lesson['goals'])))
        for section in lesson['sections']:
            add(section, 'title'); add(section['points'], *range(len(section['points'])))
        for figure in lesson['figures']:
            figure['alt'] = re.sub(r'[$*`]|\\[a-z]+', '', figure['caption'].replace(LINE_BREAK, ' ')); add(figure, 'caption')
        for pair in lesson['terms'] + lesson['quiz']: add(pair, 0, 1)
        for exercise in lesson['exercises']: add(exercise, 0, 1, 2)
    if not (MARKUP/'node_modules').exists():
        errors.append('markup: scripts/markup has no node_modules (run: npm ci --prefix scripts/markup)')
        return
    texts = [owner[key].replace(LINE_BREAK, '\n') for owner, key, _ in fields]
    run = subprocess.run(['node', str(MARKUP/'render.mjs')], input=json.dumps(texts), capture_output=True, text=True, check=False)
    if run.returncode:
        errors.append(f'markup: render.mjs failed: {run.stderr.strip()[-500:]}')
        return
    for (owner, key, where), text, result in zip(fields, texts, json.loads(run.stdout)):
        if 'error' in result: errors.append(f'{locate(where, text)}: {result["error"]}')
        else: owner[key] = result['html']
    for q in questions:
        if len(set(q['opts'])) != len(q['opts']): errors.append(f'{q["id"]}: two options look the same once rendered')
    css = subprocess.run(['node', str(MARKUP/'render.mjs'), '--css'], capture_output=True, text=True, check=True).stdout
    target = ROOT/'app/src/markup.css'
    if not target.exists() or target.read_text(encoding='utf8') != css: target.write_text(css, encoding='utf8')


SVG = re.compile(r'<svg\b.*?</svg>', re.S)


def optimize_figures(questions, lessons, errors):
    """Optimises every inline SVG (own figures, charts) with svgo (scripts/markup/render.mjs --svg),
    in one call to Node: the same drawings in fewer bytes for the bundle and the booklets."""
    fields = [(f, 'svg') for lesson in lessons.values() for f in lesson['figures'] if f.get('svg')] + [(q, 'fig') for q in questions if q.get('fig')]
    svgs = [m.group(0) for owner, key in fields for m in SVG.finditer(owner[key])]
    if not svgs: return
    run = subprocess.run(['node', str(MARKUP/'render.mjs'), '--svg'], input=json.dumps(svgs), capture_output=True, text=True, check=False)
    if run.returncode:
        errors.append(f'svgo: render.mjs failed: {run.stderr.strip()[-500:]}')
        return
    done = iter(json.loads(run.stdout))
    for owner, key in fields: owner[key] = SVG.sub(lambda _: next(done), owner[key])


def locate(where, text):
    """file:line of a field, from its block's source (file, first line, lines): the line that holds
    the field's first line, else the block's first line."""
    if not where: return 'markup'
    path, start, lines = where
    first = text.split('\n')[0].strip()
    return f'{path}:{next((start + n for n, line in enumerate(lines) if first and first in line), start)}'


def blocks(path):
    """The blank-line separated blocks of a content file, each with the number of its first line."""
    start, block = None, []
    for n, line in enumerate(path.read_text(encoding='utf8').splitlines() + [''], 1):
        if line.strip(): start, block = start or n, block + [line]
        elif block:
            yield start, '\n'.join(block).strip()
            start, block = None, []


# The tags of fields that hold one text: a second line with the same tag would replace the first.
QUESTION_SINGLE, LESSON_SINGLE = ('Y', 'P', 'Q', 'L', 'K', *'abcde'), ('E', '>', '!', '?')


def repeated_fields(path, start, block, single):
    """file:line of every line in a block that repeats a single-valued tag (continuation lines,
    "+ ", belong to the field above and are skipped)."""
    seen, errors = set(), []
    for n, line in enumerate(block.split('\n')):
        tag = line.partition(' ')[0]
        if tag in single:
            if tag in seen: errors.append(f'{path}:{start + n}: a second {tag!r} line in this block (only one is kept; merge them)')
            seen.add(tag)
    return errors


def check_i_iii(q):
    """A format:i-iii question has three statements and five options from I_III_OPTIONS in their order;
    statements belong to that format only."""
    if 'format:i-iii' not in q.get('labels', []):
        return [f'{q["id"]}: S lines without the label format:i-iii'] if q.get('claims') else []
    errors = []
    if len(q.get('claims', [])) != 3: errors.append(f'{q["id"]}: format:i-iii needs three S lines')
    if any(o not in I_III_OPTIONS for o in q['opts']): errors.append(f'{q["id"]}: format:i-iii options must be from {I_III_OPTIONS}')
    elif q['opts'] != sorted(q['opts'], key=I_III_OPTIONS.index): errors.append(f'{q["id"]}: format:i-iii options out of order')
    return errors


def read_lessons(course_dir, course_id, catalog, errors):
    """Parses all lesson files. External figures (figures/external/, fetched by fetch_figures.py) take
    precedence over the course's own SVG drawing of the same name and carry their credit line."""
    videos = {}
    for line in (course_dir/'videos.tsv').read_text(encoding='utf8').splitlines():
        key, video_id, title = line.split('\t')
        videos[key] = dict(id=video_id, title=title)
        if key not in catalog: errors.append(f'video: key {key} not in catalog')
    planned_file, credits_file = course_dir/'figures/external.tsv', course_dir/'figures/external/credits.json'
    planned = {l.split('\t')[0]: l.split('\t')[1] for l in planned_file.read_text(encoding='utf8').splitlines() if l.strip()} if planned_file.exists() else {}
    credits = json.loads(credits_file.read_text(encoding='utf8')) if credits_file.exists() else {}
    lessons = {}
    for path in sorted((course_dir/'lessons').glob('*.txt')):
        for start, block in blocks(path):
            lines = CONTINUATION.sub(LINE_BREAK, block).split('\n')
            src = (path.relative_to(course_dir).as_posix(), start, block.split('\n'))
            key = lines[0][1:].strip()
            errors += repeated_fields(src[0], start, block, LESSON_SINGLE)
            lesson = dict(goals=[], intro='', sections=[], figures=[], terms=[], example='', remember='', pitfall='', exercises=[], quiz=[])
            for line in lines[1:]:
                tag, _, text = line.partition(' ')
                parts = [x.strip() for x in text.split(' | ', 1)]  # once: the second part may hold a Markdown table
                if tag == '=': lesson['sections'].append(dict(title=text, points=[], prose=[]))
                elif tag in ('-', 'P'):
                    if not lesson['sections']: lesson['sections'].append(dict(title='Das Wichtigste', points=[], prose=[]))
                    section = lesson['sections'][-1]
                    # A paragraph is a point shown as prose: prose lists the indices of those points.
                    if tag == 'P': section['prose'].append(len(section['points']))
                    section['points'].append(text)
                elif tag == 'Z': lesson['goals'].append(text)
                elif tag == 'E': lesson['intro'] = text
                elif tag == 'B':
                    name, caption, after = parts[0], parts[1] if len(parts) > 1 else '', len(lesson['sections']) - 1
                    c = credits.get(name)
                    external, own = course_dir/'figures/external'/(c['file'] if c else name), course_dir/'figures'/name
                    if c and not all(re.match(r'https?://', url) for url in (c['page'], c.get('license_url') or 'https://')):
                        errors.append(f'lesson {key}: figure {name}: source page and licence URL must be http(s) links')
                    if c and external.exists():
                        if INLINE_FIGURES: src = f'data:{MIME[external.suffix]};base64,{base64.b64encode(external.read_bytes()).decode()}'
                        else:
                            target = ROOT/'app/public/figures'/course_id
                            target.mkdir(parents=True, exist_ok=True)
                            shutil.copy(external, target/external.name)
                            src = f'./figures/{course_id}/{external.name}'
                        lesson['figures'].append(dict(src=src, file=external.relative_to(ROOT).as_posix(), caption=caption,
                                                      credit=f"{c['title'].rsplit('.', 1)[0]}: {c['author']}, {c['license']}, via Wikimedia Commons",
                                                      link=c['page'], license=c['license'], licenseLink=c.get('license_url', ''), after=after))
                    elif own.exists() and own.suffix == '.svg':
                        # Inline in HTML a stray "<" still renders; as a file (PDF, <img>, other tools) it does not.
                        try: xml.etree.ElementTree.parse(own)
                        except xml.etree.ElementTree.ParseError as err: errors.append(f'lesson {key}: figure {name} is not valid XML: {err}')
                        lesson['figures'].append(dict(svg=own.read_text(encoding='utf8'), caption=caption, credit='Eigene Darstellung', after=after))
                    elif name not in planned: errors.append(f'lesson {key}: figure {name} missing')
                elif tag == 'T' and len(parts) == 2: lesson['terms'].append(parts)
                elif tag == 'F' and len(parts) == 2: lesson['quiz'].append(parts)
                elif tag == 'U':
                    exercise = [x.strip() for x in text.split(' | ', 2)]
                    if len(exercise) == 3 and all(exercise): lesson['exercises'].append(exercise)
                    else: errors.append(f'lesson {key}: exercise {text[:30]!r} needs task | hint | solution')
                elif tag == '>': lesson['example'] = text.removeprefix('Beispiel: ')
                elif tag == '!': lesson['remember'] = text.removeprefix('Merke: ')
                elif tag == '?': lesson['pitfall'] = text.removeprefix('Falle: ')
                else: errors.append(f'lesson {key}: unknown line {line[:30]!r}')
            if key in videos: lesson['video'] = videos[key]
            if key not in catalog or key in lessons: errors.append(f'lesson {key}: unknown or duplicate')
            if sum(len(s['points']) for s in lesson['sections']) < 3 or not lesson['remember'] or not lesson['pitfall']: errors.append(f'lesson {key}: incomplete')
            lesson['_src'] = src
            lessons[key] = lesson
    return lessons, videos, planned, credits


def figure_shortfalls(catalog, lessons, subjects):
    """(errors, warnings) for the lessons without a figure: errors in the subjects whose course.json
    entry has "figures": "required", warnings in the others."""
    errors, warnings = [], []
    for key, lesson in lessons.items():
        subject = catalog.get(key, {}).get('subject')
        if lesson['figures'] or subject not in subjects: continue
        (errors if subjects[subject].get('figures') == 'required' else warnings).append(f'lesson {key}: no figure (B line)')
    return errors, warnings


def check_format_shares(course, catalog, questions):
    """An exam's formatShare ({"i-iii": 0.6}: at most floor(share x count) questions of that answer
    format per draw, app/src/exam.js) must name a format the course uses and leave enough other
    questions (whole passages for a grouped exam, which may take it past count; the cap then
    counts the questions drawn) to fill the exam without breaking the cap. The check fills
    greedily, fewest capped questions first, file order among equals. That is cautious: it may refuse
    a pool that another choice of passages could fill, but a pool it accepts the app can always fill,
    because the app's last attempt draws in the same order (app/src/exam.js)."""
    errors = []
    for exam in course['exams']:
        shares = exam.get('formatShare')
        if not shares: continue
        pool = [q for q in questions if catalog.get(q['cat'], {}).get('subject') in exam['subjects']]
        n = min(exam['count'], len(pool))
        for fmt, share in shares.items():
            if not (isinstance(share, (int, float)) and 0 <= share <= 1): errors.append(f'exam {exam["name"]}: formatShare {fmt} must be 0..1')
            elif not any(q.get('format') == fmt for q in questions): errors.append(f'exam {exam["name"]}: formatShare names {fmt}, a format no question has')
        caps = {f: s for f, s in shares.items() if isinstance(s, (int, float))}
        units = list({q.get('passage'): [p for p in pool if p.get('passage') == q.get('passage')] for q in pool}.values()) \
            if exam.get('kind') == 'grouped' else [[q] for q in pool]
        used, filled = collections.Counter(), 0
        for unit in sorted(units, key=lambda u: sum(q.get('format') in caps for q in u)):
            need = collections.Counter(q['format'] for q in unit if q.get('format') in caps)
            total = max(n, filled + len(unit))
            if filled < n and all(used[f] + c <= int(caps[f] * total + 1e-9) for f, c in need.items()):
                used += need; filled += len(unit)
        if filled < n: errors.append(f'exam {exam["name"]}: its pool fills only {filled} of {n} questions within formatShare')
    return errors


def check_facts(f):
    """The fact-learning word lists must fill every offered case count."""
    errors = []
    groups = len(f['ages'])
    for cases in sorted(set(f.get('caseOptions', []) + [f['cases']])):
        per = cases // groups
        if cases % groups: errors.append(f'facts: {cases} cases do not split into {groups} age groups')
        if any(len(s) < per for s in f['nameSets']) or any(len(s) < per for s in f['jobSets']):
            errors.append(f'facts: {cases} cases need {per} names and jobs per set')
        if len(f['diagnoses']) < cases or len(f['traits']) < cases:
            errors.append(f'facts: {cases} cases need {cases} diagnoses and traits')
    if f['cases'] not in f.get('caseOptions', [f['cases']]): errors.append('facts: cases is not one of caseOptions')
    if f.get('female') and not any(j.endswith(f['female']) for s in f['jobSets'] for j in s):
        errors.append('facts: no job has the female suffix')
    return errors


def visibility_errors(visibility):
    """What is wrong with a course's visibility: "public", "signed-in" or {"groups": [names]}."""
    if visibility in ('public', 'signed-in'): return []
    if isinstance(visibility, dict) and set(visibility) == {'groups'} and isinstance(visibility['groups'], list) \
            and 0 < len(visibility['groups']) <= 20 and all(isinstance(g, str) and GROUP.match(g) for g in visibility['groups']):
        return []
    return [f'visibility must be "public", "signed-in" or {{"groups": [names]}}, not {json.dumps(visibility)}']


def build(course_dir, raise_floors=False):
    course = json.loads((course_dir/'course.json').read_text(encoding='utf8'))
    print(f"== course {course['id']} ==")
    catalog = {}
    for line in (course_dir/'catalog.tsv').read_text(encoding='utf8').splitlines():
        key, subject, section, topic = line.split('\t')
        catalog[key] = dict(subject=subject, section=section, topic=topic)
    errors = visibility_errors(course.get('visibility'))
    subjects = {s['name']: s for s in course['subjects']}
    for key, entry in catalog.items():
        if entry['subject'] not in subjects: errors.append(f'{key}: subject {entry["subject"]!r} not in course.json')
    questions, passages = read_questions(course_dir, catalog, errors)
    asked = collections.Counter(q['cat'] for q in questions)
    background = {n for n, s in subjects.items() if s.get('background')}
    for name, subject in subjects.items():
        tips = subject.get('tips', [])
        if not isinstance(tips, list) or not all(isinstance(x, str) and x.strip() for x in tips):
            errors.append(f'subject {name!r}: tips must be a list of non-empty strings')
    errors += [f'{q["id"]}: {catalog[q["cat"]]["subject"]} is background reading without questions' for q in questions if catalog.get(q['cat'], {}).get('subject') in background]
    uncovered = [k for k, e in catalog.items() if not asked[k] and not (subjects.get(e['subject'], {}).get('generated') or e['subject'] in background)]
    position = collections.Counter(LETTERS[q['a']] for q in questions if q['a'] is not None)
    per_subject = collections.Counter(catalog[q['cat']]['subject'] for q in questions if q['cat'] in catalog)
    print(f'{len(questions)} questions | {dict(per_subject)}')
    print(f'catalog coverage: {len(catalog) - len(uncovered)}/{len(catalog)} topics' + (f' | missing: {uncovered}' if uncovered else ''))
    print(f'arithmetic checks: {sum(1 for q in questions if q.get("checked"))} | position of the correct option: {dict(sorted(position.items()))}')
    lessons, videos, planned, credits = read_lessons(course_dir, course['id'], catalog, errors)
    without_lesson = [k for k in catalog if k not in lessons]
    full = sum(1 for l in lessons.values() if l['goals'] and l['quiz'])
    print(f'lessons: {len(lessons)}/{len(catalog)} ({full} in full format, {sum(len(l["figures"]) for l in lessons.values())} figures)'
          + (f' | missing: {without_lesson}' if without_lesson else '') + f' | videos: {len(videos)}')
    figure_errors, figure_warnings = figure_shortfalls(catalog, lessons, subjects)
    errors += figure_errors + notation_rule.check(course_dir)
    if figure_warnings: print(f'warning: {len(figure_warnings)} lessons without a figure: {", ".join(w.split()[1].rstrip(":") for w in figure_warnings)}')
    if planned:
        pending = sorted(set(planned) - set(credits))
        print(f'external figures: {len(credits)} fetched' + (f' | not fetched yet (scripts/fetch_figures.py): {pending}' if pending else ''))
    for exam in course['exams']:
        pool = [q for q in questions if catalog.get(q['cat'], {}).get('subject') in exam['subjects']]
        if exam.get('kind') != 'facts' and len(pool) < exam['count']: errors.append(f'exam {exam["name"]}: only {len(pool)} of {exam["count"]} questions')
    if course.get('facts'): errors += check_facts(course['facts'])
    errors += check_format_shares(course, catalog, questions)
    targets, pools = coverage.check(course_dir, course, catalog, lessons, questions, passages, errors, raise_floors)
    cues = cue_rule.check(course_dir, [s['name'] for s in course['subjects']], catalog, questions, errors, raise_floors)
    longest = {r['subject']: f'{r["k"]}/{r["n"]}' for r in cues}
    print(f'correct option the longest: {longest}')
    report = None
    if targets is not None:
        gaps = sum(max(0, t['min'] - t['count']) for t in targets)
        print(f'coverage: {len(targets)} targets, {sum(t["count"] >= t["min"] for t in targets)} at their minimum, sum of the gaps {gaps}')
        report = coverage.report(course, targets, pools) + '\n' + cue_rule.report(cues, coverage.table)
    summary = course_summary.markdown(course, catalog, questions, lessons)
    for q in questions:
        q.pop('labels', None); q.pop('chart', None)
    render_markup(course_dir, questions, passages, lessons, errors)
    if not errors: optimize_figures(questions, lessons, errors)
    if errors or without_lesson or uncovered:
        print('\n'.join(errors))
        return None
    # Printable collections of lessons: one per subject (f1, f2 …) and one per section (s01 …) where a subject has several.
    sheets = []
    for i, subject in enumerate(course['subjects'], 1):
        keys = [k for k in catalog if catalog[k]['subject'] == subject['name']]
        if not keys: continue
        sheets.append(dict(id=f'f{i}', subject=subject['name'], title=subject['name'], keys=keys))
        sections = list(dict.fromkeys(catalog[k]['section'] for k in keys))
        if len(sections) > 1:
            for section in sections:
                sheets.append(dict(id=f's{len(sheets):02d}', subject=subject['name'], title=section, keys=[k for k in keys if catalog[k]['section'] == section]))
    built = dict(course, catalog=catalog, questions=questions, passages=passages, lessons=lessons, sheets=sheets)
    return built, report, summary


def pack(course_dir, out):
    """Builds one protected course into out (JSON) for scripts/packs.mjs, which encrypts it."""
    result = build(course_dir)
    if result is None: return 1
    course = result[0]
    if course['visibility'] == 'public':
        print(f'{course["id"]}: a public course belongs in content/courses/, not in a pack'); return 1
    pathlib.Path(out).write_text(json.dumps(course, ensure_ascii=False), encoding='utf8')
    print('OK ->', out)
    return 0


if __name__ == '__main__':
    if '--pack' in sys.argv[1:]:
        at = sys.argv.index('--pack')
        sys.exit(pack(pathlib.Path(sys.argv[at + 1]), sys.argv[at + 2]))
    dirs = [d for d in sorted((ROOT/'content/courses').iterdir()) if (d/'course.json').exists()]
    # Only public courses reach the bundle: a protected one is a pack (content/packs/). Checked
    # before anything is built, so none of its figures is copied into the app.
    hidden = [d.name for d in dirs if json.loads((d/'course.json').read_text(encoding='utf8')).get('visibility') != 'public']
    if hidden:
        print(f'not public: {", ".join(hidden)}. content/courses/ holds public courses only; a protected course is '
              'written in private/courses/<id>/ and packed (node scripts/packs.mjs pack <id>, docs/DESIGN-protected-courses.md)')
        sys.exit(1)
    results = [build(d, '--ratchet' in sys.argv[1:]) for d in dirs]
    if None in results: sys.exit(1)
    courses, reports = [c for c, _, _ in results], [r for _, r, _ in results if r]
    stale = course_summary.update(ROOT/'README.md', {c['id']: s for c, _, s in results}, '--check' in sys.argv[1:])
    if stale: sys.exit(stale)
    if reports:
        (ROOT/'dist').mkdir(exist_ok=True)
        (ROOT/'dist/coverage.md').write_text('# Coverage\n\nGenerated by `make content` from each course\'s `targets.tsv`.\n\n'
                                             + '\n'.join(reports), encoding='utf8')
    out = ROOT/'app/src/data.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dict(courses=courses), ensure_ascii=False), encoding='utf8')
    print('OK ->', out.relative_to(ROOT))
