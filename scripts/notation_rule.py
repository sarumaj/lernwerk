#!/usr/bin/env python3
r"""Notation rule: formulas, exponents, indices and chemical formulas are KaTeX math, never plain text.

KaTeX renders $m_s$ as m with a lowered s; written outside math, m_s or cm^2 reaches the learner as
it is typed, and Unicode look-alikes (x², v₀, √2, H₂O) are half-way notation the course does not
use. The rule flags, in every shown line of the lesson and question files:

- a letter followed by _ and a letter, digit or { (m_s, x_1, U_{eff}) and a letter, digit or )
  followed by ^ and a letter, digit, minus sign, { or ( (x^2, 10^-3, (a+b)^2);
- any Unicode sub- or superscript character and any root sign (x², 10⁻³, m², v₀, H₂O, Na⁺, √2):
  write $x^2$, $10^{-3}$, $\text{m}^2$, $v_0$, $\ce{H2O}$, $\ce{Na+}$, $\sqrt{2}$; units are no
  exception, a value with a unit goes whole into math ($12\ \text{m}^2$);
- a number written straight before a variable (3x, 0,5a, 2π, 10b): a product with a variable is
  a formula ($3x + 12$, $2\pi r$). A hyphen after it marks a word (3d-Orbitale) and is not flagged.

Text inside $…$ and $$…$$, code spans (`…`), fenced code (```), and links (http…) is exempt, as are
the lines the learner never sees (ids, labels, charts, arithmetic checks: I, Y, G, K). Number-only
arithmetic without exponents or roots (3 + 4 · 2 = 11, 400 m : 80 s = 5 m/s) may stay plain.
The plain-text fields (course.json's strings: the mascot's tips, module texts, sources; the catalogue's
section and lesson titles) have no math renderer, so they may hold no Unicode sub- or superscript or
root either: say it in words there ("602 Trilliarden", "NAD"). Charts and tables (G lines) are
drawings like the figures and keep their Unicode units.
Run as a script, it prints the findings of the given files.
"""
import json, pathlib, re, sys

HIDDEN = {'I', 'Y', 'G', 'K'}
PLAIN = re.compile(r'[^\W\d_]_(?:[^\W_]|\{)|(?:[^\W_]|\))\^(?:[^\W_]|[-−{(])')
EXEMPT = re.compile(r'\$\$.*?\$\$|(?<!\\)\$(?:\\.|[^$\\])*?\$|`[^`]*`|https?://\S+')
FENCE = re.compile(r'^(?:\+ )?\s*```')
UNICODE = re.compile('[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁱⁿˣʸᵃᵇᶜᵈᵉᶠᵍʰʲᵏˡᵐᵒᵖʳˢᵗᵘᵛʷᶻ₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵢᵣᵤᵥ√∛∜]+')
COEF = re.compile(r'(?<![\w,.\-])\d+(?:,\d+)?[a-zα-ω](?![\w-])')


def findings(text, name):
    """file:line messages for the plain sub- and superscripts in one content file's text."""
    out, fenced = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        tag = line.partition(' ')[0]
        if fenced or tag in HIDDEN or line.startswith('#'): continue
        shown = EXEMPT.sub(' ', line)
        for m in PLAIN.finditer(shown):
            out.append(f'{name}:{n}: plain-text sub/superscript {m.group()!r} outside math; write it in $…$ (e.g. $m_s$, $x^2$)')
        for m in UNICODE.finditer(shown):
            out.append(f'{name}:{n}: Unicode sub/superscript or root {m.group()!r} outside math; write it in $…$ '
                       r'(e.g. $x^2$, $10^{-3}$, $\text{m}^2$, $\sqrt{2}$, $\ce{H2O}$)')
        for m in COEF.finditer(shown):
            out.append(f'{name}:{n}: number times a variable {m.group()!r} outside math; write the formula in $…$ (e.g. $3x + 12$)')
    return out


def plain_findings(course, catalog_text):
    """Messages for Unicode sub/superscripts and roots in course.json's strings and catalog.tsv's titles."""
    out = []
    def walk(value, path):
        if isinstance(value, str):
            out.extend(f'course.json {path}: Unicode sub/superscript or root {m.group()!r} in a plain-text field; '
                       'write it in words (no math is rendered there)' for m in UNICODE.finditer(value))
        elif isinstance(value, list):
            for i, v in enumerate(value): walk(v, f'{path}[{i}]')
        elif isinstance(value, dict):
            for k, v in value.items(): walk(v, f'{path}.{k}' if path else k)
    walk(course, '')
    for n, line in enumerate(catalog_text.splitlines(), 1):
        out.extend(f'catalog.tsv:{n}: Unicode sub/superscript or root {m.group()!r} in a title; write it in words '
                   '(no math is rendered there)' for m in UNICODE.finditer(line))
    return out


def check(course_dir):
    """Findings for every lesson and question file of a course and its plain-text fields, with paths
    relative to the course."""
    files = sorted((course_dir/'lessons').glob('*.txt')) + sorted((course_dir/'questions').glob('*/*.txt'))
    out = [e for path in files for e in findings(path.read_text(encoding='utf8'), path.relative_to(course_dir).as_posix())]
    course = json.loads((course_dir/'course.json').read_text(encoding='utf8'))
    return out + plain_findings(course, (course_dir/'catalog.tsv').read_text(encoding='utf8'))


if __name__ == '__main__':
    found = [e for arg in sys.argv[1:] for e in findings(pathlib.Path(arg).read_text(encoding='utf8'), arg)]
    print('\n'.join(found))
    sys.exit(1 if found else 0)
