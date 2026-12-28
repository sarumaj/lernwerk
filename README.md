# Lernwerk

Statische Lern-App mit Kursen. Der erste Kurs ist **TMSnat** (Medizinertest, erster Termin geplant
für 8./9. Mai 2027). Aus derselben Inhaltsbasis entstehen die App und druckfertige PDFs.

## Stand

| Kurs | Inhalt | Stand |
|---|---|---|
| TMSnat, Modul 1 | Naturwissenschaftliche Kenntnisse | 140 Aufgaben, 103 Lektionen (alle Themen des HAM-Nat-Katalogs), davon 34 ausgebaut (gesamte Biologie, 19 Abbildungen), 24 Videos |
| TMSnat, Modul 2 | Quantitative und formale Probleme, Arithmetisches Problemlösen | 36 Aufgaben, 11 Lektionen |
| TMSnat, Module 3–5 | Diagramme, MedNat/Text, Fakten/Testtag | offen |

## Benutzen

- **App:** `dist/app/index.html` (eine Datei). Läuft per Doppelklick; eingebettete YouTube-Videos und die
  Anmeldung brauchen einen Webserver (beliebiger statischer Host).
- **PDF:** `dist/pdf/` (Aufgabenband je Modul mit Antwortbogen und Lösungen, Lernskript).
- **Lernzettel:** die PDF-Fassung jeder Lektion (Knopf in der Lektion), dazu Sammlungen je Fach und
  Abschnitt, unter `dist/app/lernzettel/<kurs>/`. Der Ordner muss neben der `index.html` liegen, damit der Download-Knopf funktioniert.

## Abbildungen aus fremden Quellen

`content/kurse/<id>/bilder/extern.tsv` nennt je Zeile einen lokalen Dateinamen und den Dateititel auf
Wikimedia Commons. Einmalig laden:

    python3 scripts/hole_bilder.py tmsnat && make

Das Skript lädt die Dateien nach `bilder/extern/` und liest Urheber, Lizenz und Quellseite aus den
Metadaten von Commons. Es bricht ab, wenn eine Lizenz nicht frei verwendbar ist. Der Build nimmt eine
geladene Datei anstelle der gleichnamigen eigenen Zeichnung und setzt den Nachweis mit Link unter die
Abbildung (App und Lernzettel). Ohne geladene Dateien bleibt es bei den eigenen Zeichnungen.
Die geladenen Dateien werden nicht eingecheckt (`.gitignore`).

## Testtag-Simulation

`testtag` in `kurs.json` legt die Reihenfolge der Aufgabengruppen und die Pause fest. Die App spielt die
vorhandenen Gruppen mit ihren Originalzeiten ab, ohne Rückmeldung, mit automatischer Abgabe und Auswertung
am Ende. Gruppen ohne Aufgabenbestand (`fehlt`) werden angezeigt und übersprungen, bis ihr Modul existiert.

## Architektur

Die App ist rein statisch: eine HTML-Datei plus vorab erzeugte PDFs. Aufgabenwahl, Lernkartei, Auswertung
und Speicherung laufen im Browser. Der Server liefert nur Dateien aus. Der optionale Sync-Server speichert
und liefert je Profil eine JSON-Datei und rechnet nichts.

## Bauen

    make            # prüft die Inhalte, baut App und PDFs

Voraussetzungen: Python 3 mit Playwright, Node 20+, Google Chrome (für den PDF-Druck).

