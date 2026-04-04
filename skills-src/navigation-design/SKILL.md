---
name: navigation-design
description: Menuemuster, Breadcrumbs, Suchfunktion, Informationsarchitektur und Nutzerfluss. Navigation als Rueckgrat jeder Website mit barrierefreier Umsetzung.
---

# Navigation Design

> Die Navigation ist das Inhaltsverzeichnis der Website. Sie zeigt dem Nutzer jederzeit, wo er ist, wohin er kann und wie er zurueckkommt.

## Anwendungsbereich

Verwende diesen Skill wenn du:
- Eine Navigationsstruktur entwirfst oder ueberpruefst
- Menuemuster fuer einen bestimmten Website-Typ auswaehlst
- Breadcrumbs, Metanavigation oder Footer-Navigation gestaltest
- Eine Suchfunktion integrierst
- Die Informationsarchitektur in Navigation uebersetzt
- Barrierefreie Navigation sicherstellen musst

## Prinzipien

### 1. Navigation ist Orientierung
Die Navigation zeigt dem Nutzer jederzeit, wo er ist, wohin er kann und wie er zurueckkommt. Sie ist das Inhaltsverzeichnis der Website.

### 2. Informationsarchitektur vor Navigation
Erst die Inhalte strukturieren, dann die Navigation daraus ableiten. Nie umgekehrt.

### 3. Verstaendlichkeit vor Kreativitaet
Bei der Benennung von Navigationspunkten geht Klarheit vor Originalitaet. Nutzer muessen vorhersagen koennen, was hinter einem Link liegt.

### 4. Sichtbarkeit auf grossen Screens
Auf Desktop die Navigation niemals verstecken. Das Hamburger-Menue ist ein Mobile-Pattern, kein Universal-Pattern.

### 5. 3-Klick-Regel als Richtlinie
Nutzer sollten jede wichtige Information in maximal 3 Klicks erreichen. Nicht als Dogma, aber als Gestaltungsmassstab.

## Regeln

### DO: Hauptnavigation klar strukturieren
- BESCHRAENKE die Hauptnavigation auf 5-7 Punkte.
- PLATZIERE die wichtigsten Links am Anfang und Ende (Serial Position Effect).
- BEGINNE mit dem Kernangebot, ende mit dem primaeren CTA ("Kontakt", "Demo buchen").
- VERWENDE eine horizontale Hauptnavigation im Header als Standard.

### DO: Beschreibende Menuepunkte verwenden
- BENENNE Menuepunkte praezise (z.B. "WordPress Tutorials" statt "Tutorials").
- VERWENDE die Sprache der Zielgruppe, nicht interne Fachbegriffe.
- INTEGRIERE relevante Keywords fuer SEO.

### DO: Mehrere Navigationswege anbieten
- KOMBINIERE Hauptnavigation, Metanavigation, Footer-Navigation und Breadcrumbs.
- BIETE eine Suchfunktion an ab ca. 100 Unterseiten.
- NUTZE seiteninterne Verlinkungen im Inhaltsbereich.
- SETZE einen "Zurueck-nach-oben"-Button bei langen Seiten.

### DO: Metanavigation einsetzen
- PLATZIERE die Metanavigation oben rechts im Header.
- INKLUDIERE: Suchfunktion, Sprachauswahl, Login, Kontakt, Impressum.
- HALTE die Metanavigation auf allen Seiten identisch.

### DO: Footer als Zusatznavigation nutzen
- WIEDERHOLE die wichtigsten Links im Footer.
- ERGAENZE mit Sekundaerlinks (AGB, Datenschutz, Sitemap, Social Media).
- GRUPPIERE Footer-Links thematisch mit klaren Ueberschriften.

### DO: Breadcrumbs richtig einsetzen
- SETZE Breadcrumbs bei mehr als 2 Hierarchieebenen ein.
- BEGINNE mit Link zur Startseite.
- Die aktuelle Seite ist das letzte Element und kein Link.
- PLATZIERE Breadcrumbs direkt unter der globalen Navigation.

### DO: Barrierefreie Navigation umsetzen
- STELLE vollstaendige Keyboard-Bedienbarkeit sicher.
- IMPLEMENTIERE sichtbare Fokus-Indikatoren.
- VERWENDE logische Tab-Reihenfolge und Skip-Links.
- DIMENSIONIERE Touch-Targets auf mindestens 44x44px.
- HALTE Mindestkontrast 4.5:1 fuer Text, 3:1 fuer Icons.

### DON'T: Hamburger-Menu auf Desktop verwenden
- ZEIGE auf grossen Bildschirmen immer die vollstaendige Hauptnavigation.
- VERSTECKE keine Navigation hinter Icons, wenn genug Platz vorhanden ist.

### DON'T: Zu tiefe Hierarchien bauen
- VERMEIDE mehr als 3 Navigationsebenen.
- BEGRENZE Drop-Down-Menues auf 2-3 Ebenen.

