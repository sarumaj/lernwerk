# Completeness audit of the TMSnat course

<!-- cspell:disable -->

The course should be **self-sufficient**: a learner with no other book, gaps in school knowledge
included, learns every concept the TMSnat needs from the lessons alone and can solve every question
in the bank. This audit (December 2026) checks that claim concept by concept and question by
question. It replaces the measure of the depth pass (words and worked examples per lesson) with the
question that matters: is a concept *taught*?

## How it was measured

**Grades.** A concept is

- **taught** when the lessons give an intuition, the rule with its reason, when it applies and when
  it does not, worked examples graded from easy to test level, the typical mistakes, and practice
  (self-test cards or bank questions);
- **thin** when some of these are missing (each row says which);
- **missing** when no lesson teaches it.

**Concept map.** The concepts come from the official sources the course already follows
(`content/courses/tmsnat/sources.tsv`): the TMSnat structure on tmsnat.org (groups, item counts,
times), the NaWi catalogue *Naturwissenschaftliche Kenntnisse* (December 2026, the HAM-Nat catalogue
of July 2024 unchanged, P6) bullet by bullet, the task types of the ITB brochure (P2) and every
target of `targets.tsv`. Each catalogue bullet was broken down into the concepts its questions
use, and the school knowledge they silently assume was added as *prerequisites* (Grundlagen).

**Self-sufficiency test.** For every question of a subject (all 491 questions of Mathematik,
Quantitative und formale Probleme, Arithmetisches Problemlösen, Physik, Chemie and Biologie; samples
of
Diagramme, MedNat and Textverständnis, whose questions are meant to be answered from their own
text), each step of the worked solution and the knowledge needed to reject the distractors was
checked against what the lessons say. A question fails when a step needs a rule, fact or method
no lesson gives, and counts as *partly* solvable when every rule is there but the question needs a
step that no lesson shows.

**Independent student.** A second model (Codex, read-only) played a student who owns only these
lessons and Mittelstufe knowledge with gaps, on 54 randomly drawn questions across all subjects
(seed 20261230), without looking at the keys first. Its findings are in the section
"Independent student check".

The grades of different subjects were made by different reviewers; the maths reviewer applied the
"graded examples from easy to test level" part most strictly, which is part of why maths scores
lowest. Read the grades within a subject, not as a ranking across subjects.

## Summary

| Subject                              | Concepts | Taught | Thin | Missing | Questions checked | Not solvable | Partly |
|--------------------------------------|---------:|-------:|-----:|--------:|------------------:|-------------:|-------:|
| Mathematik, Quantitative, Arithmetik | 113      | 59     | 42   | 12      | 166               | 0            | 10     |
| Physik                               | 122      | 91     | 28   | 3       | 81                | 0            | 7      |
| Chemie                               | 159      | 125    | 16   | 18      | 136               | 0            | 5      |
| Biologie                             | 98       | 85     | 13   | 0       | 108               | 0            | 2      |
| Diagramme und Tabellen               | 29       | 20     | 8    | 1       | 20 sample         | 0            | 4      |
| MedNat                               | 10       | 9      | 1    | 0       | 15 sample         | 0            | 0      |
| Textverständnis                      | 5        | 4      | 1    | 0       | 8 sample          | 0            | 0      |
| Fakten lernen, Strategie             | 7        | 7      | 0    | 0       | –                 | –            | –      |
| Prerequisites (school basics)        | 23       | 12     | 7    | 4       | –                 | –            | –      |

What this means:

1. **Coverage is complete, teaching is not.** No question needs a rule that no lesson names. But
   24 questions of the full passes (and 4 of the 20 sampled chart questions) need a step that no
   lesson *shows* (a combination of two rules, a method named in
   one clause), and a weak student fails exactly there.
2. **Kombinatorik is the weakest area of the course: 0 of its 10 concepts are taught.** Lesson M4
   packs probability, combinatorics, statistics and test quality into one lesson; combinatorics is
   five bullets and one worked example, with no counting principle, no identical objects, no urn
   table, no "all minus the forbidden" and no practice. Probability and statistics: 7 of 20 taught;
   conditional probability, Bernoulli chains, quartiles and boxplots are missing.
3. **School basics are assumed, not taught.** Fractions with letters, negative numbers and the
   order of operations, rearranging multi-step formulas, binomial formulas, estimating square
   roots, vectors and the area under a graph are used by questions in maths, physics, chemistry
   and biology, and no lesson teaches them.
4. **Several lessons are overloaded** (M4, M1, QF4, AP2, AP4, AP5; PM1, PM3, PM4, PO5, PL1; CR1,
   CC2,
   CS6, CS7, CG9; BS5; DT1, DT4; MN3): several concepts in a few bullets each. Splits are proposed
   below.
5. **The lesson format limited the teaching**: bullets only, one example box, no practice with a
   hint, unstyled tables. The minimal change is in the section "Format limits".

## Mathematik, Quantitative und formale Probleme, Arithmetisches Problemlösen

### Concepts

| Concept                                           | Key | Taught in    | Grade   | Missing                                                                                  |
|---------------------------------------------------|-----|--------------|---------|------------------------------------------------------------------------------------------|
| Potenzgesetze (Produkt, Quotient, Potenz)         | M1  | M1           | taught  | –                                                                                        |
| Negative Hochzahl, a⁰ = 1                         | M1  | M1           | thin    | reason in one clause; no own example, no practice beyond one card                        |
| Wissenschaftliche Schreibweise, Vorzahl normieren | M1  | M1, QF2      | taught  | –                                                                                        |
| Summe von Zehnerpotenzen (gleiche Hochzahl)       | M1  | M1           | thin    | one bullet; no example, no practice                                                      |
| Wurzel als Potenz, Wurzel aus Zehnerpotenz        | M1  | M1           | thin    | one bullet + one card; no worked example                                                 |
| Quadratwurzel abschätzen (nicht-Quadratzahlen)    | –   | –            | missing | √1,375, √2 ≈ 1,41, √10 ≈ 3,2 by bracketing; needed by QF3-48a273, PL6                    |
| Zweierpotenzen, 2¹⁰ ≈ 10³                         | M1  | M1, QF5      | taught  | –                                                                                        |
| Logarithmus: Definition, Vorzeichen               | M1  | M1, QF5      | taught  | –                                                                                        |
| Logarithmengesetze                                | M1  | M1           | taught  | –                                                                                        |
| Stützwerte lg 2, lg 3, lg 5                       | M1  | M1, QF5      | taught  | –                                                                                        |
| Von lg zurück zur Zahl (10^0,7 ≈ 5)               | M1  | M1, QF5      | thin    | only inside examples; no rule "split into integer + fraction part", no practice          |
| Natürlicher Logarithmus ln, e                     | M1  | M1           | thin    | one bullet; no reason for 2,3, no example, no practice                                   |
| Exponentialgleichungen lösen                      | M1  | M1           | thin    | one bullet + example 4; no question practices it                                         |
| Prozent: Grundwert, Prozentwert, Prozentsatz      | M2  | M2           | thin    | formula only; no worked example for each of the three basic tasks                        |
| Prozent als Bruch, Prozent vertauschen            | M2  | M2, AP5      | taught  | –                                                                                        |
| Änderungsfaktor, verkettete Änderungen            | M2  | M2, AP2, QF3 | taught  | –                                                                                        |
| Rückrechnen auf den Grundwert                     | M2  | M2, AP2      | taught  | –                                                                                        |
| Prozentpunkte                                     | M2  | M2           | taught  | –                                                                                        |
| Promille                                          | M2  | M2           | thin    | one bullet + card; no example                                                            |
| Anteil bei sich änderndem Ganzen                  | M2  | M2, QF4      | taught  | –                                                                                        |
| Dreisatz proportional                             | M2  | M2, QF1      | taught  | –                                                                                        |
| Dreisatz antiproportional                         | M2  | M2, QF1, AP3 | taught  | –                                                                                        |
| Proportionalität prüfen (Quotient/Produkt)        | QF1 | QF1, M2      | taught  | –                                                                                        |
| Zusammengesetzter Dreisatz (mehrere Größen)       | QF1 | QF1, AP3     | taught  | –                                                                                        |
| Dosierung, Infusionsrate, Tropfen                 | QF1 | QF1          | taught  | –                                                                                        |
| Flächen: Rechteck, Dreieck, Trapez, Kreis         | M3  | M3, AP5      | thin    | formulas listed; no reason for πr², trapezoid no example; no area practice card          |
| Satz des Pythagoras                               | M3  | M3, AP5      | thin    | no reason/picture why it holds, no case "Kathete gesucht"                                |
| Volumen Prisma/Zylinder (Grundfläche × Höhe)      | M3  | M3           | taught  | –                                                                                        |
| Kugel: Volumen, Oberfläche                        | M3  | M3           | thin    | formulas only; one card; used only for O/V                                               |
| Flächen- und Volumeneinheiten                     | M3  | M3, AP5      | taught  | –                                                                                        |
| Skalieren (k, k², k³), O/V-Verhältnis             | M3  | M3           | taught  | –                                                                                        |
| Maßstab, ähnliche Dreiecke                        | AP2 | AP2          | thin    | two bullets; no worked example (questions AP2-d139da, AP2-538ae3)                        |
| Laplace-Wahrscheinlichkeit                        | M4  | M4, AP4      | thin    | rule + caveat; no basic worked example (one die, one urn), no "count the outcomes"       |
| Zählprinzip (Produktregel)                        | M4  | M4, AP4      | thin    | two bullets (menus, PIN); no derivation as a tree of choices, no restrictions            |
| Permutationen n!                                  | M4  | M4           | thin    | one bullet + one card; no derivation, no example                                         |
| Permutationen mit gleichen Objekten n!/(k₁!·k₂!)  | –   | –            | missing | anagrams, arrangements of identical items                                                |
| Geordnet ohne Zurücklegen n·(n−1)·…               | M4  | M4, AP4      | thin    | only k = 2 worked; no n!/(n−k)! reason; one question (M4-ed738c)                         |
| Geordnet mit Zurücklegen nᵏ                       | M4  | M4           | thin    | one clause; no example, no question                                                      |
| Ungeordnet ohne Zurücklegen (Binomialkoeffizient) | M4  | M4, AP4      | thin    | reason for ÷k! given, only k = 2 worked; no k ≥ 3 by hand, no C(n,k) = C(n,n−k)          |
| Ungeordnet mit Zurücklegen                        | –   | –            | missing | C(n+k−1, k); at least named as the fourth cell                                           |
| Urnenmodell als 2×2-Tabelle                       | –   | –            | missing | order yes/no × replacement yes/no with a reason per formula                              |
| Teams aus zwei Gruppen                            | M4  | M4           | thin    | named as "typische Aufgabe" only; no worked example (question M4-9787cf)                 |
| Abzählen über das Gegenteil (verbotene Fälle)     | –   | –            | missing | "all minus forbidden" (question AP4-04fd56)                                              |
| Unabhängigkeit, Produktregel „und“                | M4  | M4, AP4      | thin    | rule + term; no example of dependence vs independence apart from urn                     |
| Additionsregel, Ein- und Ausschluss               | M4  | M4           | thin    | one bullet; no worked example of the overlap formula                                     |
| Gegenereignis, „mindestens einer“                 | M4  | M4, AP4      | taught  | –                                                                                        |
| Baumdiagramm, Pfadregeln                          | M4  | M4, AP4      | taught  | –                                                                                        |
| Ziehen ohne Zurücklegen (Wahrscheinlichkeit)      | AP4 | AP4          | taught  | –                                                                                        |
| Bedingte Wahrscheinlichkeit P(A \| B)             | –   | (QF4, AP2)   | missing | only implicitly via the Vierfeldertafel; no notation, no "given that" reading            |
| Vorhersagewert über natürliche Häufigkeiten       | QF4 | QF4, AP2     | taught  | –                                                                                        |
| Sensitivität, Spezifität                          | M4  | M4, QF4      | taught  | –                                                                                        |
| Negativer Vorhersagewert                          | QF4 | QF4          | thin    | one bullet + one example step; no card or question                                       |
| Bernoulli-Kette, Binomialverteilung               | –   | –            | missing | P(k of n) = C(n,k)·pᵏ·(1−p)ⁿ⁻ᵏ ("genau 2 von 3 Kindern")                                 |
| Erwartungswert (n·p, erwartete Anzahl)            | AP2 | AP2          | thin    | used ("bequeme Gesamtzahl") but never named or defined                                   |
| Mittelwert, Median, Modus                         | M4  | M4           | taught  | –                                                                                        |
| Gewichteter Mittelwert, Häufigkeitstabelle        | M4  | M4, AP2      | taught  | –                                                                                        |
| Durchschnitt über Summen (fehlender Wert)         | AP2 | AP2          | taught  | –                                                                                        |
| Durchschnittsgeschwindigkeit (harmonisch)         | AP3 | AP3, QF3     | taught  | –                                                                                        |
| Standardabweichung                                | M4  | M4           | thin    | "Maß für die Streuung" only; no intuition, no computation of a small example             |
| Normalverteilung 68/95                            | M4  | M4           | thin    | bullet + card; no example                                                                |
| Quartile, Spannweite, Boxplot, Perzentil          | –   | –            | missing | not in maths lessons (check DT lessons)                                                  |
| Korrelation ist keine Ursache                     | M4  | M4           | thin    | one bullet (DT5 may cover it)                                                            |
| SI-Vorsilben                                      | QF2 | QF2, PE3     | taught  | –                                                                                        |
| Zusammengesetzte Einheiten umrechnen              | QF2 | QF2          | taught  | –                                                                                        |
| Einheitengleichung, Einheit einer Konstanten      | QF2 | QF2          | taught  | –                                                                                        |
| mg/dl ↔ mmol/l                                    | QF2 | QF2          | taught  | –                                                                                        |
| Größenordnungen, Plausibilität                    | QF2 | QF2          | taught  | –                                                                                        |
| Formeln umstellen                                 | QF3 | QF3, AP1     | thin    | one-step example only; no multi-step drill (sum under a root, variable in a denominator) |
| Formeln aus Text aufstellen, Zahlenprobe          | QF3 | QF3          | taught  | –                                                                                        |
| Potenz-, Wurzel-, Kehrwertabhängigkeit            | QF3 | QF3          | taught  | –                                                                                        |
| Potenzen kleiner Faktoren (1,1², 0,8⁴)            | QF3 | QF3, AP5     | taught  | –                                                                                        |
| Bruchterme mit Variablen (1/t₁ + 1/t₂)            | –   | –            | missing | common denominator with letters; needed by QF3-382d12, QF3-ace014, PO3, PL4              |
| Binomische Formeln                                | –   | –            | missing | (1 + a)(1 − a) = 1 − a² (QF3-523da2)                                                     |
| Mischen, Verdünnen (Mengenbilanz)                 | QF4 | QF4, AP2     | taught  | –                                                                                        |
| Mischungskreuz                                    | QF4 | QF4          | taught  | –                                                                                        |
| Wiederholter Austausch                            | QF4 | QF4          | taught  | –                                                                                        |
| Massenanteil, Reinheit eines Pulvers              | QF4 | QF4          | thin    | one bullet; no worked example (QF4-3ce309)                                               |
| Überschneidung zweier Gruppen (min/max)           | QF4 | QF4          | taught  | –                                                                                        |
| Schubfachprinzip, ungünstigster Fall              | QF4 | QF4          | thin    | one bullet; no worked example (QF4-7ca175)                                               |
| Exponentielles Wachstum/Abnahme in Schritten      | QF5 | QF5          | taught  | –                                                                                        |
| Halbwertszeit vorwärts und rückwärts              | QF5 | QF5          | taught  | –                                                                                        |
| Zinseszins-Muster, 70er-Regel                     | QF5 | QF5, AP2     | taught  | –                                                                                        |
| Verdünnungsreihe, Koloniezählung                  | QF5 | QF5          | thin    | one bullet; no worked example (QF5-37a81e)                                               |
| Wiederholte Gaben, Kumulation                     | QF5 | QF5          | thin    | one bullet; no worked example (QF5-a2d6d4)                                               |
| Logarithmische Skalen (pH, dB, Extinktion)        | QF5 | QF5, M1      | taught  | –                                                                                        |
| Bilanz, Netto-Rate, Fließgleichgewicht            | QF6 | QF6          | taught  | –                                                                                        |
| Clearance                                         | QF6 | QF6          | taught  | –                                                                                        |
| Spannweiten kombinieren (min/max-Bilanz)          | QF6 | QF6          | thin    | one bullet; no example (QF6-7e826f)                                                      |
| HZV, Fick, alveoläre Ventilation, Brennwerte      | QF6 | QF6          | taught  | –                                                                                        |
| Text in Gleichung übersetzen                      | AP1 | AP1, QF3     | taught  | –                                                                                        |
| Lineare Gleichung lösen (Äquivalenzumformung)     | AP1 | AP1          | thin    | "Waage" bullet only; no steps with brackets, negatives, x in fractions                   |
| Gleichungssystem mit zwei Unbekannten             | AP1 | AP1          | taught  | –                                                                                        |
| „Alles von einer Sorte“, Altersaufgaben           | AP1 | AP1          | taught  | –                                                                                        |
| Rückwärtsrechnen mit den Optionen                 | AP1 | AP1          | taught  | –                                                                                        |
| Verhältnisse teilen und verketten                 | AP2 | AP2          | taught  | –                                                                                        |
| Einfache Zinsen                                   | AP2 | AP2          | thin    | formula only; no worked example (two questions)                                          |
| Begegnen, Einholen, Strömung                      | AP3 | AP3          | taught  | –                                                                                        |
| Gemeinsame Arbeit, Zu- und Abfluss                | AP3 | AP3          | taught  | –                                                                                        |
| Überrunden, Zug im Tunnel                         | AP3 | AP3          | thin    | named only / one clause; no example                                                      |
| Folgen (Differenzen, Quotienten, verschachtelt)   | AP4 | AP4          | taught  | –                                                                                        |
| Teilbarkeitsregeln                                | AP4 | AP4          | thin    | no reason (why the Quersumme works), no practice for 4/8                                 |
| Primzahlen, Primfaktorzerlegung                   | AP4 | AP4          | thin    | list + one decomposition; no method (divide by 2, 3, 5 …)                                |
| ggT, kgV                                          | AP4 | AP4          | taught  | –                                                                                        |
| Anzahl der Teiler                                 | AP4 | AP4          | thin    | formula without reason or example (AP4-cc5cd7)                                           |
| Reste (Wochentage), Zaunpfahl                     | AP4 | AP4          | thin    | one bullet each; no worked example (AP4-29826a, AP4-82d210)                              |
| Ziffernaufgaben 10a + b                           | AP4 | AP4          | thin    | one bullet; no example (AP4-3)                                                           |
| Kopfrechentricks, Zerlegen, Komma verschieben     | AP5 | AP5          | taught  | –                                                                                        |
| Bruchrechnung (erweitern, kürzen, +, ·, :)        | AP5 | AP5          | thin    | rules assumed; no "what a fraction is", erweitern, Bruch · Bruch, gemischte Zahlen       |
| Brüche vergleichen                                | AP5 | AP5          | taught  | –                                                                                        |
| Überschlagen                                      | AP5 | AP5          | taught  | –                                                                                        |
| Quadratzahlen bis 20²                             | AP5 | AP5          | thin    | "auswendig" without the list                                                             |
| Negative Zahlen, Vorzeichenregeln                 | –   | –            | missing | assumed in M1 (exponents), PO3 (b < 0), temperatures                                     |
| Rechenreihenfolge (Klammer, Punkt vor Strich)     | –   | –            | missing | assumed everywhere                                                                       |

