#!/usr/bin/env python3
"""Coverage rule: every official target of a course is named in targets.tsv and has its questions.

targets.tsv (tab-separated, one row per target; lines starting with # are comments, the first other
line is the header):
    id      unique target id, e.g. NW-PO2
    group   test group as numbered in the official structure (1-8), or - for strategy topics
    topic   the target's wording in its source
    source  a source id from sources.tsv, - for this project's own assumption (conf A)
    page    page or section in the source, - if none
    conf    O official primary source, S secondary source, A own assumption
    keys    catalog keys, comma-separated; * and ? match like in file names (MN* = MN1 ... MN4)
    floor   questions there are at least; raised by `--ratchet`, never lowered
    min     questions the target should have (the audit's minimum); the gap shows in the report
    form    optional filter of the counted questions:
              format:<x> / tag:<x>  questions with that label on their Y line (Y format:i-iii)
              chart:<t>             questions with a G graphic of type t (chart:any: any graphic)
              words:<n>[-<m>]       questions whose stimulus (X lines or passage) has n (to m) words
              setting:<path>=<v>    course.json value at the dotted path (list items by number,
                                    testDay.6.exam); v is read as JSON if it parses, else as text;
                                    counts 1 if it matches

sources.tsv: id, conf, url, title (url - for a source without one).

Fails on: a malformed row, a duplicate id, a key pattern that matches no catalog key, a key without
a lesson, a catalog key that no target names, an unknown source, an official (O) target whose
source is not official or has no URL, and a count that differs from its floor. Below the floor means
questions were lost; above it means the floor must rise (`make ratchet`), so floors only go up.
Warns while an exam's question pool is smaller than four test days (4 x its count).

`python3 scripts/build_content.py --ratchet` (make ratchet) raises every floor to today's count,
only when the content has no other error. `python3 scripts/coverage_rule.py --compare OLD NEW`
fails if NEW lowers a floor or drops a target of OLD (CI compares a pull request with its base).
"""
import fnmatch, json, os, re, sys, textwrap

COLUMNS = ['id', 'group', 'topic', 'source', 'page', 'conf', 'keys', 'floor', 'min', 'form']
LABEL = re.compile(r'^(format|tag|source):[a-z0-9-]+$')
FORM = re.compile(r'^((format|tag):[a-z0-9-]+|chart:[a-z]+|words:[0-9]+(-[0-9]+)?|setting:[A-Za-z0-9_.-]+=.+)$')
GROUPS = {str(n) for n in range(1, 9)} | {'-'}
POOL_DAYS = 4


def read_tsv(path, errors, columns):
    """Rows of a tab-separated file with a header line, as dicts; comment lines (#) are skipped."""
    lines = [l for l in path.read_text(encoding='utf8').splitlines() if l.strip() and not l.startswith('#')]
    if not lines or lines[0].split('\t') != columns:
        errors.append(f'{path.name}: header must be {" ".join(columns)}')
        return []
    rows = []
    for n, line in enumerate(lines[1:], 2):
        cells = line.split('\t')
        cells += [''] * (len(columns) - len(cells))
        if len(cells) != len(columns): errors.append(f'{path.name}: row {n} has {len(cells)} columns'); continue
        rows.append(dict(zip(columns, (c.strip() for c in cells))))
    return rows


def read_sources(path, errors):
    sources = {}
    for r in read_tsv(path, errors, ['id', 'conf', 'url', 'title']) if path.exists() else []:
        if not r['id'] or r['id'] in sources: errors.append(f'source {r["id"]!r}: missing or duplicate id')
        else: sources[r['id']] = r
    return sources


