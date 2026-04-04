---
name: ux-design
description: Nutzerforschung, Interaktionsmuster, Informationsarchitektur und UX-Methoden. Definiert das 5-Ebenen-Modell, User Flows, UX-Gesetze und Validierungsmethoden fuer nutzerzentrierte digitale Produkte.
---

# UX Design

> Nutzererlebnisse systematisch gestalten -- von der Strategie bis zur validierten Interaktion.

## Anwendungsbereich

Verwende diesen Skill wenn: Du Nutzerforschung planst, Personas erstellst, Informationsarchitekturen definierst, User Flows dokumentierst, Interaktionsmuster gestaltest, oder bestehende Produkte auf UX-Qualitaet pruefst.

## Prinzipien

### 1. Der Nutzer bestimmt das Design -- nicht der Designer
Jede Design-Entscheidung basiert auf realen Nutzerdaten. Annahmen ohne Validierung sind Spekulationen.

### 2. Erlebnisse statt Oberflaechen gestalten
UX umfasst die gesamte Interaktion -- von der ersten Wahrnehmung bis zur langfristigen Nutzung.

### 3. Einfachheit schlaegt Vollstaendigkeit
Eine Funktion, die jeder versteht, ist wertvoller als zehn Funktionen, die niemand findet.

### 4. Emotionen sind messbare Erfolgsfaktoren
Positive Erlebnisse erzeugen Vertrauen und Wiederkehr. UX ist direkt geschaeftskritisch.

### 5. Iteration ueber Perfektion
Schnelle Prototypen, fruehes Testen, kontinuierliches Verbessern schlaegt lange Planungsphasen.

## Regeln

### Die 5 Ebenen der User Experience (Garrett-Modell)

- **DO**: Von unten nach oben arbeiten: Strategie > Umfang > Struktur > Raster > Oberflaeche.
- **DO**: Auf Ebene 1 (Strategie) definieren: Wer sind die Nutzer? Was sind ihre Ziele? Was sind die Geschaeftsziele?
- **DO**: Auf Ebene 2 (Umfang) Funktionen nach Nutzerbedarf priorisieren, nicht nach Stakeholder-Wuenschen.
- **DON'T**: Direkt zu Visual Design (Ebene 5) springen, ohne die darunterliegenden Ebenen zu definieren.

### Nutzerforschung

- **DO**: Mindestens 5 Nutzerinterviews oder Usability-Tests VOR dem Design durchfuehren.
- **DO**: Datenbasierte Personas erstellen: Name, Demografie, Ziele, Schmerzpunkte, Kontext.
- **DO**: Empathy Maps als Schnellformat nutzen: Was denkt, fuehlt, sagt und tut der Nutzer?
- **DON'T**: Personas auf Basis von Team-Annahmen erstellen. Mindestens 3 reale Datenpunkte pro Persona.
- **DON'T**: Nur mit Kollegen testen. Immer mit der realen Zielgruppe.

### Informationsarchitektur (IA)

- **DO**: Inhalte nach dem mentalen Modell der Nutzer strukturieren, nicht nach Unternehmensstruktur.
- **DO**: Card-Sorting zur Validierung der Inhaltsstruktur durchfuehren.
- **DO**: Navigationstiefe flach halten: max. 3 Klicks bis zum Zielinhalt.
- **DO**: Navigationspunkte in Nutzersprache benennen, nicht im Fachjargon.
- **DON'T**: Mega-Menues mit mehr als 7 Hauptkategorien (Miller's Law: 7 +/- 2).

### Interaktionsdesign

