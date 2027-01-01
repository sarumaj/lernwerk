# Lernwerk

A study app with printable course material, for learners preparing for German exams. The first
course is **TMSnat**, the German admission test for medical studies (first held in May 2027):
lessons, practice questions with worked solutions, exam simulations and a full test day. The app
is built to hold further courses; a course is a folder of plain-text content.

Everything runs in the browser, also as one HTML file, no account needed (guest mode, progress in the
browser). An optional small server adds sign-in through your own identity provider and keeps
progress in step across devices.

The source code is in English. The user interface is available in English and German. Course content
is written in the language of the course (TMSnat: German, because the test is held in German).

| Start page                                        | Lesson with a figure                                         | About                                        |
|---------------------------------------------------|--------------------------------------------------------------|----------------------------------------------|
| ![Start page](docs/screenshots/desktop-today.png) | ![Lesson with a figure](docs/screenshots/desktop-lesson.png) | ![About](docs/screenshots/desktop-about.png) |

| Question with worked solution                                           | Phone                                      | Phone, question                                         |
|-------------------------------------------------------------------------|--------------------------------------------|---------------------------------------------------------|
| ![Question with worked solution](docs/screenshots/desktop-question.png) | ![Phone](docs/screenshots/phone-today.png) | ![Phone, question](docs/screenshots/phone-question.png) |

## Quick start

```sh
git lfs install && git clone "$REPOSITORY_URL" lernwerk && cd lernwerk  # figures, icons: Git LFS
docker compose up --build                                        # http://localhost:8080, guest mode
```

Or build without Docker (Node 26, Python 3; see "Architecture"): `make`, then open
`dist/app/index.html` (which opens the single file next to it, `offline.html`). `make offline`
gives one HTML file that works from a USB stick.

## What the TMSnat course contains

<!-- Written by `make content` (scripts/course_summary.py); CI fails when it is out of date. -->
<!-- counts:tmsnat -->

| Part                                                 | Lessons | Questions            |
|------------------------------------------------------|---------|----------------------|
| Biologie, Chemie, Physik, Mathematik                 | 128     | 473                  |
| Medizinisch-naturwissenschaftliches Grundverständnis | 5       | 104                  |
| Quantitative und formale Probleme                    | 7       | 93                   |
| Textverständnis                                      | 3       | 83 (16 texts)        |
| Fakten lernen                                        | 3       | generated in the app |
| Diagramme und Tabellen                               | 7       | 124                  |
| Arithmetisches Problemlösen                          | 9       | 69                   |
| Hintergrundwissen                                    | 10      | none                 |
| Strategie und Testtag                                | 4       | none                 |

- 176 lessons, each with goals, introduction, sections, terms, example, key point, pitfall and
  self-test; 434 figures (7 of them from Wikimedia Commons); 23 embedded videos. Every lesson is
  also a PDF study sheet (Lernzettel).
- 946 questions, each with a worked solution and a note on every wrong option. 523 carry an
  arithmetic check that the build evaluates.
- All 7 task groups can be simulated with their real size and time, and the whole test day runs in
  the order of the test (156 questions, 298 minutes, 1 break); Textverständnis takes whole reading
  passages, so it may have a few questions more, each with the same time.

<!-- /counts:tmsnat -->

All questions and texts are written for this project. They are not official test items. The data in
the charts and tables is invented for practice.

## Using the app

Build it first (`make`, see below; `dist/` is not kept in the repository), then open
`dist/app/index.html` in a browser, or serve the folder `dist/app` from any static web server.
The folder contains the app (`index.html`, a small page that loads the code from `assets/` with a
progress bar; opened as a file, it switches to `offline.html`, the same app as one file), the study
sheets (`sheets/`) and the external figures (`figures/`). Progress is stored in the browser
(localStorage), per profile and course; it can be exported and imported as a file under "More".

