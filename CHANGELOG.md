# Changelog

All notable changes to this project are documented in this file. The release bot
writes each version's section from the commits (Conventional Commits) and the hand-written
Unreleased section.

<!-- markdownlint-disable MD013 -->

## Unreleased

- **mascot:** Mito's own voice and sounds, off by default (a setting next to the talk level): a
  babble of pitched syllables synthesised with Web Audio, timed to its line, seeded by the line,
  in a mood per event (bright, calm, sleepy, curious), capped in length; a pop for a tap, a giggle,
  a whoosh for a spin, a fanfare with the confetti and a yawn on waking. No speech and no audio
  files; silent in timed tasks and while the page is hidden; the music dips while Mito speaks; one
  AudioContext shared with the generated lo-fi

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