## Aufbau

    content/kurse/<id>/kurs.json      Titel, Fächer (Name, Icon, Farbe), Prüfungsformate, Module, Quellen
    content/kurse/<id>/katalog.tsv    Themen: Schlüssel, Fach, Oberthema, Thema
    content/kurse/<id>/modulN/*.txt   Aufgaben
    content/kurse/<id>/lernen/*.txt   Lerneinheiten
    content/kurse/<id>/videos.tsv     Schlüssel, YouTube-ID, Titel
    scripts/build_content.py          prüft alle Kurse, schreibt app/src/data.json
    scripts/build_pdf.py              PDFs eines Kurses
    app/                              React-App (Vite, Ausgabe als einzelne HTML-Datei)
    server/                           optionaler Sync-Server (Node)

### Einen Kurs hinzufügen

Ordner `content/kurse/<id>/` mit den Dateien oben anlegen und `make` ausführen. Die App zeigt den Kurs
in der Kursübersicht; Navigation, Lernkartei, Übungsformen und Fortschritt gelten je Kurs.

### Aufgabenformat

    #BZ4                       Katalogschlüssel
    Q Fragetext
    A Option                   fünf Optionen, die richtige mit Stern (z. B. `C* ...`)
    L Lösungsweg
    K 80*10*15/20 ~ 600        optional: Rechenkontrolle, wird beim Bauen nachgerechnet
    a Warum A falsch ist       je falscher Option eine Erklärung

### Format der Lektionen

    #BZ4
    Z Lernziel                     optional, mehrfach
    E Einstiegstext                optional
    = Abschnittsüberschrift        optional; ohne Abschnitt landen die Stichpunkte unter „Das Wichtigste“
    - Stichpunkt                   mindestens drei je Lektion
    B datei | Bildunterschrift | Bildnachweis   Abbildung aus bilder/ (SVG, PNG, JPG), erscheint nach dem
                                   laufenden Abschnitt; der Nachweis (Urheber, Lizenz, Quelle) ist bei
                                   fremden Bildern Pflicht, ohne Angabe steht „Eigene Darstellung“
    T Begriff | Erklärung          Glossar
    > Beispiel: ...                optional
    ! Merke: ...
    ? Falle: ...
    F Frage | Antwort              Selbsttest

Die App zeigt daraus die Lektion; der Build erzeugt dieselbe Lektion als Lernzettel-PDF
(`dist/app/lernzettel/<kurs>/<Schlüssel>.pdf`) sowie Sammlungen je Fach und Abschnitt. Abbildungen sind
eigene SVG-Schemata; `scripts/bilder_tmsnat.py` zeichnet sie. Videos stehen in `videos.tsv`.

Das Prüfskript bricht ab bei: nicht genau fünf Optionen, nicht genau einer richtigen Antwort, doppelten
Optionen, fehlender Distraktor-Erklärung, abweichender Rechenkontrolle, unbekanntem Schlüssel, Thema ohne
Aufgabe oder ohne Lerneinheit.

## Profile und Anmeldung (OIDC)

Ohne Konfiguration läuft die App im Gastmodus; der Fortschritt liegt im `localStorage`, getrennt nach
Profil und Kurs, und lässt sich unter „Mehr“ als Datei sichern.

Für persönliche Profile `config.example.json` als `config.json` neben die `index.html` legen:

    { "oidc": { "authority": "https://id.example.org/...", "clientId": "lernwerk", "scope": "openid profile email" },
      "syncUrl": "https://lernen.example.org/api" }

- Beim Anbieter einen **öffentlichen Client** mit Authorization Code und PKCE anlegen; Redirect-URI ist die
  Adresse der App (Ursprung plus Pfad der `index.html`).
- Das Profil ist der Claim `sub`. Beim ersten Anmelden wird der Gast-Stand übernommen.
- `syncUrl` ist optional. Ist es gesetzt, gleicht die App den Stand mit `server/sync-server.mjs` ab
  (`GET`/`PUT /progress/<kurs>` mit Bearer-Token; der neuere Stand gewinnt).

      cd server && npm install
      OIDC_ISSUER=https://id.example.org/... CORS_ORIGIN=https://lernen.example.org node sync-server.mjs

Der Sync-Server prüft JWT-Tokens lokal über die Schlüssel des Anbieters und opake Tokens über dessen
UserInfo-Endpunkt.

### Authelia

Client in der Authelia-Konfiguration (Beispiel, Adressen anpassen):

    identity_providers:
      oidc:
        cors:
          endpoints: ['authorization', 'token', 'revocation', 'introspection', 'userinfo']
          allowed_origins: ['https://lernen.example.org']
        clients:
          - client_id: 'lernwerk'
            client_name: 'Lernwerk'
            public: true
            authorization_policy: 'one_factor'
            require_pkce: true
            pkce_challenge_method: 'S256'
            redirect_uris: ['https://lernen.example.org/']
            scopes: ['openid', 'profile', 'email']
            response_types: ['code']
            grant_types: ['authorization_code']
            token_endpoint_auth_method: 'none'

`config.json` der App: `"authority": "https://auth.example.org"`, `"clientId": "lernwerk"`.

- Die App ruft Token- und UserInfo-Endpunkt aus dem Browser auf, deshalb braucht Authelia den CORS-Eintrag
  für die Adresse der App. Der `cors`-Block ist aus dem Gedächtnis notiert; bitte gegen die Doku der
  eingesetzten Authelia-Version prüfen.
- Authelia stellt Access-Tokens standardmäßig opak aus. Der Sync-Server kommt damit zurecht (UserInfo).
  Wer JWT-Tokens möchte, setzt am Client `access_token_signed_response_alg: 'RS256'`.
- Ohne den Scope `offline_access` gibt es kein Refresh-Token; nach Ablauf des Tokens meldet man sich neu an.
  Der lokale Fortschritt bleibt dabei erhalten.

### Teststand

Getestet: Weiterleitung zum Anbieter mit PKCE (gegen einen nachgebauten Discovery-Endpunkt) und der
Sync-Server mit selbst signierten JWTs sowie mit einem nachgebauten UserInfo-Endpunkt. Der vollständige
Login gegen Authelia ist noch nicht getestet.

## Lernprinzipien der App

- Erst lernen, dann abrufen: Lerneinheit in Stichpunkten, danach Mini-Check.
- Abrufen statt Wiederlesen, in vier Formen: Multiple Choice, freies Abrufen, Wahr/Falsch-Blitz, Prüfung.
- Verteiltes Wiederholen: Lernkartei mit fünf Fächern (Abstände 0, 1, 3, 7, 21 Tage).
- Vermischtes Üben: Sitzungen wechseln reihum zwischen den Fächern.
- Selbsteinschätzung „sicher / unsicher / geraten“; sicher und trotzdem falsch wird eigens ausgewiesen.
- Tagesziel und Serie halten die Einheiten klein und regelmäßig. Maskottchen Mito lässt sich abschalten.

## Rechtliches

Alle Aufgaben und Lerneinheiten sind neu geschrieben. Es sind keine offiziellen Testaufgaben und keine
Altfragen enthalten; diese sind in der App unter „Quellen“ verlinkt. Videos werden von YouTube eingebettet
und erst nach einem Klick geladen.
