# Technical review

Review of the code as imported (11 commits, then the fixes of this pull request). Course content
(the correctness and didactics of `content/`, `facts.js` and the TMS course) is reviewed
separately and only comes up here where its structure is technical.

Line numbers refer to this branch. Severity: **critical** (exploitable or data loss in normal use,
fix before anyone relies on it), **high** (fix before hosting), **medium** (fix soon), **low**
(when touching the code anyway).

## Summary

| Area          | State                                                                                                    |
|---------------|----------------------------------------------------------------------------------------------------------|
| Architecture  | Static React app plus an optional sync server. Small and readable. No tests, lint or CI                  |
| Build         | Builds in a clean `node:24` container (content: 277 questions, 169 checks OK; app: 1.27 MB, 462 kB gzip) |
| Dependencies  | `npm audit --omit=dev`: 0 vulnerabilities (app and server). Dev only: vite 5 / esbuild (dev server)      |
| Security      | No XSS path for user input. The sync server needs hardening before it faces the internet                 |
| Sync and data | Whole-document last-write-wins; signing in on a second device can overwrite the server's progress        |
| Multi-course  | Courses, per-course progress and a picker exist; question model is TMS multiple-choice only              |
| Accessibility | Real buttons and focus styles; selection and feedback not exposed to screen readers                      |
| Offline / PWA | Works offline as a file (`file://`); hosted, there is no manifest or service worker                      |
| Hosting       | No Dockerfile, no health endpoint; PDFs need Chrome at build time                                        |

Fixed in this pull request (one commit each): the project name (`lernwerk`), `dist/` no longer
tracked, `eval` removed from the content build, build paths kept out of the bundle, sync server
no longer crashes on storage errors and writes atomically.

## Findings

### High

**H1. Signing in on a second device can overwrite the progress on the server.**
`app/src/store.js:31-32`, `app/src/App.jsx:140-151`. A signed-in profile without local progress
takes over the device's guest progress (`load`). On opening, the remote copy is only taken if its
`updated` is newer (`App.jsx:144`); the guest copy was saved recently, so it wins, and the next
change pushes it over the server's copy. The same happens whenever two devices are used in turn:
each device pulls once, on opening, and then pushes its whole state; whoever writes last wins and
the other device's answers are lost. For Maciej (phone and laptop) this is the normal case.
*Fix:* merge instead of replace: per card keep the entry with more `seen` (or merge the `log`
arrays by time), union `read`, take the maximum per day in `days`, concatenate `exams` by `t`.
Pull before every push (or on `visibilitychange`) and merge. Take the guest copy only after
asking ("Take over the progress of this device?"). On the server, store `updated` and answer
`409` to a PUT based on an older version (an `If-Match`/version field), so the client merges and
retries.

**H2. Any token of the identity provider is accepted, for any client.**
`server/sync-server.mjs:27` (`audience` optional), `:29-39` (UserInfo). A JWT for another client
of the same issuer passes when `OIDC_AUDIENCE` is unset, and every opaque token that UserInfo
accepts passes, whichever client it was issued to. With a family-wide provider, a token from
any other app (or a leaked one) reads and overwrites the learner's progress.
*Fix:* require `OIDC_AUDIENCE` (refuse to start without it) and check `azp`/`client_id`; for opaque
tokens use the provider's introspection endpoint with the sync server as a confidential client
and check `client_id` and `active`. Alternative that avoids bearer tokens in the browser
altogether: serve app and sync from one origin and use a session cookie (BFF); see H5.

**H3. No limits on the sync server.** `server/sync-server.mjs:19,20,29-39,56-61`.
Each request with a new random opaque token makes one UserInfo request to the provider (the cache
only remembers valid tokens and is emptied at 1000 entries), so the server amplifies a flood
towards the provider. A signed-in user can create any number of course files (`/progress/<any
128-char id>`, 2 MB each) and fill the disk.
*Fix:* allow only known course ids (`COURSES` env, or the ids from `data.json` at build time);
a per-profile quota; cache negative UserInfo answers for a short time; a small per-address limit
(or rely on the reverse proxy and document that it is required).

**H4. Directory names derived from `sub` can collide or escape.** `server/sync-server.mjs:19,61`.
`safe` admits `@ | :` and `.`; the file name then maps `@`, `|`, `:` to `_`, so `a@b` and `a_b`
share one directory, and a `sub` of `..` resolves to the parent of `DATA_DIR`. `sub` comes from
the provider, so this needs a misbehaving or shared provider, but the fix is trivial.
*Fix:* directory = `sha256(issuer + '\n' + sub)` in hex.

