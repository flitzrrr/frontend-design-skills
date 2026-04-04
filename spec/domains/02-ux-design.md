# Domain: UX Design

> Nutzerforschung, Interaktionsmuster, Informationsarchitektur, UX-Methoden

## Prinzipien

### 1. Der Nutzer bestimmt das Design -- nicht der Designer
Jede Design-Entscheidung muss sich an realen Nutzerdaten orientieren. Annahmen ohne Validierung sind Spekulationen. User Research ist keine optionale Phase, sondern die Grundlage.

### 2. Erlebnisse statt Oberflaechen gestalten
UX Design geht ueber die visuelle Gestaltung hinaus. Es umfasst die gesamte Interaktion eines Nutzers mit einem Produkt -- von der ersten Wahrnehmung bis zur langfristigen Nutzung.

### 3. Einfachheit schlaegt Vollstaendigkeit
Eine Funktion, die jeder Nutzer versteht, ist wertvoller als zehn Funktionen, die niemand findet. Reduziere Komplexitaet auf das Minimum, das den Nutzerzweck erfuellt.

### 4. Emotionen sind messbare Erfolgsfaktoren
Positive Nutzererlebnisse erzeugen Vertrauen, Wiederkehr und Empfehlung. Negative Erlebnisse erzeugen Absprung und Reputationsschaden. UX ist kein Soft-Faktor -- es ist direkt geschaeftskritisch.

### 5. Iteration ueber Perfektion
Kein Design ist beim ersten Versuch optimal. Schnelle Prototypen, fruehes Testen und kontinuierliches Verbessern fuehren zu besseren Ergebnissen als lange Planungsphasen.

## Regeln

### Die 5 Ebenen der User Experience

- **DO**: Gestalte UX nach dem 5-Ebenen-Modell (Garrett): Strategie > Umfang > Struktur > Raster > Oberflaeche. Arbeite von unten nach oben -- nie die Oberflaeche gestalten, bevor Strategie und Struktur stehen.
- **DO**: Definiere auf Ebene 1 (Strategie) klar: Wer sind die Nutzer? Was sind ihre Ziele? Was sind die Geschaeftsziele?
- **DO**: Priorisiere auf Ebene 2 (Umfang) Funktionen und Inhalte nach Nutzerbedarf, nicht nach Stakeholder-Wuenschen.
- **DON'T**: Springe direkt zu Visual Design (Ebene 5), ohne die darunterliegenden Ebenen definiert zu haben.

### Nutzerforschung

- **DO**: Fuehre mindestens 5 Nutzerinterviews oder Usability-Tests durch, bevor du mit dem Design beginnst.
- **DO**: Erstelle datenbasierte Personas. Jede Persona braucht: Name, Demografie, Ziele, Schmerzpunkte, Kontext der Nutzung.
- **DO**: Nutze Empathy Maps als Schnellformat: Was denkt, fuehlt, sagt und tut der Nutzer?
- **DON'T**: Erstelle Personas auf Basis von Annahmen des Teams. Jede Persona muss durch mindestens 3 reale Datenpunkte gestuetzt sein.
- **DON'T**: Teste nur mit Kollegen oder Freunden. Teste mit der realen Zielgruppe.

### Informationsarchitektur (IA)

- **DO**: Strukturiere Inhalte nach dem mentalen Modell der Nutzer, nicht nach der Unternehmensstruktur.
- **DO**: Fuehre Card-Sorting durch, um die Inhaltsstruktur zu validieren.
- **DO**: Halte die Navigationstiefe flach: Maximal 3 Klicks bis zum Zielinhalt (3-Klick-Regel als Orientierung, nicht als Dogma).
- **DO**: Benenne Navigationspunkte in der Sprache der Nutzer, nicht im Fachjargon des Unternehmens.
- **DON'T**: Erstelle Mega-Menues mit mehr als 7 Hauptkategorien. Das ueberfordert das Arbeitsgedaechtnis (Miller's Law: 7 plus/minus 2).

### Interaktionsdesign

