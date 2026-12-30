# Protected courses

Status: decided (owner, 2026-12-29) and built: encrypted course packs, decrypted by the app
server at runtime and served through its API only. No protected course exists yet; the TMSnat
course is public and nothing changes for it.

## What a course's visibility says

Every course says who may see it, in its `course.json` (`visibility`):

| Value                     | Who sees the course                                   |
|---------------------------|-------------------------------------------------------|
| `"public"`                | everyone, guests included (the TMSnat course)         |
| `"signed-in"`             | every signed-in person                                |
| `{"groups": ["a", "b"]}`  | signed-in members of one of the groups (and admins)   |

A public course is part of the static bundle, as before. Any other course is a **protected
course**: it never is in the bundle, the image's files, the offline file, the study sheets of the
image or a release asset. It exists in the repository only as an encrypted pack.

## Threat model

Must not read a protected course:

- **The public:** visitors of the app, readers of the public repository and its history, forks,
  anyone pulling the public image from the registry or downloading a release asset.
- **Signed-in people outside its visibility:** the API answers them 404 for the course, as if it
  did not exist, and lists it nowhere.
- **CI:** public jobs (pull requests, forks) and their logs and artefacts. No CI job holds the key.

May read it: the people its visibility names. Once the course is in their browser (or in their
offline file) they can copy it: this is **access control, not DRM**. The offline export is
marked with the person and the date, which discourages passing it on and tells where a copy came
from, but prevents nothing.

What stays visible even so (a public repository cannot hide it): that a pack exists, its file
name (the course id), its size and when it changed, and commit messages. So a protected course's
id, its pack's commit messages and `content/packs/index.json` (id, visibility, canary) must reveal
nothing private: use neutral ids (`course-b`), not names of people, schools or exams.

## At rest in the public repository

Compared:

|                                  | git-crypt                                          | age-encrypted packs (chosen)                                      |
|----------------------------------|----------------------------------------------------|-------------------------------------------------------------------|
| Key                              | one symmetric repository key, shared by all        | per recipient key pairs: the owner's and the server's             |
| Working tree                     | plaintext once unlocked (transparent)              | ciphertext; plaintext only in a git-ignored work folder           |
| A mistake (unlocked, bad filter) | plaintext committed, in the history for good       | the plaintext folder is ignored; CI refuses an unencrypted course |
| Public builds, forks, CI         | must cope with locked binary files                 | never touch the packs; build without any key                      |
| Rotation, removing someone       | re-key the repository, everyone gets the new key   | re-encrypt the packs to the new recipient list                    |
| Server                           | would need the repository key, or a decrypted copy | its own identity decrypts at runtime, nothing else                |
| File names, sizes                | visible per file                                   | visible per pack (one file per course)                            |