### Prerequisites (Grundlagen)

School knowledge the maths group and the science calculations assume. "Assumed in" names questions
or
lessons whose solution needs it.

| Prerequisite                                      | Assumed in                                                                         | Grade              |
|---------------------------------------------------|------------------------------------------------------------------------------------|--------------------|
| Bruchrechnung (erweitern, kürzen, +, −, ·, :)     | AP3 work rates, AP5-2, AP5-4, QF3-382d12; physics PO3 (Linsengleichung), PL4 (1/R) | thin               |
| Bruchterme mit Variablen, Hauptnenner mit Buchst. | QF3-ace014, QF3-382d12, QF3-afbcd8; PO3, PL4                                       | missing            |
| Negative Zahlen, Vorzeichen, Klammern auflösen    | M1 exponents, M1-2, PO3 (b = −12 cm), temperatures                                 | missing            |
| Rechenreihenfolge                                 | every K/L line                                                                     | missing            |
| Gleichungen lösen (lineare)                       | AP1 all, chemistry isotope mix (10x + 11(1−x)), QF4-5                              | thin               |
| Formeln umstellen (mehrstufig)                    | QF3 (9 questions), physics passim, chemistry c = n/V, pH formulas                  | thin               |
| Lineare Gleichungssysteme                         | AP1-a2ebaa, AP1-3                                                                  | taught             |
| Binomische Formeln                                | QF3-523da2                                                                         | missing            |
| Zehnerpotenzen, wissenschaftliche Schreibweise    | QF2-1, chemistry Kw 10⁻¹⁴, KL                                                      | taught             |
| Wurzeln (exakt und abgeschätzt)                   | QF3-48a273, QF3-9d08ea, physics PL6 (√2), PO4 (T = 2π√(m/D)), chemistry KL = x²    | thin               |
| Logarithmus                                       | QF5-dd019c, chemistry pH, Henderson-Hasselbalch, physics dB                        | taught             |
| Einheiten umrechnen                               | QF2, physics PE1, all calculations                                                 | taught             |
| Proportionalität, umgekehrtes Quadrat             | QF1-b3f2cd, physics PL2 (Coulomb), PO7 (Intensity)                                 | taught             |
| Prozentrechnung                                   | M2, AP2, chemistry yields, physics partial pressure                                | thin               |
| Formelzeichen lesen (Index, Δ, Punkt, ~)          | QF3 formula questions (V̇, c_a, Δp)                                                 | thin               |
| Fläche unter einer Kurve                          | physics PM1 (v-t diagram)                                                          | missing (in maths) |
| Winkel, sin/cos/tan                               | physics PE2, PM2 (cos 30°), PO1                                                    | taught in PE2      |
| Kelvin ↔ Celsius                                  | QF3-ec2149, physics PW1                                                            | taught in PW1      |

### Questions not solvable from the lessons alone

Full pass over all 166 questions: each step of the L solution checked against what the lessons
teach.

| Id         | Needs                                                              | Should be taught in          |
|------------|--------------------------------------------------------------------|------------------------------|
| M4-3       | partly: 3 from 10 unordered, ÷ 3! (only k = 2 worked)              | Kombinatorik: Auswählen      |
| M4-9787cf  | partly: teams from two groups = C(5,2)·C(4,2) (named, never shown) | Kombinatorik: Auswählen      |
| AP4-04fd56 | partly: count all, subtract the forbidden cases                    | Kombinatorik: Auswählen      |
| AP4-cc5cd7 | partly: prime factorisation of 72 by method, why (a+1)(b+1)        | AP4 / Grundlagen Teiler      |
| AP4-29826a | partly: 20 doses = 19 intervals, remainder mod 7 (one bullet each) | AP4                          |
| QF3-48a273 | partly: estimate √1,375 ≈ 1,17                                     | Grundlagen Wurzeln           |
| QF3-523da2 | partly: (1 + a)(1 − a) = 1 − a² (number probe works around it)     | Grundlagen Gleichungen/Terme |
| QF3-ace014 | partly: s/v₁ + s/v₂ over a common denominator with letters         | Grundlagen Bruchterme        |
| QF3-382d12 | partly: 1/t₁ + 1/t₂ = (t₁ + t₂)/(t₁t₂), then the reciprocal        | Grundlagen Bruchterme        |
| QF3-9db1b0 | partly: rearrange with a sum before the root (multi-step)          | QF3 / Grundlagen Umstellen   |

checked 166, not solvable 0, partly 10

Every other question follows steps a lesson shows. The gap is depth, not coverage: most rules exist
as one bullet, and the questions above need a step no example demonstrates.

### Overloaded lessons

| Lesson | Packs                                                                         | Proposed split                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|--------|-------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M4     | probability, combinatorics (5 bullets), statistics, test quality: four topics | 1. „Zählen: Zählprinzip und Anordnungen“ (Produktregel, n!, gleiche Objekte, geordnet mit/ohne Zurücklegen) · 2. „Auswählen: k aus n“ (Binomialkoeffizient von Hand, 2×2-Urnentabelle, Teams aus zwei Gruppen, Gegenteil abziehen; questions M4-3, M4-ed738c, M4-9787cf, AP4-04fd56, AP4-7c24a0) · 3. „Wahrscheinlichkeit“ (Laplace, und/oder, Gegenereignis, Baum, ohne Zurücklegen, bedingt; M4-1, AP4 probability questions) · 4. „Bernoulli-Ketten und Erwartungswert“ (if kept in scope; genetics uses „genau k von n“) · 5. „Statistik: Lage und Streuung“ (Mittel, Median, Modus, gewichtet, SD, 68/95, Quartile; M4-2, M4-da6ca0). Test quality moves to the diagnostic-test lesson below. |
| AP4    | sequences, divisibility, digits, counting, probability                        | „Folgen“ · „Teiler, ggT/kgV, Reste, Zaunpfahl, Ziffern“; the counting and probability part points to the M4 lessons (AP4 questions on counting/probability stay on AP4 but are covered by them)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| M1     | powers, roots, scientific notation, logs, exponential equations               | „Potenzen, Zehnerpotenzen, Wurzeln“ · „Logarithmus und Exponentialgleichungen“                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| QF4    | mixing, diagnostic tests, overlaps                                            | „Mischen und Verdünnen“ · „Diagnostische Tests: Vierfeldertafel, Vorhersagewerte“ (absorbs M4 Testgüte and AP2 „Erwartete Anzahlen“; QF4-3, AP2-13dd51) · overlaps/Schubfach stay with mixing or go to counting                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| AP2    | ratios, averages, percent/interest, scale, expected counts                    | „Verhältnisse und Maßstab“ · „Durchschnitte“; percent/interest duplicates M2 (keep a pointer); expected counts move to the diagnostic-test lesson                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| AP5    | mental arithmetic, fractions, fixed values, geometry                          | fractions become a Grundlagen lesson; AP5 keeps mental arithmetic and Überschlag; geometry points to M3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| M3     | areas, Pythagoras, volumes, units, scaling                                    | acceptable as one lesson, or „Flächen, Pythagoras, ähnliche Figuren“ · „Volumen, Einheiten, Skalieren“                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

Proposed Grundlagen lessons (school basics the course assumes): G1 „Rechnen mit Zahlen“ (negative
numbers, order of operations, brackets), G2 „Bruchrechnung“ (what a fraction is, erweitern/kürzen,
+,
−, ·, :, Bruchterme mit Buchstaben), G3 „Gleichungen lösen und Formeln umstellen“ (Äquivalenz­
umformungen with brackets and fractions, multi-step rearranging, binomische Formeln), G4 „Quadrate
und
Wurzeln“ (table to 20², estimating roots, √2, √10), G5 „Prozentrechnung von Grund auf“ (if M2 stays
compact).

## Physik

### Concepts