- **DO**: Gib sofortiges Feedback auf jede Nutzeraktion (Hover-States, Ladeanzeigen, Bestaetigungen). Maximale Wartezeit ohne Feedback: 400ms.
- **DO**: Gestalte Fehlerbehandlung hilfreich: Sage dem Nutzer WAS schiefging und WIE er es beheben kann.
- **DO**: Biete Undo-Moeglichkeiten fuer destruktive Aktionen (Loeschen, Senden). Mindestens 5 Sekunden Rueckgaengig-Fenster.
- **DO**: Reduziere die Anzahl der Entscheidungen pro Seite. Hick's Law: Die Entscheidungszeit steigt logarithmisch mit der Anzahl der Optionen.
- **DON'T**: Zeige Fehlermeldungen erst nach dem Absenden eines Formulars. Inline-Validierung in Echtzeit ist Standard.
- **DON'T**: Nutze Bestaetigungsdialoge fuer triviale Aktionen. Reserviere sie fuer irreversible oder kritische Handlungen.

### UX-Gesetze anwenden

- **DO**: Beachte Fitts' Gesetz -- interaktive Elemente muessen gross genug und nah genug am Erwartungsort sein. Mindestgroesse fuer Touch-Targets: 44x44px.
- **DO**: Beachte Jakob's Law -- Nutzer verbringen die meiste Zeit auf ANDEREN Websites. Halte dich an etablierte Konventionen.
- **DO**: Beachte die Doherty-Schwelle -- Systemantworten unter 400ms fueehlen sich sofortig an. Darueeber braucht es Ladeindikatoren.
- **DO**: Beachte das Postel-Gesetz -- sei grosszuegig bei dem, was du vom Nutzer akzeptierst, und streng bei dem, was du ausgibst.

### User Flows

- **DO**: Definiere fuer jede Seite einen primaeren User Flow (Happy Path) und mindestens 2 Alternativpfade (Edge Cases, Fehlerfaelle).
- **DO**: Dokumentiere User Flows als Flussdiagramme mit Entscheidungspunkten, Aktionen und Endpunkten.
- **DO**: Validiere User Flows mit realen Nutzern, bevor du Wireframes erstellst.
- **DON'T**: Designe Flows, die Nutzer in Sackgassen fuehren (Seiten ohne naechste Aktion oder Rueckweg).

## Patterns

### Progressive Disclosure
**Wann**: Komplexe Inhalte, lange Formulare, umfangreiche Einstellungen.
**Umsetzung**: Zeige nur das Wesentliche auf der ersten Ebene. Biete "Mehr erfahren"-Optionen fuer Details. Mehrstufige Formulare statt einem langen Formular.
**Vorteil**: Reduziert kognitive Uebberlastung und senkt die Einstiegshuerde.

### Onboarding-Flow
**Wann**: Neue Nutzer, komplexe Anwendungen, SaaS-Produkte.
**Umsetzung**: Maximal 3-5 Schritte. Fortschrittsanzeige sichtbar. Jeder Schritt hat eine klare Aktion. Ueberspringen-Option anbieten. Nach Abschluss: Direkter Zugang zum Kernwert des Produkts.

### Suchzentriertes Design
**Wann**: Content-lastige Websites, E-Commerce, Wissensdatenbanken.
**Umsetzung**: Prominente Suchleiste (kein verstecktes Lupen-Icon). Autocomplete mit Sofortergebnissen. Filteroptionen nach Kategorien. Null-Ergebnis-Seite mit alternativen Vorschlaegen.

### Feedback-Loop
**Wann**: Jede Nutzerinteraktion.
**Umsetzung**: Visuelles Feedback (Hover, Active-State), System-Feedback (Ladeanzeige), Ergebnis-Feedback (Erfolgsmeldung). Taktiles Feedback auf Mobile (Vibration bei kritischen Aktionen).

### Empty States
**Wann**: Leere Listen, neue Accounts, keine Suchergebnisse.
**Umsetzung**: Niemals leere Flaechen zeigen. Immer: Erklaerung + Handlungsaufforderung. "Du hast noch keine Projekte. Erstelle dein erstes Projekt." Mit passendem Illustration/Icon.