Mito, the mascot (a mitochondrion), reacts to answers, streaks and milestones, greets once a day and
gives a short tip for the subject on screen when tapped; it can be dragged to the other bottom
corner, dozes off when the page is idle and stays away during exam simulations, the fact-learning
drill and the test day. Under "More" it can be hidden, and how much it talks is set there (quietly:
only taps and milestones; normally; a lot). Its animations follow the system's reduced-motion
setting. Mito can also speak its lines (off by default, switched on under "More", with its own
volume): each line was spoken in advance by an open voice model
([Pocket TTS](https://github.com/kyutai-labs/pocket-tts) by Kyutai, CC BY 4.0, with its preset voice
"jane", a speaker of the CC BY 4.0 VCTK corpus, the same in German and English;
`content/voice/CREDITS.md`), so it sounds the same everywhere; a line's small audio file is
fetched only when Mito says it. A count or a name that changes (a streak, a subject) is shown in
the bubble, not spoken. Lines without a file (the offline file, protected courses) are spoken by
the browser's own speech. The music dips under it, and it is silent in timed tasks and while the
page is hidden. After changing a line, `node scripts/mito_voice.mjs generate --python <python with
pocket-tts 4.0.1> --download` speaks the new lines and removes the files of old ones; CI checks that
every line has its file.

Background music is optional and off by default: in lessons and free practice the ♪ button in the
header opens a small player (tracks or generated, play or pause, next, volume; volume, source,
mood and the shuffle's place are kept in the browser). It never starts by itself, pauses on every
other page and in timed tasks (the exam simulations, the fact-learning drill and the test day,
where it says why: the real test is silent). The tracks are not part of the single-file app: the
app server streams those of `content/music/` (`server/music.mjs`) only after the first press of
play. "Generated" plays lo-fi made in the browser instead (`app/src/lofi.js` composes seeded songs
in three moods, focus, night and dreamy; `app/src/lofiEngine.js` synthesises them with Web Audio,
no samples, about 10 kB in the bundle), so it works without the server and in the offline file
(`file://`), where it is the only source. Every track is CC0 or CC BY; "More" →
"Music credits" lists them with artist, licence and source, as does `content/music/CREDITS.md`
(written from `tracks.json` by `scripts/check_music.py --write`, which CI runs as a check: every
audio file is a listed track with an allowed licence and its source page).

The footer of every page names the app's version (its release and commit) and opens "About":
what Lernwerk is, its licence, the source repository, the release notes of this version (its
section of `CHANGELOG.md`) and the credits. An open tab asks the server for `version.json` a few
seconds after it starts, every hour, when it is shown again and when the connection returns; when
the server has a newer build than the one the tab runs (a later release, or the same one from
another commit), a notice under the header offers a reload ("Later" closes it until the next
build). The version is the newest release of `CHANGELOG.md` unless `LERNWERK_VERSION` is set; the
commit and the source address come from `LERNWERK_COMMIT` and `LERNWERK_SOURCE_URL`, else from
Git (HEAD, the remote `origin`). The image build has no `.git`: CI passes all three as build
arguments; a plain `docker build` shows the version alone. None of them is needed.

Videos are embedded from YouTube and only loaded after a click. Opened from `file://`, a video
opens in a new tab instead, because YouTube refuses playback there.

## Architecture

- `app/` React 19 + Vite, bundled into a single HTML file. No server-side logic: selection of
  questions, grading, spaced repetition, timers, the fact-learning generator and all statistics run
  in the browser.
- `content/courses/<id>/` course content as text files (format documented in
  `scripts/build_content.py`).
- `scripts/build_content.py` validates the content and writes `app/src/data.json`; with
  `scripts/coverage_rule.py` it checks a course's `targets.tsv` and reports in `dist/coverage.md`.
- `scripts/markup/render.mjs` renders the markup of the course text at build time: LaTeX math
  (`$…$`, `$$…$$`, KaTeX, with `\ce{…}` from mhchem for chemistry) and a Markdown subset (emphasis,
  lists, tables, highlighted code). It checks every formula and leaves it as a placeholder holding
  its TeX, which the app renders with KaTeX when it shows the text (`app/src/math.js`, the same
  KaTeX release) and `build_pdf.py` has rendered for the booklets (`render.mjs --expand`); about a
  fiftieth of the size of KaTeX's markup. One style sheet (`app/src/markup.css`, KaTeX's fonts
  inlined). It also optimises the inline SVG figures with svgo (`--svg`, lossless presets).
- `scripts/build_pdf.py` renders question booklets, the script and the study sheets with headless
  Chromium.
- `scripts/figures_tmsnat.py` draws the course's own SVG figures.
- `scripts/fetch_figures.py` fetches figures from Wikimedia Commons together with author and licence.
- `app/icons/` the icon's SVG sources; `make icons` (libvips) renders the favicon and the app icons
  into `app/public/`, which are committed. The pages carry the SVG favicon inline.
- `server/server.mjs` optional: serves the app and stores the progress per person (accounts and sync).

```sh
make            # content -> app -> PDFs
make content    # validate; also writes the counts above into this README
make ratchet    # raise the coverage floors to today's question counts
```

Requirements for building: Node 26 (`.nvmrc`) for the app and the markup (`make content` installs
`scripts/markup/` once with `npm ci`); Python 3 with the packages of
`requirements.txt` and Playwright's Chromium (`python3 -m playwright install chromium`, or
`CHROME_PATH` pointing to a Chrome) for the PDFs.

