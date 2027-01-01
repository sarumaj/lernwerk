# AGENTS.md

Guidance for anyone (human or AI agent) continuing work on this project. It records the decisions
made so far, the conventions that hold the project together, and what is still open.

## What this project is

**Lernwerk** is a static, client-side study app plus printable material (repository `lernwerk`).
It has one course:

1. **TMSnat**, the German admission test for medical studies (human medicine). The test is first
   held on 8/9 May 2027; the course is planned towards the November 2027 sitting, with May 2028 as
   a second chance. It assumes a basic science level (GK/Mittelstufe, biology possibly not taken
   at school), so lessons come before questions, and goes deeper in chemistry and physics; content
   is clearly structured.

This course is the scope; a second course (an Abitur course was planned) is not. Lernwerk is not a
general course system: content and progress stay per course and person, as they are, but nothing is
generalised beyond the TMSnat. The one exception, asked for by the owner: further courses that are
not public can be added as encrypted packs (`docs/DESIGN-protected-courses.md`); the public
bundle, image and repository never hold their plaintext.

Users: learners and admins; an admin sees everyone's progress read-only, downloads it as a backup
(one person's or everyone's), restores it from one (merged into the stored copy, or replacing it)
and can delete a person's data. Learners and guests download their own backup and load it
(merged), also to move a guest's progress to another browser. Sign-in comes from a single sign-on
in front of the app; progress is stored per person.

## Requirements that were set and must keep holding

1. **Language.** Source code is English: identifiers, comments, file and folder names, README. The
   user interface is bilingual (English and German). Course content is in the course's language;
   the TMSnat course is German because the test is in German.
2. **Client-side only.** The app must stay light on the server: a static bundle, all computing in the
   browser. The only server component is the optional app server (`server/`): it serves the
   bundle and stores progress as JSON; it computes nothing for the learner.
3. **Courses are content.** Nothing course-specific belongs in `app/src`; it goes into
   `content/courses/<id>/`. Where the app still carries TMS specifics (texts in `i18n.js`, the
   multiple-choice-only question model), see `docs/REVIEW-technical.md`, section "Several courses".
4. **Lessons are real lessons.** Every topic is a lesson (goals, introduction, sections, terms,
   example, key point, pitfall, self-test), not a bullet list. The "Lernzettel" is the PDF version of
   the same lesson. This applies to every module.
5. **Media depend on the content.** Lessons get figures and videos where they help. Anatomy and other
   figures that need textbook quality are taken from free sources instead of being drawn by hand; any
   external figure needs author, licence and source, shown below the figure.
6. **Exam realism.** Questions are at exam level, exactly one correct option, a worked solution and
   an explanation for every distractor. The test-day simulation follows the real order and times.
7. **No copied exam material.** Past papers and official samples (viaMINT, ITB brochure, Profiling
   Institut) are linked under "Sources", never copied. All questions and texts are written for this
   project. Free sources and the official paid material (TMS brochure, ITB *Originalversionen*) may
   be planned into the course at the right time, as links and study plan steps.
8. **AI-assisted content is checked and marked.** New questions may be written with AI help; each
   one is checked independently (answer, explanation, source, difficulty) before it goes in, and is
   marked as such in the data: the label `Y source:ai-checked`. The check is a separate
   read-only review by another model (key, ambiguity, a second defensible option, level,
   typography) whose findings are fixed before the pull request; the pull request names it.
9. **Look and feel.** Friendly and colourful, deliberately not the cream/teal look of earlier drafts:
   violet and yellow, thick outlines, hard offset shadows, the mascot "Mito" (a mitochondrion). Must
   work on phones. The mascot stays hidden during exams and the test day.
   Mito never nags: taps and milestones always get a line, reactions to answers only above the
   "quietly" talk level, spontaneous lines (greetings, a lesson opened, waking up) at most one per
   gap of the talk level and never while a question is open or the learner types (`mito.js`). Its
   lines are short, friendly, and any science in them must be correct; no medical advice. Motion
   follows `prefers-reduced-motion`; the bubble is `role="status"` and never takes the focus.
   Mito speaks (owner's decision, 2026-12-31, replacing the babble of 2026-12-30): every line is
   generated in advance with an open voice model (Kyutai's Pocket TTS, weights CC BY 4.0, code MIT;
   `content/voice/voices.json`, the files pinned by revision and SHA-256; owner's choice of
   2026-12-31 over Piper): its preset voice "jane" (VCTK speaker p339, CC BY 4.0; a preset, never a
   cloned voice), the same voice in German (`german_24l`) and English, unaltered (no pitch or
   formant effect), with a fixed seed; listen with `mito_voice.mjs sample`. One small audio file
   per line and language, fetched only when Mito says it; the same voice on every device. The
   browser's speech synthesis is only the fallback for a line without a file (a protected course's
   tip, the offline file). Sentences with a placeholder (`{n}`, `{s}`) are not
   spoken, the bubble shows them; a line needs a sentence without one. Tips are spoken in the
   course's language, the other lines in the interface's. Off by default (a setting per device, with
   its volume), never before a learner's action, one line at a time, silent in timed tasks and while
   the page is hidden, the music dipping under it; the mouth follows the line's loudness. A changed
   line needs its new audio (`node scripts/mito_voice.mjs generate --python <python with
   pocket-tts 4.0.1> --download`; some 5–15 s per line on two CPU threads, 3 GB of memory;
   ffmpeg with libopus; committed through Git LFS); CI's check fails otherwise.
