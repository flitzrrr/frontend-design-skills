# Webdesign-Review -- Workflow (Referenz)

## Review-Ablauf im Detail

### Phase 1: Kontext erfassen

Bevor das Review beginnt, klaere:
- **Zielgruppe**: Wer sind die Nutzer? Alter, Technik-Affinitaet, Geraete?
- **Geschaeftsziele**: Was soll die Website erreichen? (Leads, Verkaeufe, Information)
- **Branche**: Welche Konventionen und Erwartungen gelten?
- **Wettbewerber**: Wer sind die direkten Konkurrenten?
- **Scope**: Welche Seiten/Screens werden geprueft?

### Phase 2: Gesamtbetrachtung (5 Minuten)

Erste Einschatzung OHNE Checklisten:
- Erster Eindruck in 3 Sekunden -- was faellt auf?
- Ist der Zweck der Seite sofort erkennbar?
- Wirkt die Seite professionell und vertrauenswuerdig?
- Funktioniert die Seite auf dem aktuellen Geraet?

### Phase 3: Systematische Domain-Analyse

Reihenfolge nach Prioritaet:

#### Prioritaet 1 -- Pflicht (immer pruefen)
1. **accessibility** -- Barrierefreiheit
   - Semantisches HTML, Kontraste, Tastaturnavigation, ARIA, Formulare
   - BFSG-Compliance pruefen

2. **usability** -- Benutzerfreundlichkeit
   - Nielsen-Heuristiken, Fehlerbehandlung, Konsistenz

3. **ux-design** -- Nutzererlebnis
   - User Flows, Informationsarchitektur, Feedback-Loops

#### Prioritaet 2 -- Wichtig (Standard-Review)
4. **ui-design** -- Layout und Komponenten
   - Grid, Hierarchie, Whitespace, Zustaende

5. **web-typography** -- Schriftgestaltung
   - Schriftwahl, Skala, Zeilenhoehe, Zeilenlaenge, Performance

6. **color-theory** -- Farbgestaltung
   - Schema, Kontraste, Semantik, Dark Mode

7. **responsive-design** -- Responsivitaet
   - Breakpoints, Mobile-First, Touch-Targets

8. **navigation-design** -- Navigation
   - Struktur, Klarheit, Breadcrumbs, Mobile-Navigation

#### Prioritaet 3 -- Ergaenzend (Deep Audit)
9. **images-media** -- Bilder und Medien
10. **branding-identity** -- Markenkonsistenz
11. **landing-pages** -- Conversion (wenn Landing Page)
12. **customer-journey** -- Nutzerreise
13. **component-patterns** -- Komponentenarchitektur
14. **ui-patterns** -- Interaktionsmuster
15. **visual-direction** -- Visuelle Richtung
16. **design-trends** -- Aktualitaet
17. **design-process** -- Prozessqualitaet
18. **ai-design-workflow** -- KI-Einsatz
19. **website-audit** -- Technische Qualitaet
20. **agent-ui-design** -- Agent-Interfaces

### Phase 4: Befunde konsolidieren

Jeden Befund strukturieren:

```
## [Domain] -- [Kurztitel]
**Schweregrad**: Kritisch | Wichtig | Empfehlung
**Regel**: [Referenz zur verletzten Regel]
**Befund**: [Beschreibung des Problems]
**Loesung**: [Konkreter Verbesserungsvorschlag]
```

### Phase 5: Zusammenfassung

- Top-5-Prioritaeten benennen
- Kritische Befunde hervorheben
- Positive Aspekte wuerdigen
- Naechste Schritte vorschlagen
- Zeitrahmen fuer Umsetzung einschaetzen

## Befund-Schweregrade

### Kritisch (MUSS sofort behoben werden)
- WCAG-Verstoesse Level A
- BFSG-relevante Maengel
- Funktionale Fehler (Buttons, Links, Formulare defekt)
- Sicherheitsprobleme
- Inhalte nicht lesbar (Kontrast, Schriftgroesse)

### Wichtig (SOLLTE vor Launch behoben werden)
- WCAG-Verstoesse Level AA
- Usability-Probleme (unklare Navigation, fehlende Fehlerbehandlung)
- Inkonsistenzen im Design-System
- Performance-Maengel (> 3s Ladezeit)
- Mobile-Darstellungsfehler

### Empfehlung (KANN in Iterationen umgesetzt werden)
- Best-Practice-Verbesserungen
- Stilistische Optimierungen
- Micro-Interaktionen
- Typografische Feinheiten
- Trend-Aktualisierungen

## Report-Template

```markdown
# Design-Review: [Projektname]
Datum: [Datum]
Reviewer: [Name]
Scope: [gepruefte Seiten]
Tiefe: Quick | Standard | Deep

## Zusammenfassung
[2-3 Saetze Gesamteindruck]

## Top-5-Prioritaeten
1. [Kritisch] ...
2. [Kritisch] ...
3. [Wichtig] ...
4. [Wichtig] ...
5. [Wichtig] ...

## Staerken
- ...

## Befunde nach Domain
### accessibility
...
### usability
...
[weitere Domains]

## Naechste Schritte
1. ...
2. ...
3. ...
```
