# Roadmap

<!-- cspell:ignoreRegExp \b[A-Z]{2}-[A-Z0-9-]+\b -->
<!-- cspell:words HOWTOMED KCGO Altfragen Arithmetik aufstellen Auswahltestzentrale -->
<!-- cspell:words Auswertung Beispielaufgaben Durchführungssatzung Einheitengleichung -->
<!-- cspell:words Ergebnis Formeln Fristen Geplante Keimzellen Naturwissenschaften Termine -->
<!-- cspell:words Testregeln Themenkatalog Universität Vererbung Wasserhärte Wichtiges -->
<!-- cspell:words Zusammensetzung -->

What is planned for Lernwerk, in order. It builds on the coverage rule (`targets.tsv`, from PR #9).
The TMSnat items come from the coverage audit of December 2026 (an audit of the course against the
official structure, the ITB brochure, the Heidelberg *Durchführungssatzung* and the HAM-Nat
catalogue of July 2024). `make content` writes `dist/coverage.md`, which shows the gap per target of
`content/courses/tmsnat/targets.tsv`; this file says in which order the gaps close. When an item is
done, its targets reach their minimum in the report and the item leaves this file.

## TMSnat: content growth, ranked

Ranked by exam weight (items per test day) times how far the pool is from four unseen test days.

| Rank | What                                                                                                                                                                                              | Group, items per day          | Targets                                                |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|--------------------------------------------------------|
| 1    | Pools of MedNat, Text and Diagramme to four test days: +56 MedNat, +55 Text, +56 Diagramme (80 each; Text 16 passages of five questions)                                                          | MedNat 20, Text 20, DT 20     | MN-POOL, TV-POOL, DT-POOL                              |
| 2    | "Aussagen I–III" answer format: lesson sections, MedNat's 30 and Text's 20 items are done; open: at least 10 Diagramme items, labelled `Y format:i-iii`                                           | DT                            | DT-I-III                                               |
| 3    | NaWi depth: every catalogue bullet to its minimum (3, or 4 for calculation-heavy ones), about 190 new items, which gives about 330 NaWi items or eight unseen 40-item blocks                      | NaWi 40                       | NW-* (one row per bullet)                              |
| 4    | Quanti: "Formeln aufstellen" with symbolic answer options (about half of the Quanti items in the brochure), the unit equation (*Einheitengleichung*) as a lesson section and items                | Quanti 20                     | QF-FORMEL, QF-SYMBOL, QF-EINHEIT                       |
| 5    | Realistic stimuli: reading passages of about one page, 600–900 words (T6–T9 done, T1–T5 still 218–263); the MedNat introductions of 100–250 words are done                                        | Text                          | TV-LAENGE                                              |
| 6    | Diagramme chart types: stacked bars, relative units, logarithmic axis, scatter plot, phase diagram, multi-panel figures; each a new `G` type in `build_content.py`, then at least five items each | DT 20                         | DT-GESTAPELT, DT-LOG, DT-STREU, DT-SONDER, DT-MEHRFACH |
| 7    | MedNat pathways: a lesson section on supply areas of nerves and vessels (and the visual pathway), then 15 items                                                                                   | MedNat 20                     | MN-BAHNEN                                              |
| 8    | Arithmetik: the pool to 64 and the HAM-Nat word-problem types: interest, geometry, probability and combinatorics                                                                                  | Arithmetik 16                 | AP-POOL, AP-ZINS, AP-GEOM, AP-WAHRSCH                  |
| 9    | NaWi sub-parts without enough questions: Keimzellen, Gene und Vererbung, Wasserhärte, combinatorics, concave lenses, balancing redox equations; at least three items each                         | NaWi                          | NW-BZ5-KEIM, NW-BG1-GENE, NW-CS7-HAERTE, …             |
| 10   | NaWi item forms: ten items with a graph, a physics sketch or a structural formula                                                                                                                 | NaWi                          | NW-GRAFIK                                              |
| 11   | Background lessons for a learner without school biology: immune defence, heart and circulation, kidney, muscle, synapse; marked as background, without exam keys and without questions            | MedNat, Text (their passages) | new `extra` rows when the lessons exist                |
| 12   | The answer-length cue: the longest option is the correct one in 72 % of the biology and 56 % of the chemistry items; rebalance while editing them                                                 | NaWi                          | –                                                      |

Every new item follows the content rules of `AGENTS.md` (exam level, one correct option, worked
solution, an explanation per distractor, `K` checks for calculations, marked when AI-assisted and
checked independently). After adding items, `make ratchet` raises the floors.

## TMSnat: question pools to four test days

A simulation should not repeat questions before the fourth run. The build warns while a pool is
smaller than four times its exam's item count; once a pool is grown, the warning for that group
becomes an error (a change of `POOL_DAYS` handling in `scripts/coverage_rule.py`).

| Group                       | Items per day | Pool now | Four days | To add |
|-----------------------------|---------------|----------|-----------|--------|
| Naturwissenschaften         | 40            | 140      | 160       | 20     |
| MedNat                      | 20            | 54       | 80        | 26     |
| Quantitative Probleme       | 20            | 34       | 80        | 46     |
| Textverständnis             | 20            | 45       | 80        | 35     |
| Diagramme und Tabellen      | 20            | 24       | 80        | 56     |
| Arithmetisches Problemlösen | 16            | 30       | 64        | 34     |

NaWi reaches four days long before its depth target (rank 3), which asks for about 330 items.

## TMSnat: sources to link

The course's `sources` in `course.json`, from the audit. Linked, never copied (`AGENTS.md`, rule 7).

| Source                                                                                | For                                     | To do                                             |
|---------------------------------------------------------------------------------------|-----------------------------------------|---------------------------------------------------|
| Geplante Zusammensetzung des TMSnat (tms-info.org)                                    | structure                               | linked                                            |
| ITB Beispielaufgaben (brochure; items pp. 7–11, 14–17, 19–33, explanations pp. 34–52) | MedNat, Quanti, Fakten, Text, Diagramme | add page hints                                    |
| Durchführungssatzung TMSnat (Universität Heidelberg)                                  | scoring, rules                          | linked with the official test rules               |
| tms-info.org: Wichtiges am Testtag, Testregeln, Fristen, Ergebnis und Auswertung      | organisation                            | add Testregeln, Ergebnis und Auswertung           |
| HAM-Nat Themenkatalog July 2024 (archived copy)                                       | NaWi                                    | add, marked as archived                           |
| viaMINT HAM-Nat Altfragen (free account)                                              | NaWi, Arithmetik                        | linked; note when it is back online               |
| Profiling Institut free TMSnat test, PDFs per group                                   | all groups (calibration, unofficial)    | add MedNat, Quanti, Fakten, Arithmetik PDFs       |
| heiTEST "Tutorial der Testtag"                                                        | test day                                | add                                               |
| HOWTOMED free area (study plans of 14–20 weeks, review sheet)                         | study plan                              | optional (commercial provider)                    |
| ITB TMS-Originalversionen (paid books)                                                | MedNat, Quanti, Text, DT, Fakten        | study-plan steps: one as baseline, one at the end |

The learner works through the free practice sets himself; the course only calibrates level and
format from them. Scans of bought or copyrighted material are not used.

## TMSnat: watching tms-info.org

A scheduled agent (monthly, more often around registration) checks the official pages and opens
an issue when something changed; an agent updates the course from that issue and the owner reviews
it. What it checks:

| Watch                                           | Signal                                                         | Course impact                     |
|-------------------------------------------------|----------------------------------------------------------------|-----------------------------------|
| Planned composition PDF: hash and "Stand" date  | a change in groups, item counts, times (Fakten lernen 15/20)   | course.json exams, testDay, facts |
| tms-info.org news and new uploads               | "TMSnat" in a title; a new PDF (brochure, sample items)        | formats, sources, targets.tsv     |
| The TMSnat registration site (not live yet)     | goes live; registration window; test places; rules             | ST4, sources                      |
| Fristen und Termine                             | the November 2027 dates and registration window                | ST4, a reminder for the learner   |
| Wichtiges am Testtag, Testregeln                | allowed items, timers, the notes rule for Fakten lernen        | ST1, ST4, FL1                     |
| Ergebnis und Auswertung                         | a TMSnat text replacing the TMS one (items not scored, report) | ST2, ST4                          |
| Heidelberg Durchführungssatzung and fee statute | a new version or amendment                                     | ST2, ST4                          |
| Auswahltestzentrale: Themenkatalog              | a TMSnat catalogue or a new HAM-Nat version                    | catalog.tsv, targets.tsv          |
| viaMINT                                         | relaunch, TMSnat material                                      | sources                           |

The watcher lives outside this repository (it is part of the hosting); this file only says what it
must look at.

## Abitur Hessen 2027

The second course: the Landesabitur Hessen 2027 for the learner's subjects only, Mathematik (LK),
Informatik (LK), Deutsch (GK), Sport (GK and LK, the theory part) and Ethik (GK). Its catalogue
comes from the Hessian *Kerncurriculum* (KCGO) and the topics the 2027 *Abiturerlass* sets for each
subject; to be confirmed with the owner before writing content: which subjects are written, oral or
the presentation exam, and the aids allowed per subject.

The app first needs what `docs/REVIEW-technical.md`, section "Two courses", lists:

1. Small changes that also help the TMSnat: courses without exam formats (M-C2), TMS texts out of
   the UI strings into `course.json` (M-C3), provenance per question (M-C6).
2. Question types (M-C4): `open` (parts with points, material, an expected answer; the learner
   rates each part as known, partly or not, which feeds the repetition boxes) and `numeric` (value,
   tolerance, unit; for Mathematik and Informatik). Informatik code shown with highlighting from a
   package. The TMSnat keeps multiple choice.
3. The Abitur simulation (M-C5): the choice between proposals, the working time per subject and
   level, the allowed aids, self-marking against the expected answer with the points-to-grade table.
4. The PDF build for both courses (M-C7) and lazy loading of a course's content (M-C8), with the
   fully inlined offline build kept as its own `make` target; with lazy loading, the active course
   as a React context instead of the `K` singleton and `setCourse` during render (M-C9).

Then the content, subject by subject, each with a `targets.tsv` like the TMSnat's: the topics of the
*Kerncurriculum* and the *Abiturerlass* as targets, lessons before questions, and exercises in the
style of the Hessian exam tasks (operators such as *nennen*, *erläutern*, *beweisen*; parts with
points). Past Hessian exam tasks are linked, not copied. The course ages out after the 2027 exams;
it is not generalised to other subjects or years.