10. **Sign-in is generic and configurable.** Either a trusted header set by an authenticating reverse
    proxy (forward auth) or OpenID Connect (authorization code + PKCE, public client). Guest mode
    must keep working without any configuration.
11. **Learning psychology.** Retrieval practice, spaced repetition, interleaving, confidence ratings,
    daily goal and streak are part of the design, not decoration. Keep them when changing flows.
12. **Background music is optional and quiet.** Off by default, never autoplayed (also not after a
    reload), only in lessons and free practice; paused in every timed task with a short note why
    (the real test is silent). Two sources: tracks, not in the app's bundle but streamed
    from the server after the first play; and lo-fi generated in the browser (fully synthesised,
    seeded, moods focus, night, dreamy), which works offline. Tracks only CC0 or CC BY (no NC, ND,
    SA or "royalty-free" licences, no lyrics), each with its source page checked and credited
    (`content/music/tracks.json`, the credits screen, `CREDITS.md`); enough of them (2–3 hours)
    that they are not memorised quickly. Changes to the generator's sound are checked by
    listening to a rendered sample, not only by its tests.

## Owner rules for the repository

- **Licence:** AGPL-3.0-or-later, holder Dawid Ciepiela (`LICENSE`). The repository is
  public: nothing personal (names of learners, their progress, screenshots of real accounts) and
  nothing of the hosting environment goes into files, commits or pull requests.
- **Commits:** Conventional Commits (`type(scope): …`), configured by `.cz.toml` (commitizen). The
  release bot tags releases and writes `CHANGELOG.md` from the commits; keep its `## Unreleased`
  section for hand-written notes.
- **Dependencies:** Renovate (`renovate.json`) keeps every dependency current with its upstream:
  npm packages and lock files, the Python build packages (`requirements.txt`), Node (`.nvmrc`),
  container images (with digests) and the tools CI runs. Nothing is bundled statically without a
  Renovate-tracked version: prefer a package; vendor only where none exists, and then with a pinned
  version and checksum that a Renovate custom manager updates.
- **Binaries** (PNG and other images) go through Git LFS (`.gitattributes`).
- **Pull requests:** run CI's commands locally before handing over (content build, lock files in
  sync, install, audit, app build, `markdownlint-cli2`); do not wait for CI runs.
- **Generic repository:** no names of the hosting environment (hosts, domains, identity provider
  instances). Hosting is an app of an app platform: a `Dockerfile` and compose files, all
  configuration from the environment. The integration lives outside this repository.

## Layout

