---
name: usability
description: Heuristische Evaluation, Conversion-Optimierung, Formulardesign, Fehlerbehandlung und Benutzerfreundlichkeit als messbares Qualitaetskriterium nach ISO 9241 und Nielsen-Heuristiken.
---

# Usability

> Benutzerfreundlichkeit ist kein Bauchgefuehl, sondern ein messbares Qualitaetskriterium. Jede Interaktion muss ohne kognitive Anstrengung funktionieren.

## Anwendungsbereich

Verwende diesen Skill wenn du:
- Eine Website oder einzelne Seiten auf Benutzerfreundlichkeit pruefst
- Formulare gestaltest oder optimierst
- Fehlerzustaende und Rueckmeldungen designst
- Eine heuristische Evaluation nach Nielsen durchfuehrst
- Conversion-Raten durch bessere Usability steigern willst
- Content scannbar und lesbar aufbereiten musst

## Prinzipien

### 1. Don't Make Me Think
Jede Interaktion funktioniert ohne kognitive Anstrengung. Nutzer lesen nicht, sie ueberfliegen. Nutzer waehlen nicht optimal, sie nehmen den erstbesten Weg.

### 2. Effektivitaet vor Effizienz vor Zufriedenheit
Die drei ISO-9241-Kriterien bauen aufeinander auf. Zuerst muss die Aufgabe loesbar sein, dann mit minimalem Aufwand, dann mit Freude.

### 3. Konventionen schlagen Kreativitaet
Nutzer haben erlernte Muster (Logo links oben = Startseite, Suche rechts oben, Warenkorb-Icon). Breche diese nur mit nachweisbarem Grund.

### 4. Aesthetic-Usability-Effekt
Aesthetisch ansprechende Interfaces werden als benutzerfreundlicher wahrgenommen. Schoenheit ist kein Luxus, sondern ein Usability-Faktor.

### 5. Fehlertoleranz als Pflicht
Nutzer machen Fehler. Jede Interaktion muss fehlertolerant sein und klare Rueckmeldungen geben.

### 6. Messbarkeit
Usability wird gemessen durch Aufgabenerfuellung, Fehlerrate, Bearbeitungszeit und Zufriedenheitswerte.

## Regeln

### DO: Konsistenz durchsetzen
- VERWENDE einheitliche Schriften, Farben, Designelemente und Schreibweisen auf allen Seiten.
- STELLE SICHER, dass gleichartige Seitentypen identische Layouts haben.
- NUTZE ein einheitliches Interaktionsmodell (gleiche Button-Styles, gleiche Hover-Effekte, gleiche Formularlogik).

### DO: Above the Fold optimieren
- PLATZIERE die wichtigste Botschaft, den primaeren CTA und eine klare Headline im sichtbaren Bereich ohne Scrollen.
- VERMEIDE "Herzlich Willkommen" als erste Headline. Nutze stattdessen nutzenorientierte Aussagen.

### DO: Formulare minimal halten
- FRAGE nur Pflichtfelder ab. Jedes zusaetzliche Feld senkt die Conversion-Rate.
- KENNZEICHNE Pflichtfelder eindeutig.
- VERWENDE klare Feldbezeichnungen, keine Platzhalter als einzige Labels.
- GEBE Fehlerhinweise direkt am betroffenen Feld.
- SPEICHERE korrekt ausgefuellte Felder bei Fehlern.

### DO: Fehlerzustaende gestalten
- ERSTELLE individuelle 404-Seiten mit Weiterfuehrung.
- GEBE eindeutige Rueckmeldungen auf jede Nutzeraktion (Erfolg, Fehler, Ladevorgang).
- VERHINDERE automatisches Abspielen von Videos oder Audio.
- ZEIGE keine leeren Zustaende ohne Handlungsanweisung.

### DO: Content scannbar machen
- STRUKTURIERE Texte mit Zwischenueberschriften, Listen, Tabellen und visuellen Ankerpunkten.
- BEGRENZE Zeilenlaengen auf 8-10 Woerter pro Zeile.
- VERWENDE linksbuendigen Text (kein Blocksatz im Web).
- SETZE Fliesstext-Schriftgroesse auf mindestens 18px.

### DON'T: Unnoetige Komplexitaet einfuehren
- VERMEIDE unnoetige Animationen, Frames und Pop-Ups.
- VERMEIDE Unterstreichungen ausser fuer Links.
- VERMEIDE generische Stockfotos ohne Informationswert.
- VERMEIDE versteckte oder unerwartete Navigation.

### DON'T: Ladezeiten ignorieren
- HALTE Ladezeiten unter 3 Sekunden.
- VERWENDE sprechende URLs.
- OPTIMIERE Bilder und Medien fuer schnelle Auslieferung.

