# Domain: Usability

> Heuristische Evaluation, Conversion-Optimierung, Formulardesign, Fehlerbehandlung und Benutzerfreundlichkeit als messbares Qualitätskriterium.

## Prinzipien

1. **Don't Make Me Think**: Jede Interaktion muss ohne kognitive Anstrengung funktionieren. Nutzer lesen nicht, sie ueberfliegen. Nutzer waehlen nicht optimal, sie nehmen den erstbesten Weg.
2. **Effektivitaet vor Effizienz vor Zufriedenheit**: Diese drei ISO-9241-Kriterien bauen aufeinander auf. Zuerst muss die Aufgabe ueberhaupt loesbar sein, dann mit minimalem Aufwand, dann mit Freude.
3. **Konventionen schlagen Kreativitaet**: Nutzer haben erlernte Muster (Logo links oben = Startseite, Suche rechts oben, Warenkorb-Icon). Breche diese Konventionen nur mit nachweisbarem Grund.
4. **Aesthetic-Usability-Effekt**: Aesthetisch ansprechende Interfaces werden als benutzerfreundlicher wahrgenommen. Schoenheit ist kein Luxus, sondern ein Usability-Faktor.
5. **Fehlertoleranz als Pflicht**: Nutzer machen Fehler. Jede Interaktion muss fehlertolerant sein und klare Rueckmeldungen geben.
6. **Messbarkeit**: Usability ist kein Bauchgefuehl. Sie wird gemessen durch Aufgabenerfuellung, Fehlerrate, Bearbeitungszeit und Zufriedenheitswerte.

## Regeln

### DO: Konsistenz durchsetzen
- VERWENDE einheitliche Schriften, Farben, Designelemente und Schreibweisen auf allen Seiten.
- STELLE SICHER, dass gleichartige Seitentypen identische Layouts haben.
- NUTZE ein einheitliches Interaktionsmodell (gleiche Button-Styles, gleiche Hover-Effekte, gleiche Formularlogik).
- **Rationale**: Konsistenz reduziert kognitive Last und erfuellt Nutzererwartungen.

### DO: Above the Fold optimieren
- PLATZIERE die wichtigste Botschaft, den primaeren CTA und eine klare Headline im sichtbaren Bereich ohne Scrollen.
- VERMEIDE "Herzlich Willkommen" als erste Headline. Nutze stattdessen nutzenorientierte Aussagen.
- **Rationale**: Der erste Eindruck entscheidet in Sekundenbruchteilen ueber Bleiben oder Abspringen.

### DO: Formulare minimal halten
- FRAGE nur Pflichtfelder ab. Jedes zusaetzliche Feld senkt die Conversion-Rate.
- KENNZEICHNE Pflichtfelder eindeutig.
- VERWENDE klare Feldbezeichnungen, keine Platzhalter als einzige Labels.
- GEBE eindeutige Fehlerhinweise direkt am betroffenen Feld.
- SPEICHERE korrekt ausgefuellte Felder bei Fehlern.
- **Rationale**: Formulare sind Conversion-Tore. Jede Huerde kostet Abschluesse.

### DO: Fehlerzustaende gestalten
- ERSTELLE individuelle 404-Seiten mit Weiterfuehrung zu nuetzlichen Inhalten.
- GEBE eindeutige Rueckmeldungen auf jede Nutzeraktion (Erfolg, Fehler, Ladevorgang).
- VERHINDERE automatisches Abspielen von Videos oder Audio.
- ZEIGE keine leeren Zustaende ohne Handlungsanweisung.
- **Rationale**: Fehler sind unvermeidlich, aber Frustration durch schlechte Fehlerbehandlung nicht.

### DO: Content scannbar machen
- STRUKTURIERE Texte mit Zwischenueberschriften, Listen, Tabellen und visuellen Ankerpunkten.
- BEGRENZE Zeilenlaengen auf 8-10 Woerter pro Zeile.
- VERWENDE linksbuendigen Text (kein Blocksatz im Web).
- SETZE Fliesstext-Schriftgroesse auf mindestens 18px.
- NUTZE Textauszeichnungen (Fettung, Farbe, Groesse) fuer visuelle Hierarchie.
- **Rationale**: Lesen am Monitor ist 25% langsamer als auf Papier. Nutzer scannen, bevor sie lesen.