```text
app/                      React 19 + Vite: the hosted page (index.html, the loader: loader.js, progress bar
                          and retry) with the code in assets/ (content-hashed), and the same app as one
                          HTML file (mode offline, vite-plugin-singlefile: offline.html, make offline)
  src/App.jsx             root, course list, start page, session, exam, result, progress, settings,
                          fact-learning drill, test day
  src/Learn.jsx           lesson list and lesson view
  src/Practice.jsx        free recall, true/false blitz
  src/router.js           hash routes (#/c/<course>/<view>…) and the browser history: Back/Forward,
                          the question before a run is left, scroll per entry (tested in
                          server/test/router.test.mjs); src/navigation.js its React hooks
  src/search.js           search in the browser: folding (ä=ae, ß=ss), stems, ranking, snippets
                          (tested in server/test/search.test.mjs); src/Search.jsx field and page
  src/Question.jsx        shared rendering of passage, stimulus, chart/table and question text
  src/math.js             the formulas' placeholders rendered with KaTeX when a text is shown (memoised)
  src/Header.jsx          the header's controls: line icons, the sync state, the account panel (name,
                          language, settings, sign-in/out); the bar keeps brand, course, search, music, sync
  src/About.jsx           the version in every page's footer, the about page (#/about: version, licence,
                          source, this version's release notes, credits) and the notice of a newer
                          build (polls version.json); src/version.js the build's version, the check
                          and the changelog's notes (tested in server/test/version.test.mjs)
  src/Mascot.jsx          the mascot and the say() event channel; its device settings (lernwerk:mito)
  src/mito.js             the mascot's decisions: rate limit per talk level, line picking, answer
                          and greeting events (tested in server/test/mito.test.mjs)
  src/mitoLines.js        Mito's spoken lines: the text spoken, the file per voice and text, every line
                          (tested in server/test/mito-lines.test.mjs); src/mitoAudio.js plays them:
                          the setting, a learner's action first, one line at a time, the fallback
  src/audio.js            the app's one AudioContext (the lo-fi), run while held; the music's dip
  src/course.js           the active course (K) and helpers
  src/store.js            progress state, migration, Leitner grading, sync client
  src/facts.js            generator for fact-learning patients and questions
  src/exam.js             draws an exam's questions (subject mix, passages, formatShare caps)
  src/i18n.js             all UI strings (en, de), t(), unit(), language switch
  src/Music.jsx           the optional background music: the player, its header control, the credits
  src/music.js            the music's rules: where it plays (lessons, free practice), the shuffle
                          without repeats, the format, the source (tested in server/test/music-rules.test.mjs)
  src/lofi.js             the generated lo-fi's composer: moods, chords, voicing, melody, drums
                          (seeded; sources studied in its header; tested in server/test/lofi.test.mjs)
  src/lofiEngine.js       its synthesiser and scheduler in Web Audio (server/test/lofi-engine.test.mjs)
  src/auth.js             sign-in (header, OIDC), the API client, the protected courses after sign-in
  src/share.js            share links of protected courses: the shared course of this browser, the API
                          calls; Share.jsx the dialog, the list under More and the note in a shared course
  src/data.json           generated by build_content.py (not committed)
  icons/                  SVG sources of the icons: icon.svg (tile with shadow), maskable.svg (full
                          bleed), favicon.svg (reduced for 16 px); make icons renders them
  public/                 copied into the bundle's folder: favicon.ico, the icon PNGs (Git LFS),
                          manifest.webmanifest; icon-512.png is a stable name other pages may link to
content/courses/tmsnat/   course.json, catalog.tsv, videos.tsv, lessons/, questions/<module>/, figures/,
                          targets.tsv + sources.tsv (the coverage rule), cues.tsv (the length cue),
                          watch/ (the official pages the watcher compares, and their snapshots)
scripts/build_content.py  validates content, writes app/src/data.json and dist/coverage.md (public
                          courses only); --pack builds one protected course for packs.mjs
scripts/packs.mjs         protected courses: keygen, pack (encrypt to content/packs/recipients.txt),
                          unpack (into the git-ignored private/courses/<id>/)
scripts/check_packs.py    no protected plaintext in the repository, dist/ or the image (CI; no key)
content/packs/            the protected courses' age-encrypted packs, index.json, recipients.txt
content/voice/            Mito's voice: voices.json (engine, model files, voice, licences, SHA-256), lines.json
                          (each line's text and loudness envelope), CREDITS.md, files/<lang>/ one
                          Opus/WebM and one AAC/M4A file per line (Git LFS); never in the bundle
scripts/mito_voice.mjs    lists, checks (CI) and generates Mito's audio (Pocket TTS via mito_voice_tts.py)
content/music/            the background music: tracks.json, CREDITS.md (written from it), one Opus/WebM
                          and one AAC/M4A file per track (Git LFS); only CC0 and CC BY, never in the bundle
scripts/check_music.py    the music's rule: every audio file a listed track, CC0/CC BY, source page (CI)
private/                  git-ignored: plaintext of protected courses while they are edited
scripts/markup/           build-time Markdown of the content, formulas checked (KaTeX, mhchem) and kept as
                          placeholders with their TeX; svgo for the inline SVG figures
scripts/coverage_rule.py  the coverage rule: targets.tsv against catalogue, lessons and questions
scripts/cue_rule.py       the answer-length cue: the correct option the longest no more often than chance
scripts/i_iii.py          writes "Aussagen I–III" questions from a compact spec; splices fixed ones back
scripts/assign_ids.py     gives new questions a stable id
scripts/watch_official.py the weekly watcher of the official pages (.forgejo/workflows/watch.yml):
                          content/courses/<id>/watch/pages.json against watch/snapshots/, one issue
tests/                    unit tests (unittest)
e2e/                      browser tests (Playwright) of the built app; e2e/fixtures/ holds the
                          protected test course, its pack and its TEST-ONLY key (public on purpose)
scripts/build_pdf.py      question booklets, script, study sheets (Chromium via Playwright)
scripts/figures_tmsnat.py draws the course's own SVG figures
scripts/fetch_figures.py  fetches figures from Wikimedia Commons with credits
scripts/build_icons.py    renders app/icons/*.svg into app/public/ (libvips), writes favicon.ico
server/                   app server: static app (static.mjs: the build's Brotli/zstd/gzip copies by
                          Accept-Encoding, ETag and 304), config.json, CSP, API (auth modes, sync, admin),
                          the music's files (music.mjs: Range requests, only listed tracks), the share
                          links of protected courses (shares.mjs: /api/shares, the visitor's /s/ paths)
app/src/progress.js       progress document: version, migration, validation, merge (app and server)
docs/REVIEW-technical.md  technical review with ranked findings and proposals
docs/DESIGN-protected-courses.md  protected courses: threat model, packs, keys, CI, the owner's steps
docs/ROADMAP.md           what comes next: ranked content growth, pools, watcher
docs/AUDIT-completeness.md  completeness audit: every concept graded taught/thin/missing, unsolvable questions
Dockerfile                content -> app -> PDFs -> app server (non-root, /data); compose.yaml (local run),
                          docker-compose.yaml (app platform: image by digest, settings from the environment)
dist/                     build output, not committed: dist/app (app, sheets/, figures/), dist/pdf
```