def read_targets(path, catalog, sources, errors):
    """Parses and validates targets.tsv; returns the targets with their keys expanded."""
    targets, seen = [], set()
    for row in read_tsv(path, errors, COLUMNS):
        tid = row['id']
        if not tid or tid in seen: errors.append(f'target {tid!r}: missing or duplicate id'); continue
        seen.add(tid)
        if row['group'] not in GROUPS: errors.append(f'target {tid}: group {row["group"]!r} is not 1-8 or -')
        if row['conf'] not in ('O', 'S', 'A'): errors.append(f'target {tid}: conf must be O, S or A')
        source = sources.get(row['source'])
        if row['source'] != '-' and not source: errors.append(f'target {tid}: source {row["source"]!r} not in sources.tsv')
        if row['conf'] == 'O' and not (source and source['conf'] == 'O' and source['url'].startswith('http')):
            errors.append(f'target {tid}: an official target needs an official source with a URL')
        if row['conf'] != 'A' and row['source'] == '-': errors.append(f'target {tid}: only an assumption (A) may have no source')
        if row['form'] and not FORM.match(row['form']): errors.append(f'target {tid}: unknown form {row["form"]!r}'); continue
        try: row['floor'], row['min'] = int(row['floor']), int(row['min'])
        except ValueError: errors.append(f'target {tid}: floor and min must be whole numbers'); continue
        keys = []
        for pattern in filter(None, (p.strip() for p in row['keys'].split(','))):
            matched = [k for k in catalog if fnmatch.fnmatchcase(k, pattern)]
            if not matched: errors.append(f'target {tid}: key {pattern} matches no catalog key')
            keys += [k for k in matched if k not in keys]
        if not keys: errors.append(f'target {tid}: no keys')
        targets.append(dict(row, keys=keys, patterns=row['keys']))
    return targets


def stimulus_words(q, passages):
    text = ' '.join(q.get('stem', []))
    if q.get('passage') in passages: text += ' ' + ' '.join(passages[q['passage']]['text'])
    return len(text.split())


MISSING = object()


def setting(course, path):
    """The course.json value at a dotted path (numbers index lists), MISSING if there is none."""
    value = course
    for part in path.split('.'):
        if isinstance(value, dict) and part in value: value = value[part]
        elif isinstance(value, list) and part.isdigit() and int(part) < len(value): value = value[int(part)]
        else: return MISSING
    return value


def parse_value(text):
    try: return json.loads(text)
    except ValueError: return text


def count(target, course, questions, passages):
    """How many questions (or, for a setting, 0 or 1) the target has today."""
    kind, _, arg = target['form'].partition(':')
    if kind == 'setting':
        path, _, want = arg.partition('=')
        value = setting(course, path)
        return int(value is not MISSING and value == parse_value(want))
    pool = [q for q in questions if q['cat'] in target['keys']]
    if kind in ('format', 'tag'): return sum(target['form'] in q.get('labels', ()) for q in pool)
    if kind == 'chart': return sum(bool(q.get('chart')) and arg in ('any', q['chart']) for q in pool)
    if kind == 'words':
        lo, _, hi = arg.partition('-')
        return sum(int(lo) <= stimulus_words(q, passages) <= (int(hi) if hi else float('inf')) for q in pool)
    return len(pool)


def check(course_dir, course, catalog, lessons, questions, passages, errors, raise_floors=False):
    """Applies the coverage rule to a built course. Returns (targets with counts, pool rows, warnings);
    targets is None when the course has no targets.tsv. raise_floors raises the floors in
    targets.tsv to today's counts, provided errors holds nothing and no count is below its floor."""
    path = course_dir/'targets.tsv'
    if not path.exists(): return None, [], []
    sources = read_sources(course_dir/'sources.tsv', errors)
    for sid, s in sources.items():
        if s['conf'] not in ('O', 'S'): errors.append(f'source {sid}: conf must be O or S')
    targets = read_targets(path, catalog, sources, errors)
    named = {k for t in targets for k in t['keys']}
    for key in catalog:
        if key not in named: errors.append(f'{key}: no target in targets.tsv names it')
    for t in targets:
        for key in t['keys']:
            if key not in lessons: errors.append(f'target {t["id"]}: {key} has no lesson')
        t['count'] = count(t, course, questions, passages)
    if raise_floors and not errors and all(t['count'] >= t['floor'] for t in targets):
        raised = ratchet(path, {t['id']: t['count'] for t in targets})
        print(f'floors raised: {", ".join(raised) or "none"}')
        for t in targets: t['floor'] = max(t['floor'], t['count'])
    for t in targets:
        if t['count'] < t['floor']: errors.append(f'target {t["id"]}: {t["count"]} questions, below its floor {t["floor"]}')
        elif t['count'] > t['floor']: errors.append(f'target {t["id"]}: {t["count"]} questions, raise its floor from {t["floor"]} (make ratchet)')
    pools, warnings = [], []
    for exam in course['exams']:
        if exam.get('kind') == 'facts': continue
        size = sum(1 for q in questions if catalog.get(q['cat'], {}).get('subject') in exam['subjects'])
        pools.append(dict(name=exam['name'], count=exam['count'], pool=size))
        if size < POOL_DAYS * exam['count']:
            warnings.append(f'exam {exam["name"]}: pool {size} is under {POOL_DAYS} test days ({POOL_DAYS * exam["count"]})')
    return targets, pools, warnings


