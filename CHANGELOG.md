# Changelog

All notable changes to this project are documented in this file. The release bot
writes each version's section from the commits (Conventional Commits) and the hand-written
Unreleased section.

<!-- markdownlint-disable MD013 -->

## Unreleased

## 0.6.0 - 2027-01-01

### Added

- **app:** version in the footer, an about page and a notice when a newer version is served

### Fixed

- **app:** one version check at a time, clearer labels for a same-release build

## 0.5.0 - 2026-12-31

- **app:** a calmer header: one right-aligned row on every width; the sync state is an icon chip
  (synced, syncing, offline, a problem) with its text as tooltip and name; name, language, settings and
  sign-out sit in an account panel behind the avatar; on a phone the search is an icon that opens the field.
- **mascot:** Mito truly speaks: every line (and every tip, in its course's language) generated in
  advance with Kyutai's Pocket TTS (CC BY 4.0) in its preset voice "jane" (VCTK speaker p339,
  CC BY 4.0), the same voice in German and English and unaltered, one small Opus/AAC file per line
  fetched only when Mito says it, the mouth moving with the line's loudness; the browser's speech
  only for a line without a file. The setting "Mito's voice" (with a volume) replaces "Mito's
  sounds", which it carries over; the babble and the sound effects are gone. Sentences with a
  changing count or name stay unspoken, so "New personal best" now comes before its number

## 0.4.0 - 2026-12-31

The TMSnat course is complete: every concept of every task group is taught in full, every question can be
solved from the lessons alone, every formula is KaTeX and every lesson has its own figure.

### Added

- **content:** physics, chemistry and biology taught in full: intuition, the rule with its reason,
  graded worked examples up to TMS level, typical mistakes and exercises in every lesson, with figures
  for every concept (vectors and areas under a curve, reaction energetics, metabolism, genetics and
  more)
- **content:** mathematics from the ground up (Grundlagen, powers and logarithms, percent, geometry,
  Kombinatorik and probability, statistics), and the quantitative and arithmetic lessons taught in full
- **content:** Diagramme und Tabellen, MedNat-Grundverständnis (with organ basics in Hintergrundwissen)
  and Textverständnis taught in full, with new questions, each checked independently
- **content:** a figure of its own for every one of the 176 lessons (434 figures), the build requires
  one per lesson