## Commands

```sh
make            # content -> app -> PDFs (PDFs must come after the app build, which empties dist/app)
make content    # validate content only; run this after every content edit
make ratchet    # raise the coverage floors in targets.tsv to today's counts (after adding questions)
make test       # unit tests (tests/)
make e2e        # browser tests (e2e/) in a container, after building the app
make offline    # the app as one self-contained HTML file (dist/offline/index.html)
docker compose up --build  # the production image locally (compose.yaml, guest mode)
python3 scripts/assign_ids.py            # give new questions their id
python3 scripts/watch_official.py --dry-run  # compare the official pages with their snapshots
python3 scripts/watch_official.py --update   # rewrite the snapshots (with the course update)
python3 scripts/figures_tmsnat.py        # regenerate own SVG figures
python3 scripts/fetch_figures.py tmsnat  # fetch external figures listed in figures/external.tsv
make icons      # render the icons after changing app/icons/*.svg (needs libvips: vips)
```

Building needs Node 26 (`.nvmrc`; also for `scripts/markup/`, installed by `make content`) and
Python 3 with `requirements.txt` (Playwright). The PDFs use
Playwright's Chromium (`python3 -m playwright install chromium`) or the browser `CHROME_PATH`
names. Everything in `dist/` must come out of `make`; nothing in it is committed.

## Content formats

The authoritative description is the docstring of `scripts/build_content.py`. In short:

- `catalog.tsv`: key, subject, section, topic. Keys M1–M4, `P*`, `C*`, `B*` follow the official
  TMSnat NaWi catalogue (December 2026), which is the HAM-Nat catalogue of July 2024 without
  its logical-reasoning part. `QF*`, `AP*`, `DT*`, `MN*`,
  `TV*`, `FL*`, `ST*` are this project's own breakdown, because no official catalogue exists for
  those groups.
- Lessons (`lessons/*.txt`): `#KEY`, `Z` goal, `E` introduction, `=` section, `-` bullet, `P`
  paragraph (connected text in a section, shown as prose between its bullets),
  `B file | caption`, `T term | definition`, `>` example, `!` key point, `?` pitfall,
  `U task | hint | solution` (an exercise: the hint is revealed first, then the worked solution;
  the hint holds no ` | `), `F question | answer`. Markdown tables in a lesson field are styled
  (written with continuation lines).
- Questions (`questions/<module>/*.txt`): `#KEY`, `I` id, optional `X` stimulus paragraph, `P`
  passage id, `Y` labels (`format:i-iii`, `tag:mesomerie`, counted by `targets.tsv`;
  `source:ai-checked`, the provenance), `G` chart/table spec (JSON), `Q`, `S` statements of the
  "Aussagen I–III" format, options `A`–`E` with `*` on the correct one, `L` solution,
  `K expr ~ value` arithmetic check (plain arithmetic only: numbers, `+ - * / **`, parentheses),
  `a`–`e` distractor explanations. A block starting with `@id Title` defines a reading passage.
- Markup in every text field of questions, passages and lessons: LaTeX math `$…$` / `$$…$$`
  (KaTeX, mhchem `\ce{}`), Markdown emphasis and code, and, with continuation lines (a line
  starting with a plus and a space continues the field above), block Markdown: lists, tables,
  fenced code. It is rendered at build time (`scripts/markup/`), each formula kept as a placeholder
  with its TeX that KaTeX renders in the app (`app/src/math.js`) and for the PDFs; a formula KaTeX
  cannot parse fails the build with file and line. Raw HTML is escaped; links are checked (no
  `javascript:`), Markdown images are off (figures go through `B` lines with credits). Code spans
  and fenced code keep `$` literal. In `T`, `F` and `B` lines the first ` | ` separates the two parts.