| Concept                                                                  | Key         | Taught in                     | Grade   | Missing                                                                               |
|--------------------------------------------------------------------------|-------------|-------------------------------|---------|---------------------------------------------------------------------------------------|
| SI-Basiseinheiten und Basisgrößen                                        | PE1         | PE1                           | taught  | –                                                                                     |
| Abgeleitete Einheiten in Basiseinheiten zerlegen                         | PE1         | PE1 (Bsp. 2)                  | taught  | –                                                                                     |
| Einheitenprobe (Formel prüfen)                                           | PE1         | PE1 (Bsp. 1)                  | taught  | –                                                                                     |
| Umrechnen km/h, kcal, kWh, bar                                           | PE1         | PE1 (Bsp. 3, 4)               | taught  | –                                                                                     |
| mmHg ↔ Pa                                                                | PE1         | PE1, PM4 (bullets)            | thin    | no worked conversion; PM4-8955c7 needs it                                             |
| Einheiten mit negativen Exponenten (kg·m⁻⁴·s⁻¹)                          | PE1         | –                             | thin    | lessons write units as fractions only; PE1-1, PE1-59c8e5 use the exponent form        |
| Grad ↔ Bogenmaß                                                          | PE2         | PE2 (Bsp. 1)                  | taught  | –                                                                                     |
| Bogenlänge s = r·φ                                                       | PE2         | PE2 (Bsp. 2)                  | taught  | –                                                                                     |
| sin/cos/tan im rechtwinkligen Dreieck                                    | PE2         | PE2 (Bsp. 3)                  | taught  | no reason why the table values hold (only a mnemonic)                                 |
| Kleinwinkelnäherung                                                      | PE2         | PE2 (Bsp. 4)                  | taught  | –                                                                                     |
| Kraft- und Geschwindigkeitskomponenten (Vektor zerlegen, zusammensetzen) | PE2/PM1/PM3 | –                             | missing | used in PM1-3 (resultant speed), PM2-a815db, W = F·s·cos α; no lesson teaches vectors |
| SI-Präfixe, wissenschaftliche Schreibweise                               | PE3         | PE3 (Bsp. 1, 4)               | taught  | –                                                                                     |
| Flächen- und Volumeneinheiten                                            | PE3         | PE3 (Bsp. 3)                  | taught  | –                                                                                     |
| Gleichförmige Bewegung v = s/t                                           | PM1         | PM1, PE1 (Bsp. 4)             | taught  | –                                                                                     |
| Durchschnittsgeschwindigkeit                                             | PM1         | PM1 (bullet, pitfall)         | thin    | no worked example, no practice card                                                   |
| s-t- und v-t-Diagramm: Steigung und Fläche                               | PM1         | PM1 (bullets, figure, F), DT2 | thin    | no worked example computing an area from a piecewise v-t graph (PM1-69b8ef)           |
| Gleichmäßig beschleunigte Bewegung s = ½·a·t², v = a·t                   | PM1         | PM1 (Bsp. 1)                  | taught  | –                                                                                     |
| v² = 2·a·s, Bremsweg                                                     | PM1         | PM1 (Bsp. 1)                  | taught  | –                                                                                     |
| Freier Fall                                                              | PM1         | PM1 (Bsp. 2)                  | taught  | –                                                                                     |
| Waagerechter Wurf                                                        | PM1         | PM1 (one bullet)              | thin    | no example; how to combine the two components is not shown (PM1-3)                    |
| Impuls, Kraftstoß                                                        | PM1         | PM1 (Bsp. 3)                  | taught  | –                                                                                     |
| Impulserhaltung, unelastischer Stoß                                      | PM1         | PM1 (Bsp. 4)                  | taught  | –                                                                                     |
| Elastischer Stoß                                                         | PM1         | –                             | missing | only the inelastic case is described                                                  |
| Frequenz, Periodendauer, Winkelgeschwindigkeit                           | PM2         | PM2 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Bahngeschwindigkeit v = ω·r                                              | PM2         | PM2 (Bsp. 1)                  | taught  | –                                                                                     |
| Zentripetalbeschleunigung und -kraft                                     | PM2         | PM2 (Bsp. 2, 3)               | taught  | –                                                                                     |
| Drehmoment, senkrechter Hebelarm                                         | PM2         | PM2 (Bsp. 4, figure)          | taught  | –                                                                                     |
| Drehimpuls, Trägheitsmoment                                              | PM2         | PM2 (outlook bullet)          | thin    | one sentence; catalogue says only "Rotation" (low priority)                           |
| Newtonsche Gesetze, F = m·a                                              | PM3         | PM3 (Bsp. 4)                  | taught  | –                                                                                     |
| Masse und Gewichtskraft                                                  | PM3         | PM3                           | taught  | –                                                                                     |
| Reibung (Gleit-, Haftreibung)                                            | PM3         | PM3 (one bullet)              | thin    | no example, no practice; µ never used in a calculation                                |
| Arbeit W = F·s, Kraft in Wegrichtung                                     | PM3         | PM3 (Bsp. 3)                  | taught  | –                                                                                     |
| Arbeit bei schräger Kraft (F·s·cos α), schiefe Ebene                     | PM3         | –                             | missing | only qualitative ("Anteil in Wegrichtung"); needs vectors                             |
| Potenzielle und kinetische Energie                                       | PM3         | PM3 (Bsp. 2)                  | taught  | –                                                                                     |
| Energieerhaltung                                                         | PM3         | PM3 (Bsp. 2), PO4 (Bsp. 4)    | taught  | –                                                                                     |
| Energieverlust durch Reibung als Differenz                               | PM3         | PM3 (bullet, typical tasks)   | thin    | no worked example (PM3-3)                                                             |
| Leistung P = W/t                                                         | PM3         | PM3 (Bsp. 1)                  | taught  | –                                                                                     |
| Leistung P = F·v                                                         | PM3         | PM3 (bullet)                  | thin    | no worked example (PM3-56d930); PE1 Bsp. 1 only checks its unit                       |
| Wirkungsgrad                                                             | PM3/PW3     | PM3 (Bsp. 1), PW3 (Bsp. 2, 3) | taught  | –                                                                                     |
| Dichte                                                                   | PM4         | PM4 (Bsp. 3)                  | taught  | –                                                                                     |
| Druck p = F/A                                                            | PM4         | PM4 (Bsp. 1)                  | taught  | –                                                                                     |
| Hydrostatischer Druck, Gesamtdruck                                       | PM4         | PM4 (Bsp. 2)                  | taught  | –                                                                                     |
| Pascal: Druckfortpflanzung, hydraulische Presse                          | PM4         | PM4 (bullet)                  | thin    | no example of the force ratio F₁/A₁ = F₂/A₂                                           |
| Auftrieb, Schwimmen                                                      | PM4         | PM4 (Bsp. 3)                  | taught  | –                                                                                     |
| Scheinbares Gewicht, Unterwasserwägung                                   | PM4         | PM4 (named in typical tasks)  | thin    | "apparent weight = weight − buoyancy" never stated or worked (PM4-2)                  |
| Kontinuitätsgleichung                                                    | PM4         | PM4 (Bsp. 4)                  | taught  | –                                                                                     |
| Hagen-Poiseuille (r⁴)                                                    | PM4         | PM4 (Bsp. 4)                  | taught  | –                                                                                     |
| Hebelgesetz, ein- und zweiseitiger Hebel                                 | PM5         | PM5 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Hookesches Gesetz, Spannenergie                                          | PM5         | PM5 (Bsp. 3)                  | taught  | –                                                                                     |
| Feste/lose Rolle, Flaschenzug, goldene Regel                             | PM5         | PM5 (Bsp. 4)                  | taught  | –                                                                                     |
| Celsius und Kelvin, Differenzen                                          | PW1         | PW1 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Temperatur und Wärme, thermisches Gleichgewicht                          | PW1         | PW1 (Bsp. 3)                  | taught  | –                                                                                     |
| Wärmeausdehnung, Anomalie des Wassers                                    | PW1         | PW1 (bullet)                  | thin    | qualitative bullet only, no example or card                                           |
| Q = m·c·ΔT                                                               | PW2         | PW2 (Bsp. 1)                  | taught  | –                                                                                     |
| Wärmekapazität aus einer Heizkurve (ΔT = P·t/(m·c))                      | PW2         | PW2 (bullet, F)               | thin    | no worked example reading the slope (PW2-2a5ae6)                                      |
| Schmelz- und Verdampfungswärme                                           | PW2         | PW2 (Bsp. 3, figure)          | taught  | –                                                                                     |
| Mischungsregel                                                           | PW2         | PW2 (Bsp. 2)                  | taught  | –                                                                                     |
| Wärmetransport (Leitung, Konvektion, Strahlung, Verdunstung)             | PW2         | PW2 (bullets, F)              | thin    | no example contrasting the modes                                                      |
| 0. und 1. Hauptsatz, Vorzeichen                                          | PW3         | PW3 (Bsp. 1)                  | taught  | –                                                                                     |
| 2. Hauptsatz, Entropie, Kühlschrank                                      | PW3         | PW3 (bullets, F)              | taught  | conceptual; no worked statement-check example                                         |
| Carnot-Wirkungsgrad                                                      | PW3         | PW3 (bullet, F)               | thin    | no worked example                                                                     |
| Energiebilanz des Körpers                                                | PW3         | PW3 (Bsp. 2, 3)               | taught  | –                                                                                     |
| p·V = n·R·T (mit R rechnen)                                              | PW4         | PW4 (bullet)                  | thin    | no example computes n, p or V with R                                                  |
| Kombinierte Zustandsänderung p·V/T                                       | PW4         | PW4 (Bsp. 1)                  | taught  | –                                                                                     |
| Boyle-Mariotte, Gay-Lussac, Amontons                                     | PW4         | PW4 (Bsp. 2, 4), PM4 (Bsp. 2) | taught  | –                                                                                     |
| Molvolumen                                                               | PW4         | PW4 (bullet)                  | thin    | no example in physics (check chemistry CC1)                                           |
| Partialdruck, Dalton                                                     | PW4         | PW4 (Bsp. 3)                  | taught  | –                                                                                     |
| Henry-Gesetz                                                             | PW4         | PW4 (bullet, Bsp. 3)          | thin    | qualitative only                                                                      |
| Reflexionsgesetz, Winkel gegen das Lot                                   | PO1         | PO1 (F)                       | taught  | no worked example, but trivial                                                        |
| Brechungsgesetz (Snellius)                                               | PO1         | PO1 (Bsp. 1)                  | taught  | –                                                                                     |
| n = c/v, Wellenlänge im Medium                                           | PO1         | PO1 (Bsp. 2)                  | taught  | –                                                                                     |
| Totalreflexion, Grenzwinkel                                              | PO1         | PO1 (Bsp. 3, figure)          | taught  | –                                                                                     |
| Dispersion                                                               | PO1         | PO1 (bullets, F)              | thin    | qualitative only                                                                      |
| Sammel- und Zerstreuungslinse, Brennweite                                | PO2         | PO2                           | taught  | –                                                                                     |
| Bildkonstruktion mit Hauptstrahlen                                       | PO2         | PO2 (figure)                  | thin    | no step-by-step construction example (examples all calculate)                         |
| Bildarten nach Gegenstandsweite                                          | PO2         | PO2 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Zerstreuungslinse: Bild und Strahlengang                                 | PO2         | PO2 (Bsp. 3)                  | taught  | –                                                                                     |
| Linsengleichung, Abbildungsmaßstab                                       | PO3         | PO3 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Brechkraft, Dioptrien, Addition                                          | PO3         | PO3 (Bsp. 4)                  | taught  | –                                                                                     |
| Fehlsichtigkeit und Brillen (kurz-, weit-, alterssichtig)                | PO2/PO3     | PO2 (Bsp. 4), PO3 (Bsp. 3)    | taught  | hyperopia only stated, no example                                                     |
| Akkommodation                                                            | PO3         | PO3                           | taught  | –                                                                                     |
| T, f, Amplitude                                                          | PO4         | PO4 (Bsp. 1)                  | taught  | –                                                                                     |
| Fadenpendel                                                              | PO4         | PO4 (Bsp. 2)                  | taught  | –                                                                                     |
| Federpendel                                                              | PO4         | PO4 (Bsp. 3)                  | taught  | –                                                                                     |
| Energie in der Schwingung                                                | PO4         | PO4 (Bsp. 4)                  | taught  | –                                                                                     |
| Dämpfung, Resonanz                                                       | PO4         | PO4 (bullets, F)              | thin    | qualitative only                                                                      |
| c = λ·f                                                                  | PO5         | PO5 (Bsp. 1)                  | taught  | –                                                                                     |
| Transversal- und Longitudinalwellen                                      | PO5         | PO5 (bullets, F)              | thin    | no example or card that applies the distinction                                       |
| Mediumwechsel: f bleibt                                                  | PO5         | PO5 (Bsp. 2)                  | taught  | –                                                                                     |
| Elektromagnetisches Spektrum, Photonenenergie E = h·f                    | PO5         | PO5 (Bsp. 3)                  | taught  | –                                                                                     |
| Echolaufzeit, Ultraschall                                                | PO5         | PO5 (Bsp. 4)                  | taught  | –                                                                                     |
| Doppler-Effekt                                                           | PO5         | PO5 (bullet)                  | thin    | qualitative bullet only                                                               |
| Interferenz, Gangunterschied                                             | PO6         | PO6 (Bsp. 1)                  | taught  | –                                                                                     |
| Kohärenz                                                                 | PO6         | PO6 (F)                       | taught  | –                                                                                     |
| Beugung, Auflösungsgrenze (Abbe)                                         | PO6         | PO6 (Bsp. 2)                  | taught  | –                                                                                     |
| Stehende Wellen                                                          | PO6         | PO6 (Bsp. 3)                  | taught  | –                                                                                     |
| Intensität, Abstandsgesetz 1/r²                                          | PO7         | PO7 (Bsp. 3)                  | taught  | –                                                                                     |
| Schallpegel in dB                                                        | PO7         | PO7 (Bsp. 1, 2)               | taught  | depends on M1 logarithms                                                              |
| Dämpfung in dB                                                           | PO7         | PO7 (Bsp. 4)                  | taught  | –                                                                                     |
| Ladung, Elementarladung                                                  | PL1         | PL1 (Bsp. 1)                  | taught  | –                                                                                     |
| Elektrisches Feld E = F/Q = U/d                                          | PL1         | PL1 (Bsp. 3)                  | taught  | –                                                                                     |
| Spannung als Energie pro Ladung (W = Q·U)                                | PL1         | PL1 (bullet)                  | thin    | no worked example                                                                     |
| Kapazität Q = C·U, Energie ½·C·U²                                        | PL1         | PL1 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Plattenkondensator C ∝ A/d, fest U oder fest Q                           | PL1         | PL1 (Bsp. 4)                  | taught  | –                                                                                     |
| Coulombsches Gesetz, Verhältnisse                                        | PL2         | PL2 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Coulomb-Kraft in Wasser                                                  | PL2         | PL2 (Bsp. 3)                  | taught  | –                                                                                     |
| I = Q/t                                                                  | PL3         | PL3 (Bsp. 4)                  | taught  | –                                                                                     |
| Ohmsches Gesetz                                                          | PL3         | PL3 (Bsp. 1)                  | taught  | –                                                                                     |
| Widerstand eines Leiters R = ρ·l/A                                       | PL3         | PL3 (Bsp. 2)                  | taught  | –                                                                                     |
| Nicht-ohmsche Kennlinie                                                  | PL3         | PL3 (bullet, F)               | thin    | no example reading R = U/I from a curve (PL3-18b6c7)                                  |
| Körperstrom, Hautwiderstand                                              | PL3         | PL3 (Bsp. 3)                  | taught  | –                                                                                     |
| Reihenschaltung, Spannungsteiler                                         | PL4         | PL4 (Bsp. 1)                  | taught  | –                                                                                     |
| Parallelschaltung                                                        | PL4         | PL4 (Bsp. 2, 4)               | taught  | –                                                                                     |
| Gemischte Schaltung                                                      | PL4         | PL4 (Bsp. 3)                  | taught  | –                                                                                     |
| Kirchhoffsche Regeln                                                     | PL4         | PL4 (named)                   | thin    | rules only named, not stated or worked                                                |
| Strom- und Spannungsmesser                                               | PL4         | PL4 (bullet, F)               | thin    | no example                                                                            |
| P = U·I = R·I² = U²/R                                                    | PL5         | PL5 (Bsp. 1, 4)               | taught  | –                                                                                     |
| Elektrische Energie, kWh                                                 | PL5         | PL5 (Bsp. 2)                  | taught  | –                                                                                     |
| Stromwärme mit Q = m·c·ΔT                                                | PL5         | PL5 (bullet)                  | thin    | no worked example (PL5-36616b)                                                        |
| Wechselstrom: f, T, Scheitel- und Effektivwert                           | PL6         | PL6 (Bsp. 1, 2)               | taught  | –                                                                                     |
| Transformator                                                            | PL6         | PL6 (Bsp. 3)                  | taught  | –                                                                                     |
| Hochspannungsübertragung                                                 | PL6         | PL6 (Bsp. 4)                  | taught  | –                                                                                     |

