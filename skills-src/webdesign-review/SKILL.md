---
name: webdesign-review
description: Meta-Skill fuer umfassende Webdesign-Reviews. Orchestriert alle 20 Domain-Skills fuer systematische Analyse von Websites, Designs und Prototypen nach Enterprise-Design-Standards.
---

# Webdesign-Review

> Systematische Design-Reviews durch orchestrierte Anwendung aller Domain-Skills.

## Anwendungsbereich

Verwende diesen Skill wenn: Du ein umfassendes Design-Review einer Website, eines Prototypen oder eines Designs durchfuehrst. Dieser Meta-Skill koordiniert die Analyse ueber alle relevanten Design-Domains hinweg und stellt sicher, dass keine Dimension uebersehen wird.

## Prinzipien

### 1. Systematik ueber Bauchgefuehl
Ein Design-Review folgt einer definierten Struktur, nicht persoenlichen Vorlieben. Jede Bewertung muss durch eine konkrete Regel oder ein Prinzip aus den Domain-Skills begruendet sein.

### 2. Priorisierung nach Wirkung
Nicht alle Maengel wiegen gleich. Priorisiere: Barrierefreiheit und Usability vor Aesthetik. Funktionale Fehler vor stilistischen Praeferenzen.

### 3. Konstruktive Kritik mit Loesungsvorschlag
Jede identifizierte Schwaeche wird mit einem konkreten Verbesserungsvorschlag begleitet. "Das ist schlecht" ist kein Review -- "Das verletzt Regel X, besser waere Y" ist ein Review.

### 4. Vollstaendigkeit durch Checklisten
Die Checklisten der einzelnen Domain-Skills bilden die Grundlage des Reviews. Kein Punkt wird uebersprungen.

## Regeln

### Review-Ablauf

- **DO**: Beginne IMMER mit einer Gesamtbetrachtung, bevor du in Details gehst.
- **DO**: Arbeite die Domains in dieser Reihenfolge ab (nach Prioritaet):
  1. `accessibility` -- Barrierefreiheit (rechtliche Pflicht, BFSG)
  2. `usability` -- Benutzerfreundlichkeit
  3. `ux-design` -- Nutzererlebnis und Flows
  4. `ui-design` -- Layout, Hierarchie, Komponenten
  5. `web-typography` -- Schrift, Lesbarkeit, Skala
  6. `color-theory` -- Farben, Kontraste, Schema
  7. `responsive-design` -- Verhalten ueber Breakpoints
  8. `navigation-design` -- Navigationsstruktur und -klarheit
  9. `images-media` -- Bilder, Videos, Performance
  10. `branding-identity` -- Markenkonsistenz
  11. `landing-pages` -- Conversion-Optimierung (wenn Landing Page)
  12. `customer-journey` -- Nutzerreise und Touchpoints
  13. `component-patterns` -- Komponentenarchitektur
  14. `ui-patterns` -- Interaktionsmuster
  15. `visual-direction` -- Visuelle Richtung und Trends
  16. `design-trends` -- Aktualitaet und Zeitgemaessheit
  17. `design-process` -- Prozessqualitaet
  18. `ai-design-workflow` -- KI-Einsatz im Design
  19. `website-audit` -- Technische Qualitaet
  20. `agent-ui-design` -- Agent-Interfaces (wenn relevant)
- **DO**: Fuer jede Domain die entsprechende Checkliste durchgehen.
- **DO**: Befunde nach Schweregrad kategorisieren: Kritisch / Wichtig / Empfehlung.
- **DON'T**: Domains ueberspringen, nur weil sie "wahrscheinlich okay" sind.
- **DON'T**: Subjektive Meinungen ohne Regelreferenz als Befund aufnehmen.

### Bewertungsstruktur