### DON'T: Unnoetige Komplexitaet einfuehren
- VERMEIDE unnoetige Animationen, Frames und Pop-Ups.
- VERMEIDE Unterstreichungen ausser fuer Links.
- VERMEIDE generische Stockfotos, die keine Information transportieren.
- VERMEIDE versteckte oder unerwartete Navigation.
- **Rationale**: Jedes Element, das nicht zur Aufgabenerfuellung beitraegt, ist Rauschen.

### DON'T: Ladezeiten ignorieren
- HALTE Ladezeiten unter 3 Sekunden. Jede zusaetzliche Sekunde erhoet die Absprungrate.
- VERWENDE sprechende URLs.
- OPTIMIERE Bilder und Medien fuer schnelle Auslieferung.
- **Rationale**: Performance ist die erste Usability-Huerde. Langsame Seiten werden nicht benutzt.

## Patterns

### Pattern: Heuristische Evaluation (nach Nielsen)
**Wann**: Bei jeder Design-Review oder Qualitaetssicherung.
**Was**: Pruefe systematisch gegen die 10 Usability-Heuristiken:
1. Sichtbarkeit des Systemstatus
2. Uebereinstimmung zwischen System und realer Welt
3. Nutzerkontrolle und Freiheit
4. Konsistenz und Standards
5. Fehlervermeidung
6. Wiedererkennung statt Erinnerung
7. Flexibilitaet und Effizienz
8. Aesthetisches und minimalistisches Design
9. Fehlerbehebung unterstuetzen
10. Hilfe und Dokumentation

### Pattern: Progressive Disclosure
**Wann**: Bei komplexen Inhalten oder vielen Optionen.
**Was**: Zeige zuerst nur das Wesentliche. Biete "Mehr erfahren"-Optionen fuer Details. Reduziere die initiale kognitive Last.
**Beispiel**: FAQ-Akkordeons, ausklappbare Produktdetails, mehrstufige Formulare.

### Pattern: Confirmation-Dialog
**Wann**: Bei destruktiven oder unwiderruflichen Aktionen.
**Was**: Fordere explizite Bestaetigung vor Loeschen, Kuendigen, Absenden. Zeige klar, was passieren wird. Biete immer eine Abbruch-Option.

### Pattern: Inline-Validierung
**Wann**: Bei Formularen mit mehr als 3 Feldern.
**Was**: Validiere Eingaben sofort beim Verlassen des Feldes. Zeige Erfolg (gruener Haken) und Fehler (roter Hinweis mit Korrekturvorschlag) direkt am Feld.

### Pattern: Breadcrumb-Orientierung
**Wann**: Bei Websites mit mehr als 2 Hierarchieebenen.
**Was**: Zeige den aktuellen Pfad relativ zur Gesamtstruktur. Die aktuelle Seite ist das letzte Element und kein Link. Beginne mit der Startseite.

### Pattern: Social Proof zur Conversion
**Wann**: Auf Landing Pages, Produktseiten und Kontaktseiten.
**Was**: Platziere Testimonials, Bewertungen, Kundenzahlen oder Logos nahe am CTA. Nutze echte, verifizierbare Aussagen.

## Anti-Patterns

### Anti-Pattern: Mystery Meat Navigation
**Problem**: Navigation ohne erkennbare Links oder mit kryptischen Icons ohne Labels.
**Warum schlecht**: Nutzer muessen raten, wohin ein Klick fuehrt. Erhoehte Absprungrate.
**Loesung**: Klare, beschreibende Linkbezeichnungen. Icons immer mit Textlabel kombinieren.

### Anti-Pattern: Formular-Overkill
**Problem**: Zu viele Felder, unnoetige Pflichtangaben, mehrseitige Formulare ohne Fortschrittsanzeige.
**Warum schlecht**: Jedes zusaetzliche Feld senkt die Abschlussrate um ca. 5-10%.
**Loesung**: Nur notwendige Felder. Bei mehrstufigen Formularen: Fortschrittsbalken anzeigen.

### Anti-Pattern: Auto-Play Media
**Problem**: Videos oder Audio starten automatisch beim Seitenbesuch.
**Warum schlecht**: Stoert Nutzer in oeffentlichen Raeumen, verbraucht Datenvolumen, ist respektlos.
**Loesung**: Medien immer im pausierten Zustand laden. Play-Button prominent anzeigen.