### Adding a course

Create `content/courses/<id>/` with `course.json` (title, subjects, exam formats, test-day order),
`catalog.tsv` (key, subject, section, topic), `lessons/*.txt`, `questions/<module>/*.txt` and
`videos.tsv`. Run `make`. The course appears on the start page.

Optionally add `targets.tsv` and `sources.tsv`: the official targets of the course (source, page,
confidence, catalog keys, the questions each should have). The build then fails on a catalog key
that no target names and on a target that lost questions, and `dist/coverage.md` shows the gap per
target (columns in `scripts/coverage_rule.py`).

Each course says who may see it in `course.json`: `"visibility": "public"` (everyone, the TMSnat
course), `"signed-in"` or `{"groups": ["…"]}`. Only public courses are in `content/courses/` and in
the app's bundle. A protected course is written in the git-ignored `private/courses/<id>/` and
committed as an age-encrypted pack (`node scripts/packs.mjs pack <id>` into `content/packs/`); the
server decrypts it at runtime with its key (`COURSE_PACKS_KEY_FILE` or `COURSE_PACKS_KEY`) and
serves it through the API to whom its visibility names, who can also download an offline copy
with it. Keys, editing, the CI check and the threat model:
[docs/DESIGN-protected-courses.md](docs/DESIGN-protected-courses.md).

### Figures and credits

A lesson refers to a figure by name (`B name.svg | caption`). If `figures/external.tsv` lists that name
with a file title on Wikimedia Commons, `python3 scripts/fetch_figures.py <id>` stores a rendering under
`figures/external/` and records author, licence and source page in `credits.json`. The build then uses
it instead of the course's own drawing and prints the credit below the figure, in the app and in the
PDFs. Only public-domain, CC0, CC BY and CC BY-SA files are accepted. The TMSnat course's Commons figures
are listed in its `figures/external.tsv`; all others are own drawings.

## Accounts and sync (optional)

Without configuration the app runs in guest mode: progress stays in the browser. With the server
(`server/server.mjs`, Node 26), the app and its API come from one origin, and progress is stored per
person and course and kept in step across devices. The server serves the built app (`dist/app`),
writes `config.json` from its environment, and sends a Content-Security-Policy that allows only the
bundle's own inline script (hashes from the build, `dist/app/csp.json`).

```sh
cd server && npm ci && cd ..
# The proxy at 192.0.2.10 sends the same secret in X-Auth-Proxy-Secret.
AUTH_MODE=header TRUSTED_PROXY=192.0.2.10 AUTH_PROXY_SECRET="$(cat proxy-secret)" node server/server.mjs
```

`AUTH_MODE` selects how people sign in:

- **`header`** (recommended): an authenticating reverse proxy in front of the app (forward auth)
  signs the person in and passes the user in a header. The browser holds no token. The server
  trusts the headers only from `TRUSTED_PROXY` (addresses or CIDR ranges, required) and only
  together with a shared secret the proxy adds to every request: `AUTH_PROXY_SECRET` (at least 32
  characters, required; or `AUTH_PROXY_SECRET_FILE`, a file whose first line is the secret) in the
  header `AUTH_PROXY_SECRET_HEADER` (`X-Auth-Proxy-Secret`). Without it the server does not start;
  a request without the matching secret is not signed in, whatever user headers it carries. So a
  route that reaches the app without passing the authenticating proxy (another proxy in the trusted
  range, a misconfigured route) cannot sign anyone in. The server takes the secret header off each
  request before handling it. Header names: `AUTH_HEADER_USER` (`Remote-User`),
  `AUTH_HEADER_NAME` (`Remote-Name`), `AUTH_HEADER_GROUPS` (`Remote-Groups`, comma-separated);
  `LOGOUT_URL` shows a sign-out button. `AUTH_OPTIONAL=true` makes the sign-in optional (below).
- **`oidc`**: the app signs in itself with OpenID Connect (authorization code with PKCE, public
  client; tokens kept in the tab's `sessionStorage`) and sends the access token to the API. The
  provider must issue JWT access tokens for the audience `OIDC_AUDIENCE`; the server checks
  signature, issuer (`OIDC_ISSUER`, which must match the provider's discovery document), audience,
  expiry and the authorised party (`OIDC_CLIENT_ID`). `PUBLIC_URL` is the app's URL and its redirect
  URI. Opaque tokens are not accepted.
- **`none`** (default): guest mode; the API is off.

Further variables: `COURSES` (optional: the course ids progress may be stored for, comma-separated;
by default every course the app was built with, from the build's `courses.json`; an id the build
does not have is an error; a build without `courses.json` needs `COURSES`), `DATA_DIR`
(`server/data`), `APP_DIR` (`dist/app`), `PORT` (8080), `ADMIN_GROUP` (`admins`; members of this
group see the "Learners" view: everyone's progress read-only, as a backup download (one person's or
everyone's), a restore from such a file (a preview per person and course, then merge or replace,
confirmed by typing a word; a copy changed since the preview is not overwritten; each restore is
logged), and can delete a person's data; groups are comma-separated; `OIDC_GROUPS_CLAIM`, default
`groups`, in OIDC mode), `COURSE_PACKS_KEY_FILE` or `COURSE_PACKS_KEY` (the server's age identity
for the protected courses' packs; without one only the public courses are served) and
`COURSE_PACKS_DIR` (`content/packs`), and `MUSIC_DIR` (`content/music`: the background music).
Only `TRUSTED_PROXY` and `AUTH_PROXY_SECRET` (header mode) or the `OIDC_*` settings and
`PUBLIC_URL` (OIDC) depend on the deployment, and `LOGOUT_URL` if wanted; everything else has a
default the app knows itself.

A forward-auth proxy only needs to protect the app's host, pass the user's name and groups in the
headers above and add the secret header (for example a headers middleware on the same route); the
identity provider's own documentation has the snippet for its proxy integration. The proxy must
remove any user headers the browser sent (forward-auth integrations do). For OIDC, register a
public client with PKCE (S256), the redirect URI `PUBLIC_URL`, the scopes `openid profile` and an
access-token audience.

**A public app with an optional sign-in** (`AUTH_OPTIONAL=true`, header mode): the proxy lets
everyone see the app and protects only `/api/`. Visitors learn as guests, their progress in their
browser alone: the app sends nothing and sets no cookie, and it asks `/api/me` only in a browser
that signed in before, so a visitor causes no refused request. *Sign in* (in the header and under
*More*) opens `/api/login`: the proxy signs the person in on the way, and the server sends them
back to the app, which then finds them at `/api/me` and offers to take the guest's progress along.
Whatever the proxy answers `/api/me` without a session (401, 403, or a redirect to its sign-in
page) leaves a guest. So the proxy must protect `/api/` (with its secret header added there) and
may serve every other path without asking, with the visitor's user headers removed; a
forward-auth proxy that answers 401 to requests that do not accept HTML (Authelia does) needs
nothing else. Without `AUTH_OPTIONAL` the proxy protects everything, as before.

**Share links** of protected courses (`docs/DESIGN-protected-courses.md`): a person who may see a
protected course can share it, or one module of it, with someone without an account, for 1 to 90
days, and only while they may see it themselves; the visitor's link lies under `/s/`, which the
proxy must let through without a sign-in (with `AUTH_OPTIONAL=true` it does already).

How sync works: every document has a revision on the server. A device pulls, merges its own
answers into the server's copy (per question the copy with more answers, per day the higher
count, exams and lessons united; a reset or an admin's replacing restore wins, a loaded backup
joins) and uploads based on that
revision; if another device wrote in between, the server answers 409 and the device merges again.
Each request names the profile the tab was loaded for, so a tab opened for one person can never
write into another person's account on a shared device. Progress files are
`DATA_DIR/<hash of the user>/<course>.json`; the data directory belongs in the host's backup.
Deleting a person's data keeps only a marker per course (a revision number, no progress), so a
device that synced before drops its copy instead of uploading it again.

## Deployment

The app runs as one container: `Dockerfile` validates the content, builds the app,
prints the study sheets with Playwright's Chromium and puts it all behind the app server (Node,
as the unprivileged user `node`). The server serves the app, `/config.json` (from the
environment), `/api` (accounts and sync, see above) and `/healthz`; progress is stored in the
volume `/data`. Check out with Git LFS (`git lfs pull`) first: the figures and icons are LFS
objects.

