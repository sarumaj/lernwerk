# Technical review

Review of the code as imported (11 commits), with the fixes of the pull request that adds this
file. Course content (the correctness and didactics of `content/`, `facts.js` and the TMS course)
is reviewed separately and only comes up here where its structure is technical. An independent
second review (OpenAI Codex, read-only) checked this one; its additional findings are included and
marked *(2nd review)*, and the claims it corrected are corrected.

Line numbers refer to this branch. Severity: **critical** (data loss or exposure in normal use),
**high** (fix before hosting or before the learner relies on sync), **medium** (fix soon), **low**
(when touching the code anyway).

Scope set by the owner: two courses (TMSnat, towards the November 2027 sitting, and Abitur Hessen
2027 for a fixed set of subjects), learners and an admin, sign-in from a single sign-on in front
of the app, progress per person, hosting as an app of an app platform.

## Summary

| Area          | State                                                                                                     |
|---------------|-----------------------------------------------------------------------------------------------------------|
| Architecture  | Static React app plus an optional sync server; small and readable. No unit or browser tests               |
| Build         | Builds in a clean `node:24` container (content: 277 questions, 169 checks OK; app 1.27 MB, 462 kB gzip)   |
| Dependencies  | `npm audit --omit=dev`: 0 vulnerabilities (app and server). Dev only: vite 5 / esbuild (dev server)       |
| Security      | No XSS path for user input. The sync server's authentication needs hardening before it faces the internet |
| Sync and data | Whole-document last-write-wins: a second device or tab can overwrite the server's progress                |
| Two courses   | Courses, per-course progress and a picker exist; the question model is TMS multiple choice only           |
| Accessibility | Real buttons; selection, feedback and exam state are not exposed to screen readers                        |
| Offline / PWA | Works offline as a file (`file://`); hosted, there is no manifest or service worker                       |
| Hosting       | No Dockerfile, no health endpoint; the PDFs need Chromium at build time                                   |

Fixed in this pull request, one commit each:

| Commit                                                        | What                                                                   |
|---------------------------------------------------------------|------------------------------------------------------------------------|
| `fix(sync): upload progress to the course it belongs to`      | switching courses within 1.5 s overwrote the other course (was C1)     |
| `fix(sync): keep damaged progress and decode request bodies…` | a damaged file read as "nothing stored"; UTF-8 split across chunks     |
| `fix(sync): answer 500 on storage errors and write …`         | one storage error ended the process; non-atomic writes                 |
| `fix(content): evaluate arithmetic checks without eval`       | `K` lines went through Python's `eval`                                 |
| `fix(content): keep build paths out of the app bundle`        | absolute build paths in `data.json` and the bundle                     |
| `fix(lessons): start each lesson with fresh state`            | "Next lesson" kept revealed answers and auto-started the next video    |
| `fix(a11y): show the focus outline on link buttons`           | `all: unset` removed the focus outline                                 |
| `build: …`, `ci: …`, `chore: …`                               | `dist/` ignored, reproducible build, CI, Renovate, commitizen, licence |

## Findings

Status (accounts and sync pull request): C2, H1–H5, H7, M1, M3, M4 and M10 are fixed as proposed
below, with one difference: OIDC accepts JWT access tokens only (no introspection), so the
provider must issue them for the app's audience. H6: an unsaved change and a failed sync are shown
in the header; a damaged local copy is kept aside, not yet offered for download. The server now
also serves the app (one origin, CSP from build-time hashes); see the README.

### Critical

**C1. (fixed) Course switch uploaded one course's progress as the other's.** *(2nd review)*
`app/src/App.jsx:146-152`. The debounced upload read `K.course.id` when the timer fired; `K`
follows the open course. Fixed by taking the id when the upload is scheduled.

**C2. (fixed) A tab or device can upload one person's progress into another person's account.**
*(2nd review)* `app/src/App.jsx:140-152`, `app/src/auth.js:23,45`, `app/src/store.js:39-53`.
Each tab keeps the state it loaded for profile A but takes the *current* token from shared
`localStorage` at every upload. When the owner signs in on the learner's laptop in another tab
(or, with forward auth, the session cookie changes), the next upload from the old tab writes A's
progress under B. The two users here make this a realistic case. *Fix:* the upload carries the
profile it was loaded for (`owner` field or header); the server rejects a mismatch with 409; the
client listens to `storage` events and reloads on a change of user.

