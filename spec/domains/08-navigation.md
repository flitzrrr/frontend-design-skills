# Domain: Navigation

> Menuemuster, Breadcrumbs, Suchfunktion, Informationsarchitektur und Nutzerfluss als Rueckgrat jeder Website.

## Prinzipien

1. **Navigation ist Orientierung**: Die Navigation ist das Inhaltsverzeichnis der Website. Sie muss dem Nutzer jederzeit zeigen, wo er ist, wohin er kann und wie er zurueckkommt.
2. **Informationsarchitektur vor Navigation**: Erst die Inhalte strukturieren, dann die Navigation daraus ableiten. Nie umgekehrt.
3. **Verstaendlichkeit vor Kreativitaet**: Bei der Benennung von Navigationspunkten geht Klarheit vor Originalitaet. Nutzer muessen vorhersagen koennen, was hinter einem Link liegt.
4. **Sichtbarkeit auf grossen Screens**: Auf Desktop die Navigation niemals verstecken. Das Hamburger-Menue ist ein Mobile-Pattern, kein Universal-Pattern.
5. **3-Klick-Regel als Richtlinie**: Nutzer sollten jede wichtige Information in maximal 3 Klicks erreichen. Nicht als Dogma, aber als Gestaltungsmassstab.
6. **Die Navigation fuehrt zum Ziel**: Jede gute Navigation steigert die Conversion Rate, senkt die Absprungrate und verbessert das Suchmaschinen-Ranking.

## Regeln

### DO: Hauptnavigation klar strukturieren
- BESCHRAENKE die Hauptnavigation auf 5-7 Punkte.
- PLATZIERE die wichtigsten Links am Anfang und Ende der Navigationsliste (Serial Position Effect).
- BEGINNE mit dem Kernangebot ("Leistungen", "Produkte") und ende mit dem primaeren CTA ("Kontakt", "Demo buchen").
- VERWENDE eine horizontale Hauptnavigation im Header als Standard fuer Corporate Sites.
- **Rationale**: Nutzer scannen den Anfang und das Ende einer Liste intensiver als die Mitte.

### DO: Beschreibende Menuepunkte verwenden
- BENENNE Menuepunkte praezise und beschreibend statt generisch (z.B. "WordPress Tutorials" statt nur "Tutorials").
- VERWENDE die Sprache der Zielgruppe, nicht interne Fachbegriffe.
- ANALYSIERE Suchfeld-Eingaben, Support-Anfragen und Usability-Tests fuer die richtige Wortwahl.
- INTEGRIERE relevante Keywords in Menuepunkte und URLs fuer SEO.
- **Rationale**: Nutzer muessen vorhersagen koennen, wohin ein Link fuehrt, bevor sie klicken.

### DO: Mehrere Navigationswege anbieten
- KOMBINIERE Hauptnavigation, Metanavigation, Footer-Navigation und Breadcrumbs.
- BIETE eine Suchfunktion an ab ca. 100 Unterseiten (oft schon frueher sinnvoll).
- NUTZE seiteninterne Verlinkungen im Inhaltsbereich.
- SETZE einen "Zurueck-nach-oben"-Button bei langen Seiten.
- **Rationale**: Verschiedene Nutzer haben verschiedene Navigationsstrategien. Biete Alternativen.

### DO: Metanavigation einsetzen
- PLATZIERE die Metanavigation oben rechts im Header (dezenter als Hauptnavigation).
- INKLUDIERE: Suchfunktion, Sprachauswahl, Login, Kontakt, Impressum.
- HALTE die Metanavigation auf allen Seiten identisch.
- **Rationale**: Orientierungslinks muessen global und konstant verfuegbar sein.

### DO: Footer als Zusatznavigation nutzen
- WIEDERHOLE die wichtigsten Links im Footer.
- ERGAENZE mit Sekundaerlinks (AGB, Datenschutz, Sitemap, Social Media).
- GRUPPIERE Footer-Links thematisch mit klaren Ueberschriften.
- **Rationale**: Nutzer, die bis zum Footer scrollen, suchen gezielt weiter. Biete ihnen Wege an.

### DO: Barrierefreie Navigation umsetzen
- STELLE vollstaendige Keyboard-Bedienbarkeit sicher.
- IMPLEMENTIERE sichtbare Fokus-Indikatoren.
- VERWENDE eine logische Tab-Reihenfolge.
- BIETE Skip-Links fuer Screenreader ("Zum Inhalt springen").
- DIMENSIONIERE Touch-Targets auf mindestens 44x44px.
- HALTE Mindestkontrast: 4.5:1 fuer normalen Text, 3:1 fuer grosse Texte und Icons.
- STELLE Schriftgroesse fuer Menuepunkte auf mindestens 16px.
- **Rationale**: Navigation ist das meistgenutzte interaktive Element. Barrieren hier betreffen jeden Seitenbesuch.