**H5. Access tokens in `localStorage`, no Content-Security-Policy.** `app/src/auth.js:23`,
`app/vite.config.js:5`, `app/index.html`. The OIDC user (access token, ID token with name and
e-mail) is stored in `localStorage`, readable by any script on the origin, and nothing restricts
which scripts run. There is no XSS path today (see the security notes), so this is defence in
depth, but the single-file build inlines all scripts and styles, which rules out a strict CSP.
*Fix:* for the hosted build, drop `vite-plugin-singlefile` (keep it for an optional offline
file build) and send `Content-Security-Policy: default-src 'self'; img-src 'self' data:;
frame-src https://www.youtube-nocookie.com; connect-src 'self' <issuer>; style-src 'self'
'unsafe-inline'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'` (inline `style`
attributes are used for colours). Store the user in `sessionStorage` or memory and use refresh
tokens, or move to a same-origin session cookie (BFF) together with H2.

### Medium

**M1. Token renewal is fragile and failures are silent.** `app/src/auth.js:24,29-31`,
`app/src/store.js:39-53`. `automaticSilentRenew` without a `silent_redirect_uri` loads the whole
app in the hidden iframe (oidc-client-ts defaults it to `redirect_uri`); the iframe then runs
`signinRedirectCallback`, not the silent callback, so the parent waits for a message that never
comes. Without `offline_access` there is no refresh token. When the token has expired, `push`
gets 401 and ignores it (`store.js:53` swallows only network errors; `fetch` does not throw on
401), so progress stays local without any hint. *Fix:* call `mgr.signinCallback()` (handles
redirect, silent and popup), or a tiny `silent.html`; request `offline_access` if the provider
allows it for public clients; check `r.ok` in `push`, retry once after renewal, and show a sync
state ("saved on this device only") in the header.

**M2. Question ids depend on their position.** `scripts/build_content.py:135-136`. The id is
`<topic key>-<n-th question of that key>` in file order. Inserting, deleting or moving a question
renumbers the following ones, and the learner's boxes, logs and error pile attach to different
questions. This matters as soon as the content is edited after Maciej started. *Fix:* an explicit
id line per question (`I tmsnat-BZ1-a3f`), generated once by a script and validated as unique;
keep the current ids as the ids of the existing questions so stored progress stays valid.

**M3. Node process stops on a provider outage at start.** `server/sync-server.mjs:17`. Discovery
runs once at top level; if the provider is unreachable the process exits (a crash loop under a
restart policy), and a later key rotation relies on `jose`'s JWKS refetch only. *Fix:* retry
discovery with backoff and serve 503 until it succeeded; add `GET /healthz` (needed for the
container health check anyway).

**M4. `CORS_ORIGIN` defaults to `*`.** `server/sync-server.mjs:15`. Harmless for bearer tokens,
but a wrong default for a server that holds personal data. *Fix:* require it (or serve the app and
the API from one origin, where CORS is not needed at all).

**M5. Accessibility of the practice views.** `app/src/App.jsx:360,372,434-437,443`.
The chosen option is shown by colour/class only (no `aria-pressed`), the verdict after answering
is not announced (no `aria-live`), the exam's question grid marks answered/flagged by class only,
and changing the view only scrolls (focus stays on the old button). The `<html lang>` follows the
UI language (`app/src/i18n.js:181,193`) while the content is German, so an English UI reads German
text with English pronunciation. Data charts (`q.fig`, inline SVG) have no text alternative.
*Fix:* `aria-pressed` on options and grid buttons plus `aria-label` ("3, answered, flagged"),
`role="status"` on the verdict, move focus to the new view's `h1`, `lang={course.lang}` on the
course content container, `role="img"` with `aria-label` (series and values) on generated charts,
`aria-hidden` on decorative emoji in buttons.

**M6. No tests, lint or CI.** The only automated check is `build_content.py`'s validation.
*Proposal:* Vitest for `store.js` (`grade`, `migrate`, `streak`, the merge of H1), `facts.js` and
the session/exam builders; `node:test` for the sync server against a mock provider (the check used
for this review is ten lines: discovery, UserInfo, 401/404/200/500); ESLint (with
`eslint-plugin-react-hooks`, which would flag the effects in `App.jsx:144,417-424`), Prettier
optional; `ruff` for `scripts/`. CI as below. Renovate with `local>dawid/renovate-config`.