### Prerequisites (Grundlagen)

| Basic skill                                             | Assumed in                                                      | Taught where                                                  |
|---------------------------------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------|
| Rearranging formulas (solve for a variable, squares, √) | nearly every calculation (PM1 Bsp. 2, PO3, PL4-3, PM5-2, PW2-1) | QF3 "Formeln lesen und umstellen"; physics never points to it |
| Fractions, common denominator, reciprocal               | lens equation (PO3), parallel resistors (PL4-2, PL4-3)          | AP5 (Hauptnenner, Kehrwert); PO3 one bullet                   |
| Powers of ten, negative exponents                       | PE3, PL1-2, PL2-3fa433, PE3-e62b0d, PO5-1                       | M1, PE3 (taught)                                              |
| Units with negative exponents (m⁻¹, s⁻²)                | PE1-1, PE1-59c8e5                                               | not taught (M1 has a⁻ⁿ = 1/aⁿ only for numbers)               |
| Square roots by hand (√2, √(l/g), √ of non-squares)     | PM1-3, PO4, PL6-1, PL6-de67a9, PM1 Bsp. 2                       | M1 (roots of powers of ten only)                              |
| Proportionality, scaling with squares and roots         | PL2, PO4-1, PO4-9e5864, PL5-6b9fe3, PM3-56d930                  | QF1/QF3, M2 (proportional/antiproportional)                   |
| Vectors: components, resultant (Pythagoras), angle      | PM1-3, PM2-a815db, work with oblique force                      | not taught (Pythagoras in M3, sin/cos in PE2)                 |
| Reading graphs: slope and area                          | PM1-69b8ef, PW2-2a5ae6, PL3-18b6c7                              | DT2 (slope; area only named)                                  |
| Logarithm base 10                                       | PO7 (all dB questions)                                          | M1 (taught)                                                   |
| Percent, relative change                                | PW1-91181c, PW3 efficiency                                      | M2 (taught)                                                   |
| sin/cos values without calculator                       | PO1-cddf6e, PM2-a815db                                          | PE2 (taught; values usually given in the question)            |

### Questions not solvable from the lessons alone

Full pass over all 81 questions (Q, options, L solution, distractors). No question needs a fact or
rule that no
lesson states; the gaps are steps the solution takes that no worked example shows.

| Id         | Needs                                                                                                                 | Should be taught in                          |
|------------|-----------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| PM1-3      | Combining horizontal and vertical velocity to the speed (Pythagoras on components) or the energy route v² = v₀² + 2gh | PM1 (waagerechter Wurf), Grundlagen Vektoren |
| PM1-69b8ef | Area under a piecewise v-t graph as triangles plus rectangle                                                          | PM1 (worked example), DT2                    |
| PM4-2      | Apparent weight under water = weight − buoyancy; buoyancy in kg ↔ displaced litres                                    | PM4 (Unterwasserwägung example)              |
| PE1-59c8e5 | Units with negative exponents; dividing by m³·s⁻¹ = multiplying by m⁻³·s                                              | PE1 (exponent notation), M1                  |
| PL5-36616b | Linking W = P·t with Q = m·c·ΔT and solving for t (no example does it)                                                | PL5 (worked example)                         |
| PW2-2a5ae6 | Reading ΔT per minute from a T-t chart and solving c = P·t/(m·ΔT)                                                     | PW2 (heating-curve example)                  |
| PM3-56d930 | P = F·v, then scaling F ∝ v² (P ∝ v³)                                                                                 | PM3 (P = F·v example)                        |

Checked 81, not solvable 0, partly 7 (PM1-3 and PM4-2 are the two where a weak student is most
likely to fail;
the other five combine two taught rules in a way no example demonstrates).

### Overloaded lessons

| Lesson | Packs                                                                                        | Proposed split                                                                                                                                                                                                                               |
|--------|----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PM1    | uniform motion, graphs, acceleration, free fall, horizontal throw, momentum, collisions      | (a) Bewegung beschreiben: v, Durchschnitt, s-t/v-t-Diagramme (slope, area); (b) Beschleunigung, freier Fall, waagerechter Wurf (with components); (c) Impuls, Kraftstoß, Stöße (elastic and inelastic)                                       |
| PM3    | Newton's laws, friction, work, energy, conservation, power, efficiency                       | (a) Kraft: Newton, Gewichtskraft, Reibung, Kraftzerlegung/schiefe Ebene; (b) Arbeit und Energie, Energieerhaltung, Reibungsverlust; (c) Leistung (W/t, F·v) und Wirkungsgrad                                                                 |
| PM4    | density, pressure, Pascal, hydrostatics, buoyancy, flow (continuity, Hagen-Poiseuille)       | (a) Druck und hydrostatischer Druck (incl. mmHg, Pascal); (b) Dichte, Auftrieb, Unterwasserwägung; (c) Strömung (Kontinuität, Hagen-Poiseuille) — catalogue bullet is only "Druck, Dichte", (c) can stay as a section if a split is too much |
| PO5    | wave basics, wave types, sound/light speeds, EM spectrum, photon energy, ultrasound, Doppler | (a) Wellen und c = λ·f, Mediumwechsel; (b) Ultraschall und Doppler (Echo, Auflösung, Dämpfung link to PO7); spectrum may stay in (a)                                                                                                         |
| PL1    | charge, field, voltage, capacitance, plate capacitor, membrane                               | (a) Ladung, Feld, Spannung (W = Q·U); (b) Kondensator: Kapazität, Energie, Plattenabstand, Membran                                                                                                                                           |
| PW2    | heat capacity, heating curve, latent heat, mixing, heat transport                            | sections are fine; add the heating-curve and transport examples rather than split                                                                                                                                                            |

The remaining 19 lessons each hold one catalogue bullet with 2–4 worked examples and need examples
added for the
thin concepts, not a split.

## Chemie

### Concepts

