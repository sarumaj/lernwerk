"""The counts in README.md (lessons, questions, figures, videos per course), written by the build.

README.md holds each course's summary between two marker lines:
    <!-- counts:<course id> -->
    ...
    <!-- /counts:<course id> -->
`make content` (scripts/build_content.py) rewrites what is between them; with `--check` (CI) the
build fails instead when README.md differs from what it would write. So the numbers in the README
cannot go stale; do not edit them by hand.
"""
import re, textwrap

from coverage_rule import table


def markdown(course, catalog, questions, lessons):
    """The summary of one course: a table per part (an exam's subjects, then the subjects no exam
    draws from) and the totals."""
    subject_of = lambda key: catalog.get(key, {}).get('subject')
    parts = [(e, e['subjects']) for e in course['exams']]
    examined = {s for _, names in parts for s in names}
    parts += [(None, [s['name']]) for s in course['subjects'] if s['name'] not in examined]
    rows = []
    for exam, names in parts:
        asked = [q for q in questions if subject_of(q['cat']) in names]
        if exam and exam.get('kind') == 'facts': count = 'generated in the app'
        elif not asked: count = 'none'
        elif exam and exam.get('kind') == 'grouped': count = f'{len(asked)} ({len({q.get("passage") for q in asked})} texts)'
        else: count = str(len(asked))
        rows.append([', '.join(names), sum(1 for k in lessons if subject_of(k) in names), count])
    figures = [f for l in lessons.values() for f in l['figures']]
    external = sum(1 for f in figures if f.get('link'))
    videos = sum(1 for l in lessons.values() if l.get('video'))
    test_day = course.get('testDay', [])
    exams = {e['name']: e for e in course['exams']}
    day_items = sum(exams[s['exam']]['count'] for s in test_day if 'exam' in s)
    day_minutes = sum(exams[s['exam']]['minutes'] for s in test_day if 'exam' in s) \
        + sum(course.get('facts', {}).get('minutes', 0) for s in test_day if 'memorize' in s)
    breaks = sum(1 for s in test_day if 'break' in s)
    bullets = [f'{len(lessons)} lessons, each with goals, introduction, sections, terms, example, key point, pitfall '
               f'and self-test; {len(figures)} figures ({external} of them from Wikimedia Commons); {videos} embedded '
               'videos. Every lesson is also a PDF study sheet (Lernzettel).',
               f'{len(questions)} questions, each with a worked solution and a note on every wrong option. '
               f'{sum(1 for q in questions if q.get("checked"))} carry an arithmetic check that the build evaluates.']
    if test_day:
        bullets.append(f'All {len(course["exams"])} task groups can be simulated with their real size and time, and the '
                       f'whole test day runs in the order of the test ({day_items} questions, {day_minutes} minutes, '
                       f'{breaks} break{"" if breaks == 1 else "s"}).')
        grouped = [e['name'] for e in course['exams'] if e.get('kind') == 'grouped']
        if grouped:
            bullets[-1] = bullets[-1][:-1] + (f'; {", ".join(grouped)} takes whole reading passages, so it may have a few '
                                              'questions more, each with the same time.')
    lines = [table(['Part', 'Lessons', 'Questions'], rows), '']
    lines += [textwrap.fill(b, 100, initial_indent='- ', subsequent_indent='  ', break_on_hyphens=False) for b in bullets]
    return '\n'.join(lines)


def marks(course_id):
    return f'<!-- counts:{course_id} -->', f'<!-- /counts:{course_id} -->'


def splice(text, course_id, block):
    """README text with the course's block between its markers; ValueError without both markers."""
    start, end = marks(course_id)
    found = re.search(re.escape(start) + r'\n.*?' + re.escape(end), text, flags=re.S)
    if not found: raise ValueError(f'README.md has no "{start}" … "{end}" lines')
    return text[:found.start()] + f'{start}\n\n{block}\n\n{end}' + text[found.end():]


def update(path, blocks, check):
    """Writes the blocks ({course id: markdown}) into README.md, or with check only compares.
    Returns an error message, or None. Without README.md (the image's build copies only scripts/
    and content/) there is nothing to write; --check still needs it."""
    if not path.exists():
        return 'README.md is missing' if check else None
    text = path.read_text(encoding='utf8')
    try:
        new = text
        for course_id, block in blocks.items(): new = splice(new, course_id, block)
    except ValueError as err:
        return str(err)
    if new == text: return None
    if check: return 'README.md: its course counts are out of date (run make content and commit README.md)'
    path.write_text(new, encoding='utf8')
    return None
