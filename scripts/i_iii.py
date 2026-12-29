#!/usr/bin/env python3
"""Writes "Aussagen I–III" questions (Y format:i-iii) from a compact spec, and splices regenerated
ones back into a question file.

    python3 scripts/i_iii.py gen SPEC [--positions A,B,C,D,E] > blocks.txt
    python3 scripts/i_iii.py splice QUESTION_FILE blocks.txt

Spec blocks, separated by a blank line:
    #KEY                catalog key
    Y labels            extra labels (optional; format:i-iii and source:ai-checked are added)
    X / P / G lines     passed through unchanged (stimulus, passage, chart)
    Q question          optional; default DEFAULT_Q
    S+ statement | why it follows | the mistake of someone who leaves it out
    S- statement | why it does not follow | the mistake of someone who counts it
                        exactly three S lines, in the order I, II, III
    L text              optional sentence appended to the generated solution

gen picks, per question, four distractors from I_III_OPTIONS (build_content.py) and so the letter
of the correct option: it evens out the letters (starting from the course's current counts, or
--positions), prefers distractors one statement away from the key (the near misses an exam uses),
and avoids making the correct option the longest one more often than chance (scripts/cue_rule.py).
The solution (L) and each distractor's explanation (a–e) are built from the statements' reasons
and mistakes. The blocks have no I line: run scripts/assign_ids.py after pasting them, or splice.

splice is for fixing a batch after a review: each regenerated block names the question it
replaces by an I line (put `I <id>` into the spec block; gen passes it through), and only those
questions of QUESTION_FILE change. Every other block, older ai-checked ones included, stays as it is.
"""
import collections, itertools, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_content import I_III_OPTIONS, LETTERS, ROOT  # noqa: E402

SETS = [{1}, {2}, {3}, {1, 2}, {1, 3}, {2, 3}, {1, 2, 3}, set()]  # the statements each option says follow
assert len(SETS) == len(I_III_OPTIONS)
ROMAN = {1: 'I', 2: 'II', 3: 'III'}
DEFAULT_Q = 'Welche der folgenden Aussagen lassen sich aus dem Text ableiten?'


def parse(text):
    """The spec's questions as dicts: key, lines (passed through), q, claims, extra, labels."""
    items = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = block.strip().split('\n')
        it = dict(key=lines[0][1:].strip(), lines=[], claims=[], q=DEFAULT_Q, extra='', labels='')
        for line in lines[1:]:
            tag, _, rest = line.partition(' ')
            if tag in ('S+', 'S-'):
                parts = [p.strip() for p in rest.split(' | ')]
                if len(parts) != 3: raise ValueError(f'{it["key"]}: an S line needs statement | reason | mistake: {line[:60]!r}')
                it['claims'].append(dict(text=parts[0], follows=tag == 'S+', reason=parts[1], mistake=parts[2]))
            elif tag == 'Q': it['q'] = rest
            elif tag == 'L': it['extra'] = rest
            elif tag == 'Y': it['labels'] = rest
            else: it['lines'].append(line)
        if len(it['claims']) != 3: raise ValueError(f'{it["key"]}: {len(it["claims"])} S lines, need 3')
        items.append(it)
    return items


def key_set(it):
    return {n for n, c in enumerate(it['claims'], 1) if c['follows']}


def choose(correct, positions, longest_so_far, done):
    """(option indexes in order, position of the key, key is the longest) for one question."""
    k = SETS.index(correct)
    best = None
    for distractors in itertools.combinations([i for i in range(len(SETS)) if i != k], 4):
        idx = sorted(distractors + (k,))
        p = idx.index(k)
        lengths = [len(I_III_OPTIONS[i]) for i in idx]
        longest = all(lengths[p] > l for j, l in enumerate(lengths) if j != p)
        near = sum(len(SETS[i] ^ correct) == 1 for i in distractors)
        over_chance = longest and longest_so_far >= (done + 1) / 5
        score = -positions[p] * 10 + near * 3 - (8 if over_chance else 0)
        if best is None or score > best[0]: best = (score, idx, p, longest)
    return best[1:]


def verdict(correct):
    if not correct: return 'Keine der drei Aussagen ist ableitbar.'
    if len(correct) == 3: return 'Ableitbar sind also alle drei Aussagen.'
    if len(correct) == 1: return f'Ableitbar ist also nur {ROMAN[min(correct)]}.'
    return 'Ableitbar sind also ' + ' und '.join(ROMAN[n] for n in sorted(correct)) + '.'