### High

**H1. (fixed) Signing in on a second device, or using two devices in turn, overwrites progress.**
`app/src/store.js:31-32`, `app/src/App.jsx:140-152`. A signed-in profile without local progress
takes over the device's guest progress (`load`). On opening, the remote copy is only taken if its
`updated` is newer (`App.jsx:144`); the guest copy was saved recently, so it wins, and the next
change pushes it over the server's copy. The same happens whenever two devices are used in turn:
each device pulls once, on opening, and then pushes its whole state; whoever writes last wins.
*(2nd review)* The pull also compares against the state of the first render, so answers given
while it is pending are dropped, and the applied remote copy is stamped and uploaded again.
Closing the page during the 1.5 s debounce loses the upload; nothing retries it on the next start.
*Fix:* a versioned document instead of whole-state replace. Each answer becomes an event with an
id (`{id, card, t: ms, ok, conf}`); the state is derived from the events, so merging is a union by
event id (not by day: `t` in `log` is a day and `log` keeps only six entries, so a merge on the
current shape cannot tell events apart). Resets are explicit events. The server keeps a revision
and answers `409` to a PUT based on an older one; the client merges and retries. Pull on start,
on `visibilitychange` and before each push; keep a dirty flag in `localStorage` and retry on start
and on `online`. Take the guest copy only after asking.

**H2. (fixed) The sync server accepts tokens of any client and has a weak authentication path.**
`server/sync-server.mjs:15-39`. A JWT for another client of the same issuer passes when
`OIDC_AUDIENCE` is unset, and every opaque token that UserInfo accepts passes. A JWT that fails
verification (wrong audience, expired) is then tried against UserInfo, which bypasses the audience
check *(2nd review)*. Discovery's `issuer` and endpoints are not checked against `OIDC_ISSUER`
*(2nd review)*. A UserInfo answer is cached for 60 s even after the token expired or was revoked,
and a provider outage looks like an invalid token (401 instead of 503). The effect is limited to
the token's own `sub` (data is selected by the verified subject), so another app's token reads
and writes its own user's progress, not someone else's.
*Fix, preferred for this deployment:* the owner's sign-on in front of the app (forward auth). The
app and the API are served from one origin behind it, and the server takes the user from a trusted
header (`AUTH_HEADER_USER`, e.g. `Remote-User`; optional `AUTH_HEADER_GROUPS` and `ADMIN_GROUP`
for the admin), accepted only from the proxy (`TRUSTED_PROXY` addresses, or listening on a
private network only, documented as required) and only with the proxy's shared secret
(`AUTH_PROXY_SECRET`), so a second route around the sign-on cannot sign anyone in. No tokens in
the browser, no CORS. *Fix for the OIDC mode, kept as an option:* require `OIDC_AUDIENCE`, check
`azp`; for opaque tokens, the provider's introspection with the server as a confidential client
(check `active`, `client_id`, `exp`); no fallback from a failed JWT; check discovery's `issuer`
equals the configured one and require HTTPS; negative and outage-aware caching.
`AUTH_MODE=header|oidc|none` selects one.

**H3. (fixed) No limits on the sync server.** `server/sync-server.mjs:19-20,29-39,56-61`. Each request
with a new random opaque token makes one UserInfo request to the provider (the cache only keeps
valid tokens and is emptied at 1000 entries), so the server amplifies a flood. A signed-in user
can create any number of course files (`/progress/<any 128-character id>`, 2 MB each) and fill the
disk. *Fix:* only the known course ids (from the build or `COURSES`), a per-profile quota, a small
per-address limit (or a documented requirement that the reverse proxy limits).