- **DO**: Sofortiges Feedback auf jede Aktion (max. 400ms ohne Feedback).
- **DO**: Fehlerbehandlung hilfreich: WAS schiefging und WIE beheben.
- **DO**: Undo-Moeglichkeit fuer destruktive Aktionen (min. 5 Sekunden Rueckgaengig-Fenster).
- **DO**: Entscheidungen pro Seite reduzieren (Hick's Law).
- **DON'T**: Fehlermeldungen erst nach Formular-Absenden. Inline-Validierung ist Standard.
- **DON'T**: Bestaetigungsdialoge fuer triviale Aktionen. Nur fuer irreversible Handlungen.

### UX-Gesetze

- **DO**: Fitts' Gesetz -- Touch-Targets mindestens 44x44px, nah am Erwartungsort.
- **DO**: Jakob's Law -- etablierte Konventionen einhalten (Nutzer kennen andere Websites).
- **DO**: Doherty-Schwelle -- Systemantworten unter 400ms fuehlen sich sofortig an.
- **DO**: Postel-Gesetz -- grosszuegig akzeptieren, streng ausgeben.

### User Flows

- **DO**: Primaeren Flow (Happy Path) + mindestens 2 Alternativpfade definieren.
- **DO**: Flows als Flussdiagramme mit Entscheidungspunkten dokumentieren.
- **DO**: Flows mit realen Nutzern validieren, bevor Wireframes erstellt werden.
- **DON'T**: Flows, die in Sackgassen fuehren (Seiten ohne naechste Aktion oder Rueckweg).

## Patterns

Detaillierte Pattern-Beschreibungen: siehe `references/patterns.md`

### Progressive Disclosure
Nur das Wesentliche auf der ersten Ebene. Details hinter "Mehr erfahren". Mehrstufige Formulare statt einem langen Formular.

### Onboarding-Flow
Max. 3-5 Schritte. Fortschrittsanzeige sichtbar. Ueberspringen-Option. Nach Abschluss: direkter Zugang zum Kernwert.

### Suchzentriertes Design
Prominente Suchleiste. Autocomplete mit Sofortergebnissen. Filteroptionen. Null-Ergebnis-Seite mit Alternativen.

### Feedback-Loop
Visuelles Feedback (Hover, Active), System-Feedback (Ladeanzeige), Ergebnis-Feedback (Erfolgsmeldung).

### Empty States
Niemals leere Flaechen. Immer: Erklaerung + Handlungsaufforderung + passendes Visual.

## Anti-Patterns

### Feature Creep
Immer mehr Funktionen ohne Validierung. **Loesung**: Jedes Feature braucht validierten Nutzerbedarf. Unter 20% Nutzung = entfernen oder verstecken.

### Assumption-Driven Design
"Ich denke, der Nutzer will..." **Loesung**: Mindestens 3 Datenpunkte pro wesentliche Entscheidung.

### The Happy Path Only
Nur den Idealfall gestalten. **Loesung**: Mindestens 3 Fehlerfaelle pro Flow definieren und gestalten.

### Kognitiver Overload
Zu viele Optionen pro Seite. **Loesung**: Miller's Law (7 +/- 2). Eine Seite = ein Hauptziel.

### Ignoring Context
Gleiche UX fuer alle Geraete. **Loesung**: Kontextabhaengig gestalten (Mobile: unterwegs, eine Hand; Desktop: mehr Aufmerksamkeit).

## Checkliste

- [ ] Strategie-Ebene definiert: Nutzer-Ziele und Geschaeftsziele dokumentiert?
- [ ] Mindestens 3 datenbasierte Personas erstellt?
- [ ] User Flows dokumentiert (Happy Path + Edge Cases)?
- [ ] Informationsarchitektur validiert (Card Sorting oder Tree Testing)?
- [ ] Navigationspunkte in Nutzersprache (kein interner Jargon)?
- [ ] Navigationstiefe max. 3 Ebenen?
- [ ] Sofortiges Feedback auf jede Aktion (unter 400ms)?
- [ ] Fehlerbehandlung hilfreich (WAS + WIE)?
- [ ] Undo fuer destruktive Aktionen?
- [ ] Inline-Validierung bei Formularen?
- [ ] Empty States mit Erklaerung und Handlungsaufforderung?
- [ ] Touch-Targets mindestens 44x44px?
- [ ] Max. 7 Hauptnavigationspunkte?
- [ ] Kein Feature ohne validierten Nutzerbedarf?

## Querverweise

- `ui-design` -- Visuelle Umsetzung der UX-Konzepte
- `accessibility` -- Inklusives Design als UX-Grundpfeiler
- `usability` -- Testmethoden und Heuristiken
- `navigation-design` -- IA-Umsetzung in Navigationsstrukturen
- `customer-journey` -- UX im Gesamtkontext der Nutzerreise
- `design-process` -- UX-Methoden im Projektablauf
- `landing-pages` -- Conversion-optimierte UX-Patterns