**M7. Build is not reproducible as documented.** `Makefile:6,9`, `scripts/build_pdf.py:51`.
`make app` runs `npm install` (rewrites the lock file); Python requirements (Playwright) are not
declared; `build_pdf.py` hard-codes `/usr/bin/google-chrome`; the Node version is not pinned;
`make pdf` and the default of `build_pdf.py`/`fetch_figures.py` know only `tmsnat`.
*Fix:* `npm ci`; `requirements.txt` (`playwright==…`) and Chromium from Playwright, or
`CHROME_PATH` env; `"engines": { "node": ">=24" }` plus `.nvmrc`; loop `make pdf` over
`content/courses/*`. The Dockerfile below makes this one command.

**M8. Development dependencies are a major version behind.** `npm audit` (all deps): esbuild
≤0.24.2 through vite 5.4 (GHSA-67mh-4wv8-2f99, a website can read the *dev server*); reported as
critical/moderate but only `npm run dev` is affected, not the built app. `npm outdated`: vite 8,
`@vitejs/plugin-react` 6, React 19, `jose` 6 are current. *Fix:* upgrade vite and the plugin
(their configuration here is three lines); React 19 and jose 6 need no code changes visible in this
code base, but test sign-in after jose 6.

### Low

- **L1.** Inline SVG through `dangerouslySetInnerHTML` (`app/src/Learn.jsx:72`,
  `app/src/Question.jsx:13`): the SVGs are the course's own files and the build's charts (whose
  text is escaped, `build_content.py:73-120`), so content is trusted. A course from someone else
  would be able to run script. *Fix:* sanitize SVG at build time (allow-list of elements and
  attributes, drop `script`, `on*`, `foreignObject`, external `href`) or render them as
  `<img src="data:image/svg+xml…">`.
- **L2.** Licence attribution in the app (`app/src/Learn.jsx:73`): the caption names author and
  licence and links the Commons page, but not the licence itself; CC BY 2.5 (`ohr.png`) asks for a
  link to the licence. `credits.json` has `license_url`; pass it through and link the licence
  name. The four other external figures are public domain. Own drawings carry "Eigene
  Darstellung". Fonts: Nunito (OFL) is bundled, no external font requests.
- **L3.** Keyboard shortcuts in a session (`app/src/App.jsx:313-316`) also fire with Ctrl/Alt/Meta
  (Ctrl+C selects option C). Ignore events with modifiers or from inputs.
- **L4.** `setCourse(course)` runs during render (`app/src/App.jsx:87`); it works because the course
  view is keyed by course, but it is a side effect in render and a module-level singleton (`K`).
  Fine for one course at a time; see the multi-course section.
- **L5.** A running exam or test day (up to 5 hours) is lost on reload; only `beforeunload` warns.
  Persist the run (answers, `endsAt`) in `sessionStorage` and offer to resume.
- **L6.** Guest progress is offered to *every* profile that signs in on that device for the first
  time (`store.js:31-32`), e.g. a sibling on a shared laptop. Ask first (with H1).
- **L7.** Performance: the bundle is 1.27 MB (462 kB gzip): `data.json` 827 kB, the Nunito variable
  font inlined as base64 (~200 kB, all subsets), the rest React. Fine for now; grows with every
  course (see the multi-course section). Figures are 1280-px PNGs of 300–590 kB; WebP or AVIF at
  ~800 px would be a quarter of that.
- **L8.** Unknown `subjects` in `course.json` crash the app at runtime in some places
  (`K.CAT[...]`, `examOf` without exams: `app/src/course.js:38-44`). The build validates subjects
  but not that every course has an exam format; see multi-course M-C3.

### Security notes without findings

- **XSS:** all content and user text is rendered as React text; the two `dangerouslySetInnerHTML`
  sinks get build-time SVG only (L1). Links are content URLs with `rel="noreferrer"`. Backup import
  goes through `migrate()` and is only rendered as text.
- **Prototype pollution:** imported or pulled JSON is spread into new objects; `JSON.parse` makes
  `__proto__` an own property, so nothing reaches `Object.prototype`.
- **Path traversal via course id:** blocked (`safe()`, percent-encoding is not decoded); see H4 for
  `sub`.
- **Request size:** PUT bodies are capped at 2 MB.
- **YouTube:** embedded from `youtube-nocookie.com` only after a click.
- **History:** no tokens, keys, `config.json` or addresses besides the owner's in any of the 11
  commits; the PDFs' metadata names only headless Chrome. The old bundles in history contain a
  build path (`/home/claude/...`), not personal.

## Data and privacy

What is stored, per profile and course:

| Where                  | What                                                                                                                                                                                                     |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Browser `localStorage` | progress (`lernwerk:<profile>:<course>`): per question box, due day, counts, the last 6 answers with day, confidence and milliseconds; answers per day; exam results; lessons read; daily goal; language |
| Browser `localStorage` | the OIDC user: access token, ID token, profile claims (name, e-mail)                                                                                                                                     |
| Sync server (file)     | the same progress document, under the profile's `sub`; no name or e-mail                                                                                                                                 |

This is learning behaviour of an identifiable person, i.e. personal data. Maciej's age is not
known: if he is under 16 and the service is offered to him as an online service, Art. 8 GDPR (in
Germany 16) asks for a parent's consent; within the family it is likely the household exception,
but that depends on who operates it for whom. Not a legal opinion; to be decided by the owner.

Proposals: a short privacy note in the app ("what is stored where, how to delete it"); scope
`openid profile` (the server does not need `email`, the app uses only the name); a `DELETE
/progress/<course>` and "delete my data on the server" in *More*; no access log with tokens (there
is none today; keep it so); the sync volume belongs in the host's backup.

## Several courses (TMS now, Abitur Hessen next)

Already there:

- **Content per course:** `content/courses/<id>/` with its own `course.json`, catalog, lessons,
  questions, figures and videos; `build_content.py` builds every folder into `data.json`
  (`courses[]`). Figures (`figures/<id>/`) and study sheets (`sheets/<id>/`) are per course.
- **Progress per course:** `lernwerk:<profile>:<course>` locally, `/progress/<course>` on the
  server. Profiles and courses are independent.
- **Course picker:** `CourseList` (`App.jsx:107-134`) lists all courses with their progress;
  the choice is remembered. Optional TMS features (fact learning, test day, exam formats) are
  switched on by `course.json` (`facts`, `testDay`, `exams`).

TMS-specific today, ranked by what blocks an Abitur course (effort: S < 1 day, M 1–3 days,
L > 3 days):

| #     | What                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Effort |
|-------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| M-C1  | **Question model is multiple-choice with exactly five options** (`build_content.py:157-163`, `Blitz` assumes five, `LETTERS = 'ABCDE'`). Abitur tasks are open (operators *nennen*, *erläutern*, *beweisen*), in parts with points (BE), with material (M1, M2) and an expected-answer rubric. Add question types: `mc` (current), `open` (parts with points and a rubric; the learner rates each part, which feeds the boxes as "known/partly/not"), `numeric` (value with tolerance and unit). A type field per block, the renderer per type. | L      |
| M-C2  | **Stable question ids** (M2): a must before a second course grows in parallel.                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | S      |
| M-C3  | **Courses without exam formats crash** (`course.js:38-44`, `targetSecs` used in every session). Make pacing optional (`exams` may be empty, no clock then); validate in the build.                                                                                                                                                                                                                                                                                                                                                              | S      |
| M-C4  | **TMS texts in the UI strings** (`i18n.js`: `modes.facts.sub` "15 patients", `td.rule1-4` "no calculator", `td.norm`, `facts.*`). Move course-specific texts into `course.json` (`texts`), keep generic UI strings in `i18n.js`.                                                                                                                                                                                                                                                                                                                | S      |
| M-C5  | **German authoring words in the parser** (`build_content.py:199,212,214,218-220`: "Das Wichtigste", "Eigene Darstellung", "via Wikimedia Commons", `Beispiel:`/`Merke:`/`Falle:`) and German number format for every course (`fmt`, `:64`). Take them from the course's `lang`. Fine for Abitur (German), needed for any other language.                                                                                                                                                                                                        | S      |
| M-C6  | **PDF build knows TMS** (`build_pdf.py`: module booklets, "Arbeite ohne Taschenrechner", `{title}-Vorbereitung`, default `tmsnat`; `Makefile:9`). Loop over courses; booklet texts from `course.json`.                                                                                                                                                                                                                                                                                                                                          | M      |
| M-C7  | **One bundle for all courses**: every course's content is inlined in one HTML. With an Abitur course per subject this reaches several MB. Split: `data.json` → `courses/<id>.json` loaded when a course opens (dynamic `import()` or `fetch`), a small index (id, title, icon, counts) for the picker. Costs the `file://` mode unless a separate offline build keeps inlining.                                                                                                                                                                 | M      |
| M-C8  | **Course structure for Abitur:** one course per subject and level (`abitur-he-mathe-lk`, …) keeps progress and bundles small and matches how one prepares; add `group` ("Abitur Hessen") and `level` (GK/LK) to `course.json` so the picker groups them, and a catalog that follows the *Kerncurriculum* half-years (Q1–Q4) and the year's *Abiturerlass* focus topics (with the year as a field, since the focus changes yearly).                                                                                                              | S      |
| M-C9  | **Exam simulation for Abitur:** choice between proposals (*Vorschlagsauswahl*), working time per subject and level, allowed aids (calculator type), self-marking against the rubric with a points-to-grade table. Builds on M-C1.                                                                                                                                                                                                                                                                                                               | M      |
| M-C10 | **Global singleton `K`** (`course.js:9-30`) and `setCourse` in render (L4): replace by a context or by passing the course; needed once two courses' data are loaded lazily.                                                                                                                                                                                                                                                                                                                                                                     | S      |

