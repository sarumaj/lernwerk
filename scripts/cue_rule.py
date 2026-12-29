#!/usr/bin/env python3
"""Answer-length cue: within a subject, the correct option must not be the longest option more
often than chance allows.

A test-wise guesser picks the longest option. Per subject of the course, the rule counts the
questions whose correct option is strictly longer (in visible characters: the source without LaTeX
commands, braces, Markdown marks and spaces) than each of
the other four. Under chance that happens for at most one question in five, so the count is
compared with LIMIT(n): the largest count that chance (binomial, p = 1/5) still reaches with a
probability of at least 5 %. What a subject has above that is its excess.

cues.tsv (tab-separated; lines starting with # are comments; header `subject ceiling`) holds the
excess each subject may have, for the subjects that still carry the cue from before the rule. It
works like the coverage floors, the other way round: a subject without a row has the ceiling 0. A
course with a targets.tsv must keep the file (at least its header), so it cannot be dropped and
brought back with higher ceilings.
The build fails when a subject's excess is above its ceiling (new questions made the cue worse) and
when it is below (the ceiling must come down: `make ratchet`). `--compare OLD NEW` fails if NEW
raises a ceiling or adds one (CI compares a pull request with its base, when the base has a
cues.tsv), so ceilings only fall.
The report (dist/coverage.md) shows every subject.
"""
import math, os, re, sys

P_CHANCE = 1 / 5
ALPHA = 0.05
HEADER = ['subject', 'ceiling']


def limit(n):
    """The largest count k with P(X >= k) >= ALPHA for X ~ Bin(n, P_CHANCE): what chance still explains."""
    tail = 1.0  # P(X >= k), starting at k = 0
    for k in range(n + 1):
        if tail < ALPHA: return k - 1
        tail -= math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
                         + k * math.log(P_CHANCE) + (n - k) * math.log(1 - P_CHANCE))  # P(X = k), in logs for large n
    return n


MARKUP = re.compile(r'\\[A-Za-z]+|[${}^_*`\\]|\s+')


def visible_length(text):
    """Length of an option as read: LaTeX commands, braces, $, Markdown marks and spaces left out, so
    $\\frac{m}{V}$ counts its two letters, not its source."""
    return len(MARKUP.sub('', text))


def longest_correct(q):
    """True if the correct option is strictly longer (visible_length) than every other option."""
    lengths = [visible_length(o) for o in q['opts']]
    return q['a'] is not None and all(lengths[q['a']] > l for i, l in enumerate(lengths) if i != q['a'])


def read_ceilings(text, errors=None, name='cues.tsv'):
    lines = [l for l in text.splitlines() if l.strip() and not l.startswith('#')]
    ceilings = {}
    if not lines: return ceilings
    if lines[0].split('\t') != HEADER:
        if errors is not None: errors.append(f'{name}: header must be {" ".join(HEADER)}')
        return ceilings
    for line in lines[1:]:
        subject, _, value = line.partition('\t')
        if not value.strip().isdigit() or subject in ceilings:
            if errors is not None: errors.append(f'{name}: bad or duplicate row {line!r}')
            continue
        ceilings[subject] = int(value)
    return ceilings


def check(course_dir, subjects, catalog, questions, errors, ratchet=False):
    """Counts the cue per subject (in course.json order) and checks it against cues.tsv.
    Returns the rows for the report. ratchet lowers the ceilings to today's excess, provided
    errors holds nothing and no subject is above its ceiling."""
    path = course_dir/'cues.tsv'
    if not path.exists() and (course_dir/'targets.tsv').exists():
        errors.append(f'{path.name} missing: a course with a targets.tsv keeps one, at least its header line')
    ceilings = read_ceilings(path.read_text(encoding='utf8'), errors) if path.exists() else {}
    rows = []
    for subject in subjects:
        pool = [q for q in questions if catalog.get(q['cat'], {}).get('subject') == subject]
        if not pool: continue
        n, k = len(pool), sum(map(longest_correct, pool))
        rows.append(dict(subject=subject, n=n, k=k, limit=limit(n), excess=max(0, k - limit(n)), ceiling=ceilings.get(subject, 0)))
    for subject in ceilings:
        if subject not in subjects: errors.append(f'cues.tsv: unknown subject {subject!r}')
    if ratchet and not errors and all(r['excess'] <= r['ceiling'] for r in rows) and any(r['excess'] < r['ceiling'] for r in rows):
        write(path, {r['subject']: r['excess'] for r in rows if r['excess']})
        print('cue ceilings lowered: ' + ', '.join(r['subject'] for r in rows if r['excess'] < r['ceiling']))
        for r in rows: r['ceiling'] = r['excess']
    for r in rows:
        if r['excess'] > r['ceiling']:
            errors.append(f'answer-length cue: {r["subject"]}: the correct option is the longest in {r["k"]} of {r["n"]} '
                          f'questions, chance explains {r["limit"]}; excess {r["excess"]} is above its ceiling {r["ceiling"]} '
                          '(shorten the correct options or lengthen the distractors)')
        elif r['excess'] < r['ceiling']:
            errors.append(f'answer-length cue: {r["subject"]}: excess {r["excess"]}, lower its ceiling from {r["ceiling"]} (make ratchet)')
    return rows


def write(path, ceilings):
    """Rewrites cues.tsv with the given ceilings, keeping its comment lines."""
    old = path.read_text(encoding='utf8').splitlines() if path.exists() else []
    lines = [l for l in old if l.startswith('#')] + ['\t'.join(HEADER)] + [f'{s}\t{c}' for s, c in ceilings.items()]
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text('\n'.join(lines) + '\n', encoding='utf8')
    os.replace(tmp, path)


def report(rows, table):
    """The cue section of the coverage report; table is coverage_rule.table."""
    return '\n'.join(['### Answer-length cue', '',
                      'Correct = questions whose correct option is the longest; Chance = the most that chance',
                      f'explains (binomial, p = 1/5, {ALPHA:.0%}); Excess = Correct − Chance; Ceiling = cues.tsv (only falls).', '',
                      table(['Subject', 'Items', 'Correct', 'Share', 'Chance', 'Excess', 'Ceiling'],
                            [[r['subject'], r['n'], r['k'], f'{r["k"] / r["n"]:.0%}', r['limit'], r['excess'], r['ceiling']] for r in rows]), ''])


def raised(old_text, new_text):
    """Subjects whose ceiling the new cues.tsv raises (a missing row is 0)."""
    old, new = read_ceilings(old_text), read_ceilings(new_text)
    return [f'{s}: ceiling {old.get(s, 0)} raised to {c}' for s, c in new.items() if c > old.get(s, 0)]


if __name__ == '__main__':
    if len(sys.argv) != 4 or sys.argv[1] != '--compare': sys.exit('usage: cue_rule.py --compare OLD NEW')
    old = open(sys.argv[2], encoding='utf8').read()
    found = raised(old, open(sys.argv[3], encoding='utf8').read())
    for line in found: print(f'{sys.argv[3]}: {line}')
    sys.exit(1 if found else 0)
