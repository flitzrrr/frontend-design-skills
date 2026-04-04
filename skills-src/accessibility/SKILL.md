---
name: accessibility
description: WCAG-Konformitaet, BFSG-Compliance, semantisches HTML, ARIA, Tastaturnavigation, Kontrast, Formulare und assistive Technologien. Definiert verbindliche Regeln fuer barrierefreie Web-Interfaces nach WCAG 2.1 AA.
---

# Barrierefreiheit

> Barrierefreie Web-Interfaces sind Pflicht -- rechtlich, ethisch und geschaeftlich.

## Anwendungsbereich

Verwende diesen Skill wenn: Du HTML-Struktur und Semantik pruefst, ARIA-Attribute setzt, Tastaturnavigation implementierst, Kontraste pruefst, Formulare barrierefrei gestaltest, Medien zugaenglich machst, BFSG-Compliance sicherstellst, oder bestehende Interfaces auf Barrierefreiheit auditierst.

## Prinzipien

### 1. Barrierefreiheit ist Grundvoraussetzung -- keine Sonderfunktion
Barrierefreies Design kommt ALLEN zugute. Situative Einschraenkungen (Sonnenlicht, laute Umgebung, eine Hand belegt) betreffen jeden.

### 2. Von Anfang an -- nicht nachtraeglich
Nachruesten ist 10x teurer und 10x schlechter. Barrierefreiheit gehoert in jede Phase: Konzept, Design, Entwicklung, Testing.

### 3. Die vier POUR-Prinzipien sind verbindlich
Wahrnehmbar (Perceivable), Bedienbar (Operable), Verstaendlich (Understandable), Robust (Robust).

### 4. Technik und Design muessen zusammenarbeiten
Nicht nur Entwickler-Thema (HTML) und nicht nur Design-Thema (Kontraste). Beide Disziplinen synchron.

### 5. Rechtliche Pflicht (BFSG ab 28.06.2025)
Das Barrierefreiheitsstaerkungsgesetz verpflichtet viele Unternehmen zur digitalen Barrierefreiheit. Es ist nicht optional.

## Regeln

### Semantisches HTML

- **DO**: Native Elemente fuer ihre Funktion: `<button>` fuer Aktionen, `<a>` fuer Navigation, `<nav>`, `<main>`, `<article>`.
- **DO**: Logische Heading-Hierarchie: genau ein `<h1>` pro Seite. Keine Ebenen ueberspringen.
- **DO**: Landmark-Elemente nutzen: `<header>`, `<nav>`, `<main>`, `<aside>`, `<footer>`.
- **DON'T**: `<div>` oder `<span>` fuer interaktive Elemente. `<div onclick>` ist KEIN Button.
- **DON'T**: Headings fuer Styling missbrauchen.

### ARIA-Attribute

- **DO**: ARIA nur wenn kein natives HTML-Element die Aufgabe erfuellt.
- **DO**: `aria-label` auf interaktive Elemente ohne sichtbaren Text (Icon-Buttons).
- **DO**: `aria-live="polite"` fuer dynamische Inhalte (Toast-Benachrichtigungen).
- **DO**: `role="alert"` fuer Fehlermeldungen.
- **DON'T**: Elemente mit ARIA ueberladen. Ueberfluessiges ARIA schadet.
- **DON'T**: `aria-hidden="true"` auf sichtbaren, interaktiven Elementen.

### Tastaturnavigation

- **DO**: ALLE interaktiven Elemente per Tastatur erreichbar (Tab, Enter, Space, Escape, Pfeiltasten).
- **DO**: Sichtbare Fokus-Anzeige: min. 3:1 Kontrast, 2-3px Outline.
- **DO**: Fokus-Trap in Modalen.
- **DO**: Skip-to-Content-Link als erstes fokussierbares Element.
- **DO**: Tab-Reihenfolge entspricht visueller Lesereihenfolge. `tabindex` nur 0 oder -1.
- **DON'T**: `tabindex > 0` (bricht natuerliche Reihenfolge).
- **DON'T**: `outline: none` ohne adaequaten Ersatz.

### Kontrast & Farben

- **DO**: Normaler Text: min. **4.5:1** (WCAG AA).
- **DO**: Grosser Text (>= 24px / >= 18.66px bold): min. **3:1**.
- **DO**: UI-Komponenten: min. **3:1**.
- **DO**: Farbe NIEMALS als einziges Signal. Immer zweites Signal: Text, Icon, Muster.
- **DO**: Farbfehlsichtigkeit testen (Chrome DevTools > Rendering > Emulate vision deficiencies).
- **DON'T**: Rot-Gruen-Unterscheidungen fuer kritische Informationen (8% maennlicher Nutzer betroffen).

### Bilder & Medien

- **DO**: Informative Bilder: beschreibender `alt`-Text (Inhalt, nicht Aussehen).
- **DO**: Dekorative Bilder: `alt=""` (leerer Alt-Text).
- **DO**: Videos mit Untertiteln. Audio mit Transkripten.
- **DO**: Animationen pausierbar. `prefers-reduced-motion` in CSS beachten.
- **DON'T**: Blinkende Inhalte (> 3 Blitze/Sekunde loesen Anfaelle aus).

### Formulare