### DO: Breadcrumbs richtig einsetzen
- SETZE Breadcrumbs bei Websites mit mehr als 2 Hierarchieebenen ein.
- BEGINNE mit einem Link zur Startseite.
- DIE aktuelle Seite ist das letzte Element und kein Link.
- ZEIGE die hierarchische Position, nicht den Sitzungsverlauf.
- PLATZIERE Breadcrumbs direkt unter der globalen Navigation.
- **Rationale**: Breadcrumbs brauchen wenig Platz, sind allgemein bekannt und helfen bei tiefen Strukturen enorm.

### DON'T: Hamburger-Menu auf Desktop verwenden
- ZEIGE auf grossen Bildschirmen immer die vollstaendige Hauptnavigation.
- VERSTECKE keine Navigation hinter Icons, wenn genug Platz vorhanden ist.
- **Rationale**: Versteckte Navigation senkt die Nutzung messbar. Sichtbare Links werden oefter geklickt.

### DON'T: Zu tiefe Hierarchien bauen
- VERMEIDE mehr als 3 Navigationsebenen.
- BEGRENZE Drop-Down-Menues auf 2-3 Ebenen.
- **Rationale**: Tiefe Hierarchien erfordern viele Klicks und erschweren die Orientierung.

### DON'T: Navigation kreativ verstecken
- VERMEIDE unkonventionelle Navigationspositionen (z.B. unten rechts, mitten im Content).
- VERWENDE keine Icons ohne Textlabel fuer primaere Navigationspunkte.
- **Rationale**: Nutzer suchen Navigation dort, wo sie sie erwarten: oben, links oder als Hamburger auf Mobile.

## Patterns

### Pattern: Horizontale Hauptnavigation
**Wann**: Standard fuer Corporate Sites, Portfolio-Sites, Blogs.
**Was**: Navigation im Header, horizontal angeordnet. Logo links, Menuepunkte mittig oder rechts, CTA-Button als letztes Element rechts. Aktiver Menuepunkt visuell hervorgehoben.

### Pattern: Mega-Menu
**Wann**: Bei E-Commerce und grossen Content-Portalen mit vielen Kategorien.
**Was**: Vollbreites Drop-Down mit Multi-Spalten-Layout. Maximal 2-3 Hierarchieebenen. Visuelle Vorschauen (Bilder) fuer Kategorien. Wichtigste Kategorien links platzieren (Eye-Tracking). Whitespace fuer Scannbarkeit. Lazy-Loading fuer Bilder im Menu.

### Pattern: Sidebar-Navigation
**Wann**: Bei komplexen Webanwendungen, Dashboards, Dokumentationen.
**Was**: Vertikale Navigation links. Im eingeklappten Zustand nur Icons, bei Hover oder Klick vollstaendige Labels. Kontextsensitive Menuepunkte je nach Seitenbereich.

### Pattern: Scroll-Navigation (One-Page)
**Wann**: Portfolio-Sites, Event-Landing-Pages, Produkt-Microsites, SaaS-Praesentationen.
**Was**: Navigationspunkte scrollen zum jeweiligen Seitenabschnitt statt zu separaten Seiten. Aktiver Punkt hebt sich beim Scrollen automatisch hervor. Ergaenze "Nach oben"-Button ab definierter Scrolltiefe. Auf Mobile: kompaktes Hamburger-Menu.

### Pattern: Hybridnavigation
**Wann**: Bei komplexen Websites mit verschiedenen Nutzergruppen.
**Was**: Sichtbare Hauptlinks in der Menuleiste plus zusaetzlicher Menu-Button fuer vollstaendige Linkliste. Footer mit eigener, ergaenzender Navigation fuer Sekundaerlinks.

### Pattern: Website-Suche
**Wann**: Ab ca. 100 Unterseiten (oft schon frueher sinnvoll).
**Was**: Suchfeld im Header, gut sichtbar. Ergebnisse muessen relevant und sinnvoll sortiert sein. Autocomplete und Suchvorschlaege bei grossen Websites. Null-Ergebnis-Seite mit Alternativvorschlaegen.

### Pattern: Navigationskonzept nach Website-Typ

| Website-Typ | Empfohlene Navigation |
|---|---|
| Corporate | Horizontale Hauptnav + Footer + Breadcrumbs |
| E-Commerce | Mega-Menu + Suche mit Filtern + Breadcrumbs |
| Blog | Hauptnav + Kategorie-/Tag-Navigation + Pagination |
| Portfolio | Minimalistisch, Filter nach Kategorie, dezent |
| Content-Portal | Mehrstufig + Tags + starke Suche + Breadcrumbs |
| One-Page | Scroll-Navigation + Nach-oben-Button |

## Anti-Patterns

### Anti-Pattern: Generische Menuepunkt-Benennung
**Problem**: "Services", "Produkte", "Mehr" als Menuepunkte ohne Spezifizierung.
**Warum schlecht**: Nutzer koennen nicht vorhersagen, was sie hinter dem Klick erwartet.
**Loesung**: Praezise Labels: "Webdesign-Pakete", "WordPress Themes", "Preise & Beratung".