| Concept                                                  | Key     | Taught in                              | Grade   | Missing                                                               |
|----------------------------------------------------------|---------|----------------------------------------|---------|-----------------------------------------------------------------------|
| Kern und Hülle, Masse/Größe                              | CA1     | CA1                                    | taught  |                                                                       |
| Z, A, Ladung → p, n, e⁻                                  | CA1     | CA1                                    | taught  |                                                                       |
| Schalenmodell, Valenzelektronen                          | CA1     | CA1                                    | taught  |                                                                       |
| Oktettregel, Ionenbildung                                | CA1     | CA1                                    | taught  |                                                                       |
| Isoelektronische Teilchen                                | CA1     | CA1                                    | taught  |                                                                       |
| Orbitalmodell, Konfiguration 1s² 2s² 2p⁶                 | CA1     | – (T line names s/p only)              | missing | whole concept; not in the bank, catalogue says only "Elektronenhülle" |
| Isotope vs Ionen vs Elemente                             | CA2     | CA2                                    | taught  |                                                                       |
| Mittlere Atommasse (gewichtet), rückwärts                | CA2     | CA2                                    | taught  |                                                                       |
| u ↔ g/mol                                                | CA2     | CA2, CC1                               | taught  |                                                                       |
| EN: Begriff, Trend mit Grund                             | CA3     | CA3                                    | taught  |                                                                       |
| ΔEN → unpolar/polar/ionisch, δ+/δ−                       | CA3     | CA3                                    | taught  |                                                                       |
| Bindungsdipol → Moleküldipol                             | CA3     | CA3, CB2                               | taught  |                                                                       |
| Periode/Gruppe ↔ Schalen/Valenz, Ionenladung             | CA4     | CA4                                    | taught  |                                                                       |
| Trends Radius, IE, Metallcharakter                       | CA4     | CA4                                    | taught  |                                                                       |
| IE-Sprung → Gruppe, Oxidformel                           | CA4     | CA4                                    | taught  |                                                                       |
| Ionen- vs Atomradius                                     | CA4     | CA4                                    | taught  |                                                                       |
| Haupt-/Nebengruppen, IUPAC 1–18                          | CA4     | CA4                                    | thin    | bullets only, no exercise                                             |
| Metalle, Nichtmetalle, Halbmetalle                       | CA4     | CA4 (in passing)                       | thin    | no classification rule or example                                     |
| α, β⁻, β⁺, γ: Kerngleichungen                            | CA5     | CA5                                    | taught  |                                                                       |
| Halbwertszeit: Rest und rückwärts                        | CA5     | CA5                                    | taught  |                                                                       |
| Abschirmung, Wirkung, Schutz                             | CA5     | CA5                                    | taught  |                                                                       |
| Aktivität, Becquerel                                     | CA5     | CA5                                    | thin    | no example with Bq values beyond one                                  |
| Biologische/effektive Halbwertszeit                      | CA5     | CA5                                    | thin    | one bullet, no rule or example                                        |
| Dosis (Gray, Sievert)                                    | CA5     | –                                      | missing | not in bank or catalogue; optional                                    |
| Ionenbindung, Gitter, Gitterenergie                      | CB1     | CB1                                    | taught  |                                                                       |
| Salzformeln (Kreuzregel, mehratomige Ionen)              | CB1     | CB1, CS6                               | taught  |                                                                       |
| Eigenschaften der Salze, Leitfähigkeit                   | CB1     | CB1                                    | taught  |                                                                       |
| Dissoziation: Teilchen pro Formeleinheit                 | CB1     | CB1, CC2                               | taught  |                                                                       |
| Ionennamen (-id, -at, Hydrogen-)                         | CB1     | CB1, CS6                               | taught  |                                                                       |
| Lewis-Formeln abzählen, freie Paare                      | CB2     | CB2                                    | taught  |                                                                       |
| Bindigkeit, Mehrfachbindungen                            | CB2     | CB2                                    | taught  |                                                                       |
| EPA-Modell: Bau und Winkel                               | CB2     | CB2                                    | taught  |                                                                       |
| Lewis-Formeln von Ionen, Formalladung                    | CB2     | –                                      | missing | NH₄⁺/H₃O⁺ named, never drawn or counted                               |
| Koordinative Bindung                                     | CB2     | CB2 (one bullet)                       | thin    | no rule or example                                                    |
| Hybridisierung sp³/sp²/sp                                | CB2     | –                                      | missing | used in a distractor (CG5-adef3f)                                     |
| Metallbindung                                            | –       | –                                      | missing | not a catalogue bullet; metals' properties unexplained                |
| Wasserstoffbrücke: Donor/Akzeptor                        | CB3     | CB3                                    | taught  |                                                                       |
| Folgen bei Wasser, DNA, Proteine                         | CB3     | CB3                                    | taught  |                                                                       |
| Van-der-Waals: Ursache, Größe, Form                      | CB4     | CB4                                    | taught  |                                                                       |
| Dipol-Dipol, Rangfolge der Kräfte                        | CB4     | CB4                                    | taught  |                                                                       |
| Aggregatzustände, Übergänge                              | CZ1     | CZ1                                    | taught  |                                                                       |
| Plateaus, latente Wärme, Q = c·m·ΔT                      | CZ1     | CZ1                                    | taught  |                                                                       |
| Druck und Siedepunkt, Dampfdruck                         | CZ1     | CZ1                                    | taught  |                                                                       |
| Phasendiagramm, Tripelpunkt                              | CZ1     | –                                      | missing | not in bank; optional                                                 |
| Reinstoff, Element, Verbindung, Gemischarten             | CZ2     | CZ2                                    | taught  |                                                                       |
| Kolloid, Tyndall-Effekt                                  | CZ2     | CZ2                                    | thin    | bullets + F card, no example                                          |
| Trennverfahren und genutzter Unterschied                 | CZ2     | CZ2                                    | taught  |                                                                       |
| Polarität → Löslichkeit                                  | CZ3     | CZ3                                    | taught  |                                                                       |
| Amphiphil, Mizelle, Doppelschicht                        | CZ3     | CZ3                                    | taught  |                                                                       |
| Gaslöslichkeit, Henry-Gesetz                             | CZ3     | CZ3                                    | taught  |                                                                       |
| Gefrierpunktserniedrigung, Siedepunktserhöhung           | CZ2/CZ3 | CZ2 (one clause)                       | missing | colligative rule and reason                                           |
| Gleichungen ausgleichen, Koeffizient ≠ Index             | CR1     | CR1                                    | taught  |                                                                       |
| Redoxgleichung in saurer Lösung                          | CR1     | CR1, CO1                               | taught  |                                                                       |
| Redoxgleichung in alkalischer Lösung                     | CR1     | CR1 (one clause)                       | thin    | no worked example (bank: CR1-a2b1ef)                                  |
| Masse → Stoffmenge → Masse/Volumen                       | CR1     | CR1                                    | taught  |                                                                       |
| Begrenzender Stoff                                       | CR1     | CR1                                    | taught  |                                                                       |
| Molvolumen, Avogadro (Gase)                              | CR1     | CR1                                    | taught  |                                                                       |
| Ausbeute in %                                            | CR1     | –                                      | missing |                                                                       |
| ΔH exotherm/endotherm                                    | CR2     | CR2                                    | taught  |                                                                       |
| ΔG, exergon/endergon, Entropie                           | CR2     | CR2                                    | taught  |                                                                       |
| Grenztemperatur T = ΔH/ΔS                                | CR2     | CR2                                    | taught  |                                                                       |
| Energetische Kopplung                                    | CR2     | CR2                                    | taught  |                                                                       |
| Satz von Hess, Bindungsenthalpien rechnen                | CR2     | CR2 (qualitative)                      | missing | no calculation rule                                                   |
| Dynamisches Gleichgewicht                                | CR3     | CR3                                    | taught  |                                                                       |
| MWG aufstellen, K berechnen                              | CR3     | CR3                                    | taught  |                                                                       |
| Einheit von K                                            | CR3     | CR3 (one step)                         | thin    | bank uses l/mol (CR3-1)                                               |
| Q vs K, Neueinstellung                                   | CR3     | CR3                                    | taught  |                                                                       |
| Le Chatelier (c, p, T, Katalysator)                      | CR3     | CR3                                    | taught  |                                                                       |
| Aktivierungsenergie, Energiediagramm                     | CR4     | CR4                                    | taught  |                                                                       |
| Katalysator, Enzym                                       | CR4     | CR4                                    | taught  |                                                                       |
| Temperatur und Energieverteilung                         | CR4     | CR4                                    | taught  |                                                                       |
| Einflüsse (Stoßmodell), RGT-Regel                        | CR5     | CR5                                    | taught  |                                                                       |
| Kinetik 0./1. Ordnung, Ordnung aus Daten                 | CR5     | CR5                                    | taught  |                                                                       |
| Geschwindigkeitsgesetz v = k·cⁿ                          | CR5     | CR5 (implicit)                         | thin    | general form and k not shown                                          |
| Mol, Avogadro-Konstante                                  | CC1     | CC1                                    | taught  |                                                                       |
| Molare Masse aus Formel, n = m/M                         | CC1     | CC1                                    | taught  |                                                                       |
| mg ↔ mmol, Teilchen vs Atome                             | CC1     | CC1                                    | taught  |                                                                       |
| c = n/V, β, % (m/V), mg/dl                               | CC2     | CC2                                    | taught  |                                                                       |
| Massenanteil % (m/m), Vol.-%, ppm                        | CC2     | –                                      | missing | only % (m/V) taught                                                   |
| Osmolarität, Plasmaabschätzung                           | CC2     | CC2                                    | taught  |                                                                       |
| Hypo-/iso-/hyperton, wirksame Teilchen                   | CC2     | CC2                                    | taught  |                                                                       |
| Osmotischer Druck quantitativ (π = c·R·T)                | CC2     | CC2 (qualitative)                      | missing |                                                                       |
| Osmolalität vs Osmolarität                               | CC2     | –                                      | missing | minor                                                                 |
| c₁·V₁ = c₂·V₂, Wasserzugabe                              | CC3     | CC3                                    | taught  |                                                                       |
| Verdünnungsreihen, Rückrechnen                           | CC3     | CC3                                    | taught  |                                                                       |
| Mischen zweier Lösungen                                  | CC3     | CC3                                    | taught  |                                                                       |
| Oxidation/Reduktion, Rollen                              | CO1     | CO1                                    | taught  |                                                                       |
| Halbgleichungen, Elektronenbilanz                        | CO1     | CO1                                    | taught  |                                                                       |
| Redox in der Biochemie (NAD⁺)                            | CO1     | CO1, CG3                               | taught  |                                                                       |
| Oxidationszahlen: Regeln, x-Ansatz                       | CO2     | CO2                                    | taught  |                                                                       |
| Oxidationszahlen in organischen Molekülen                | CO2     | CO2                                    | taught  |                                                                       |
| Disproportionierung                                      | CO2     | CO2                                    | taught  |                                                                       |
| Galvanisches Element: Anode/Kathode, Pole                | CO3     | CO3                                    | taught  |                                                                       |
| Salzbrücke, Ionenwanderung                               | CO3     | CO3                                    | taught  |                                                                       |
| Massenänderung über n(e⁻)                                | CO3     | CO3                                    | taught  |                                                                       |
| Elektrolyse                                              | CO3     | CO3                                    | taught  |                                                                       |
| Ladung Q = I·t, Faraday                                  | CO3     | CO3 (constant only)                    | thin    | no example with current and time                                      |
| Standardpotenzial, Spannungsreihe                        | CO4     | CO4                                    | taught  |                                                                       |
| Zellspannung, Freiwilligkeit                             | CO4     | CO4                                    | taught  |                                                                       |
| Metalle in Säure, Korrosionsschutz                       | CO4     | CO4                                    | taught  |                                                                       |
| Nernst-Gleichung, Konzentrationszelle                    | CO4     | –                                      | missing | not in bank; optional                                                 |
| Formelarten (Summen-, Struktur-, Skelettformel)          | CG1     | CG1                                    | thin    | skeleton formulas never read in an example                            |
| Funktionelle Gruppen erkennen                            | CG1     | CG1                                    | taught  |                                                                       |
| Gruppen: sauer/basisch/neutral                           | CG1     | CG1, CS5                               | taught  |                                                                       |
| Alkane/Alkene/Alkine, Summenformeln                      | CG2     | CG2                                    | taught  |                                                                       |
| Substitution vs Addition, Bromwasser                     | CG2     | CG2, CG5                               | taught  |                                                                       |
| Ringe + Doppelbindungen aus der Formel                   | CG2     | CG2                                    | taught  |                                                                       |
| Nomenklatur (Hauptkette, Nummern, Alkylreste, Endungen)  | CG1–CG4 | CG1, CG2 (bullets), CG3/CG4 (examples) | thin    | no rule set with a worked naming example for branched chains          |
| Eliminierung                                             | CG2     | –                                      | missing | minor; reaction types named only as substitution/addition             |
| Alkohole primär/sekundär/tertiär                         | CG3     | CG3                                    | taught  |                                                                       |
| Oxidationsreihe, Fehling/Tollens                         | CG3     | CG3                                    | taught  |                                                                       |
| Carbonsäuren: Acidität, Form im Blut                     | CG4     | CG4                                    | taught  |                                                                       |
| Veresterung, Hydrolyse, Verseifung, Esternamen           | CG4     | CG4                                    | taught  |                                                                       |
| Amidbildung                                              | CG4     | CG4, CG7                               | thin    | named; no example except peptides                                     |
| Benzol: Bau, Stabilisierung                              | CG5     | CG5                                    | taught  |                                                                       |
| Mesomerie: Grenzformeln vs Isomere/Tautomere             | CG5     | CG5                                    | taught  |                                                                       |
| Aromatische Substitution, Phenol                         | CG5     | CG5                                    | taught  |                                                                       |
| Namen einfacher Aromaten (Benzoe-, Salicylsäure, Toluol) | CG5     | –                                      | missing | bank: CG4-bb93ec                                                      |
| Monosaccharide Aldose/Ketose                             | CG6     | CG6                                    | taught  |                                                                       |
| Ringbildung, α/β                                         | CG6     | CG6, CG9                               | taught  |                                                                       |
| Haworth-Formel lesen                                     | CG6     | –                                      | missing | rings described in words only                                         |
| Glykosidische Bindung, Disaccharide                      | CG6     | CG6                                    | taught  |                                                                       |
| Reduzierende Zucker                                      | CG6     | CG6                                    | taught  |                                                                       |
| Polysaccharide                                           | CG6     | CG6                                    | taught  |                                                                       |
| Aminosäuren: Bau, Restklassen                            | CG7     | CG7                                    | taught  |                                                                       |
| Zwitterion, IEP, Ladung bei pH                           | CG7     | CG7                                    | taught  |                                                                       |
| Peptidbindung, Zählregel, Masse                          | CG7     | CG7                                    | taught  |                                                                       |
| Strukturebenen, Denaturierung                            | CG7     | CG7                                    | taught  |                                                                       |
| Triglyceride, Fettsäuren, Notation                       | CG8     | CG8                                    | taught  |                                                                       |
| Phospholipide, Cholesterin                               | CG8     | CG8                                    | taught  |                                                                       |
| Energiegehalt, Fettabbau rechnen                         | CG8     | CG8                                    | taught  |                                                                       |
| Konstitutionsisomerie                                    | CG9     | CG9                                    | taught  |                                                                       |
| cis-trans-Isomerie                                       | CG9     | CG9                                    | taught  |                                                                       |
| Chiralität, 2ⁿ Stereoisomere                             | CG9     | CG9                                    | taught  |                                                                       |
| Fischer-Projektion, D/L                                  | CG9     | CG9                                    | taught  |                                                                       |
| Enantiomere, Diastereomere, Epimere, Anomere             | CG9     | CG9                                    | taught  |                                                                       |
| R/S (CIP)                                                | CG9     | –                                      | missing | not in bank; optional                                                 |
| pH-Definition, Logarithmus                               | CS1     | CS1                                    | taught  |                                                                       |
| pH starker Säuren/Basen, pOH                             | CS1     | CS1                                    | taught  |                                                                       |
| pH schwacher Säuren                                      | CS1     | CS1                                    | taught  |                                                                       |
| pH schwacher Basen                                       | CS1     | –                                      | missing | pOH = ½(pKb − lg c) not given                                         |
| pH nach Verdünnung                                       | CS1     | CS1                                    | taught  |                                                                       |
| Puffer: Prinzip, Henderson-Hasselbalch                   | CS2     | CS2                                    | taught  |                                                                       |
| Puffer nach Säurezugabe                                  | CS2     | CS2                                    | taught  |                                                                       |
| Blutpuffer, Atmung/Niere                                 | CS2     | CS2                                    | taught  |                                                                       |
| Titrationskurve: Äquivalenzpunkt, pKs ablesen            | CS2/CS6 | CS2 (figure, F card), CS6              | thin    | no worked example reading a curve                                     |
| Brönsted, konjugierte Paare                              | CS3     | CS3                                    | taught  |                                                                       |
| Ampholyte                                                | CS3     | CS3                                    | taught  |                                                                       |
| Lage von Säure-Base-Gleichgewichten                      | CS3     | CS3                                    | thin    | one bullet                                                            |
| Autoprotolyse, Kw, Neutralpunkt bei 37 °C                | CS4     | CS4                                    | taught  |                                                                       |
| Ks/pKs, Säurestärke und Struktur                         | CS5     | CS5                                    | taught  |                                                                       |
| pKs + pKb, protoniert/deprotoniert                       | CS5     | CS5                                    | taught  |                                                                       |
| Namen/Formeln Säuren, Basen, Salze                       | CS6     | CS6                                    | taught  |                                                                       |
| Neutralisation, Titrationsrechnung                       | CS6     | CS6                                    | taught  |                                                                       |
| pH am Äquivalenzpunkt, Indikatorwahl                     | CS6     | CS6                                    | thin    | bullets only, one indicator named                                     |
| Salzlösungen sauer/neutral/basisch                       | CS6     | CS6                                    | taught  |                                                                       |
| Löslichkeitsprodukt, s für AB und AB₂                    | CS7     | CS7                                    | taught  |                                                                       |
| Fällung, gleichioniger Zusatz, pH                        | CS7     | CS7                                    | taught  |                                                                       |
| Wasserhärte (Carbonat-, bleibende, Gesamthärte)          | CS7     | CS7                                    | taught  |                                                                       |

### Prerequisites (Grundlagen)