- **DO**: Jedes Feld mit sichtbarem `<label>` ueber `for`/`id` verknuepfen.
- **DO**: Pflichtfelder: Text + `aria-required="true"`.
- **DO**: Fehlermeldungen direkt am Feld + `aria-describedby`.
- **DO**: `autocomplete`-Attribute auf Standardfeldern.
- **DON'T**: Placeholder als Label-Ersatz.
- **DON'T**: CAPTCHAs ohne barrierefreie Alternative.

### Responsive & Touch

- **DO**: Touch-Targets min. **44x44px** (WCAG), besser **48x48px**.
- **DO**: Abstand zwischen Targets min. **8px**.
- **DO**: Zoom bis 200% ohne Funktionsverlust.
- **DON'T**: Zoomen blockieren (`user-scalable=no`, `maximum-scale=1`).

### Bewegung & Animation

- **DO**: `prefers-reduced-motion` respektieren. Animationen reduzieren oder entfernen.
- **DO**: Automatische Bewegung (Karussells, Videos) pausierbar machen.
- **DON'T**: Parallax oder grosse Bewegungseffekte ohne `prefers-reduced-motion`-Fallback.

Detaillierte Pattern-Beschreibungen und Code-Beispiele: siehe `references/patterns.md`

## Patterns

### Skip-Navigation
Erster fokussierbarer Link: "Zum Inhalt springen". Visuell versteckt, bei Fokus sichtbar. Verlinkt zu `<main>`.

### Accessible Modal
`role="dialog"` + `aria-modal="true"` + `aria-labelledby`. Fokus-Trap. Escape schliesst. Fokus kehrt zum Ausloeser zurueck.

### Error Summary
Fehlerzusammenfassung oben im Formular mit Links zu betroffenen Feldern. `role="alert"`. Zusaetzlich Inline-Fehler.

### Accessible Accordion
`<button>` als Trigger mit `aria-expanded`. Content mit `aria-labelledby`. Pfeiltasten fuer Navigation.

## Anti-Patterns

### Div-Suppe
Alles aus `<div>` und `<span>`. **Loesung**: Native HTML-Elemente verwenden.

### Unsichtbare Fokus-Anzeige
`outline: none` ohne Ersatz. **Loesung**: Sichtbare Focus-Styles mit min. 3:1 Kontrast.

### Placeholder als Label
Felder ohne `<label>`. **Loesung**: Immer sichtbares Label. Placeholder nur als Ergaenzung.

### Automatisch startende Medien
Autoplay mit Ton. **Loesung**: Nur auf Nutzeraktion starten. Autoplay nur stumm mit Pause-Option.

### ARIA-Ueberladung
`role="button"` auf einem `<button>`. **Loesung**: Natives HTML bevorzugen. ARIA nur als letzte Option.

### Zoom-Blockade
`maximum-scale=1` im Viewport-Meta. **Loesung**: Viewport ohne Zoom-Einschraenkung.

## Checkliste

### Struktur & Semantik
- [ ] Genau ein `<h1>` pro Seite?
- [ ] Heading-Hierarchie lueckenlos?
- [ ] Landmark-Elemente vorhanden?
- [ ] Skip-to-Content-Link vorhanden?
- [ ] Keine interaktiven `<div>` / `<span>`?

### Kontrast & Farben
- [ ] Normaler Text min. 4.5:1?
- [ ] Grosser Text min. 3:1?
- [ ] UI-Komponenten min. 3:1?
- [ ] Farbe nie als einziges Signal?
- [ ] Farbfehlsichtigkeit getestet?

### Tastatur & Interaktion
- [ ] Alles per Tastatur erreichbar?
- [ ] Sichtbare Fokus-Anzeige?
- [ ] Focus-Trap in Modalen?
- [ ] Tab-Reihenfolge = visuelle Reihenfolge?
- [ ] Kein `tabindex > 0`?

### Bilder & Medien
- [ ] Informative Bilder mit `alt`-Text?
- [ ] Dekorative Bilder mit `alt=""`?
- [ ] Videos mit Untertiteln?
- [ ] `prefers-reduced-motion` beachtet?

### Formulare
- [ ] Jedes Feld mit sichtbarem `<label>`?
- [ ] Pflichtfelder markiert + `aria-required`?
- [ ] Inline-Fehler mit `aria-describedby`?
- [ ] Kein Placeholder als Label?

### Mobile & Responsive
- [ ] Touch-Targets min. 44x44px?
- [ ] Zoom bis 200% moeglich?

### Rechtlich
- [ ] BFSG-Relevanz geprueft?
- [ ] WCAG 2.1 AA als Mindeststandard?
- [ ] Accessibility Statement vorhanden?

## Querverweise

- `ui-design` -- Barrierefreie UI-Komponenten und Zustaende
- `web-typography` -- Lesbare Schriftgroessen und Kontrastanforderungen
- `color-theory` -- WCAG-Kontrastvorgaben, Farbfehlsichtigkeit
- `usability` -- Ueberschneidung Barrierefreiheit und Benutzerfreundlichkeit
- `responsive-design` -- Touch-Targets, Zoom, Mobile Screenreader
- `navigation-design` -- Tastaturnavigation, Skip-Links, Landmarks