**H4. (fixed) Directory names derived from `sub` can collide or escape.** `server/sync-server.mjs:19,61`.
`safe` admits `@ | :` and `.`; the file name maps `@`, `|`, `:` to `_`, so `a@b` and `a_b` share
one directory, and a `sub` of `..` resolves to the parent of `DATA_DIR`. `sub` comes from the
provider, so this needs a misbehaving or shared provider. *Fix:* directory =
`sha256(issuer + '\n' + sub)` in hex (with header auth: of the header's user). Locally, key
profiles by issuer and subject too (`App.jsx:82`) *(2nd review)*.

**H5. (fixed) Progress documents are not validated.** *(2nd review)* `app/src/store.js:17-23`,
`server/sync-server.mjs:78`, `app/src/App.jsx:589-596`. Both sides check only `v` and that
`cards` is an object (`null` passes); malformed `log`, `days` or `exams` crash the app on every
start once stored, and arbitrary extra fields are stored and synced. A backup carries no course
id, so importing another course's backup replaces this course's progress and is uploaded.
*Fix:* a schema (one module used by app and server) that normalises and rejects; a backup envelope
`{app: 'lernwerk', course, v, state}` checked on import, with a confirmation before replacing.

**H6. (partly fixed) Storage failures are silent.** *(2nd review)* `app/src/store.js:26-35`. Quota
errors on save are swallowed (progress lives in memory only, without a hint), and an unreadable
profile state falls back to the guest copy. *Fix:* tell missing, damaged and unavailable storage
apart, show "not saved" in the header, offer the export.

**H7. (fixed) Access tokens in `localStorage`, no Content-Security-Policy.** `app/src/auth.js:23`,
`app/vite.config.js:5`. The OIDC user (access token, ID token with name and e-mail) is readable by
any script on the origin, and nothing restricts which scripts run. There is no XSS path today, so
this is defence in depth. With forward auth (H2) there are no tokens in the browser at all. *CSP:*
the single-file bundle is intentional (AGENTS.md); its inline script and style can be allowed by
hashes the build writes (`script-src 'sha256-…'`), served as a header by the app server:
`default-src 'self'; script-src 'sha256-…'; style-src 'self' 'unsafe-inline'; img-src 'self' data:;
frame-src https://www.youtube-nocookie.com; connect-src 'self'; object-src 'none'; base-uri 'none';
frame-ancestors 'none'` (in OIDC mode add the issuer to `connect-src` and `frame-src` for the
silent renewal).

**H8. The PDF build renders content in Chromium without sandbox.** *(2nd review)*
`scripts/build_pdf.py:52,58-60,64`. `--no-sandbox`, raw SVG and course metadata into the page.
Content is the project's own, so the risk is a malicious contribution running in CI. *Fix:* run
it in the build container only, without `--no-sandbox` where the container allows, with
JavaScript disabled (`java_script_enabled=False` on the page) and requests blocked
(`page.route('**', abort)` except data URLs).

### Medium

**M1. (fixed) Token renewal is fragile and failures are silent.** `app/src/auth.js:15-38`,
`app/src/store.js:48-53`. `automaticSilentRenew` without a `silent_redirect_uri` loads the whole
app in the hidden iframe (oidc-client-ts defaults it to `redirect_uri`), which then runs
`signinRedirectCallback`, not the silent callback, so the parent waits for a message that never
comes. Whether a refresh token is issued depends on the provider; the app does not request
`offline_access`. When the token has expired, `push` gets 401 and ignores it (`fetch` does not
throw on 401), so progress stays local without a hint. OIDC error responses (`?error=`) are not
handled, the redirect URI follows whatever path was visited, and an exception outside the
callback's `try` leaves the app on "Loading" *(2nd review)*. *Fix:* moot with forward auth; in
OIDC mode `mgr.signinCallback()`, a fixed redirect URI from the config, check `r.ok` in `push`,
and a sync state in the header.

**M2. (fixed) Question ids depend on their position.** `scripts/build_content.py:135-136`. The id is
`<topic key>-<n-th question of that key>` in file order. Inserting, deleting or moving a question
renumbers the following ones, and the learner's boxes and error pile attach to other questions.
The content review's fixes and the larger pool will do exactly that. *Fix:* an explicit id line
per question (`I …`), generated once by a script that gives the existing questions their current
ids, so stored progress stays valid; validated as unique. *Fixed:* every question has an `I` line;
the existing ones kept their positional ids, so no stored progress needed migrating, and
`scripts/assign_ids.py` gives new questions `<key>-<random hex>`.

**M3. (fixed) Start-up and health.** `server/sync-server.mjs:17`. Discovery runs once at top level;
an unreachable provider ends the process. There is no health endpoint. *Fix:* retry with backoff and
answer 503 until ready; `GET /healthz`.

**M4. (fixed) `CORS_ORIGIN` defaults to `*`.** `server/sync-server.mjs:15`. *Fix:* require it in
OIDC mode; not needed with one origin.

**M5. Exam clock and runs.** *(2nd review)* `app/src/App.jsx:417-425`. The exam's interval has no
dependency list, so it is torn down and recreated on every render; quick answering keeps
postponing its first tick, and answers are accepted after the deadline. Header navigation leaves
an exam or a test day without a warning, and opening one group's details after a test day loses
the others' (`App.jsx:759`). A standalone exam has no `beforeunload` warning (only the test day
has one). *Fix:* one interval per exam (`[]` dependencies, answers in a ref), a deadline check in
the answer and submit handlers, a guard on navigation during a run, the test day's results kept
above the result view; persist a running exam in `sessionStorage` and offer to resume.