| Prerequisite                                               | Assumed in                                      | Taught?                                                                                                                                         |
|------------------------------------------------------------|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Element symbols and names (Mn, Cr, Sn, Pb, Ag …)           | CO2, CO4, CS7; CO2-1, CO4-9b5218                | partly: scattered, no reference list; questions give the symbol. CA4 says a periodic table is handed out in the test (check against tmsnat.org) |
| Reading formulas: indices, brackets, Kristallwasser        | CC1, CB1; CC1-0e5827                            | yes (CC1, CB1)                                                                                                                                  |
| Periodic table layout                                      | CA4; CA4-1, CA4-055b9e                          | yes (CA4)                                                                                                                                       |
| Powers of ten, scientific notation                         | CC1, CS1, CS4, CS7; CS4-1, CS7-1                | in M1 (maths), not linked from chemistry                                                                                                        |
| Logarithms (lg 2, lg 3, lg of reciprocals, 10^0,3)         | CS1, CS2, CS5; CS1-2, CS2-2                     | yes (CS1 + M1)                                                                                                                                  |
| Square roots of powers of ten                              | CS1 (weak acid), CS7; CS7-1, CS4-5b345e         | in M1; CS4 example 3                                                                                                                            |
| Rearranging formulas, solving for x                        | CC1, CC3, CR2, CO2, CA2; CA2-882cc5, CR2-63557c | by example only; no general Grundlagen lesson in chemistry (AP1/QF3 cover equations)                                                            |
| Units: mol/mmol/µmol, g/mg, l/ml/dl, mg/dl                 | CC1, CC2; CC2-ed1724, CS7-aab702                | yes (CC1, CC2)                                                                                                                                  |
| J/kJ, W = J/s, Q = P·t                                     | CZ1, CR2; CZ1-de0332, CR2-63557c                | yes by example (CZ1, CR2); rule in physics PM3                                                                                                  |
| Kelvin vs °C                                               | CR2, CS4; CR5-1, CR2-63557c                     | in physics PW1; CR2 uses it                                                                                                                     |
| Proportionality, Dreisatz, ratios                          | CR1, CC3, CO1                                   | in M2 (maths)                                                                                                                                   |
| Percent, percent of a total                                | CC2, CG8; CG8-44a674                            | M2; % (m/V) in CC2; % (m/m) and Vol.-% missing                                                                                                  |
| Fractions and halving series (1/2)ⁿ                        | CA5, CR5; CA5-2, CR5-2                          | yes locally (CA5, CR5); fraction arithmetic itself not taught anywhere in chemistry                                                             |
| Weighted mean                                              | CA2                                             | yes (CA2)                                                                                                                                       |
| Vectors (dipoles cancel)                                   | CA3, CB2                                        | qualitative, enough                                                                                                                             |
| Reading line charts and tables                             | CZ1-01e8ec, CS2-7e3b6a, CR5-d78fcb, CA4-055b9e  | DT lessons; chemistry examples for heating curve and kinetics, none for titration curves                                                        |
| Basic vocabulary (Atom, Molekül, Ion, Element, Verbindung) | all                                             | yes (CA1, CZ2)                                                                                                                                  |

### Questions not solvable from the lessons alone

Full pass over all 136 questions (solution steps and the facts needed for the key and for rejecting
plausible distractors).

| Id         | Needs                                                                                                                 | Should be taught in                                |
|------------|-----------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| CR1-a2b1ef | balancing a half-equation in alkaline solution (OH⁻ and H₂O); only one clause in CR1, no example                      | CR1 (worked alkaline example)                      |
| CG4-bb93ec | the names Salicylsäure (HO–C₆H₄–COOH) and Benzoesäure; key needs the name of the ring product                         | CG5 or CG4 (names of simple aromatic acids)        |
| CG1-d2c6ac | (partly, distractor) structure of Harnstoff H₂N–CO–NH₂; the key (ether) is derivable, rejecting "Harnstoff" is not    | CG1 (urea as diamide)                              |
| CG5-adef3f | (partly, distractor) "sp³-hybridisiert"; hybridisation is never taught; the key is                                    | CB2 (one bullet on hybridisation) or drop the term |
| CB3-6a4ac8 | (partly, distractor) Phosphodiester and N-glykosidische Bindung in DNA; not in chemistry, Phosphodiester in no lesson | BN1 (DNA backbone bonds)                           |

Checked 136, not solvable 0, partly 5 (2 for the key, 3 only for a distractor).
Borderline but solvable: CS2-7e3b6a (pKs from a titration curve: rule in a CS2 bullet, an F card
and the figure, no worked example), CR3-1 (unit l/mol of K, not taught; all options carry it).

### Overloaded lessons

The format allows one lesson per catalogue key, so every split below needs the format change
(several lessons per key or own sub-keys).

| Lesson                                    | Packs                                                                                              | Proposed split                                                                                                                                                             |
|-------------------------------------------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CR1 Formelschreibweise, Stöchiometrie     | balancing, redox balancing (acid and base), mass/mole calculation, limiting reagent, gas volumes   | CR1a "Reaktionsgleichungen aufstellen und ausgleichen" (incl. redox, sauer und alkalisch); CR1b "Stöchiometrisch rechnen" (vier Schritte, Begrenzer, Gasvolumen, Ausbeute) |
| CG9 Isomerie (1209 words, 2 targets)      | constitution, cis-trans, chirality, Fischer/D-L, enantiomers/epimers/anomers                       | CG9a "Konstitutions- und cis-trans-Isomerie"; CG9b "Chiralität und Stereochemie der Zucker"                                                                                |
| CS6 Häufige Säuren, Basen, Salze          | names/formulas, neutralisation, titration calculation, titration curve, indicators, salt solutions | CS6a "Namen und Formeln, Salzlösungen"; CS6b "Neutralisation und Titration" (Rechnung, Kurve, Äquivalenzpunkt, Indikator; with the CS2 pKs reading)                        |
| CS7 Wasserhärte, Löslichkeitsprodukt      | two catalogue topics                                                                               | CS7a "Löslichkeitsprodukt und Fällung"; CS7b "Wasserhärte"                                                                                                                 |
| CC2 Konzentration, Molarität, Osmolarität | all concentration units + osmolarity/tonicity                                                      | CC2a "Konzentrationsangaben umrechnen" (c, β, % m/V, % m/m, Vol.-%, mg/dl, ppm); CC2b "Osmolarität und Tonizität"                                                          |
| CO3 Galvanisches Element                  | galvanic cell + electrolysis                                                                       | optional: own section is enough; a split "Elektrolyse und Faraday" only if Q = I·t is added                                                                                |
| CG1–CG4 naming                            | naming rules spread over four lessons                                                              | a Grundlagen lesson "Organische Moleküle benennen" (Hauptkette, Nummerierung, Alkylreste, Endungen und Vorsilben)                                                          |

## Biologie, Diagramme, MedNat, Textverständnis, Fakten lernen, Strategie

### Concepts

#### Biologie

| Concept                                                       | Key | Taught in    | Grade  | Missing                                                                                                                      |
|---------------------------------------------------------------|-----|--------------|--------|------------------------------------------------------------------------------------------------------------------------------|
| Prokaryontenzelle: Bau, 70S, Nukleoid, Plasmid                | BZ1 | BZ1          | taught |                                                                                                                              |
| Gram-Färbung, äußere Membran                                  | BZ1 | BZ1          | thin   | bullets only; no worked example (bank has BZ1-1686ee)                                                                        |
| Antibiotika-Angriffspunkte, selektive Toxizität               | BZ1 | BZ1          | taught |                                                                                                                              |
| Bakterienwachstum, Generationszeit                            | BZ1 | BZ1          | taught | growth phases (lag/stationary) not named                                                                                     |
| Organellen und ihre Funktionen                                | BZ2 | BZ2          | taught |                                                                                                                              |
| Sekretionsweg rER → Golgi → Vesikel                           | BZ2 | BZ2          | taught |                                                                                                                              |
| Membranumhüllt oder nicht, Doppelmembran                      | BZ2 | BZ2          | taught |                                                                                                                              |
| Zytoskelett, Zentriolen                                       | BZ2 | BZ2          | thin   | bullets only, no example or card                                                                                             |
| Membranaufbau (Phospholipid-Doppelschicht)                    | BZ3 | BZ3          | taught |                                                                                                                              |
| Passiver Transport, erleichterte Diffusion, Kanäle            | BZ3 | BZ3          | taught |                                                                                                                              |
| Primär/sekundär aktiver Transport, Na⁺/K⁺-ATPase              | BZ3 | BZ3          | taught |                                                                                                                              |
| Osmose, hypo-/hyper-/isoton                                   | BZ3 | BZ3          | taught | Osmolarität taught only in chemistry CC2, no link                                                                            |
| Endo-/Exozytose                                               | BZ3 | BZ2          | thin   | one bullet + term; no example                                                                                                |
| Zellzyklus, S-Phase, DNA-Menge                                | BZ4 | BZ4          | taught |                                                                                                                              |
| Mitosephasen                                                  | BZ4 | BZ4          | taught |                                                                                                                              |
| Spindelgifte                                                  | BZ4 | BZ4          | taught |                                                                                                                              |
| Meiose I/II, Chromosomen-/Chromatidenzahlen                   | BZ5 | BZ5          | taught |                                                                                                                              |
| Oogenese/Spermatogenese, Polkörperchen                        | BZ5 | BZ5          | taught |                                                                                                                              |
| Rekombination: Crossing-over, 2²³                             | BZ5 | BZ5          | thin   | bullets + card; no worked example                                                                                            |
| Non-Disjunction, Trisomie                                     | BZ5 | BZ5, BN6     | taught |                                                                                                                              |
| AB0-System, Antikörper im Plasma                              | BZ6 | BZ6          | taught |                                                                                                                              |
| Erythrozyten- vs. Plasmaspende                                | BZ6 | BZ6          | taught |                                                                                                                              |
| Rhesusfaktor, Anti-D erst nach Kontakt                        | BZ6 | BZ6          | taught |                                                                                                                              |
| Virusaufbau, Wirtsspezifität über Rezeptor                    | BZ7 | BZ7          | taught |                                                                                                                              |
| Lytischer/lysogener Zyklus, Retroviren                        | BZ7 | BZ7          | taught |                                                                                                                              |
| Virostatika, Impfung                                          | BZ7 | BZ7          | thin   | bullets only                                                                                                                 |
| Lichtweg, Akkommodation                                       | BS1 | BS1          | taught |                                                                                                                              |
| Stäbchen/Zapfen, Fovea, blinder Fleck                         | BS1 | BS1          | taught |                                                                                                                              |
| Kurz-/Weitsichtigkeit, Korrekturlinse                         | BS1 | BS1, PO2     | taught |                                                                                                                              |
| Schallleitung, Ohrtrompete, Druckausgleich                    | BS2 | BS2          | taught |                                                                                                                              |
| Corti-Organ, Ortsprinzip (Basis = hoch)                       | BS2 | BS2          | taught |                                                                                                                              |
| Dezibel                                                       | BS2 | BS2, M1, PO7 | taught |                                                                                                                              |
| Bogengänge (Dreh), Cupula-Adaptation                          | BS3 | BS3          | taught |                                                                                                                              |
| Makulaorgane: Utriculus/Sacculus, Otolithen                   | BS3 | BS3          | taught |                                                                                                                              |
| Wasser- vs. fettlösliche Hormone, Rezeptorort                 | BS4 | BS4          | taught |                                                                                                                              |
| Second Messenger cAMP                                         | BS4 | BS4          | thin   | named in bullets; no worked signal cascade                                                                                   |
| Hormonachse, negative Rückkopplung                            | BS4 | BS4          | taught |                                                                                                                              |
| Blutzucker: Insulin/Glukagon                                  | BS4 | BS4          | taught |                                                                                                                              |
| Ruhepotenzial (K⁺-Leitfähigkeit, Pumpe)                       | BS5 | BS5          | taught |                                                                                                                              |
| Gleichgewichtspotenzial (K⁺, Na⁺)                             | BS5 | BS5          | thin   | described in one bullet, never named; no Na⁺ equilibrium, no 'elektrochemischer Gradient' example; catalogue bullet names it |
| Ionenleitfähigkeit (Änderung im AP)                           | BS5 | BS5          | thin   | catalogue term not used; conductance change only implicit                                                                    |
| Aktionspotenzial: Phasen, Schwelle, Refraktärzeit             | BS5 | BS5          | taught |                                                                                                                              |
| Alles-oder-nichts, Frequenzcodierung                          | BS5 | BS5          | taught |                                                                                                                              |
| Saltatorische Leitung, Faserdicke                             | BS5 | BS5          | taught |                                                                                                                              |
| Chemische Synapse, Hemmstoffe                                 | BS5 | BS5, HG5     | taught |                                                                                                                              |
| Enzymfunktion, aktives Zentrum, Einflüsse (T, pH)             | BM1 | BM1          | taught |                                                                                                                              |
| Michaelis-Menten, Km, Vmax, Affinität                         | BM1 | BM1          | taught | rearranging v = Vmax·S/(Km+S) for S not shown (BM1-715522)                                                                   |
| Hemmtypen (kompetitiv, nichtkompetitiv)                       | BM1 | BM1          | taught |                                                                                                                              |
| Allosterie, Endprodukthemmung                                 | BM2 | BM2          | taught |                                                                                                                              |
| Kovalente Modifikation (Phosphorylierung)                     | BM2 | BM2          | thin   | bullet + pitfall only                                                                                                        |
| Langsame Regelung über Genexpression                          | BM2 | BM2          | taught |                                                                                                                              |
| ATP: Bau, Energie, Überträger                                 | BM3 | BM3          | taught |                                                                                                                              |
| Kreatinphosphat, anaerob, aerob                               | BM3 | BM3          | taught |                                                                                                                              |
| NAD⁺/NADH als Elektronenüberträger, Redox erkennen            | BM4 | BM4, CO1     | taught |                                                                                                                              |
| Lactatbildung und -verwertung                                 | BM4 | BM4          | taught |                                                                                                                              |
| Glykolyse-Bilanz, Ort                                         | BM5 | BM5          | taught |                                                                                                                              |
| Pyruvat → Acetyl-CoA (CO₂, NADH)                              | BM5 | BM5          | taught |                                                                                                                              |
| Citratzyklus-Bilanz, O₂-Abhängigkeit                          | BM6 | BM6          | taught |                                                                                                                              |
| β-Oxidation als Zufluss                                       | BM6 | BM6          | thin   | one bullet + example step                                                                                                    |
| Atmungskette, Protonengradient, ATP-Synthase                  | BM7 | BM7          | taught |                                                                                                                              |
| Entkoppler, Cyanid, Endakzeptor O₂                            | BM7 | BM7          | taught |                                                                                                                              |
| Grundbegriffe: Allel, Genotyp/Phänotyp, dominant/rezessiv     | BG1 | BG1          | taught |                                                                                                                              |
| Kreuzungsschema (Punnett), monohybrid 3:1                     | BG1 | BG1          | taught |                                                                                                                              |
| Dihybrid 9:3:3:1, Produktregel                                | BG1 | BG1, M4      | taught |                                                                                                                              |
| Rückkreuzung/Testkreuzung                                     | BG1 | BG1          | taught |                                                                                                                              |
| Intermediärer Erbgang 1:2:1                                   | BG1 | BG1          | taught |                                                                                                                              |
| Keimzelltypen 2ⁿ                                              | BG1 | BG1          | taught |                                                                                                                              |
| Genkopplung als Ausnahme                                      | BG1 | BG1          | thin   | only a pitfall line                                                                                                          |
| Hardy-Weinberg: p+q, p²+2pq+q²                                | BG2 | BG2          | taught |                                                                                                                              |
| Allelfrequenz aus gezählten Genotypen, Gleichgewicht prüfen   | BG2 | BG2          | taught |                                                                                                                              |
| HW-Voraussetzungen                                            | BG2 | BG2          | taught |                                                                                                                              |
| Stammbaumsymbole, Erbgang bestimmen (4 Erbgänge)              | BG3 | BG3          | taught |                                                                                                                              |
| Bedingte Wahrscheinlichkeit 2/3 (gesundes Kind)               | BG3 | BG3          | taught | general conditional probability not taught in M4                                                                             |
| Risiko über zwei Generationen                                 | BG3 | BG3          | taught |                                                                                                                              |
| AB0-Genotypen, Kodominanz                                     | BG4 | BG4          | taught |                                                                                                                              |
| Vaterschaftsausschluss                                        | BG4 | BG4          | taught |                                                                                                                              |
| AB0 + Rhesus kombiniert                                       | BG4 | BG4          | taught |                                                                                                                              |
| Nukleotid, Doppelhelix, Antiparallelität                      | BN1 | BN1          | taught |                                                                                                                              |
| Chargaff, G-C-Stabilität                                      | BN1 | BN1          | taught |                                                                                                                              |
| Genom, Nukleotide pro Zelle                                   | BN1 | BN1          | taught |                                                                                                                              |
| Semikonservativ, Meselson-Stahl                               | BN2 | BN2          | taught |                                                                                                                              |
| Replikationsgabel: Primase, Polymerase 5'→3', Okazaki, Ligase | BN2 | BN2          | taught |                                                                                                                              |
| Korrekturlesen, Exzisionsreparatur                            | BN2 | BN2          | thin   | bullets only, no example (bank BN2-3b149a)                                                                                   |
| Konjugation/Transformation/Transduktion unterscheiden         | BN3 | BN3          | taught |                                                                                                                              |
| Transkription: Matrize, Richtung                              | BN4 | BN4          | taught |                                                                                                                              |
| Spleißen, Exons/Introns                                       | BN4 | BN4          | taught |                                                                                                                              |
| Genetischer Code, Codon/Anticodon, Translation                | BN5 | BN5          | taught |                                                                                                                              |
| Punktmutationen: still, missense, nonsense, Raster            | BN6 | BN6          | taught |                                                                                                                              |
| Chromosomen-/Genommutationen                                  | BN6 | BN6          | thin   | bullets only; no example                                                                                                     |
| Somatisch vs. Keimbahn                                        | BN6 | BN6          | taught |                                                                                                                              |
| PCR: Schritte, Taq, Kopienzahl 2ⁿ                             | BT1 | BT1, M1      | taught |                                                                                                                              |
| Reverse Transkriptase, cDNA, RT-PCR                           | BT2 | BT2          | taught |                                                                                                                              |
| Restriktionsenzyme, klebrige Enden, Ligase, Selektionsmarker  | BT3 | BT3          | taught |                                                                                                                              |
| Gelelektrophorese, Fragmente aus Ring                         | BT3 | BT3          | taught |                                                                                                                              |
| Variation, Selektion, Fitness                                 | BV1 | BV1          | taught |                                                                                                                              |
| Gendrift, Darwin vs. Lamarck                                  | BV1 | BV1          | taught |                                                                                                                              |
| Endosymbiontentheorie, Belege                                 | BV2 | BV2          | taught |                                                                                                                              |
| Mitochondriale (mütterliche) Vererbung                        | BV2 | BV2          | taught |                                                                                                                              |