### Anti-Pattern: Falsche Affordanz
**Problem**: Elemente sehen klickbar aus, sind es aber nicht (oder umgekehrt).
**Warum schlecht**: Untergrabenes Nutzervertrauen, erhoehte Frustration.
**Loesung**: Buttons sehen aus wie Buttons, Links wie Links. Keine dekorativen Elemente mit Interaktions-Styling.

### Anti-Pattern: Endlose Scrollseiten ohne Orientierung
**Problem**: Sehr lange Seiten ohne Sprungmarken, Inhaltsverzeichnis oder Zurueck-nach-oben-Button.
**Warum schlecht**: Nutzer verlieren die Orientierung und koennen Inhalte nicht wiederfinden.
**Loesung**: Inhaltsverzeichnis am Seitenanfang, sticky Navigation, Zurueck-nach-oben-Button ab definierter Scrolltiefe.

## Checkliste

### Technik
- [ ] Ladezeit unter 3 Sekunden (gemessen mit Lighthouse)
- [ ] Sprechende URLs ohne kryptische Parameter
- [ ] Keine unnoetige Animationen oder Pop-Ups
- [ ] Individuelle 404-Seite mit Weiterfuehrung
- [ ] Eindeutige Rueckmeldungen auf alle Nutzeraktionen
- [ ] Responsives Design auf allen Breakpoints getestet
- [ ] Keine Auto-Play-Medien

### Content & Design
- [ ] Gebraeuchliche, eindeutige Bezeichnungen fuer Menuepunkte und Buttons
- [ ] Schriftgroesse mindestens 18px fuer Fliesstext
- [ ] Ausreichender Kontrast (mindestens 4.5:1 fuer normalen Text)
- [ ] Einheitliches Design (Farben, Schriften, Stile) auf allen Seiten
- [ ] Texte in scannbare Abschnitte mit Zwischenueberschriften gegliedert
- [ ] Bilder mit Informationswert, keine Dekoration ohne Zweck

### Navigation & Struktur
- [ ] Funktionierendes, intuitives Hauptmenue
- [ ] Breadcrumb bei mehr als 2 Ebenen
- [ ] Links einheitlich gekennzeichnet
- [ ] Suchfunktion ab ca. 100 Unterseiten
- [ ] Logo mit Startseiten-Verlinkung
- [ ] Alle Links erreichbar und funktional

### Formulare
- [ ] Nur notwendige Felder vorhanden
- [ ] Pflichtfelder eindeutig gekennzeichnet
- [ ] Klare Feldbezeichnungen (nicht nur Platzhalter)
- [ ] Inline-Fehlerhinweise direkt am Feld
- [ ] Korrekte Eingaben bleiben bei Fehler erhalten
- [ ] Erfolgsbestaetigung nach Absenden

### Testing
- [ ] Heuristische Evaluation gegen Nielsen-Heuristiken durchgefuehrt
- [ ] Test auf verschiedenen Endgeraeten und Browsern
- [ ] A/B-Test fuer wichtige Conversion-Elemente geplant
- [ ] Heatmap-Analyse fuer Hauptseiten eingerichtet

## Querverweise

- [02-ux-design.md](02-ux-design.md) -- UX-Design als uebergeordnete Disziplin, die Usability einschliesst
- [05-accessibility.md](05-accessibility.md) -- Barrierefreiheit als Teilaspekt der Usability
- [07-responsive-design.md](07-responsive-design.md) -- Responsive Design als technische Voraussetzung fuer geraeteuebergreifende Usability
- [08-navigation.md](08-navigation.md) -- Navigation als zentrales Usability-Element
- [03-typography.md](03-typography.md) -- Typografie-Regeln fuer Lesbarkeit und Content-Usability

## Quellen

- webdesign-journal.de: "Usability -- So gestaltest du eine benutzerfreundliche Website" (Hauptquelle fuer Kriterien, Checklisten, Best Practices)
- webdesign-journal.de: "Usability- & UX-Methoden" (UX-Prozess, Testmethoden, heuristische Evaluation)
- DIN EN ISO 9241 (referenziert in WDJ-Artikeln: Effektivitaet, Effizienz, Zufriedenheit)
- Steve Krug: "Don't Make Me Think" (referenziert als Usability-Grundlagenwerk)
