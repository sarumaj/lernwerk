# TMSnat-Trainer

Vorbereitungspaket für den TMSnat (erster Termin geplant: 8./9. Mai 2027). Eine Aufgabenbasis,
zwei Ausgaben: druckfertige PDFs und eine statische Lern-App.

## Stand

| Modul | Inhalt | Stand |
|---|---|---|
| 1 | Naturwissenschaftliche Kenntnisse | 121 Aufgaben, alle 103 Themen des HAM-Nat-Katalogs abgedeckt |
| 2 | Quantitative und formale Probleme, Arithmetisches Problemlösen | offen |
| 3 | Diagramme und Tabellen | offen |
| 4 | MedNat und Textverständnis | offen |
| 5 | Fakten lernen, Testtag-Plan, Quellenverzeichnis | offen |

## Benutzen

- App: `dist/app/index.html` im Browser öffnen (eine Datei, kein Server nötig) oder auf einen beliebigen
  statischen Host legen. Der Fortschritt liegt im `localStorage` des Browsers; unter „Einstellungen“
  lässt er sich als Datei sichern und auf einem anderen Gerät laden.
- PDF: `dist/pdf/`.

## Bauen

    make            # prüft die Aufgaben, baut App und PDF

Voraussetzungen: Python 3, Node 20+, Google Chrome (für den PDF-Druck).

## Aufbau

    content/katalog.tsv        Themenkatalog (Schlüssel, Fach, Oberthema, Thema)
    content/modulN/*.txt       Aufgaben im Textformat
    scripts/build_content.py   prüft die Aufgaben und schreibt app/src/data.json
    scripts/build_pdf.py       erzeugt das PDF eines Moduls
    app/                       React-App (Vite, Ausgabe als einzelne HTML-Datei)

### Aufgabenformat

    #BZ4                       Katalogschlüssel
    Q Fragetext
    A Option                   fünf Optionen, die richtige mit Stern (z. B. `C* ...`)
    L Lösungsweg
    K 80*10*15/20 ~ 600        optional: Rechenkontrolle, wird beim Bauen nachgerechnet
    a Warum A falsch ist       je falscher Option eine Erklärung

Das Prüfskript bricht ab bei: nicht genau fünf Optionen, nicht genau einer richtigen Antwort,
doppelten Optionen, fehlender Distraktor-Erklärung, abweichender Rechenkontrolle oder unbekanntem
Katalogschlüssel. Es meldet außerdem die Katalogabdeckung und die Verteilung der richtigen Antworten.

## Lernprinzipien der App

- Abrufen statt Wiederlesen: jede Aufgabe verlangt erst eine Antwort, dann kommt die Erklärung.
- Verteiltes Wiederholen: Lernkartei mit fünf Fächern (Abstände 0, 1, 3, 7, 21 Tage).
- Vermischtes Üben: Sitzungen wechseln reihum zwischen den Fächern.
- Selbsteinschätzung: vor der Auflösung „sicher / unsicher / geraten“; sicher und trotzdem falsch
  wird eigens ausgewiesen.
- Fehler kommen am Ende derselben Sitzung noch einmal und am nächsten Tag zuerst.
- Tagesziel und Serie halten die Einheiten klein und regelmäßig.

## Rechtliches

Alle Aufgaben sind neu geschrieben. Es sind keine offiziellen Testaufgaben und keine Altfragen
enthalten; diese sind in der App unter „Quellen“ verlinkt.