```sh
docker compose up --build        # compose.yaml: guest mode on http://localhost:8080
```

`docker-compose.yaml` is the production stack for an app platform: the image is pinned by digest
(`LERNWERK_IMAGE=<registry>/<owner>/lernwerk@sha256:…`), the root file system is read-only, all
capabilities are dropped, and every setting comes from the environment (the variables above,
default `AUTH_MODE=header`). Behind any authenticating reverse proxy with forward auth, set
`TRUSTED_PROXY` to the proxy's addresses and `AUTH_PROXY_SECRET` to a random secret
(`openssl rand -hex 32`), let the proxy pass `Remote-User`, `Remote-Name` and `Remote-Groups` and
add the secret as `X-Auth-Proxy-Secret` on its signed-in route only; make sure the container is
reachable only through the proxy. OIDC is the
alternative when no such proxy exists (`AUTH_MODE=oidc` with `OIDC_ISSUER`, `OIDC_CLIENT_ID`,
`OIDC_AUDIENCE`, `PUBLIC_URL`). A bind mount for `/data` (`LERNWERK_DATA_DIR`) must be writable for
UID 1000; it holds everyone's progress and belongs in the backup.

CI (`.forgejo/workflows/ci.yml`) builds and pushes the image after all checks passed: on `main` as
`main` and `sha-<commit>`, for a tag `v1.2.3` as `1.2.3` and `latest`, to the Forgejo container
registry of the repository (secret `PACKAGES_TOKEN`, a token allowed to write packages). Only a
release goes live: for a tag `v1.2.3` the job `deploy` then sets `LERNWERK_IMAGE` of the app
platform's application named like the repository to the pushed digest and redeploys it (variable
`APPS_URL`, secret `APPS_TOKEN`; the platform's API is Coolify's); `main` only builds its image.
Without `APPS_URL` the job is skipped.

`make offline` builds the app as a single HTML file that works without any server (double-click,
`file://`): `dist/offline/index.html`, with the external figures inlined. It runs in guest mode;
the study sheets (PDF) are not part of it.

## What has been tested, and what has not

Tested here: content validation; app build; in a browser (Chrome via Playwright) both languages, lessons,
all practice modes, every exam format, fact learning, a complete test day, migration of progress from
the previous data format, external figures in app and PDF, the mobile layout; the sync server against
mock tokens (in an earlier revision; since then only messages and the accepted format versions changed).

