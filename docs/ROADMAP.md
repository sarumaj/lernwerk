# Roadmap

<!-- cspell:ignoreRegExp \b[A-Z]{2}-[A-Z0-9-]+\b -->
<!-- cspell:words HOWTOMED KCGO Altfragen Arithmetik aufstellen Auswahltestzentrale -->
<!-- cspell:words Auswertung Beispielaufgaben Durchführungssatzung Einheitengleichung -->
<!-- cspell:words Ergebnis Formeln Fristen Geplante Keimzellen Naturwissenschaften Termine -->
<!-- cspell:words Testregeln Themenkatalog Universität Vererbung Wasserhärte Wichtiges -->
<!-- cspell:words Zusammensetzung Aktuelles Bewerbung Hinweise Inhalt Kenntnisse Lernplattform -->
<!-- cspell:words Naturwissenschaftliche Regeln Techniken Kombinatorik -->

What is planned for Lernwerk, in order. It builds on the coverage rule (`targets.tsv`, from PR #9).
The TMSnat items come from the coverage audit of December 2026 (an audit of the course against the
official structure, the ITB brochure, the Heidelberg *Durchführungssatzung* and the HAM-Nat
catalogue of July 2024). `make content` writes `dist/coverage.md`, which shows the gap per target of
`content/courses/tmsnat/targets.tsv`; this file says in which order the gaps close. When an item is
done, its targets reach their minimum in the report and the item leaves this file.

## TMSnat: a self-sufficient course

The lessons must teach every concept the TMSnat needs, school basics included, so that every
question of the bank can be solved from them alone. `docs/AUDIT-completeness.md` grades each
concept (taught, thin, missing) and each question against that, and ends with the order of the
work: the lesson format first, then Kombinatorik and probability, the maths basics, physics,
chemistry, biology and the skill groups, one pull request each.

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
| TMSnat fee statute (Universität Heidelberg), tmsnat.org registration steps                  | fee, registration steps                 | linked (checked 2026-12-30)                       |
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
tms-info.org now only points there. The workflow `.forgejo/workflows/watch.yml` checks the official
pages every week and opens one issue, "tmsnat.org changed", when something changed; an agent
updates the course from that issue and the owner reviews it (README.md, "Watching the official
pages"). What has to be watched:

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

The watcher covers the tmsnat.org pages, both PDFs from tmsnat.org (the catalogue only by its
digest, so a change shows up as a new digest and is then read by hand) and both Heidelberg
statutes; `content/courses/tmsnat/watch/pages.json` lists them with the facts each one backs. The
two learning platforms (one needs an account, the other is a script-driven app) and viaMINT are
checked by hand, along with any new version of a statute published under a new address.