#### Diagramme, MedNat, Text, Fakten, Strategie

| Concept                                                          | Key | Taught in     | Grade   | Missing                                                          |
|------------------------------------------------------------------|-----|---------------|---------|------------------------------------------------------------------|
| Lesereihenfolge (Titel, Achsen, Einheiten, Skala, Legende)       | DT1 | DT1           | taught  |                                                                  |
| Lineare vs. logarithmische Achse, Dekade, Zwischenwerte          | DT1 | DT1, M1       | taught  |                                                                  |
| Abgeschnittene Achse                                             | DT1 | DT1           | taught  |                                                                  |
| Zwei y-Achsen                                                    | DT1 | DT1           | taught  |                                                                  |
| Mehrteilige Abbildungen                                          | DT1 | DT1           | thin    | bullets only; no worked example (target DT-MEHRFACH)             |
| Besondere Diagramme (Phasen-, Bereichsdiagramm)                  | DT1 | DT1           | thin    | bullets only; no worked example (target DT-SONDER)               |
| Steigung/Änderungsrate aus zwei Punkten                          | DT2 | DT2           | taught  |                                                                  |
| Raten bei ungleich langen Abschnitten                            | DT2 | DT2           | thin    | only a pitfall line; example uses equal steps (bank DT2-a04c69)  |
| Fläche unter der Kurve: Rate × Zeit = Menge                      | DT2 | DT2           | taught  |                                                                  |
| Bestand aus Zuwächsen (laufende Summe)                           | DT2 | DT2           | thin    | one bullet, no example (bank DT2-a6ff97)                         |
| Proportional vs. linear mit Achsenabschnitt                      | DT2 | QF1 (caption) | thin    | distinction never stated (bank DT2-c4ea02)                       |
| Typische Kurven: Sättigung, S-Kurve, Abklingkurve, Dosis-Wirkung | DT2 | DT2           | taught  |                                                                  |
| Prozentuale Änderung                                             | DT2 | DT2, DT4, M2  | taught  |                                                                  |
| Tabellen: Aufbau, Bedingungen filtern                            | DT3 | DT3           | taught  |                                                                  |
| Wert je Einheit (normieren)                                      | DT3 | DT3           | taught  |                                                                  |
| Vierfeldertafel, Zeilen- vs. Spaltenanteil                       | DT3 | DT3           | taught  |                                                                  |
| Gewichteter Mittelwert verschieden großer Gruppen                | DT3 | DT3, M4       | thin    | bullet + pitfall; no worked example                              |
| Anteil, Rate, erwartete Anzahl                                   | DT4 | DT4           | taught  |                                                                  |
| Inzidenz vs. Prävalenz                                           | DT4 | DT4           | thin    | definitions only                                                 |
| Absolutes/relatives Risiko, RRR, ARR, NNT                        | DT4 | DT4           | taught  |                                                                  |
| Prozent vs. Prozentpunkte, Index                                 | DT4 | DT4           | taught  |                                                                  |
| Gestapelte und 100-%-Säulen                                      | DT4 | DT4           | taught  |                                                                  |
| Positiver Vorhersagewert aus Vierfeldertafel                     | DT4 | QF4           | taught  | taught in QF4, not referenced from DT                            |
| Ableitbar / widerlegt / nicht ableitbar                          | DT5 | DT5           | taught  |                                                                  |
| Korrelation vs. Kausalität, Störgröße, Richtung                  | DT5 | DT5           | taught  |                                                                  |
| Extrapolation, Verallgemeinerung, Einzelperson                   | DT5 | DT5           | taught  |                                                                  |
| Gegenbeispiel widerlegt „alle“                                   | DT5 | DT5           | taught  |                                                                  |
| Streudiagramm, Diagonale y = x                                   | DT5 | DT5           | thin    | diagonal one bullet only                                         |
| Streumaße in Grafiken (Fehlerbalken, Boxplot, SD)                | DT  | –             | missing | not taught; not used in bank                                     |
| Aufgabenbau, drei Sorten von Aussagen                            | MN1 | MN1           | taught  |                                                                  |
| Format Aussagen I–III                                            | MN1 | MN1, DT5, TV2 | taught  |                                                                  |
| Wirkungsketten, Plus/Minus-Pfeile                                | MN2 | MN2           | taught  |                                                                  |
| Negative/positive Rückkopplung, Hemmung des Hemmers              | MN2 | MN2           | taught  |                                                                  |
| Störung durchspielen (blockierter Schritt)                       | MN2 | MN2           | taught  |                                                                  |
| Wenn-dann, Kontraposition, notwendig/hinreichend                 | MN3 | MN3           | taught  |                                                                  |
| Mengenwörter (alle, einige, nur)                                 | MN3 | MN3           | taught  |                                                                  |
| Leitungsbahnen, Läsion, Kreuzung (Seh-/Bewegungsbahn)            | MN3 | MN3           | taught  |                                                                  |
| Umgehungskreisläufe, Endarterien                                 | MN3 | MN3           | thin    | bullets + terms; no worked example (bank MN2-64aba4, MN2-3b13d9) |
| Distraktortypen, Zeitplan                                        | MN4 | MN4           | taught  |                                                                  |
| Lesezeit einteilen, markieren, Aufbau erkennen                   | TV1 | TV1           | taught  |                                                                  |
| Reihenfolge-/Ablauffragen                                        | TV1 | TV1           | thin    | no worked order/sequence question (target TV-ABLAUF)             |
| Fragen am Text belegen, Umformulierungen                         | TV2 | TV2           | taught  |                                                                  |
| Negativfrage, I–III zum Text                                     | TV2 | TV2           | taught  |                                                                  |
| Zwei Stellen verbinden, Grenzen des Textes                       | TV3 | TV3           | taught  |                                                                  |
| Aufgabenablauf Fakten lernen, Fragetypen                         | FL1 | FL1           | taught  |                                                                  |
| Merkbild/Geschichtenmethode, Altersgruppen                       | FL2 | FL2           | taught  |                                                                  |
| Abruf, Wartezeit, Training                                       | FL3 | FL3           | taught  |                                                                  |
| Zeitrichtwerte, Abbruchregel                                     | ST1 | ST1           | taught  |                                                                  |
| Raten ohne Abzug, Ausschluss, Antwortbogen                       | ST2 | ST2           | taught  |                                                                  |
| Lernplan, Fehleranalyse                                          | ST3 | ST3           | taught  |                                                                  |
| Testtag-Ablauf, Regeln, Fristen                                  | ST4 | ST4           | taught  |                                                                  |

### Prerequisites (Grundlagen)

| Basic                                                          | Assumed in                                | Taught in         | Grade   | Note                                                      |
|----------------------------------------------------------------|-------------------------------------------|-------------------|---------|-----------------------------------------------------------|
| Atom, Ion, Molekül, polar/unpolar, Wasserstoffbrücke           | BZ3, BN1, BS5                             | CA1, CB1–CB3, CZ3 | taught  | biology lessons never point to them                       |
| Konzentration (mmol/l), Teilchenzahl, Osmolarität              | BZ3, BS5, MN texts                        | CC1, CC2          | taught  | osmosis in BZ3 not linked to CC2                          |
| Redox: Oxidation = Elektronenabgabe                            | BM4, BM7                                  | CO1, BM4          | taught  |                                                           |
| pH, sauer/basisch                                              | MN (Magen, Entzündung), BM1               | CS1               | taught  |                                                           |
| Brüche multiplizieren/teilen, Kehrwert                         | BG1–BG4, BM3-d053b2                       | AP5               | thin    | one bullet each; no exercises with fractions of fractions |
| Wahrscheinlichkeit: und/oder, Gegenereignis                    | BG1, BG3, BG4                             | M4                | thin    | see maths audit; genetics relies on it                    |
| Bedingte Wahrscheinlichkeit (Bedingung schränkt Fälle ein)     | BG3 (2/3)                                 | BG3 only          | thin    | no general rule in M4                                     |
| Quadrat, Quadratwurzel (q aus q²)                              | BG2                                       | M1                | thin    | M1 only roots of powers of ten; √0,16 = 0,4 not shown     |
| Zweierpotenzen, 2¹⁰ ≈ 10³                                      | BZ1, BT1                                  | M1                | taught  |                                                           |
| Exponentielles Wachstum, Verdopplung                           | BZ1, BT1                                  | M1, QF5           | taught  |                                                           |
| Gleichung umstellen (Variable auf beiden Seiten)               | BM1                                       | QF3               | thin    | no example with the unknown in numerator and denominator  |
| Prozent, Prozentpunkte, Anteil                                 | DT, BG2, BN1                              | M2, DT4           | taught  |                                                           |
| Einheiten µm, nm, mV, kJ/mol; km/h ↔ m/s                       | BZ1, BS5, BM3, DT1-a2dbac                 | PE3, AP3          | taught  |                                                           |
| Koordinatensystem, Wert ablesen, Interpolation                 | DT*                                       | DT1               | taught  | basic point reading assumed in passing                    |
| Druck (Mittelohr), Linsen (Auge)                               | BS1, BS2                                  | PM4, PO2          | taught  |                                                           |
| Zelle und Organellen als Vokabular                             | MN, TV                                    | BZ2               | taught  |                                                           |
| Immunabwehr, Herz/Kreislauf, Niere, Muskel, Synapse            | MN, TV                                    | HG1–HG5           | taught  | background only                                           |
| Nervensystem: ZNS/PNS, Rückenmark, Reflexbogen, vegetatives NS | MN3, TV (Sympathikus, Reflexe, Dermatome) | –                 | missing | no lesson; texts explain, but vocabulary untaught         |
| Atmung und Lunge (Bronchien, Gasaustausch)                     | MN4 (Asthma), TV T7                       | –                 | missing | no lesson                                                 |
| Verdauung, Leber, Magen-Darm                                   | MN (Gastrin, Albumin), TV T12             | –                 | missing | no lesson                                                 |
| Blut: Bestandteile, Gerinnung, Lymphe                          | MN4 (Ödem), TV T10/T14/T16                | HG2 partly        | thin    | coagulation and lymph not taught                          |
| Hormondrüsen im Überblick                                      | MN, BS4                                   | BS4               | thin    | only axis example glands                                  |
| Knochen, Haut                                                  | MN1-6, MN3-bee0cc                         | –                 | missing | no lesson; texts self-contained                           |