- **content:** every formula, exponent, root, index and chemical formula in KaTeX (mhchem for
  chemistry); the build rejects plain `x_1`/`x^2`, Unicode sub- and superscripts, roots and numbers glued
  to a variable outside math, and formulas in plain-text fields (titles, Mito's tips)
- **content:** a final completeness audit of the whole course (`docs/AUDIT-completeness.md`): 825
  concepts taught, 0 thin, 0 missing; all 946 questions solvable from the lessons
- **lessons:** paragraphs between the bullets, exercises that reveal a hint before the worked
  solution, and styled tables, in the app and the study sheets
- **exam:** the Text simulation takes whole reading passages only, never a cut one: 20 to 23 questions
  (four texts of five or six), 2.5 minutes each
- **mascot:** Mito's own voice and sounds, off by default (a setting next to the talk level): a
  babble of pitched syllables synthesised with Web Audio, timed to its line, seeded by the line,
  in a mood per event (bright, calm, sleepy, curious), capped in length; a pop for a tap, a giggle,
  a whoosh for a spin, a fanfare with the confetti and a yawn on waking. No speech and no audio
  files; silent in timed tasks and while the page is hidden; the music dips while Mito speaks; one
  AudioContext shared with the generated lo-fi
- **app:** search across the course contents in the browser (lessons, terms, sections, exercises,
  figures, questions), grouped and marked; a hit opens its place
- **app:** hash routes and browser history for every view: Back and Forward work, links open a view,
  a simulation from a link waits for its start
- **music:** optional background music for lessons and free practice: 54 calm CC0/CC BY tracks
  streamed by the server, or lo-fi generated in the browser (three moods, works offline); never
  autoplayed, paused in timed tasks
- **share:** share links for protected courses and modules: valid 1 to 90 days, only a hash stored,
  the visitor learns as a guest in exactly that scope; the creator sees uses and revokes

### Fixed

- **content:** the audit's small leftovers: the AP4W figure shows its counting idea, biology's energy
  diagram shows ΔG, „Lactat“ throughout, typographic primes and anticodon ends in the DNA figures, the
  key no longer the longest option in four biology questions, questions filed under their lessons
- **content:** review findings on chemistry, Diagramme, MedNat and Text questions
- **share:** a link works only while its creator may still see the course
- **app:** search keeps every hit and single letters, and its groups on Back; finished runs do not
  restart

## 0.3.0 - 2026-12-30

### Added

- **watch:** weekly watcher of the official TMSnat pages

### Fixed

- **content:** TMSnat fee and registration steps from the fee statute

## 0.2.0 - 2026-12-30

- Protected courses: a course's `visibility` (`public`, `signed-in`, `{"groups": […]}`); only public courses reach the bundle, protected ones are age-encrypted packs (`content/packs/`, `scripts/packs.mjs`) that the server decrypts at runtime and serves through the API (`/api/courses`) to whom may see them, with their study sheets and a per-person offline copy (`/api/offline`, named and dated). CI checks without a key that no protected plaintext reaches `dist/` or the image (`scripts/check_packs.py`). Design: `docs/DESIGN-protected-courses.md`.
- A loading indicator (violet and yellow, `role=status`, static under reduced motion) shows at once while the bundle loads: the build moves the inlined script and styles behind it; without JavaScript a note says so instead. The app shows the same indicator while it signs in and loads the learners.
- Admins restore from a backup (one person's or everyone's, new download): preview, merge or replace per person and course, typed confirmation, refused when the stored copy changed meanwhile, logged. Learners and guests load their own backup by merging it.
- Header mode can make the sign-in optional (`AUTH_OPTIONAL=true`): the proxy protects `/api/` alone, visitors learn as guests without sending anything, and *Sign in* leads through the proxy and back.
- **mascot**: Mito has many more lines (EN/DE), greetings by time of day, a welcome back, day-streak
  and personal-best milestones, answer streaks of 5 and 10, comfort after three misses, subject tips
  on a tap (from `course.json`), a wink, a spin, sleep when idle, confetti, a draggable corner and a
  talk setting (quietly, normally, a lot) with a rate limit for spontaneous lines

### Dependencies

- vite 8 with @vitejs/plugin-react 6, lock file refreshed
- update react monorepo to v19
- update node.js to v26
- update dependency jose to v6
- pin dependencies

## 0.1.0 - 2026-12-29

### Added

- **content**: more quantitative and arithmetic questions, balanced answer positions, figures from Wikimedia Commons
- **content**: modules 3 to 5 (charts and tables, MedNat, reading comprehension, fact learning, strategy) and the full test day
- **content**: physics, mathematics and module 2, all lessons in full format with 15 figures
- **content**: chemistry, all 40 lessons in full format with 15 figures
- bilingual UI (en/de), question material (passages, stimuli, charts), fact learning and progress format v2
- **figures**: import figures from Wikimedia Commons with their licence credits
- biology as full lessons with 19 figures, figure credits and the test-day simulation
- **lessons**: goals, sections, figures, terms and self-test; a study-sheet PDF per lesson; more cell biology
- module 2, study sheets (app, print, PDF), several exam formats, OIDC client docs and sync with opaque tokens
- course structure, lessons, videos, new practice modes, mascot, OIDC profiles and sync server
- TMSnat module 1 with 121 science questions, study app and PDF

### Fixed

- **sync**: keep damaged progress and decode request bodies whole
- **a11y**: show the focus outline on link buttons
- **lessons**: start each lesson with fresh state
- **sync**: upload progress to the course it belongs to
- **sync**: answer 500 on storage errors and write progress atomically
- **content**: keep build paths out of the app bundle
- **content**: evaluate arithmetic checks without eval

### Dependencies

- update dependency vite to v6 [security]