**M6. Accessibility of the practice views.** `app/src/App.jsx:361,373,435-438,444`,
`app/src/Practice.jsx:34`, `app/src/i18n.js:181,193`. The chosen option is shown by class only (no
`aria-pressed`), the verdict is not announced (no `aria-live`), the exam's question grid marks
answered and flagged by class only, the recall text box has only a placeholder as its label, the
fact table has no headers, and changing the view only scrolls (focus stays behind). `<html lang>`
follows the UI language while the content is German. Generated charts have no text alternative.
*Fix:* `aria-pressed` and `aria-label`s, `role="status"` on the verdict, a visible label, `<th>`
headers, focus to the new view's `h1`, `lang={course.lang}` on the content container, `role="img"`
with a description on charts, `aria-hidden` on decorative emoji.

**M7. (partly fixed) No unit or browser tests.** *Fixed:* the Playwright suite (`e2e/`, `make e2e`,
a CI job). *Proposal, first:* the Playwright suite AGENTS.md asks for (both languages, a lesson, a
session, every exam format, the fact drill, a test day with `page.clock`), run in CI against the
built app. Then Vitest for `store.js` (`grade`, `migrate`, `streak`, the merge of H1), `facts.js`,
the session and exam builders; `node:test` for the sync server against a mock provider (the check
used for this review: discovery, UserInfo, 401/404/200/500, damaged file, large UTF-8 body); ESLint
with `react-hooks`, `ruff` for `scripts/`.

**M8. The build accepts configurations that crash at run time.** *(2nd review)*
`scripts/build_content.py:256-268`, `app/src/App.jsx:385,661-664,679-683`. A `testDay` step
naming an unknown exam, a `facts` exam without `facts` word lists, or an empty source list pass
the build and throw in the app. In CI the figures are LFS pointers and still pass the existence
check. *Fix:* validate these cross-references; check image signatures for release builds (and
fetch LFS objects in the image build).

**M9. Development dependencies are a major version behind.** `npm audit` (all): esbuild ≤0.24.2
through vite 5.4 (GHSA-67mh-4wv8-2f99: a website can read the *dev server*); only `npm run dev` is
affected, not the built app. `npm outdated`: vite 8, `@vitejs/plugin-react` 6, React 19, `jose` 6.
Renovate (this pull request) will offer them; vite's configuration here is three lines.

**M10. (fixed) Default data directory.** *(2nd review)* `server/sync-server.mjs:15`, `.gitignore`.
`DATA_DIR` defaults to `./data` of the working directory, while Git ignores `server/data/`; started
from the root as the README shows, progress lands in an unignored `./data`. A runtime
`app/public/config.json` is not ignored either. *Fix:* resolve the default relative to the module;
ignore both.

### Low

- **L1.** Inline SVG through `dangerouslySetInnerHTML` (`app/src/Learn.jsx:72`,
  `app/src/Question.jsx:13`): own SVG files and the build's charts and tables (text escaped,
  `build_content.py:73-120`), so content is trusted. *Fix:* sanitise SVG at build time (allow
  list, no `script`, `on*`, `foreignObject`, external `href`).
- **L2.** Licence attribution (`app/src/Learn.jsx:73`): author, licence name and the Commons page
  are shown, not a link to the licence; CC BY 2.5 (`ohr.png`) asks for one. `credits.json` has
  `license_url`: pass it through. The other four external figures are public domain; own drawings
  say "Eigene Darstellung"; Nunito is OFL and bundled.
- **L3.** Session keyboard shortcuts (`app/src/App.jsx:314-317`) also fire with Ctrl/Alt/Meta.
- **L4.** `setCourse(course)` runs during render (`app/src/App.jsx:87`) and `K` is a module-level
  singleton; fine for one open course, see the course section.
- **L5.** Guest progress is offered to every profile that signs in on that device for the first
  time (`store.js:31-32`), e.g. the admin on the learner's laptop. Ask first (with H1).