Order: M-C2, M-C3, M-C4 (small, also good for TMS), then M-C1 with M-C9 (the actual Abitur
work), M-C7 when the second course lands, the rest along the way. Progress storage and the sync
server need no change beyond H1–H4.

## Hosting (app platform, like the gallery)

Target: the app runs as an app of the Coolify panel from a container image built by CI; the
homelab only registers the app. The repository stays generic: no host names, no provider names,
every setting from the environment.

Proposed files (not added yet):

- **`Dockerfile`**, multi-stage:
    1. `python:3-slim`: `scripts/build_content.py` → `app/src/data.json`, `app/public/figures/`.
    2. `node:24-alpine`: `npm ci`, `vite build` (hosted build without `vite-plugin-singlefile`, H5).
    3. `mcr.microsoft.com/playwright/python` (pinned): `build_pdf.py` for every course with
       Playwright's Chromium (`CHROME_PATH`, M7) → `sheets/`, `pdf/`.
    4. runtime `node:24-alpine`, user `10001`, read-only root file system: one process that serves
       the static app (with the CSP of H5, long cache for hashed assets, `no-cache` for
       `index.html`), `GET /config.json` generated from the environment, the sync API under
       `/api/progress/<course>`, `GET /healthz`. One origin, so no CORS and the BFF of H2/H5 is
       possible later. `VOLUME /data`, `EXPOSE 8080`,
       `HEALTHCHECK CMD wget -qO- http://127.0.0.1:8080/healthz`.
- **Environment** (documented in the README): `PORT` (8080), `DATA_DIR` (`/data`), `PUBLIC_URL`,
  `OIDC_ISSUER`, `OIDC_CLIENT_ID`, `OIDC_AUDIENCE`, `OIDC_SCOPE`; sign-in and sync off when
  `OIDC_ISSUER` is unset (guest mode, as today).
- **`compose.yaml`** for a local run (guest mode, a named volume) and **`docker-compose.yaml`**
  for the platform: `image: ${LERNWERK_IMAGE:?}`, `env_file: [.env]`, the data directory as a bind
  mount whose path comes from a variable, `read_only: true`, `cap_drop: [ALL]`,
  `security_opt: [no-new-privileges:true]`, `mem_limit`, `restart: unless-stopped`.
- **`.forgejo/workflows/ci.yml`**: on pull requests and `main`: content validation, ESLint,
  `ruff`, Vitest, `node:test`, `npm audit --omit=dev`, image build. On `main` and tags `v*`: push
  the image to the repository's registry (`PACKAGES_TOKEN`), then deploy through the panel's API
  with the repository secret `APPS_TOKEN` and the URL from a repository *variable*
  (`vars.APPS_URL`) so no address is written into the repository; wait for the deployment's
  result and query `/healthz`. `workflow_dispatch` for a manual deploy.
- **`renovate.json`** extending `local>dawid/renovate-config`, with the Playwright image and Node
  versions pinned in the Dockerfile.

The progress files in `/data` are the only state; they belong in the host's backup.

## House basics (proposals)

| Item            | Proposal                                                                    |
|-----------------|-----------------------------------------------------------------------------|
| LICENSE         | none in the repository; question to the owner (code and content may differ) |
| CI              | `.forgejo/workflows/ci.yml` as above                                        |
| Renovate        | `renovate.json` (`local>dawid/renovate-config`)                             |
| Lint / format   | ESLint + react-hooks, `ruff` for `scripts/`, `shellcheck` if scripts appear |
| Tests           | Vitest (app logic), `node:test` (sync server), content build as a test      |
| Git LFS         | images through LFS (done in the import: `.gitattributes`)                   |
| Generated files | `dist/` ignored (this PR); `data.json` and copied figures already ignored   |