def table(header, rows):
    """A Markdown table with its pipes aligned in the source."""
    cells = [header] + [[str(c) for c in r] for r in rows]
    width = [max(len(r[i]) for r in cells) for i in range(len(header))]
    line = lambda r: '| ' + ' | '.join(c.ljust(w) for c, w in zip(r, width)) + ' |'
    return '\n'.join([line(header), '|' + '|'.join('-' * (w + 2) for w in width) + '|'] + [line(r) for r in cells[1:]])


def status(t):
    return 'OK' if t['count'] >= t['min'] else 'GAP' if t['count'] == 0 else 'THIN'


def report(course, targets, pools, warnings):
    """The coverage report of one course in Markdown (dist/coverage.md)."""
    gaps = sum(max(0, t['min'] - t['count']) for t in targets)
    by_status = {s: sum(status(t) == s for t in targets) for s in ('OK', 'THIN', 'GAP')}
    out = [f'## {course["title"]}', '',
           f'{len(targets)} targets: {by_status["OK"]} OK, {by_status["THIN"]} thin, {by_status["GAP"]} without a '
           f'question.', f'Sum of the gaps: {gaps} (one question can close the gap of several targets).', '']
    out += ['### Question pools', '', table(['Exam', 'Items', 'Pool', f'{POOL_DAYS} days', 'Test days'],
            [[p['name'], p['count'], p['pool'], POOL_DAYS * p['count'], f'{p["pool"] / p["count"]:.1f}'] for p in pools]), '']
    if warnings: out += [f'{len(warnings)} of {len(pools)} pools are under {POOL_DAYS} test days.', '']
    out += ['### Targets', '', 'Q = questions today, Floor = the ratchet, Min = the aim, Gap = Min − Q.', '',
            table(['Target', 'Group', 'Topic', 'Keys', 'Form', 'Q', 'Floor', 'Min', 'Gap', 'Status', 'Conf', 'Source'],
                  [[t['id'], t['group'], t['topic'], t['patterns'], t['form'] or '–', t['count'], t['floor'], t['min'],
                    max(0, t['min'] - t['count']), status(t), t['conf'], f'{t["source"]} {t["page"]}'.replace(' -', '')]
                   for t in targets]), '']
    assumed = [t['id'] for t in targets if t['conf'] == 'A']
    if assumed: out += ['### Own assumptions (conf A)', '', textwrap.fill(', '.join(assumed), 100, break_on_hyphens=False), '']
    return '\n'.join(out)


def ratchet(path, counts):
    """Raises the floor of every target in targets.tsv to its count; returns the ids raised."""
    lines, raised, header = path.read_text(encoding='utf8').split('\n'), [], None
    for n, line in enumerate(lines):
        if not line.strip() or line.startswith('#'): continue
        cells = line.split('\t')
        if header is None: header = cells; continue
        tid, i = cells[0].strip(), header.index('floor')
        if tid in counts and counts[tid] > int(cells[i]):
            cells[i] = str(counts[tid]); lines[n] = '\t'.join(cells); raised.append(tid)
    if raised:
        tmp = path.with_name(path.name + '.tmp')
        tmp.write_text('\n'.join(lines), encoding='utf8')
        os.replace(tmp, path)
    return raised


def floor_drops(old_text, new_text):
    """Targets of the old targets.tsv that the new one drops or whose floor it lowers."""
    def floors(text):
        rows = read_tsv_text(text)
        return {r['id']: int(r['floor']) for r in rows if r.get('floor', '').isdigit()}
    old, new = floors(old_text), floors(new_text)
    return [f'{tid}: dropped' if tid not in new else f'{tid}: floor {floor} lowered to {new[tid]}'
            for tid, floor in old.items() if tid not in new or new[tid] < floor]


def read_tsv_text(text):
    lines = [l for l in text.splitlines() if l.strip() and not l.startswith('#')]
    if not lines: return []
    header = lines[0].split('\t')
    return [dict(zip(header, (c.strip() for c in l.split('\t')))) for l in lines[1:]]


if __name__ == '__main__':
    if len(sys.argv) != 4 or sys.argv[1] != '--compare': sys.exit('usage: coverage_rule.py --compare OLD NEW')
    old, new = (open(p, encoding='utf8').read() for p in sys.argv[2:])
    drops = floor_drops(old, new)
    for line in drops: print(f'{sys.argv[3]}: {line}')
    sys.exit(1 if drops else 0)

