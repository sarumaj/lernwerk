#!/usr/bin/env python3
"""Notation rule: no plain-text sub- or superscripts in what the learner reads.

KaTeX renders $m_s$ as m with a lowered s; written outside math, m_s or cm^2 reaches the learner as
it is typed. The rule flags, in every shown line of the lesson and question files, a letter followed
by _ and a letter, digit or { (m_s, x_1, U_{eff}) and a letter, digit or ) followed by ^ and a
letter, digit, minus sign, { or ( (x^2, 10^-3, (a+b)^2). Text inside $…$ and $$…$$, code spans
(`…`), fenced code (```), and links (http…) is exempt, as are the lines the learner never sees
(ids, labels, charts, arithmetic checks: I, Y, G, K). Unicode sub- and superscripts (H₂O, m², 10⁻³)
are fine. Run as a script, it prints the findings of the given files.
"""
import pathlib, re, sys

HIDDEN = {'I', 'Y', 'G', 'K'}
PLAIN = re.compile(r'[^\W\d_]_(?:[^\W_]|\{)|(?:[^\W_]|\))\^(?:[^\W_]|[-−{(])')
EXEMPT = re.compile(r'\$\$.*?\$\$|(?<!\\)\$(?:\\.|[^$\\])*?\$|`[^`]*`|https?://\S+')
FENCE = re.compile(r'^(?:\+ )?\s*```')


def findings(text, name):
    """file:line messages for the plain sub- and superscripts in one content file's text."""
    out, fenced = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        tag = line.partition(' ')[0]
        if fenced or tag in HIDDEN or line.startswith('#'): continue
        for m in PLAIN.finditer(EXEMPT.sub(' ', line)):
            out.append(f'{name}:{n}: plain-text sub/superscript {m.group()!r} outside math; write it in $…$ (e.g. $m_s$, $x^2$)')
    return out


def check(course_dir):
    """Findings for every lesson and question file of a course, with paths relative to the course."""
    files = sorted((course_dir/'lessons').glob('*.txt')) + sorted((course_dir/'questions').glob('*/*.txt'))
    return [e for path in files for e in findings(path.read_text(encoding='utf8'), path.relative_to(course_dir).as_posix())]


if __name__ == '__main__':
    found = [e for arg in sys.argv[1:] for e in findings(pathlib.Path(arg).read_text(encoding='utf8'), arg)]
    print('\n'.join(found))
    sys.exit(1 if found else 0)