Biology is self-contained in its facts; its weak base is the maths it borrows (fractions,
probability rules, conditional probability, square roots, rearranging equations), which lives in
M1/M4/AP5/QF3 with few or no exercises. MedNat and Textverständnis texts explain their own content,
but the organ vocabulary they assume (nervous system organisation, lungs, digestion and liver, blood
and lymph, bone and skin) has no lesson; HG1–HG5 cover immune system, circulation, kidney, muscle
and synapse only.

### Questions not solvable from the lessons alone

| Id         | Needs                                                           | Should be taught in                               |
|------------|-----------------------------------------------------------------|---------------------------------------------------|
| BM1-715522 | rearrange v = Vmax·[S]/(Km+[S]) for [S] (unknown on both sides) | BM1 example; QF3 algebra (Grundlagen Gleichungen) |
| BM3-d053b2 | ratio of fractions (1/2):(1/30)                                 | AP5 / Grundlagen Brüche (only cross-lesson)       |
| DT2-c4ea02 | linear with offset is not proportional                          | DT2 / QF1                                         |
| DT2-a04c69 | divide differences by unequal interval lengths                  | DT2 example                                       |
| DT2-a6ff97 | running sum of monthly changes                                  | DT2 example                                       |
| DT5-4      | positive predictive value from a 2×2 table                      | DT3/DT4 (taught in QF4 only)                      |

All other checked questions are solvable from the lessons: every fact and step their solution and
distractor explanations use was found in the lessons (biology checked fact by fact against the
lesson text, e.g. Na⁺/K⁺ 3:2, sacculus vertical, tonotopy, plasma rule, Anti-D after contact,
Metaphase-II arrest, DNase/filter test, 18O → water, mitochondrial inheritance).

- Biologie: checked 108, not solvable 0, partly 2 (BM1-715522, BM3-d053b2; both maths
  prerequisites).
- Diagramme: checked 20, not solvable 0, partly 4 (DT2-c4ea02, DT2-a04c69, DT2-a6ff97, DT5-4).
- MedNat: checked 15, not solvable 0, partly 0 (all answerable from the text with the MN1–MN3
  method; vocabulary such as Sympathikus, Kapillare, Lymphe, Hirnstamm is explained by the texts
  themselves).
- Textverständnis: checked 8, not solvable 0, partly 0.
- Fakten lernen, Strategie: no stored questions (generated drill / no questions).

### Overloaded lessons

| Lesson                       | Concepts packed                                                                             | Proposed split                                                                                                                                  |
|------------------------------|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| BS5                          | resting potential, equilibrium potential, AP phases, refractory period, conduction, synapse | BS5a Ruhe- und Gleichgewichtspotenzial, Ionenleitfähigkeit; BS5b Aktionspotenzial und Weiterleitung (synapse stays in HG5, referenced)          |
| BZ3 (1425 words)             | membrane, passive, active, osmosis                                                          | keep; optional split Osmose into its own lesson with Osmolarität from CC2                                                                       |
| DT1                          | reading order, scales, log axes, two y-axes, multi-part, phase diagrams                     | DT1 Achsen, Skalen, log-Achsen; new DT6 Besondere und mehrteilige Abbildungen (with worked phase and multi-part examples)                       |
| DT4                          | shares/rates, incidence/prevalence, risks/NNT, index, stacked bars                          | DT4a Anteile, Index, gestapelte Säulen; DT4b Risiken und Tests (RR, ARR, NNT, Inzidenz/Prävalenz, Vorhersagewert, linked to QF4)                |
| MN3 (35 bullets, 8 sections) | conditional logic, quantifiers, lesions, crossings, collaterals                             | MN3 Wenn-dann und Mengenwörter; new MN5 Leitungsbahnen, Kreuzungen, Versorgungsgebiete (with a collateral/end-artery example; target MN-BAHNEN) |

Other biology lessons hold 3–5 related concepts at 800–1200 words with examples; no further split
needed.

## Independent student check

A second model (Codex, read-only) played a student with only the lessons and Mittelstufe knowledge
with gaps. It solved 54 randomly drawn questions (8 Biologie, 8 Chemie, 4 Mathematik, 8 Physik,
5 Arithmetik, 6 Quantitative Probleme, 6 Diagramme, 6 MedNat, 3 Textverständnis) before looking at
the keys: all 54 answers matched the keys; 49 were solvable from the lessons, 5 only partly, none
not at all.

| Id         | Verdict | What the student was missing                                                                                   | Also found by the full pass |
|------------|---------|----------------------------------------------------------------------------------------------------------------|-----------------------------|
| PE1-59c8e5 | partly  | dividing a unit by m³/s: inverting the second fraction, combining exponents unit by unit                       | yes                         |
| AP4-24cdc2 | partly  | listing the 36 dice pairs systematically (an outcome grid) for several sums without gaps or double counting    | no                          |
| QF3-48a273 | partly  | building √(44/32), why the ratio reverses, estimating √1,375 ≈ 1,17 without a calculator                       | yes                         |
| QF3-200fa2 | partly  | testing a table for t·√c = constant to recognise an inverse square-root law                                    | no                          |
| MN2-2      | partly  | that progressively destroyed hormone tissue produces too little hormone despite more stimulation (not in text) | no                          |

Its own ranking of what M4, QF1–QF6 and AP1–AP5 present as rules without teaching them, most
important first: fractions from the ground up (why equal fractions are equal, common
denominators), dividing by a fraction (why the reciprocal), fraction terms with letters
(1/a + 1/b), inverse square-root laws, estimating roots, recognising a law from a table of values,
units with fractions and negative exponents, systematic listing of outcomes, why "and" multiplies
(a population divided step by step), the overlap in "or", choosing three or more and 0!, drawing
with replacement, spread and the normal distribution, prime factorisation by division, the reasons
behind divisibility rules, the number of divisors (a+1)(b+1), digit reversal from place value,
remainders across a cycle, similar triangles, relative motion (currents, overtaking on a track),
the n·p % approximation for powers, the pigeonhole principle, repeated doses, the rule of 70, renal
clearance from mass balance.

Its verdict: biology, chemistry and physics are better supported than it expected, often by a
nearly identical worked example; the main difficulty is mathematical transfer, a familiar rule in
an unfamiliar arrangement. Its most valuable improvement is a foundational maths sequence
(fractions, terms, powers, roots, units, systematic counting), each with an intuitive start, an easy
and a test-level worked example and exercises with solutions revealed step by step. The sample
cannot prove the whole bank learnable; several sampled questions are close to a lesson example.
The three questions the full pass had not flagged are added to the plan (AP4-24cdc2 to the
Kombinatorik lessons, QF3-200fa2 to QF3, MN2-2 to a review of its stimulus text).

## Format limits and the minimal change

What the lesson format allowed before this audit, and what blocked good teaching:

| Limit                                                                       | Effect on teaching                                                           | Change                                                                                                                       |
|-----------------------------------------------------------------------------|------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| Sections hold bullets only (`-`)                                            | an explanation that needs three connected sentences is cut into fragments    | `P` paragraph: connected text inside a section, shown as prose between its bullets (app and PDF)                             |
| No practice inside a lesson except self-test cards (`F question \| answer`) | no "try it, take a hint, then see the worked solution"; cards are for recall | `U task \| hint \| solution`: exercises; the app reveals the hint first, then the solution; the PDF prints both              |
| Markdown tables render without any style in lessons                         | the urn table, the Vierfeldertafel and comparison tables were avoided        | a style for tables in lessons (borders, header row, scrolling on phones)                                                     |
| One `>` example field per lesson                                            | none: it already holds several graded examples as continuation lines         | none                                                                                                                         |
| One lesson per catalogue key                                                | an overloaded official key cannot be split                                   | none in the app: a split adds the project's own catalogue keys (like `QF*`), and the official bullet's target names them all |

The first three changes are one pull request with unit tests (`tests/test_lesson_parts.py`) and a
browser test (`e2e/tests/learn.spec.js`). Splitting a lesson needs no code: new rows in
`catalog.tsv` in the subject of the old lesson, the questions moved to the new keys by their `#KEY`
line (their ids, and so the stored progress, stay), and the official target in `targets.tsv`
names the old and the new keys. Prerequisite lessons are a section "Grundlagen" at the start of
the subject that needs them, with practice questions of their own.

## Plan

One pull request per area, from `main`, highest impact first. Each brings every concept of its area
to "taught", splits its overloaded lessons, adds the prerequisites it needs and new practice where a
concept has too few questions; facts are checked by an independent read-only review per pull
request, and the coverage and length-cue rules stay green.

1. Format: `P` paragraphs, `U` exercises, lesson tables.
2. Kombinatorik and probability: M4 split into "Kombinatorik: Zählen und Anordnen", "Kombinatorik:
   Auswählen (k aus n)", "Wahrscheinlichkeit" and "Statistik und Testgüte"; counting principle,
   permutations with and without repetition, identical objects, the urn table with the reason for
   each formula, the binomial coefficient by hand, teams from two groups, "at least one", Bernoulli
   chains, conditional probability; new questions.
3. Maths prerequisites ("Grundlagen"): numbers and order of operations, fractions and fraction
   terms, equations and rearranging, squares and roots; then M1, M2, M3, QF, AP (splits of M1, QF4,
   AP2, AP4, AP5; a lesson on diagnostic tests).
4. Physics: vectors, v-t areas, apparent weight, P = F·v, heating curves, units with negative
   exponents; splits of PM1, PM3, PM4, PO5, PL1.
5. Chemistry: alkaline redox, names of simple aromatics and a naming lesson, titration curves,
   % (m/m) and Vol.-%, yield, Hess; splits of CR1, CC2, CS6, CS7, CG9.
6. Biology: equilibrium potential and conductance, Gram staining, crossing-over, DNA repair;
   organ basics for MedNat (nervous system, lungs, digestion and liver, bone and skin); split of
   BS5.
7. Diagramme, MedNat, Text, Fakten: error bars and boxplots, the splits of DT1, DT4 and MN3.

Progress is measured with the numbers of this audit: concepts taught, thin and missing per subject,
and the questions that are not or only partly solvable from the lessons.

## Final audit (30 December 2026)

After the rewrite of every subject, the KaTeX pass and the figures for every lesson, a second full
audit with the same criterion: 16 independent read-only reviewers (one per subject group) graded
every concept and checked every one of the 946 bank questions (key, recomputed numbers, distractor
explanations, solvability from the lessons alone), the figures, the notation and the
cross-references; the fixes were reviewed again by a second model. Result after the fixes:

| Area                              | Lessons | Figures (min/lesson) | Concepts taught / thin / missing (before → after) | Questions | not / partly solvable (before → after) |
|-----------------------------------|---------|----------------------|---------------------------------------------------|-----------|----------------------------------------|
| Mathematik                        | 13      | 22 (1)               | 88/9/0 → 97/0/0                                   | 57        | 0/0 → 0/0                              |
| Arithmetisches Problemlösen       | 9       | 14 (1)               | 45/0/0 → 45/0/0                                   | 69        | 0/0 → 0/0                              |
| Quantitative und formale Probleme | 7       | 8 (1)                | 48/3/0 → 51/0/0                                   | 93        | 0/0 → 0/0                              |
| Physik                            | 34      | 83 (1)               | 144/1/0 → 145/0/0                                 | 105       | 0/0 → 0/0                              |
| Chemie                            | 46      | 123 (1)              | 198/7/0 → 205/0/0                                 | 170       | 0/0 → 0/0                              |
| Biologie                          | 35      | 120 (2)              | 154/5/0 → 159/0/0                                 | 141       | 0/0 → 0/0                              |
| Diagramme und Tabellen            | 7       | 20 (2)               | 41/1/0 → 42/0/0                                   | 124       | 0/1 → 0/0                              |
| MedNat-Grundverständnis           | 5       | 11 (1)               | 25/8/0 → 33/0/0                                   | 104       | 0/0 → 0/0                              |
| Textverständnis                   | 3       | 5 (1)                | 23/8/0 → 31/0/0                                   | 83        | 0/1 → 0/0                              |
| Hintergrundwissen                 | 10      | 17 (1)               | 9/1/0 → 10/0/0                                    | –         | –                                      |
| Fakten lernen                     | 3       | 4 (1)                | 3/0/0 → 3/0/0                                     | –         | –                                      |
| Strategie und Testtag             | 4       | 6 (1)                | 4/0/0 → 4/0/0                                     | –         | –                                      |
| All                               | 176     | 433                  | 782/43/0 → 825/0/0                                | 946       | 0/2 → 0/0                              |

Every lesson of every subject has at least one own figure (all subjects are `"figures": "required"`),
the notation rule finds nothing, and no question was found with a wrong key.
