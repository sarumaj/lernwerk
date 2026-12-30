#!/usr/bin/env python3
"""Keeps protected courses out of the public: no key needed (docs/DESIGN-protected-courses.md).

    check_packs.py --repo                 the repository: content/courses/ holds public courses only,
                                          nothing under private/ is tracked, every pack is age
                                          ciphertext listed in content/packs/index.json, and no
                                          recipient is the test key's
    check_packs.py --scan <path> ...      no file below the paths holds a protected course's
                                          canary or a decrypted pack (dist/, release assets)
    check_packs.py --scan-tar -           the same for a tar stream on stdin (docker export of the image)

The canaries come from content/packs/index.json and the test course's e2e/fixtures/packs/index.json:
a random token per protected course, inside its built course, so a build artefact that holds one
holds protected plaintext. Exit status 1 with the findings, else 0."""
import json, pathlib, re, subprocess, sys, tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGE = b'age-encryption.org/v1\n'
COURSE = re.compile(r'^[a-z0-9][a-z0-9-]{0,39}$')
PACKS_FILES = {'README.md', 'recipients.txt', 'index.json'}
# What a decrypted pack, and only that, starts with (scripts/packs.mjs writes it so).
PACK_MARK = b'{"lernwerkPack":'


def recipients(path):
    """The age recipients of a recipients file (one per line, # comments)."""
    if not path.exists(): return []
    return [l.split('#')[0].strip() for l in path.read_text(encoding='utf8').splitlines() if l.split('#')[0].strip()]


def index(path):
    """The protected courses an index.json names: [{id, visibility, canary}]."""
    return json.loads(path.read_text(encoding='utf8')).get('courses', []) if path.exists() else []


def canaries(root=ROOT):
    """Every protected course's canary, as bytes: the real ones and the test course's."""
    return [c['canary'].encode() for f in ('content/packs/index.json', 'e2e/fixtures/packs/index.json') for c in index(root/f)]


def check_repo(root=ROOT, tracked=None):
    """What is wrong with the repository; tracked: the files Git tracks (default: git ls-files)."""
    errors = []
    for course in sorted((root/'content/courses').glob('*/course.json')):
        visibility = json.loads(course.read_text(encoding='utf8')).get('visibility')
        if visibility != 'public':
            errors.append(f'{course.relative_to(root)}: visibility {json.dumps(visibility)}: content/courses/ holds public courses only, '
                          'a protected course is a pack (node scripts/packs.mjs pack <id>)')
    if tracked is None:
        out = subprocess.run(['git', '-C', str(root), 'ls-files', '-z'], capture_output=True, check=True).stdout
        tracked = [f.decode('utf8', 'surrogateescape') for f in out.split(b'\0') if f]
    errors += [f'{f}: tracked, but private/ holds plaintext of protected courses and is never committed' for f in tracked if f.startswith('private/')]
    packs_dir = root/'content/packs'
    listed = index(packs_dir/'index.json')
    ids = [c.get('id') for c in listed]
    for c in listed:
        if not COURSE.match(str(c.get('id'))) or not re.fullmatch(r'[0-9a-f]{32}', str(c.get('canary'))):
            errors.append(f'content/packs/index.json: not an id and canary: {json.dumps(c)}')
        elif not (packs_dir/f'{c["id"]}.age').exists():
            errors.append(f'content/packs/index.json: {c["id"]} has no pack')
    if len(set(ids)) != len(ids): errors.append('content/packs/index.json: an id twice')
    for f in sorted(packs_dir.iterdir()) if packs_dir.exists() else []:
        if f.name in PACKS_FILES: continue
        if f.suffix != '.age': errors.append(f'content/packs/{f.name}: only packs (<id>.age) and {", ".join(sorted(PACKS_FILES))} belong here')
        elif not f.read_bytes().startswith(AGE): errors.append(f'content/packs/{f.name}: not age ciphertext')
        elif f.stem not in ids: errors.append(f'content/packs/{f.name}: not in index.json')
    test = set(recipients(root/'e2e/fixtures/packs/recipients.txt'))
    for r in recipients(packs_dir/'recipients.txt'):
        if not re.fullmatch(r'age1[0-9a-z]+', r): errors.append(f'content/packs/recipients.txt: not an age recipient: {r}')
        if r in test: errors.append('content/packs/recipients.txt: the test key is a recipient (it is public)')
    return errors


def leaks(name, data, marks):
    """The findings for one file's bytes."""
    found = [f'{name}: holds the canary of a protected course' for m in marks if m in data]
    if PACK_MARK in data: found.append(f'{name}: holds a decrypted course pack')
    return found


def scan(paths, marks):
    """The findings for every file below the paths."""
    errors = []
    for p in map(pathlib.Path, paths):
        for f in ([p] if p.is_file() else sorted(x for x in p.rglob('*') if x.is_file())):
            errors += leaks(str(f), f.read_bytes(), marks)
    return errors


def scan_tar(stream, marks):
    """The findings for every file of a tar stream."""
    errors = []
    with tarfile.open(fileobj=stream, mode='r|*') as tar:
        for member in tar:
            if member.isfile(): errors += leaks(member.name, tar.extractfile(member).read(), marks)
    return errors


def main(argv):
    errors = []
    if '--repo' in argv: errors += check_repo()
    if '--scan' in argv: errors += scan([a for a in argv[argv.index('--scan') + 1:] if not a.startswith('--')], canaries())
    if '--scan-tar' in argv: errors += scan_tar(sys.stdin.buffer, canaries())
    if not {'--repo', '--scan', '--scan-tar'} & set(argv):
        print(__doc__); return 2
    print('\n'.join(errors) if errors else 'packs: OK')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