- **L6.** Performance: bundle 1.27 MB (462 kB gzip): `data.json` 827 kB, Nunito inlined as base64
  (~200 kB, every subset), React. Topic views scan the whole question list per topic, and the
  mascot re-renders on every pointer move *(2nd review)*. Fine at this size; index questions by
  topic once and throttle with `requestAnimationFrame` when the Abitur course is added. Figures are
  1280-pixel PNGs of 300–590 kB; WebP at ~800 pixels would be a quarter.

### Security notes without findings

- **XSS:** all content and user text is rendered as React text; the two `dangerouslySetInnerHTML`
  sinks get build-time SVG and escaped tables only (L1). Links come from content, with
  `rel="noreferrer"`.
- **Prototype pollution:** imported or pulled JSON is spread into new objects; `JSON.parse` makes
  `__proto__` an own property, so nothing reaches `Object.prototype`.
- **Path traversal via course id:** blocked (`safe()`; the path is not percent-decoded); see H4.
- **Request size:** PUT bodies are capped at 2 MB, counted in bytes since this pull request.
- **YouTube:** embedded from `youtube-nocookie.com` after a click; since this pull request also on
  the next lesson.
- **History:** no tokens, keys, `config.json` or mail addresses besides the owner's in any commit;
  the import removed `dist/` (with old bundles that held a build path) from the history.

## Data and privacy

What is stored, per person and course:

| Where                  | What                                                                                                                      |
|------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Browser `localStorage` | progress (`lernwerk:<profile>:<course>`): per question box, due day, counts, the last six answers (day, confidence, time) |
| Browser `localStorage` | answers per day, exam results, lessons read, daily goal, mascot setting (same document)                                   |
| Browser `localStorage` | `lernwerk:lang`, `lernwerk:course`; in OIDC mode the OIDC user: access token, ID token, profile claims (name, e-mail)     |
| Sync server (file)     | the progress document under the profile's `sub`; any extra fields a client sends (H5)                                     |

This is learning behaviour of an identifiable person, so personal data. The app does not record
a learner's age. Where the processing rests on consent (Art. 6(1)(a) GDPR) and the app is offered
directly to a child under 16 (the German age limit), Art. 8 GDPR asks for a parent's consent; a
service run within a household may fall under the household exception. Not a legal opinion; for
whoever runs the app to decide.

Proposals: a short privacy note in the app (what is stored where, how to delete it); in OIDC mode
the scope `openid profile` (the server needs no e-mail); `DELETE /progress/<course>` and "delete
my data on the server" under *More*; no access log with tokens or headers (there is none; keep it
so); the data volume belongs in the host's backup.

## Two courses: TMSnat and Abitur Hessen 2027

> **Dropped.** The owner took the Abitur course off the roadmap (December 2026). This section is
> kept for reference; its items are not planned. The TMSnat-only items in it (M-C2, M-C3, M-C6) can
> still be done on their own merit.

The owner's scope: the app holds these two courses cleanly; no general course system. The Abitur
course covers the learner's subjects only: Mathematik (LK), Informatik (LK), Deutsch (GK), Sport
(GK and LK; the theory part), Ethik (GK), for the 2027 *Abiturerlass*.

Already there:

- **Content per course:** `content/courses/<id>/` with its own `course.json`, catalog, lessons,
  questions, figures and videos; the build turns every folder into one entry of `data.json`.
  Figures (`figures/<id>/`) and study sheets (`sheets/<id>/`) are per course.
- **Progress per course and person:** `lernwerk:<profile>:<course>` locally, `/progress/<course>` on
  the server.
- **Course picker:** `CourseList` (`App.jsx:107-134`) with each course's progress; the choice is
  remembered. Fact learning, test day and exam formats are switched on by `course.json`.

What the Abitur course needs, ranked (effort: S < 1 day, M 1–3 days, L > 3 days):