## Anti-Patterns

### Feature Creep
Immer mehr Funktionen hinzufuegen, ohne bestehende zu validieren. Ergebnis: Aufgeblaehtes, unuebersichtliches Produkt. **Loesung**: Jedes Feature muss einen validierten Nutzerbedarf adressieren. Wenn weniger als 20% der Nutzer eine Funktion nutzen, entfernen oder verstecken.

### Assumption-Driven Design
Design-Entscheidungen auf Basis von "Ich denke, der Nutzer will..." **Loesung**: Mindestens 3 Datenpunkte (Analytics, Interviews, Tests) fuer jede wesentliche Entscheidung.

### The Happy Path Only
Nur den Idealfall gestalten, Fehlerfaelle ignorieren. **Loesung**: Fuer jeden Flow mindestens 3 Fehlerfaelle definieren und gestalten (leere Daten, Netzwerkfehler, ungueltige Eingabe).

### Kognitiver Overload
Zu viele Optionen, zu viel Text, zu viele Interaktionsmoeglichkeiten pro Seite. **Loesung**: Miller's Law beachten (7 plus/minus 2 Chunks). Eine Seite = ein Hauptziel.

### Ignoring Context
Gleiche UX fuer alle Geraete und Kontexte. **Loesung**: Mobile Nutzer sind oft unterwegs, abgelenkt, mit einer Hand bedienend. Desktop-Nutzer haben mehr Aufmerksamkeit und Bildschirmflaeche. Gestalte kontextabhaengig.

## Checkliste

- [ ] Strategie-Ebene definiert: Nutzer-Ziele und Geschaeftsziele dokumentiert?
- [ ] Mindestens 3 datenbasierte Personas erstellt?
- [ ] User Flows als Flussdiagramme dokumentiert (Happy Path + Edge Cases)?
- [ ] Informationsarchitektur validiert (Card Sorting oder Tree Testing)?
- [ ] Navigationspunkte in Nutzersprache benannt (kein interner Jargon)?
- [ ] Navigationstiefe maximal 3 Ebenen?
- [ ] Sofortiges Feedback auf jede Nutzeraktion (unter 400ms)?
- [ ] Fehlerbehandlung hilfreich gestaltet (WAS + WIE beheben)?
- [ ] Undo-Moeglichkeit fuer destruktive Aktionen?
- [ ] Inline-Validierung bei Formularen?
- [ ] Empty States mit Erklaerung und Handlungsaufforderung?
- [ ] Touch-Targets mindestens 44x44px?
- [ ] Maximal 7 Hauptnavigationspunkte?
- [ ] Progressive Disclosure bei komplexen Inhalten angewendet?
- [ ] Kein Feature ohne validierten Nutzerbedarf?

## Querverweise

- [01-UI-Design](01-ui-design.md) -- Visuelle Umsetzung der UX-Konzepte
- [05-Barrierefreiheit](05-accessibility.md) -- Inklusives Design als UX-Grundpfeiler
- [06-Usability](06-usability.md) -- Testmethoden und Heuristiken
- [08-Navigation](08-navigation.md) -- IA-Umsetzung in Navigationsstrukturen
- [11-Customer-Journey](11-customer-journey.md) -- UX im Gesamtkontext der Nutzerreise
- [12-Designprozess](12-design-process.md) -- UX-Methoden im Projektablauf

## Quellen

- webdesign-journal.de: "User Experience Design -- Nutzererlebnisse gestalten" (Hauptquelle: 5-Ebenen-Modell, UX-Methoden, Erfolgsfaktoren)
- webdesign-journal.de: "Usability -- So gestaltest du eine benutzerfreundliche Website" (UX-Gesetze, Interaktionsdesign)
- webdesign-journal.de: Referenzierte UX-Gesetze (Fitts, Miller, Doherty, Postel, Jakob's Law)
- Awwwards: Preisgekroente UX-Konzepte (Interaktionsmuster, Progressive Disclosure, Onboarding-Flows)
- Dribbble: Trending SaaS/Dashboard-Designs (Empty States, Onboarding, Search-Patterns)
