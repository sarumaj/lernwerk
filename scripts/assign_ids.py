#!/usr/bin/env python3
"""Gives every question without an id line (`I <id>`) a stable id and writes it into the file.

Run it after adding questions: `python3 scripts/assign_ids.py [course-id ...]` (default: all).
Questions that have an id keep it, wherever they move. A new question gets `<key>-<six random hex
digits>`: random rather than counted or hashed, so a deleted question's id (and the progress stored
under it) never passes to a new one. The id line is written directly below `#KEY`; the rest of the
file is left byte for byte as it was.

The questions that existed before ids were explicit carry the positional ids the build used until
then (`<key>-<n>`, n counting the questions of a key in build order), so progress stored under those
ids still points at the same questions.
"""
import pathlib, re, secrets, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def question_files(course_dir):
    """Question files in build order (module number, then file name)."""
    return sorted(course_dir.glob('questions/*/*.txt'), key=lambda p: (int(p.parent.name), p.name))


def block_ids(lines):
    """The ids of a question block (normally one)."""
    return [line[2:].strip() for line in lines[1:] if line.startswith('I ')]


def assign(course_dir):
    """Adds missing ids in place and returns how many were added."""
    # The separators are kept (capturing split), so joining the parts gives back the file unchanged.
    parsed = {p: re.split(r'(\n\s*\n)', p.read_text(encoding='utf8')) for p in question_files(course_dir)}
    taken = {qid for parts in parsed.values() for part in parts[::2] for qid in block_ids(part.strip().split('\n'))}
    added = 0
    for path, parts in parsed.items():
        changed = False
        for n in range(0, len(parts), 2):
            lines = parts[n].split('\n')
            first = next((i for i, line in enumerate(lines) if line.strip()), None)
            if first is None or not lines[first].startswith('#') or block_ids(lines[first:]): continue
            key = lines[first][1:].strip()
            qid = f'{key}-{secrets.token_hex(3)}'
            while qid in taken: qid = f'{key}-{secrets.token_hex(3)}'
            taken.add(qid)
            lines.insert(first + 1, f'I {qid}')
            parts[n], changed, added = '\n'.join(lines), True, added + 1
        if changed: path.write_text(''.join(parts), encoding='utf8')
    return added


if __name__ == '__main__':
    names = sys.argv[1:] or sorted(d.name for d in (ROOT/'content/courses').iterdir() if (d/'course.json').exists())
    for name in names:
        print(f'{name}: {assign(ROOT/"content/courses"/name)} ids added')