### DON'T: Navigation kreativ verstecken
- VERMEIDE unkonventionelle Navigationspositionen.
- VERWENDE keine Icons ohne Textlabel fuer primaere Navigationspunkte.

## Patterns

### Navigationskonzept nach Website-Typ

| Website-Typ | Empfohlene Navigation |
|---|---|
| Corporate | Horizontale Hauptnav + Footer + Breadcrumbs |
| E-Commerce | Mega-Menu + Suche mit Filtern + Breadcrumbs |
| Blog | Hauptnav + Kategorie-/Tag-Navigation + Pagination |
| Portfolio | Minimalistisch, Filter nach Kategorie, dezent |
| Content-Portal | Mehrstufig + Tags + starke Suche + Breadcrumbs |
| One-Page | Scroll-Navigation + Nach-oben-Button |

### Mega-Menu
Fuer E-Commerce und grosse Content-Portale. Vollbreites Drop-Down mit Multi-Spalten-Layout, maximal 2-3 Ebenen. Visuelle Vorschauen fuer Kategorien, wichtigste Kategorien links (Eye-Tracking). Details siehe `references/navigation-patterns.md`.

### Sidebar-Navigation
Fuer Webanwendungen, Dashboards, Dokumentationen. Vertikale Navigation links, eingeklappt nur Icons, bei Hover/Klick vollstaendige Labels.

### Scroll-Navigation (One-Page)
Fuer Portfolio-Sites, Event-Landing-Pages. Navigationspunkte scrollen zum Abschnitt, aktiver Punkt hebt sich beim Scrollen hervor. "Nach oben"-Button ab definierter Scrolltiefe.

### Website-Suche
Ab ca. 100 Unterseiten. Suchfeld im Header, gut sichtbar. Autocomplete bei grossen Websites. Null-Ergebnis-Seite mit Alternativvorschlaegen.

## Anti-Patterns

### Generische Menuepunkt-Benennung
"Services", "Produkte", "Mehr" ohne Spezifizierung. Nutzer koennen nicht vorhersagen, was sie erwartet. **Loesung:** Praezise Labels: "Webdesign-Pakete", "WordPress Themes".

### Zu viele Menuepunkte
10+ Punkte in der Hauptnavigation. Ueberfordert Nutzer, verlangsamt Entscheidung. **Loesung:** Maximal 7 Punkte. Sekundaere Links in Metanavigation oder Footer.

### Nur-Icon-Navigation ohne Labels
Icons sind mehrdeutig. Nicht alle Nutzer kennen Icon-Konventionen. **Loesung:** Icons immer mit Textlabel kombinieren, mindestens als Tooltip.

### Drop-Down bei Hover auf Touch
Drop-Down-Menues funktionieren nicht auf Touch-Geraeten. **Loesung:** Hover-Menues mit Toggle-Option. Erster Tap oeffnet, zweiter navigiert.

### Defekte Zurueck-Funktion
Browser-Zurueck-Button funktioniert nicht korrekt (SPA-Routing-Fehler). **Loesung:** History-API korrekt implementieren.

## Checkliste

### Struktur
- [ ] Informationsarchitektur vor Navigation erarbeitet
- [ ] Maximal 5-7 Hauptnavigationspunkte
- [ ] Maximal 3 Hierarchieebenen
- [ ] Wichtigste Links am Anfang und Ende

### Benennung
- [ ] Menuepunkte beschreibend und in Zielgruppen-Sprache
- [ ] Keywords in Menuepunkte und URLs integriert
- [ ] Konsistente Benennung auf allen Seiten

### Elemente
- [ ] Logo mit Startseiten-Verlinkung (oben links)
- [ ] Sichtbare Hauptnavigation auf Desktop
- [ ] Hamburger-Icon nur auf Mobile
- [ ] Metanavigation vorhanden
- [ ] Footer-Navigation mit gruppierten Sekundaerlinks
- [ ] Breadcrumbs bei mehr als 2 Ebenen
- [ ] Suchfunktion bei mehr als 100 Unterseiten

### Visuelles Feedback
- [ ] Aktiver Menuepunkt visuell hervorgehoben
- [ ] Links als solche erkennbar
- [ ] Sichtbarer Fokus-Indikator fuer Keyboard-Navigation

### Barrierefreiheit
- [ ] Vollstaendige Keyboard-Bedienbarkeit
- [ ] Skip-Links vorhanden
- [ ] ARIA-Labels fuer Navigationsregionen
- [ ] Mindestkontrast 4.5:1 eingehalten
- [ ] Touch-Targets mindestens 44x44px

## Querverweise

- `usability` -- Navigation als zentrales Usability-Element
- `responsive-design` -- Responsive Navigation (Hamburger, Breakpoints)
- `accessibility` -- Barrierefreie Navigation (WCAG, Keyboard, ARIA)
- `ui-design` -- Visuelle Gestaltung der Navigationselemente
- `branding-identity` -- Navigation als Marken-Touchpoint