def generate(items, positions):
    """Question blocks for the items; positions (Counter of 0..4) is updated. Returns (blocks, longest count)."""
    # "nur I" can only stand first and "keine der drei" only last: place those keys before the others.
    order = sorted(range(len(items)), key=lambda i: SETS.index(key_set(items[i])) in (0, 7), reverse=True)
    chosen, longest_count = {}, 0
    for done, i in enumerate(order):
        idx, p, longest = choose(key_set(items[i]), positions, longest_count, done)
        positions[p] += 1
        longest_count += longest
        chosen[i] = (idx, p)
    blocks = []
    for i, it in enumerate(items):
        (idx, p), correct = chosen[i], key_set(it)
        labels = ' '.join(x for x in ['format:i-iii', it['labels'], 'source:ai-checked'] if x)
        lines = [f'#{it["key"]}', f'Y {labels}', *it['lines'], f'Q {it["q"]}', *(f'S {c["text"]}' for c in it['claims'])]
        lines += [f'{LETTERS[j]}{"*" if j == p else ""} {I_III_OPTIONS[o]}' for j, o in enumerate(idx)]
        solution = ' '.join(f'{ROMAN[n]} ist {"" if c["follows"] else "nicht "}ableitbar: {c["reason"]}' for n, c in enumerate(it['claims'], 1))
        lines.append(f'L {solution} {verdict(correct)}' + (f' {it["extra"]}' if it['extra'] else ''))
        for j, o in enumerate(idx):
            if j == p: continue
            wrong = sorted(SETS[o] ^ correct)
            lines.append(f'{"abcde"[j]} ' + ' '.join(
                f'{ROMAN[n]} ist {"" if it["claims"][n - 1]["follows"] else "nicht "}ableitbar. {it["claims"][n - 1]["mistake"]}' for n in wrong))
        blocks.append('\n'.join(lines))
    return blocks, longest_count


def course_positions(course='tmsnat'):
    """How often each letter is the correct one in the course's question files today."""
    found = collections.Counter({i: 0 for i in range(5)})
    for path in (ROOT/'content/courses'/course/'questions').glob('*/*.txt'):
        for m in re.finditer(r'^([A-E])\* ', path.read_text(encoding='utf8'), re.M): found[LETTERS.index(m.group(1))] += 1
    return found


def splice(question_text, blocks):
    """question_text with the questions named by the blocks' I lines replaced by those blocks.

    A block without an I line, an id the file lacks or holds twice, an id given twice, a key that
    differs from the file's, or a target that is not an I–III question is refused, so a slip
    cannot overwrite a question nobody meant to touch."""
    old = re.split(r'\n\s*\n', question_text.strip())
    where = collections.defaultdict(list)
    for i, b in enumerate(old):
        for l in b.split('\n'):
            if l.startswith('I '): where[l[2:].strip()].append(i)
    done = set()
    for new in blocks:
        new_lines = new.strip().split('\n')
        ids = [l[2:].strip() for l in new_lines if l.startswith('I ')]
        if len(ids) != 1: raise ValueError(f'{new_lines[0]}: a block to splice needs exactly one I line (the id it replaces)')
        qid = ids[0]
        if len(where.get(qid, [])) != 1: raise ValueError(f'{qid}: {len(where.get(qid, []))} questions with this id in the file')
        if qid in done: raise ValueError(f'{qid}: given twice')
        i = where[qid][0]
        head = old[i].split('\n')
        if head[0] != new_lines[0]: raise ValueError(f'{qid}: key {new_lines[0]} where the file has {head[0]}')
        if not any(l.startswith('Y ') and 'format:i-iii' in l.split() for l in head):
            raise ValueError(f'{qid}: not an I–III question')
        rest = [l for l in new_lines[1:] if not l.startswith('I ')]
        old[i] = '\n'.join([new_lines[0], f'I {qid}'] + rest)
        done.add(qid)
    return '\n\n'.join(old) + '\n'


def main(argv):
    if len(argv) >= 2 and argv[0] == 'gen':
        positions = course_positions()
        if '--positions' in argv:
            positions = collections.Counter(dict(enumerate(map(int, argv[argv.index('--positions') + 1].split(',')))))
        items = parse(pathlib.Path(argv[1]).read_text(encoding='utf8'))
        blocks, longest = generate(items, positions)
        print('\n\n'.join(blocks))
        print(f'positions now {dict(zip(LETTERS, (positions[i] for i in range(5))))}; key the longest option in {longest}/{len(items)}', file=sys.stderr)
    elif len(argv) == 3 and argv[0] == 'splice':
        path = pathlib.Path(argv[1])
        blocks = re.split(r'\n\s*\n', pathlib.Path(argv[2]).read_text(encoding='utf8').strip())
        path.write_text(splice(path.read_text(encoding='utf8'), blocks), encoding='utf8')
        print(f'spliced {len(blocks)} blocks into {path}', file=sys.stderr)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