- "Aussagen I–III" (`Y format:i-iii`): exactly three `S` lines, shown as I, II, III below the
  question, and five options taken in order from `I_III_OPTIONS` in `build_content.py` („nur I“ …
  „I, II und III“, „keine der drei“); the build rejects anything else. Each distractor's
  explanation names the statements it gets wrong and the typical mistake behind them.
  `scripts/i_iii.py gen SPEC` writes such questions from a compact spec (three `S+`/`S-` lines with
  statement, reason and typical mistake; its docstring has the format) and picks the options so the
  letters stay balanced and the key is not the longest option too often; `splice` puts fixed
  questions back: each block names its target by an `I` line, and nothing else in the file changes.
  Keep the specs out of the repository: the question files are the source.
- Simulation mix: an exam's `formatShare` (`{"i-iii": 0.6}`) caps the questions of an answer format
  per draw at ⌊share × count⌋ (`app/src/exam.js`, tested in `server/test/exam.test.mjs`); the build
  fails when the pool cannot fill the exam within it. The shares follow the ITB brochure's sample
  items (MedNat 5 of 8, Text 5 of 6, Diagramme 0 of 8: 0.6, 0.8, and 0.2 as our own allowance),
  recorded as the targets `MN-MIX`, `TV-MIX`, `DT-MIX` (conf A: eight sample items are a small basis).
- `course.json`: subjects (with `generated: true` for subjects without stored questions, and
  `background: true` for background reading beyond the exam: lessons only, no questions; `tips`,
  short lines in the course's language that the mascot offers when tapped in that subject: they must
  be true, like any content), exam formats (`kind`: default, `grouped` for reading passages,
  `facts`), `testDay` order, `facts` (word lists; `cases` and `caseOptions` for the number of
  patients, `female` the suffix that marks a female occupation, `genders`, `repeatedDiagnoses`; the
  build checks the lists fill every case count), sources, module texts for the booklets.

The build fails on: a missing, malformed or duplicate id, not exactly five distinct options, not
exactly one correct option, a missing distractor explanation, a second line of a field that holds
one text (a lesson's `E`, `>`, `!`, `?`; a question's `Q`, `L`, `K`, `P`, `Y`, `a`–`e`), a failed
`K` check (tolerance 1 %), an unknown key, a topic without lesson, a topic without question (unless
its subject is generated), an exam with too few questions, a missing figure, an own SVG figure that
is not valid XML.

### Coverage rule