Not tested: sign-in against a real identity provider or proxy; video playback (only the existence and
embeddability of the 23 videos was checked through YouTube's oEmbed endpoint); the level of the
questions against real past papers.

## Learning principles built into the app

Retrieval practice instead of re-reading, spaced repetition in five boxes (0, 1, 3, 7, 21 days),
interleaving of subjects, confidence ratings with a list of "sure but wrong" answers, a daily goal with
streak, and wrong answers that return at the end of a session.

## Content and sources

All questions, texts and lessons are written for this project. They are not official test items,
and past papers, official sample questions and paid preparation books are never copied: the app
links them under "Sources" (with page hints), and learners use them there. The data in the charts
and tables is invented for practice. Questions written with AI help carry the label
`source:ai-checked` and were checked by an independent review before they went in.

Figures are the project's own drawings (`scripts/figures_tmsnat.py`), except those listed in
`content/courses/tmsnat/figures/external.tsv`: files from Wikimedia Commons under public domain,
CC0, CC BY or CC BY-SA, each shown with author, licence and source below the figure, in the app and
in the PDFs (`content/courses/tmsnat/figures/external/credits.json`).

### Watching the official pages

Dates, rules, the fee and the scoring come from the test's official pages, which change. The
workflow `.forgejo/workflows/watch.yml` runs every Monday and on demand (Actions, "Run workflow"):
`scripts/watch_official.py` fetches each page listed in `content/courses/tmsnat/watch/pages.json`,
reduces it to its text (a PDF to its SHA-256 and size) and compares it with its snapshot in
`watch/snapshots/`. When something differs it opens one issue, "tmsnat.org changed", with the
diff and the lessons and facts the page backs, and updates that issue on later runs; the run that
finds every page equal to its snapshot again closes it. It never changes the course.

To resolve the issue, update the course where needed, then rewrite the snapshots and commit them
in the same pull request:

```sh
python3 scripts/watch_official.py --dry-run   # what the issue would say, without touching it
python3 scripts/watch_official.py --update    # take the pages as they are now as the snapshots
```

The watcher reads robots.txt once per host and obeys it, requests each page once with a timeout
and a generic User-Agent, and sends nothing else. A page it cannot fetch (timeout, server error,
robots.txt) is no change and does not fail the run; it is listed under "Could not check" in the
issue when one is open. A page that is gone (HTTP 404 or 410) counts as a change.

The workflow writes the issue with its own token. If the forge does not let that token write
issues (the run fails with HTTP 401 or 403 and says so), create a token with the scope
`write:issue` for an account that may open issues in the repository and add it as the Actions
secret `WATCH_TOKEN`; the workflow then uses it instead.

## Third-party software

The built app and the server include:

| Component                                  | Licence      | Where                                       |
|--------------------------------------------|--------------|---------------------------------------------|
| React, React DOM, scheduler                | MIT          | app                                         |
| oidc-client-ts                             | Apache-2.0   | app (used in OIDC mode)                     |
| jwt-decode                                 | MIT          | app (used by oidc-client-ts)                |
| Nunito (via `@fontsource-variable/nunito`) | OFL-1.1      | app (font, inlined)                         |
| KaTeX, mhchem; KaTeX fonts                 | MIT; OFL-1.1 | app (formulas); CSS and fonts inlined       |
| highlight.js                               | BSD-3-Clause | build-time code highlighting                |
| markdown-it                                | MIT          | build-time Markdown                         |
| svgo                                       | MIT          | build-time SVG optimisation                 |
| Vite (helper for loading code on demand)   | MIT          | app                                         |
| jose                                       | MIT          | server (OIDC tokens)                        |

The build collects the licence texts of everything in the bundle into
`dist/app/THIRD-PARTY-NOTICES.txt` and appends them to `index.html` as a comment, so the single
file keeps them; the server's dependency comes with its package (`server/node_modules`).

## Contributing and security

Issues and small pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Please report
security problems privately as described in [SECURITY.md](SECURITY.md).

## Licence

Copyright (C) 2026 Dawid Ciepiela. [AGPL-3.0-or-later](LICENSE). Whoever runs a modified version
for users over a network must offer them its source. Figures from Wikimedia Commons keep their own
licences (see "Content and sources"); the third-party software keeps its own.