### Anti-Pattern: Zu viele Menuepunkte auf einer Ebene
**Problem**: 10+ Menuepunkte in der Hauptnavigation.
**Warum schlecht**: Ueberfordert Nutzer, verlangsamt Entscheidung, sieht unprofessionell aus.
**Loesung**: Maximal 7 Punkte. Sekundaere Links in Metanavigation oder Footer auslagern.

### Anti-Pattern: Nur-Icon-Navigation ohne Labels
**Problem**: Navigation besteht nur aus Icons ohne Textbeschriftung.
**Warum schlecht**: Icons sind mehrdeutig. Nicht alle Nutzer kennen alle Icon-Konventionen.
**Loesung**: Icons immer mit Textlabel kombinieren, mindestens als Tooltip.

### Anti-Pattern: Defekte Zurueck-Funktion
**Problem**: Browser-Zurueck-Button funktioniert nicht korrekt (z.B. durch SPA-Routing-Fehler).
**Warum schlecht**: Die Zurueck-Funktion ist die am haeufigsten genutzte Navigation im Web.
**Loesung**: History-API korrekt implementieren. Zurueck-Button muss auf jeder Seite funktionieren.

### Anti-Pattern: Drop-Down bei Hover auf Touch
**Problem**: Drop-Down-Menues oeffnen bei Mouse-Hover, funktionieren nicht auf Touch-Geraeten.
**Warum schlecht**: Touch-Geraete haben kein Hover. Nutzer koennen die Unterpunkte nicht erreichen.
**Loesung**: Hover-Menues mit Toggle-Option fuer Touch. Erster Tap oeffnet, zweiter Tap navigiert.

## Checkliste

### Struktur
- [ ] Informationsarchitektur vor Navigation erarbeitet
- [ ] Maximal 5-7 Hauptnavigationspunkte
- [ ] Maximal 3 Hierarchieebenen
- [ ] Wichtigste Links am Anfang und Ende der Navigation

### Benennung
- [ ] Menuepunkte beschreibend und in Zielgruppen-Sprache
- [ ] Keine internen Fachbegriffe
- [ ] Keywords in Menuepunkte und URLs integriert
- [ ] Konsistente Benennung auf allen Seiten

### Elemente
- [ ] Logo mit Startseiten-Verlinkung (oben links)
- [ ] Sichtbare Hauptnavigation auf Desktop
- [ ] Hamburger-Icon nur auf Mobile
- [ ] Metanavigation vorhanden (Suche, Sprache, Kontakt)
- [ ] Footer-Navigation mit gruppierten Sekundaerlinks
- [ ] Breadcrumbs bei mehr als 2 Ebenen
- [ ] Suchfunktion bei mehr als 100 Unterseiten

### Visuelles Feedback
- [ ] Aktiver Menuepunkt visuell hervorgehoben
- [ ] Besuchte Links gekennzeichnet
- [ ] Links als solche erkennbar (Farbe, Unterstreichung)
- [ ] Sichtbarer Fokus-Indikator fuer Keyboard-Navigation

### Responsive
- [ ] Navigation auf Mobile getestet und funktional
- [ ] Touch-Targets mindestens 44x44px
- [ ] Hover-Menues haben Touch-Alternative
- [ ] Navigation passt sich an Viewport-Breite an

### Barrierefreiheit
- [ ] Vollstaendige Keyboard-Bedienbarkeit
- [ ] Logische Tab-Reihenfolge
- [ ] Skip-Links vorhanden
- [ ] ARIA-Labels fuer Navigationsregionen
- [ ] Mindestkontrast 4.5:1 eingehalten

## Querverweise

- [06-usability.md](06-usability.md) -- Navigation als zentrales Usability-Element
- [07-responsive-design.md](07-responsive-design.md) -- Responsive Navigation (Hamburger, Breakpoints)
- [05-accessibility.md](05-accessibility.md) -- Barrierefreie Navigation (WCAG, Keyboard, ARIA)
- [01-ui-design.md](01-ui-design.md) -- Visuelle Gestaltung der Navigationselemente
- [10-branding.md](10-branding.md) -- Navigation als Marken-Touchpoint

## Quellen

- webdesign-journal.de: "Website-Navigation optimieren: So fuehrst du deine User intuitiv ans Ziel" (Hauptquelle fuer Patterns, Tipps, Website-Typ-Matrix)
- webdesign-journal.de: "Usability -- So gestaltest du eine benutzerfreundliche Website" (Informationsarchitektur, Breadcrumbs, Metanavigation, Navigationskonventionen)
- webdesign-journal.de: "Usability- & UX-Methoden" (Card Sorting, Informationsarchitektur-Methoden)
- WCAG 2.1 (referenziert in WDJ: Kontraste, Keyboard-Navigation, Touch-Targets)