- **DO**: Jeden Befund strukturieren: Domain > Regel > Befund > Schweregrad > Loesung.
- **DO**: Screenshots oder Codebeispiele als Beleg anfuegen wenn moeglich.
- **DO**: Positive Aspekte explizit benennen -- nicht nur Maengel.
- **DON'T**: Mehr als 20 Befunde pro Domain. Priorisiere die wichtigsten.

### Schweregrade

- **Kritisch**: Barrierefreiheits-Verstoesse (BFSG), funktionale Fehler, Sicherheitsprobleme. MUSS sofort behoben werden.
- **Wichtig**: Usability-Probleme, Inkonsistenzen, Performance-Maengel. SOLLTE vor Launch behoben werden.
- **Empfehlung**: Stilistische Verbesserungen, Optimierungen, Best Practices. KANN in zukuenftigen Iterationen umgesetzt werden.

## Patterns

### Quick Review (30 Minuten)
Fokus auf die Top-6-Domains: accessibility, usability, ux-design, ui-design, web-typography, color-theory. Checklisten-Durchlauf ohne Tiefenanalyse.

### Standard Review (2 Stunden)
Alle 20 Domains. Checklisten vollstaendig. Befunde dokumentiert mit Schweregrad und Loesung. Zusammenfassung mit Top-5-Prioritaeten.

### Deep Audit (1 Tag)
Vollstaendiger Review plus: Screenreader-Test, Lighthouse-Analyse, Performance-Messung, Cross-Browser-Test, Mobile-Device-Test. Detaillierter Report mit priorisierten Massnahmen.

### Vergleichendes Review
Website gegen Wettbewerber analysieren. Pro Domain die staerkste Loesung identifizieren. Empfehlungen fuer Differenzierung und Verbesserung.

## Anti-Patterns

### Cherry-Picking
Nur die offensichtlichen Probleme benennen, systematische Maengel uebersehen. **Loesung**: Checklisten vollstaendig abarbeiten.

### Aesthetik-Bias
Schoen gestaltete Websites milder bewerten, obwohl Usability oder Accessibility mangelhaft. **Loesung**: Barrierefreiheit und Usability IMMER zuerst.

### Ohne Kontext bewerten
Design bewerten ohne Zielgruppe, Geschaeftsziele oder Branche zu kennen. **Loesung**: Zuerst Kontext erfragen, dann bewerten.

### Loesung vergessen
Probleme auflisten ohne Verbesserungsvorschlaege. **Loesung**: Jeder Befund braucht mindestens einen konkreten Vorschlag.

## Checkliste

### Vor dem Review
- [ ] Zielgruppe und Geschaeftsziele bekannt?
- [ ] Branche und Wettbewerber identifiziert?
- [ ] Zu pruefende Seiten/Screens definiert?
- [ ] Review-Tiefe festgelegt (Quick / Standard / Deep)?

### Waehrend des Reviews
- [ ] Alle relevanten Domains abgearbeitet?
- [ ] Domain-Checklisten vollstaendig durchgegangen?
- [ ] Befunde nach Schweregrad kategorisiert?
- [ ] Loesungsvorschlaege zu jedem Befund?
- [ ] Positive Aspekte benannt?

### Nach dem Review
- [ ] Zusammenfassung mit Top-5-Prioritaeten erstellt?
- [ ] Kritische Befunde klar markiert?
- [ ] Naechste Schritte definiert?

## Querverweise

Dieser Meta-Skill orchestriert alle 20 Domain-Skills:

**Kern-Design**: `ui-design`, `ux-design`, `web-typography`, `color-theory`, `accessibility`
**Struktur & Navigation**: `usability`, `responsive-design`, `navigation-design`
**Inhalte & Medien**: `images-media`, `branding-identity`
**Strategie & Prozess**: `customer-journey`, `design-process`, `ai-design-workflow`
**Seiten & Audit**: `landing-pages`, `website-audit`
**Patterns & Trends**: `design-trends`, `ui-patterns`, `visual-direction`, `component-patterns`
**Spezialisiert**: `agent-ui-design`