git-crypt's transparency is its risk: the plaintext sits in every unlocked working tree, and one
commit from a clone with a broken filter puts it into the history, which in a public repository
cannot be taken back. Packs keep the plaintext out of the repository by default and give the server
its own key. So: **one age-encrypted pack per protected course**, `content/packs/<id>.age`,
encrypted to the recipients in `content/packs/recipients.txt` (the owner's public key and the
server's).

A pack is one JSON document, encrypted: the built course (exactly what the bundle would hold for
a public course, its figures inlined) for the server, its source folder for editing, and its own
files (study sheets as PDF) to be served behind the API:

```json
{ "lernwerkPack": 1, "id": "course-b", "visibility": {"groups": ["course-b"]}, "canary": "…",
  "course": { …built course… }, "source": { "<path>": "<base64>" }, "files": { "sheets/f1.pdf": "<base64>" } }
```

## Tooling

`scripts/packs.mjs` (Node, the `age-encryption` package, the reference TypeScript
implementation of age by its author; X25519 keys, compatible with the `age` command line tool):

- `keygen` prints a new identity (secret key) and its recipient (public key).
- `unpack <id>` decrypts `content/packs/<id>.age` with the identity in `LERNWERK_PACK_KEY_FILE`
  into `private/courses/<id>/` (git-ignored), for editing.
- `pack <id>` builds `private/courses/<id>/` with the content build (`build_content.py --pack`:
  the same validation as every course, figures inlined, nothing copied into the app), adds the
  folder's `sheets/*.pdf`, encrypts the whole to every recipient and writes
  `content/packs/<id>.age` and its row in `content/packs/index.json`. Packing needs no secret key.
- `check` (CI, public jobs): every course under `content/courses/` is public; nothing under
  `private/` is tracked; every pack is age ciphertext; and the canaries of `index.json` appear in
  no file of the given folders (`dist/`, the image's file system, release assets).

The canary: a random token per protected course, in `index.json` (public) and inside its built
course. A build artefact that holds the canary holds protected plaintext; the check finds it
without any key.

## In the app server

- `COURSE_PACKS_DIR` (default: `content/packs` of the image, which holds only ciphertext, as
  public as the repository) and `COURSE_PACKS_KEY_FILE` (the server's identity, a container
  secret) or `COURSE_PACKS_KEY`. Without a key the server serves the public courses alone and
  says so once. With a key it decrypts every pack at start into memory; plaintext is never
  written to disk.
- `GET /api/courses` lists the protected courses the person may see, `GET /api/courses/<id>`
  gives one (404 otherwise), `GET /api/courses/<id>/files/<path>` its study sheets. Progress is
  stored for a protected course only for those who may see it; admins see every course.
- `GET /api/offline` gives the signed-in person an offline file: the public bundle with the
  protected courses they may see added as data, and a line naming them and the date, in the file
  and shown in the app. It holds nothing they could not open in the app anyway.
- The browser loads the protected courses it may see after sign-in, with the loading indicator;
  their figures come inlined, their sheets through the API.

## CI

Public jobs never get a key and need none: the content build ignores the packs, the browser tests
use a fixture pack encrypted to a test key committed for tests only (`e2e/fixtures/packs/`,
marked so, never a recipient of a real pack), and `scripts/packs.mjs check` runs over `dist/`
after the build and over the image's file system before it is pushed.

## Key management and the owner's steps

1. `node scripts/packs.mjs keygen` twice: the owner's key and the server's. Keep the owner's
   secret key in a password manager; keep the server's in the secret store of the deployment,
   which gives it to the container. Never commit a secret key.
2. Put both public keys (`age1…`) into `content/packs/recipients.txt`, one per line with a comment.
3. A new course: write it in `private/courses/<id>/` like a public one, with its visibility in
   `course.json`; `node scripts/packs.mjs pack <id>`; commit `content/packs/<id>.age` and
   `index.json` (never `private/`).
4. Editing: `LERNWERK_PACK_KEY_FILE=~/.config/lernwerk/owner.key node scripts/packs.mjs unpack
   <id>`, edit, `pack <id>` again.
5. The server: give it its secret key as `COURSE_PACKS_KEY_FILE` (a file mounted from the secret
   store) or `COURSE_PACKS_KEY`; release as usual.
6. Rotation (a key lost or a person removed): new key pair, update `recipients.txt`, unpack and
   pack every course again, deploy the server's new key. Old packs in the history stay readable
   with the old keys: rotation protects what comes after, not what was.

## Share links

Asked for by the owner (2026-12-30): a person who may see a protected course can give someone
without an account a link to the whole course or to one module (a subject of it), for 1 to 90
days. Built in `server/shares.mjs` and `app/src/share.js`.

- **The link** is `s/<code>`, the code a random UUIDv4 (`crypto.randomUUID()`, 122 random bits).
  The server stores only its SHA-256 hash (`DATA_DIR/shares.json`), with the scope, the creator,
  the times, a revocation and the number of uses; the creator sees the code once, when it is made.
- **Who:** any signed-in person who may see the course creates links; they see and revoke their
  own (under *More*), admins everyone's. Guests cannot share. Deleting one's data deletes one's
  links.
- **Expiry:** whole days, 1 to 90 (default 30), checked by the server. An unknown, expired and
  revoked code all get the same "this link has expired" page, which tells nothing about the course.
- **The visitor:** opening the link sets an HttpOnly cookie (path `/s`, SameSite=Lax, until the
  expiry) and leads to the app, which loads the course from `s/course`, cut to the scope on the
  server: a module's lessons, questions, passages, its own exams and study sheets, nothing of the
  other modules. Every request checks the share again, so a revoked link ends at once. The
  visitor learns as a guest (progress in their browser) and gets nothing of `/api/`. The course
  comes from the packs in the server's memory, as for a member; the key never leaves the server.
- **Abuse:** code lookups are limited per address (30 a minute; behind the trusted proxy by the
  address it names in `X-Forwarded-For`) and overall; the hashes are compared in constant time; at
  most 50 live links per person. The log notes creation, revocation and each use (no addresses).
- **Hosting:** the `/s/` paths must reach the app without a sign-in. With `AUTH_OPTIONAL=true` the
  proxy protects `/api/` alone, so nothing changes; a proxy that protects everything needs an
  exception for `/s/`.
- **Backups:** the links live in `DATA_DIR` with the progress, so a backup of the data volume
  covers them; the progress backups of the app (one person's, everyone's) do not hold them.
- **The creator's access:** a link works only while its creator may see the course. Each link keeps
  the creator's groups and admin flag as the server last saw them, updated with every signed-in
  request of theirs; every visitor request checks them against the course's visibility (the same
  check as the code's hash), and a creator without access gets the same "expired" page for their
  links. Access that returns before the expiry brings the links back; only revoking ends them for
  good. Deleting one's data (or an admin deleting it) deletes the links. Limit: the server learns
  of a change in the identity provider (a group removed, an account disabled) only with the
  person's next request to the API; until then their links keep working. Admins see every link
  and revoke such ones at once.
