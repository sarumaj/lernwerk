# Roadmap

<!-- cspell:ignoreRegExp \b[A-Z]{2}-[A-Z0-9-]+\b -->
<!-- cspell:words HOWTOMED KCGO Altfragen Arithmetik aufstellen Auswahltestzentrale -->
<!-- cspell:words Auswertung Beispielaufgaben Durchführungssatzung Einheitengleichung -->
<!-- cspell:words Ergebnis Formeln Fristen Geplante Keimzellen Naturwissenschaften Termine -->
<!-- cspell:words Testregeln Themenkatalog Universität Vererbung Wasserhärte Wichtiges -->
<!-- cspell:words Zusammensetzung Aktuelles Bewerbung Hinweise Inhalt Kenntnisse Lernplattform -->
<!-- cspell:words Naturwissenschaftliche Regeln Techniken -->

What is planned for Lernwerk, in order. It builds on the coverage rule (`targets.tsv`, from PR #9).
The TMSnat items come from the coverage audit of December 2026 (an audit of the course against the
official structure, the ITB brochure, the Heidelberg *Durchführungssatzung* and the HAM-Nat
catalogue of July 2024). `make content` writes `dist/coverage.md`, which shows the gap per target of
`content/courses/tmsnat/targets.tsv`; this file says in which order the gaps close. When an item is
done, its targets reach their minimum in the report and the item leaves this file.

## TMSnat: content growth, ranked

Every ranked item of the audit is done: all targets of `targets.tsv` are at their minimum
(`dist/coverage.md`, sum of the gaps 0). New growth gets a row here first, with its targets.

Scope questions settled against the official NaWi catalogue (December 2026, `sources.tsv` P6):
sugar stereochemistry (D/L, Fischer projection, epimers) is in scope under "Kohlenhydrate" and
"Isomerie" and is covered (CG9, target NW-CG9-ZUCKER); magnetism and reaction mechanisms are out
of scope, because the catalogue has no bullet for them (pp. 1–2).

Every new item follows the content rules of `AGENTS.md` (exam level, one correct option, worked
solution, an explanation per distractor, `K` checks for calculations, marked when AI-assisted and
checked independently). After adding items, `make ratchet` raises the floors.

## TMSnat: question pools to four test days

A simulation should not repeat questions before the fourth run. Every pool has reached four times
its exam's item count, and the build now fails when one falls below it (`POOL_DAYS` in
`scripts/coverage_rule.py`); `dist/coverage.md` (section "Question pools") shows each pool against
that.

## TMSnat: sources to link

The course's `sources` in `course.json`. Linked, never copied (`AGENTS.md`, rule 7). Each source
records the date its link was last checked (`checked`, shown in the app); every link answered on
that date.

| Source                                                                                      | For                                     | Status (all links checked 2026-12-29)             |
|---------------------------------------------------------------------------------------------|-----------------------------------------|---------------------------------------------------|
| tmsnat.org: Inhalt, Training, Hinweise und Techniken, Am Testtag, Regeln, Ergebnis, Termine | structure, rules, scoring, dates        | linked (official site, live since December 2026)  |
| tmsnat.org Lernplattform 1 (free account) and Lernplattform 2 (no account)                  | all groups (official practice)          | linked; Lernplattform 1 is the primary source     |
| Themenkatalog "Naturwissenschaftliche Kenntnisse" (December 2026)                           | NaWi                                    | linked with page hints; `targets.tsv` source P6   |
| ITB Beispielaufgaben (brochure of the old TMS)                                              | MedNat, Quanti, Fakten, Text, Diagramme | linked with page hints per group                  |
| Durchführungssatzung TMSnat (Universität Heidelberg)                                        | scoring, rules                          | linked with paragraph hints                       |
| Geplante Zusammensetzung des TMSnat (tms-info.org, 26.06.2026)                              | structure (history)                     | linked, marked as superseded                      |
| HAM-Nat Themenkatalog July 2024 (archived copy)                                             | NaWi (history)                          | linked, marked as archived                        |
| viaMINT HAM-Nat Altfragen (free account)                                                    | NaWi, Mathematik                        | linked; offline until 04.01.2027 (noted)          |
| Profiling Institut free TMSnat test and PDFs per group                                      | all groups (calibration, unofficial)    | linked: online test, seven group PDFs, paper test |
| heiTEST "Der TMS-Testtag" (interactive tour)                                                | test day                                | linked, marked as the old TMS                     |
| HOWTOMED free study plans (14–20 weeks)                                                     | study plan                              | linked, marked as commercial and optional         |
| ITB TMS-Originalversionen I–III (paid books)                                                | MedNat, Quanti, Text, DT, Fakten        | named in ST3 and the Training source              |
| med-freak.com                                                                               | –                                       | not linked: books only, no free TMSnat set        |

Learners work through the free practice sets themselves; the course only calibrates level and
format from them. Scans of bought or copyrighted material are not used.

## TMSnat: watching tmsnat.org

The official site moved from tms-info.org to tmsnat.org (service.tmsnat.org) in December 2026;
tms-info.org now only points there. A scheduled agent (monthly, more often around registration)
checks the official pages and opens an issue when something changed; an agent updates the course
from that issue and the owner reviews it. What it checks:

| Watch                                                       | Signal                                                              | Course impact                     |
|-------------------------------------------------------------|---------------------------------------------------------------------|-----------------------------------|
| tmsnat.org "Aktuelles" (start page)                         | a new post: dates, places, material, changes                        | sources, ST4                      |
| tmsnat.org "Inhalt"                                         | groups, item counts, times, the number of patients in Fakten lernen | course.json exams, testDay, facts |
| tmsnat.org "Termine und Fristen"                            | registration windows and test days after 2027                       | ST4, a reminder for the learner   |
| tmsnat.org "Am Testtag", "Regeln", "Hinweise und Techniken" | allowed items, timers, notes, answer-sheet rules                    | ST1, ST2, ST4, FL1                |
| tmsnat.org "Ergebnis und Bewerbung"                         | scoring (equating, standard score), validity                        | ST2, ST4                          |
| Themenkatalog-NAT.pdf: hash and "Stand" date                | a new catalogue version                                             | catalog.tsv, targets.tsv          |
| tmsnat.org Lernplattform 1 and 2                            | new practice sets, new groups covered                               | sources, ST3                      |
| Heidelberg Durchführungssatzung and fee statute             | a new version or amendment                                          | ST2, ST4                          |
| viaMINT                                                     | back online (04.01.2027), TMSnat material                           | sources                           |

The watcher lives outside this repository (it is part of the hosting); this file only says what it
must look at.

## Abitur Hessen 2027

The second course: the Landesabitur Hessen 2027 for the target learner's subjects only, Mathematik (LK),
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