`targets.tsv` lists every target of the course from its sources: for the TMSnat each bullet of the
official NaWi catalogue (December 2026, the HAM-Nat catalogue of July 2024 unchanged), the groups of
the official structure and the task types of the ITB brochure, and the test rules; each with source
(`sources.tsv`), page, confidence (O official, S secondary, A own assumption), catalogue keys, a
floor, a minimum and an optional form filter (`format:`/`tag:` labels, `chart:<type>`,
`words:<n>-<m>` stimulus length, `setting:` a course.json
value). The columns are described in `scripts/coverage_rule.py`. The build fails on a catalogue key
that no target names, a key pattern without a catalogue key or lesson, an official target without an
official source with a URL, and a count that differs from its floor: fewer means questions were
lost, more means `make ratchet` must raise the floor (commit the raised floors with the questions,
together with README.md's counts, which the build rewrites).
CI also compares `targets.tsv` with the pull request's base and fails on a lowered floor or a
dropped target, so the floors only go up; removing a wrong question needs the owner's OK in its pull
request. It fails when an exam's pool is under four test days (4 × its count). `dist/coverage.md`
shows question count, floor, minimum and gap per target; the minimums come from the coverage audit
(3 per catalogue bullet, 4 for calculation-heavy ones, pools of four test days). When a new question
covers a sub-topic or answer format that a target filters for, give it the `Y` label; a new target
type needs a row, not a code change.

Question ids are explicit (`I <id>` below `#KEY`) and stored progress refers to them, so questions
can be inserted, moved and edited freely. Never change or reuse an id: a question that changes its
meaning entirely gets a new block (and a new id). Add new questions without an `I` line and run
`python3 scripts/assign_ids.py`, which gives them `<key>-<six random hex digits>`. The questions
that existed before carry their old positional ids (`<key>-<n>`), so progress stored under those ids
still points at the same questions.

### Rules for writing content

- Give every calculation question a `K` line. Recompute by hand as well; the check only catches what
  it is told to compute.
- Each distractor should correspond to a specific, typical mistake, and its explanation should name
  that mistake.
- MedNat and reading questions must be answerable from the text alone. Options that are true in
  reality but not stated in the text are deliberate distractors; say so in the explanation.
- Reading passages have five or six questions each (T6–T8 six; only the total of 20 questions per
  test is published, the split is an assumption). The Text simulation (`kind: grouped`) takes whole
  passages only, never cuts one: passages in random order are added until the exam has at least
  its `count` (20), so it ends with 20–23 questions, four passages with today's sizes. The time
  follows the questions drawn: `minutes / count` per question (2.5 minutes, 50 for 20, 57.5 for
  23), and `formatShare` caps by the questions drawn once they pass the count
  (⌊share × max(count, drawn)⌋). Keep passages at five or six questions so a draw stays near 20.
- Data in charts and tables is invented. Keep it plausible and say nothing that reads like a study
  result.
- Keep the position of the correct option balanced (the build prints the distribution per letter).
- Do not let the correct option be the longest one. Per subject, the build counts the questions
  whose correct option is strictly longer than the others and fails when that count exceeds what
  chance explains (binomial, p = 1/5, 5 %) by more than the subject's ceiling in `cues.tsv`
  (`scripts/cue_rule.py`). Ceilings only fall: an improvement needs `make ratchet`, and CI refuses
  a raised ceiling. `dist/coverage.md` shows the counts per subject.
- Use sport and exercise-physiology contexts where they fit naturally. Do not lower the level for it.
- German typography in content: decimal comma, „…“ quotes, real minus sign in formulas.
- Formulas (owner's rule, 2026-12-30): every formula, exponent, index, root and chemical formula
  is KaTeX math, never plain-text notation: `$x^2$`, `$v_0$`, `$\sqrt{2}$`, `$3x + 12$`, `$2\pi r$`,
  `$\ce{H2O}$`, `$\ce{Na+}$`, nuclides (`$\ce{^{226}_{88}Ra}$`) and reaction equations
  (`$\ce{C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O}$`). Units are no exception: a value whose unit has an
  exponent goes whole into math (`$12\ \text{m}^2$`, `$9{,}81\ \text{m/s}^2$`,
  `$3 \cdot 10^8\ \text{m/s}$`). A whole formula is one `$…$`, never piecewise. Plain stays: prose,
  number-only arithmetic without powers or roots (3 + 4 · 2 = 11), values with simple units
  (5 m/s), arrows in running text. In math the decimal comma is `{,}` (`$6{,}02 \cdot 10^{23}$`),
  multiplication `\cdot`, minus `-`, words `\text{}`, never `|` (use `\lvert … \rvert`). A dollar
  sign in text is `\$`. Options of one question use one style. `scripts/notation_rule.py` fails the
  build on Unicode sub-/superscripts and roots, plain `x_1`/`x^2`, and numbers glued to a variable
  (3x) outside math; figures (SVG) and charts (`G`) keep Unicode indices. Plain-text fields have no
  math renderer (course.json's strings such as the mascot's `tips`, catalog.tsv's titles): no
  formulas there, say it in words („602 Trilliarden Teilchen“, „NAD“); the rule checks them too.
- Spelling follows the chemical nomenclature, with c rather than k: Lactat, Pyruvat, Glucose,
  Gluconeogenese; primes in figures are ′ (5′→3′), not an apostrophe.
- Markdown in content only where structure helps (a table or code in a lesson, a list in a
  solution); a field spans several lines with continuation lines (starting with a plus and a space).

## Code conventions

- English everywhere in code. No German identifiers, comments or class names.
- Every user-visible string goes through `t()` / `unit()` with entries in both `en` and `de` in
  `i18n.js`. Strings that come from course data are not translated.
- The printed labels in `build_pdf.py` ("Lernziele", "Merke" …) are German on purpose: they belong to
  the German courses, not to the UI.
- Progress state has a version (`v: 3`; 1 used German field values, 3 added `epoch` for resets,
  `settingsAt` for the settings and an `id` per exam attempt).
  Its shape lives in `app/src/progress.js`, shared by app and server: any change needs a step in
  `migrate()`, a rule in `normalize()` (which rejects rather than repairs) and in `merge()`, whose
  rules must stay commutative and idempotent (tests in `server/test/progress.test.mjs`). A reset or
  an admin's restore that replaces sets a new `epoch`, which wins every merge; a loaded backup and
  a restore that merges are taken in at the current epoch (`takeIn`), so nothing stored is lost.
  Backup files: `envelope()` (one course; an admin's names the person) and `peopleBackup()`
  (everyone's), read by `unwrap()` and `readPeople()`, which reject a file with any invalid part.
  An admin's restore (`PUT /api/admin/people/<id>/progress/<course>`) names the revision its
  preview saw and is refused (409) if the copy changed since; the server logs every restore.
- localStorage keys: `lernwerk:<profile>:<course>` (profile `guest` or `u:<id>`, the id from
  `/api/me`), `…:sync` (server revision, unsent changes), `…:damaged` (a stored copy that did not
  validate, kept aside), `lernwerk:course`, `lernwerk:lang`, `lernwerk:signin` (header mode: this
  browser signed in before). The old guest key `lernwerk:gast:<course>` is still read.
  `lernwerk:mito` holds the mascot's settings on this device (talk level, voice on or off and its
  volume (`sound` before the voice was spoken is still read), corner,
  day of the last greeting, time of the last spontaneous line); it is not part of the synced
  progress. Guest progress is taken over into a profile only after asking.
- Sign-in (`auth.js`, `server/auth.mjs`): `header` mode is the main path; keep the browser free of
  tokens there. Header mode trusts the user headers only from `TRUSTED_PROXY` and only with the
  proxy's shared secret (`AUTH_PROXY_SECRET`, compared in constant time, taken off the request
  first); keep both checks, never fall back to the headers alone. Every progress request names its
  profile (`X-Lernwerk-Profile`); keep that check. With `AUTH_OPTIONAL=true` the proxy protects
  `/api/` alone; the app asks `/api/me` only while `lernwerk:signin` is set (after a sign-in in
  this browser), so a visitor sends no request at all.
- Third-party notices: the app build writes the licence texts of every package in the bundle (from
  the module graph, plus KaTeX and highlight.js for `markup.css`) to
  `dist/app/THIRD-PARTY-NOTICES.txt` and into `index.html` as a comment (`app/vite.config.js`); the
  build fails when a package has no licence file. A new external figure needs its credit
  (`credits.json`: author, licence, licence URL, source page), shown in the app and the PDFs.
- The single-file app stays: the offline copy (`offline.html`, which `/api/offline` hands out, and
  `make offline`) is one file that runs on its own. The hosted page loads the same app in parts,
  with a progress bar (`app/loader.js`). Study sheets and external figures live next to it in
  `dist/app/sheets` and `dist/app/figures`; the app refers to them with relative paths.
- Own figures: add a block to `figures_tmsnat.py` using the existing helpers (`svg`, `txt`, `lab`,
  `arrow`, `axes`, `curve`, `box`, `rect`, `ring`, `line`, `save`). Always render and look at a new
  figure; label overlaps were the most common defect.
- External figures: add `name.svg<TAB>File title on Commons[<TAB>language]` to `figures/external.tsv`
  and run the fetch script. It downloads a 1280-pixel rendering, because Wikimedia throttles original
  files and non-standard sizes, and it stops on licences other than public domain, CC0, CC BY,
  CC BY-SA. Wikimedia also rate-limits the API; wait rather than retry in a loop.

## Testing

CI (`.forgejo/workflows/ci.yml`) validates the content, checks that no coverage floor drops,
checks the lock files, audits the shipped dependencies, builds the app, runs the unit tests
(`tests/`, Python's `unittest`) and the browser tests (`e2e/`), and lints the Markdown.

The browser tests (`e2e/tests/*.spec.js`, Playwright with headless Chromium) run against the built
`dist/app`, served by the real server (`server/server.mjs`, with its CSP) in guest mode: both
languages (also on a phone viewport), a lesson, a practice session with its stored progress, free
recall and the blitz, every exam format of `course.json` (read from the course, not hard-coded), an
exam that runs out of time, the fact-learning drill, a complete test day, a guest's backup moved to
another browser (`backup.spec.js`) and the mascot (`mito.spec.js`: greetings, tips, taps, the talk
setting, dragging, sleep, confetti, reduced motion; `Math.random` pinned; `mito-voice.spec.js`: the
voice setting, a tap playing its line's own file (playback stood in), a tip in the course's
language, the mouth, one line at a time, the fallback to the browser's speech, silence in a timed
task). A
second server in header mode runs `accounts.spec.js`, where each test sets the proxy's headers (with
its shared secret) itself: sync across two devices, a tab of another person, the admin view, the
admin's restore (merge and replace, from the downloaded files), deleting one's data, no CSP
violations, and user headers without the secret signing nobody in. A third server in header mode
with `AUTH_OPTIONAL=true` (project `public`) runs the guest tests again and `public.spec.js`, which
plays a proxy that protects `/api/` alone: a visitor sends nothing and gets no cookie or console
error, the sign-in through `/api/login` takes the guest's progress along, and a session that ended
leaves a guest. `navigation.spec.js` checks the hash routes: Back and Forward through course, lesson
and practice, a reload and a direct link on a deep URL (also as a guest), the question before Back
drops a round, a simulation that Forward does not resume, and the result in place of its simulation;
`public.spec.js` also signs in from a lesson and comes back to it. `search.spec.js` finds lessons,
terms, sections and questions, opens a result at its place and comes Back to the results, also by
keyboard and in German. `share.spec.js` (on the header-mode server) shares one module of the
protected test course from its card and from the Learn view; a fresh browser without an account
opens the link and sees that module alone, as a guest; the creator sees the use and revokes it,
which ends the visitor's copy and shows the expired page. `header.spec.js` (header-mode server)
keeps the header on one right-aligned row at 1280 and 800 px and inside 390 px (the search an icon
there), signed in and as a guest, names the sync state, and drives the account panel by keyboard
(focus kept inside, Escape returns it). `loading.spec.js` checks the loading
indicator of `index.html`: in the served page before the loader's script, its progress bar
counting the bytes while the app's script is held back, a retry after a failed load and a note
after a stalled one, visible while `config.json` is held back and gone once the app mounted, static
under reduced motion, the note instead of it without JavaScript, and the app's files cached for
good (a second visit fetches next to nothing). Timed phases are skipped with `page.clock`.
`make e2e` builds the app and runs them in Playwright's image (pinned by digest, the same release
as `@playwright/test`);
the server and the browser share the container, so no port is published. On a machine with rootless
Docker, `DOCKER_HOST` must point to its socket. Add a test for every new view or flow; take
screenshots for a pull request with `page.screenshot` in a scratch spec, and note that an installed
clock freezes CSS transitions, so such screenshots can show half-applied styles.

Every change is also checked by:

1. `make content` (validation output must show full catalogue coverage and no errors);
2. rendering PDF pages to images and looking at them, when the PDFs change.

The server has its own tests (`cd server && npm test`, Node's test runner): API, auth modes,
storage, static serving and the progress document. Next proposals: unit tests for `facts.js`.

Not tested at all: sign-in against a real identity provider or proxy (header mode is tested with the
headers set by the test, OIDC with locally signed tokens), actual video playback.

## Known gaps and open work

The plan for closing them, in order, is `docs/ROADMAP.md`.

- **Content review** (2026-12-28): its 14 high-severity items (a wrong fact or calculation in
  lesson lines, distractor explanations and one reading rule), 12 of its 13 medium ones and its
  low items (grouped by subject, December 2026) are fixed; no answer key was wrong. The
  answer-length cue is within chance in every subject (`dist/coverage.md`). Of the topic gaps it
  named, immunology, organ physiology and muscle are background lessons (HG1–HG5), nuclear physics
  is CA5, fluid flow PM4, the ideal gas law PW4, reaction types (substitution, addition) are named
  in CG2 and CG5, and sugar stereochemistry (D/L in the Fischer projection, enantiomers, epimers)
  is part of CG9 with the target NW-CG9-ZUCKER. Settled as out of scope, because the official NaWi
  catalogue (December 2026, `sources.tsv` P6) has no bullet for them: magnetism (its "Elektrizität"
  lists charge, field, capacity, Coulomb, current, circuits, power and alternating current, p. 1)
  and reaction mechanisms (its "Chemische Reaktionen" and "Organische Moleküle" list no
  mechanisms, p. 2). A new catalogue version reopens the question. Scoring, admission and repeat
  rules follow the Heidelberg *Satzung zur Durchführung des TMSnat* (03.02.2026) and tmsnat.org;
  what is still unpublished (the split of the texts in Textverständnis) is hedged in the lessons.
- **Technical review** (`docs/REVIEW-technical.md`): its findings on sync and sign-in (C2, H1–H5,
  H7, M1, M3, M4, M10) are fixed; open are H6 in part (storage errors are shown, not yet told apart
  from damaged data in the UI), H8, M5, M6, M8 and M9; its proposals for an Abitur course are dropped.
- The level of the questions has not been compared against real past papers (viaMINT needs an
  account).
- Videos: the topics in `videos.tsv` have a video (existence and embeddability checked through
  YouTube's oEmbed endpoint, playback not). All other topics show a YouTube search link. The
  channels suggested at the start (Khan Academy DE, Elise hat Zeit, physik-mathe einfach) were not
  researched systematically.
- Source list: TMS Buddies and Anki decks are not researched and not listed.
- External figures: those in `figures/external.tsv`. The eye is still an own drawing; membrane,
  mitosis, meiosis and DNA are candidates for replacement.
- Question pools: every group holds four test days, and the build fails when one falls below that;
  `dist/coverage.md` (section "Question pools") shows each pool against that, README.md the counts
  per part. Do not write counts into
  this file: they go stale.
- Organisational facts about the test (dates, registration, fee, permitted items, rules, scoring)
  come from the official site tmsnat.org (service.tmsnat.org, live since December 2026; tms-info.org
  now only points there) and the Heidelberg statute, and may change. The lesson ST4 and the sources
  point to tmsnat.org as the binding reference; each source in `course.json` records the date its
  link was last checked (`checked`). The weekly workflow `watch.yml` compares the official pages
  with their snapshots (`content/courses/tmsnat/watch/`) and opens one issue on changes; the course
  is updated from that issue, in a pull request that also commits the new snapshots
  (`python3 scripts/watch_official.py --update`), and reviewed by the owner. The watcher never
  edits content. When the course starts relying on another official page, add it to
  `watch/pages.json` with the facts and lessons it backs.
- No standard score is shown for simulations, because no norm values exist for TMSnat yet.

## Working agreements

- Verify before claiming: run the build, look at the rendered result, and report what was and was not
  tested.
- Progress reports to the project owner include concrete excerpts or screenshots.
- Do not copy copyrighted exam questions or figures without a free licence into the repository.
- Keep deliverables reproducible from the repository: anything in `dist/` must come out of `make`.