## Patterns

### Heuristische Evaluation (nach Nielsen)
Pruefe systematisch gegen die 10 Usability-Heuristiken: Sichtbarkeit des Systemstatus, Uebereinstimmung mit realer Welt, Nutzerkontrolle, Konsistenz, Fehlervermeidung, Wiedererkennung statt Erinnerung, Flexibilitaet, aesthetisches Design, Fehlerbehebung, Hilfe und Dokumentation. Details siehe `references/nielsen-heuristiken.md`.

### Progressive Disclosure
Bei komplexen Inhalten: Zeige zuerst nur das Wesentliche. Biete "Mehr erfahren"-Optionen fuer Details. Beispiele: FAQ-Akkordeons, ausklappbare Produktdetails, mehrstufige Formulare.

### Inline-Validierung
Bei Formularen mit mehr als 3 Feldern: Validiere Eingaben sofort beim Verlassen des Feldes. Zeige Erfolg (gruener Haken) und Fehler (roter Hinweis mit Korrekturvorschlag) direkt am Feld.

### Social Proof zur Conversion
Auf Landing Pages, Produktseiten und Kontaktseiten: Platziere Testimonials, Bewertungen, Kundenzahlen oder Logos nahe am CTA. Nutze echte, verifizierbare Aussagen.

## Anti-Patterns

### Mystery Meat Navigation
Navigation ohne erkennbare Links oder mit kryptischen Icons ohne Labels. Nutzer muessen raten, wohin ein Klick fuehrt. **Loesung:** Klare, beschreibende Linkbezeichnungen. Icons immer mit Textlabel kombinieren.

### Formular-Overkill
Zu viele Felder, unnoetige Pflichtangaben, mehrseitige Formulare ohne Fortschrittsanzeige. Jedes zusaetzliche Feld senkt die Abschlussrate um ca. 5-10%. **Loesung:** Nur notwendige Felder. Fortschrittsbalken bei mehrstufigen Formularen.

### Auto-Play Media
Videos oder Audio starten automatisch beim Seitenbesuch. **Loesung:** Medien immer im pausierten Zustand laden. Play-Button prominent anzeigen.

### Falsche Affordanz
Elemente sehen klickbar aus, sind es aber nicht (oder umgekehrt). **Loesung:** Buttons sehen aus wie Buttons, Links wie Links. Keine dekorativen Elemente mit Interaktions-Styling.

### Endlose Scrollseiten ohne Orientierung
Sehr lange Seiten ohne Sprungmarken oder Zurueck-nach-oben-Button. **Loesung:** Inhaltsverzeichnis, sticky Navigation, Zurueck-nach-oben-Button ab definierter Scrolltiefe.

## Checkliste

### Technik
- [ ] Ladezeit unter 3 Sekunden (Lighthouse)
- [ ] Sprechende URLs ohne kryptische Parameter
- [ ] Keine unnoetige Animationen oder Pop-Ups
- [ ] Individuelle 404-Seite mit Weiterfuehrung
- [ ] Eindeutige Rueckmeldungen auf alle Nutzeraktionen
- [ ] Responsives Design auf allen Breakpoints getestet

### Content und Design
- [ ] Schriftgroesse mindestens 18px fuer Fliesstext
- [ ] Ausreichender Kontrast (mindestens 4.5:1)
- [ ] Einheitliches Design auf allen Seiten
- [ ] Texte in scannbare Abschnitte gegliedert

### Navigation
- [ ] Funktionierendes, intuitives Hauptmenue
- [ ] Breadcrumb bei mehr als 2 Ebenen
- [ ] Links einheitlich gekennzeichnet
- [ ] Logo mit Startseiten-Verlinkung

### Formulare
- [ ] Nur notwendige Felder vorhanden
- [ ] Pflichtfelder eindeutig gekennzeichnet
- [ ] Inline-Fehlerhinweise direkt am Feld
- [ ] Korrekte Eingaben bleiben bei Fehler erhalten
- [ ] Erfolgsbestaetigung nach Absenden

### Testing
- [ ] Heuristische Evaluation gegen Nielsen-Heuristiken durchgefuehrt
- [ ] Test auf verschiedenen Endgeraeten und Browsern
- [ ] A/B-Test fuer wichtige Conversion-Elemente geplant

## Querverweise

- `ux-design` -- UX-Design als uebergeordnete Disziplin
- `accessibility` -- Barrierefreiheit als Teilaspekt der Usability
- `responsive-design` -- Technische Voraussetzung fuer geraeteuebergreifende Usability
- `navigation-design` -- Navigation als zentrales Usability-Element
- `web-typography` -- Typografie-Regeln fuer Lesbarkeit
- `landing-pages` -- Conversion-Optimierung auf Landingpages