| #    | What                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Effort |
|------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| M-C1 | **Stable question ids** (M2), before either pool grows.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | S      |
| M-C2 | **Courses without exam formats crash** (`course.js:38-44`: `targetSecs` runs in every session). Pacing becomes optional; the build checks the references (M8).                                                                                                                                                                                                                                                                                                                                                                                                                                | S      |
| M-C3 | **TMS texts in the UI strings** (`i18n.js`: `modes.facts.sub` "15 patients", `td.rule1-4` "no calculator", `td.norm`, `facts.*`) and German words in the parser (`build_content.py:199,212,214,218-220`). Move them into `course.json` (`texts`), as AGENTS.md requires.                                                                                                                                                                                                                                                                                                                      | S      |
| M-C4 | **Question types.** The model is multiple choice with exactly five options (`build_content.py:157-163`, `Blitz`, `LETTERS`). Abitur tasks are open (operators such as *nennen*, *erläutern*, *beweisen*), in parts with points (BE), with material (M1, M2) and an expected answer. Add `open` (parts, points, expected answer; the learner rates each part, which feeds the boxes as known/partly/not) and `numeric` (value, tolerance, unit); for Informatik, code shown with highlighting (a package, not vendored). TMS keeps `mc`; the content review's "Aussagen I–III" items fit `mc`. | L      |
| M-C5 | **Abitur simulation:** the choice between proposals (*Vorschlagsauswahl*), working time per subject and level, allowed aids, self-marking against the expected answer with the points-to-grade table. Builds on M-C4.                                                                                                                                                                                                                                                                                                                                                                         | M      |
| M-C6 | **Provenance per question** (owner rule: AI-assisted items are checked and marked): fields `origin` (`own`, `ai-assisted`), `checked` (date, by), `source`, `difficulty`; the build requires `checked` for `ai-assisted`.                                                                                                                                                                                                                                                                                                                                                                     | S      |
| M-C7 | **PDF build knows TMS** (`build_pdf.py`: module booklets, "Arbeite ohne Taschenrechner", `{title}-Vorbereitung`, default `tmsnat`; `Makefile:9`). Loop over courses; booklet texts from `course.json`.                                                                                                                                                                                                                                                                                                                                                                                        | M      |
| M-C8 | **Bundle size:** both courses inline in one HTML. With six Abitur subjects this reaches several MB. Load a course's content when it opens (`import()` of `courses/<id>.json`) with a small index for the picker; keep a fully inlined offline build as a second `make` target.                                                                                                                                                                                                                                                                                                                | M      |
| M-C9 | **`K` singleton and `setCourse` in render** (L4): a context, once two courses load lazily.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | S      |

Order: M-C1, M-C2, M-C3, M-C6 (small, also good for TMS), then M-C4 with M-C5 (the Abitur work),
M-C8 when the Abitur content lands. Progress and sync need H1, C2, H5 as well; nothing
Abitur-specific.

## Dependencies kept current (Renovate)

Inventory of everything third-party that ends up in the app, the build or CI:

| What                           | Version         | Upstream                          | Licence    | How it is tracked                                |
|--------------------------------|-----------------|-----------------------------------|------------|--------------------------------------------------|
| React, React DOM               | 18.3.1          | npm `react`, `react-dom`          | MIT        | npm, `app/package-lock.json`                     |
| oidc-client-ts                 | 3.5.0           | npm                               | Apache-2.0 | npm                                              |
| Nunito (variable font)         | 6.0.1           | npm `@fontsource-variable/nunito` | OFL-1.1    | npm (inlined into the bundle by the build)       |
| Vite, plugin-react, singlefile | 5.4 / 4.7 / 2.3 | npm                               | MIT        | npm (dev)                                        |
| jose (sync server)             | 5.10.0          | npm                               | MIT        | npm, `server/package-lock.json`                  |
| Playwright for Python          | 1.66.1          | PyPI `playwright`                 | Apache-2.0 | `requirements.txt` (new), pip manager            |
| Chromium for the PDFs          | Playwright's    | via Playwright                    | BSD        | follows the Playwright pin (was a system Chrome) |
| Node                           | 24              | nodejs.org                        | MIT        | `.nvmrc` (new), `engines`, CI image              |
| CI images (`node:24-bookworm`) | tag             | Docker Hub                        | various    | `docker:pinDigests` adds digests                 |
| markdownlint-cli2 (CI)         | 0.25.0          | npm                               | MIT        | custom regex manager on `npx --yes pkg@X.Y.Z`    |
| Wikimedia Commons figures      | file title      | commons.wikimedia.org             | PD, CC BY  | content, not software: see below                 |
| YouTube videos                 | video id        | youtube.com                       | uploader's | content, embedded, not stored                    |

