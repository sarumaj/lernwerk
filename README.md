# Lernwerk

A static, client-side study app with printable course material. The first course is **TMSnat**, the
German admission test for medical studies (first date planned for May 2027). The app is built to hold
further courses; a course is a folder of plain-text content.

The source code is in English. The user interface is available in English and German. Course content
is written in the language of the course (TMSnat: German, because the test is held in German).

## What the TMSnat course contains

| Part                                                 | Lessons | Questions            |
|------------------------------------------------------|---------|----------------------|
| Biologie, Chemie, Physik, Mathematik                 | 103     | 140                  |
| Quantitative und formale Probleme                    | 6       | 34                   |
| Arithmetisches Problemlösen                          | 5       | 30                   |
| Diagramme und Tabellen                               | 5       | 24                   |
| Medizinisch-naturwissenschaftliches Grundverständnis | 4       | 24                   |
| Textverständnis                                      | 3       | 25 (5 texts)         |
| Fakten lernen                                        | 3       | generated in the app |
| Strategie und Testtag                                | 4       | none                 |

- 133 lessons, each with goals, introduction, sections, terms, example, key point, pitfall and
  self-test; 59 figures (5 of them from Wikimedia Commons); 23 embedded videos. Every lesson is
  also a PDF study sheet (Lernzettel).
- 277 questions, each with a worked solution and a note on every wrong option. 169 carry an
  arithmetic check that the build evaluates.
- All seven task groups can be simulated with their real size and time, and the whole test day
  runs in the order of the test (156 questions, 298 minutes, one break).

All questions and texts are written for this project. They are not official test items. The data in
the charts and tables is invented for practice.

## Using the app

Build it first (`make`, see below; `dist/` is not kept in the repository), then open
`dist/app/index.html` in a browser, or serve the folder `dist/app` from any static web server.
The folder contains the app (one HTML file), the study sheets (`sheets/`) and the external figures
(`figures/`). Progress is stored in the browser (localStorage), per profile and course; it can be
exported and imported as a file under "More".

Videos are embedded from YouTube and only loaded after a click. Opened from `file://`, a video
opens in a new tab instead, because YouTube refuses playback there.

## Architecture

- `app/` React 18 + Vite, bundled into a single HTML file. No server-side logic: selection of
  questions, grading, spaced repetition, timers, the fact-learning generator and all statistics run
  in the browser.
- `content/courses/<id>/` course content as text files (format documented in
  `scripts/build_content.py`).
- `scripts/build_content.py` validates the content and writes `app/src/data.json`.
- `scripts/build_pdf.py` renders question booklets, the script and the study sheets with headless
  Chromium.
- `scripts/figures_tmsnat.py` draws the course's own SVG figures.
- `scripts/fetch_figures.py` fetches figures from Wikimedia Commons together with author and licence.
- `server/sync-server.mjs` optional: stores the progress per signed-in profile (about 70 lines, Node).

```sh
make            # content -> app -> PDFs
make content    # validate only
```

Requirements for building: Node 24 (`.nvmrc`) for the app; Python 3 with the packages of
`requirements.txt` and Playwright's Chromium (`python3 -m playwright install chromium`, or
`CHROME_PATH` pointing to a Chrome) for the PDFs.

### Adding a course

Create `content/courses/<id>/` with `course.json` (title, subjects, exam formats, test-day order),
`catalog.tsv` (key, subject, section, topic), `lessons/*.txt`, `questions/<module>/*.txt` and
`videos.tsv`. Run `make`. The course appears on the start page.

### Figures and credits

A lesson refers to a figure by name (`B name.svg | caption`). If `figures/external.tsv` lists that name
with a file title on Wikimedia Commons, `python3 scripts/fetch_figures.py <id>` stores a rendering under
`figures/external/` and records author, licence and source page in `credits.json`. The build then uses
it instead of the course's own drawing and prints the credit below the figure, in the app and in the
PDFs. Only public-domain, CC0, CC BY and CC BY-SA files are accepted. Five figures of the TMSnat course
come from Commons (animal cell, bacterium, ear, neuron, mitochondrion); all others are own drawings.

## Sign-in with OpenID Connect (optional)

Without configuration the app runs in guest mode. To enable profiles, put a `config.json` next to
`index.html` (see `app/public/config.example.json`):

```json
{ "oidc": { "authority": "https://auth.example.org", "clientId": "lernwerk", "scope": "openid profile email" },
  "syncUrl": "https://lernwerk.example.org/api" }
```

The app is a public client using the authorization code flow with PKCE. The redirect URI is the
URL of `index.html`. Progress is keyed by the `sub` claim; guest progress is taken over on first sign-in.
`syncUrl` is optional and points to the sync server.

Authelia client (verify the keys against the Authelia version in use):

```yaml
identity_providers:
  oidc:
    clients:
      - client_id: 'lernwerk'
        client_name: 'Lernwerk'
        public: true
        authorization_policy: 'one_factor'
        require_pkce: true
        pkce_challenge_method: 'S256'
        redirect_uris: ['https://lernwerk.example.org/']
        scopes: ['openid', 'profile', 'email']
        grant_types: ['authorization_code']
        response_types: ['code']
        token_endpoint_auth_method: 'none'
```

Sync server: `OIDC_ISSUER=https://auth.example.org CORS_ORIGIN=https://lernwerk.example.org node server/sync-server.mjs`.
JWT access tokens are verified against the provider's keys; opaque tokens (Authelia's default) through
the UserInfo endpoint.

## What has been tested, and what has not

Tested here: content validation; app build; in a browser (Chrome via Playwright) both languages, lessons,
all practice modes, every exam format, fact learning, a complete test day, migration of progress from
the previous data format, external figures in app and PDF, the mobile layout; the sync server against
mock tokens (in an earlier revision; since then only messages and the accepted format versions changed).

Not tested: sign-in against a real Authelia instance; video playback (only the existence and
embeddability of the 23 videos was checked through YouTube's oEmbed endpoint); the level of the
questions against real past papers.

## Learning principles built into the app

Retrieval practice instead of re-reading, spaced repetition in five boxes (0, 1, 3, 7, 21 days),
interleaving of subjects, confidence ratings with a list of "sure but wrong" answers, a daily goal with
streak, and wrong answers that return at the end of a session.

## Legal

Past papers and official sample questions are linked under "Sources" and are not copied. Figures from
Wikimedia Commons carry their credit; see `content/courses/tmsnat/figures/external/credits.json`.

## Licence

Copyright (C) 2026 Dawid Ciepiela. [AGPL-3.0-or-later](LICENSE). Whoever runs a modified version
for users over a network must offer them its source. Figures from Wikimedia Commons keep their own
licences (see above).