Nothing is vendored: there is no copied library, font, stylesheet or script in `app/public/` or
`app/src/`. The bundle inlines npm packages at build time, so a Renovate update reaches it with
the next build. The Commons figures are content: `fetch_figures.py` fetches the current rendering
by file title. *Proposal:* record the Commons revision (`timestamp`, `sha1` from `imageinfo`) in
`credits.json`, so a scheduled check can tell when a file changed upstream.

`renovate.json` (this pull request) extends `local>dawid/renovate-config`, pins image digests,
refreshes the lock files weekly (`lockFileMaintenance`) and tracks the npm tools in CI. CI checks
that both lock files match their `package.json`.

## Hosting (an app of an app platform)

Target: the app runs on an app platform (Coolify or similar) from an image built by CI; the
platform's configuration lives outside this repository. Nothing here names a host or domain.

Proposed files (not added yet):

- **`Dockerfile`**, multi-stage:
    1. `python:3-slim`: `scripts/build_content.py` → `app/src/data.json`, `app/public/figures/`.
    2. `node:24-alpine`: `npm ci`, `vite build`; writes the CSP hashes of the inline script (H7).
    3. `mcr.microsoft.com/playwright/python` at the version of `requirements.txt` (pinned, Renovate
       updates both), `pip install -r requirements.txt`, then `build_pdf.py` for every course →
       `sheets/`, `pdf/`.
    4. runtime `node:24-alpine`, user `10001`, read-only root file system: one process that serves
       the static app (CSP and security headers, long cache for figures and sheets, `no-cache` for
       `index.html`), `GET /config.json` from the environment, the sync API under
       `/api/progress/<course>`, `GET /healthz`. One origin: forward auth covers app and API, and
       no CORS is needed. `VOLUME /data`, `EXPOSE 8080`, a `HEALTHCHECK` on `/healthz`.
- **Environment** (README): `PORT` (8080), `DATA_DIR` (`/data`), `AUTH_MODE` (`header`, `oidc`,
  `none`), `AUTH_HEADER_USER`, `AUTH_HEADER_NAME`, `AUTH_HEADER_GROUPS`, `ADMIN_GROUP`,
  `TRUSTED_PROXY`, `AUTH_PROXY_SECRET` (or `AUTH_PROXY_SECRET_FILE`), `AUTH_PROXY_SECRET_HEADER`;
  for OIDC `OIDC_ISSUER`, `OIDC_CLIENT_ID`, `OIDC_AUDIENCE`, `OIDC_SCOPE`; `COURSES` (allowed
  ids; optional, default the courses of the build). Unset: guest mode, as today.
- **`compose.yaml`** for a local run (guest mode, a named volume) and **`docker-compose.yaml`** for
  the platform: `image: ${LERNWERK_IMAGE:?}`, `env_file: [.env]`, the data directory as a bind
  mount from a variable, `read_only: true`, `cap_drop: [ALL]`,
  `security_opt: [no-new-privileges:true]`, a memory limit, `restart: unless-stopped`.
- **CI, image and release:** on `main` and tags `v*` (the release bot's), build the image (fetching
  the LFS objects), start it once and query `/healthz`, push it to the repository's registry
  (`PACKAGES_TOKEN`), make the Forgejo release from the version's `CHANGELOG.md` section, and
  deploy through the platform's API with the repository secret `APPS_TOKEN` and the URL from a
  repository *variable* (`vars.APPS_URL`), so no address is written into the repository; wait for
  the deployment's result.
- The progress files in `/data` are the only state; they belong in the host's backup.

## House basics

| Item            | State                                                                                  |
|-----------------|----------------------------------------------------------------------------------------|
| LICENSE         | AGPL-3.0-or-later, holder Dawid Ciepiela (this pull request)                           |
| Commits         | Conventional Commits; history rewritten; `.cz.toml` (commitizen), `CHANGELOG.md`       |
| CI              | `.forgejo/workflows/ci.yml`: content, lock files, install, audit, build, Markdown lint |
| Renovate        | `renovate.json` (this pull request)                                                    |
| Git LFS         | images through LFS (in the import)                                                     |
| Generated files | `dist/` ignored and removed from the history; `data.json` and copied figures ignored   |
| Agent guide     | `AGENTS.md` (this pull request)                                                        |
| Lint / tests    | proposal: ESLint + react-hooks, `ruff`, Playwright suite, Vitest, `node:test` (M7)     |
| Image, deploy   | proposal: see Hosting                                                                  |
