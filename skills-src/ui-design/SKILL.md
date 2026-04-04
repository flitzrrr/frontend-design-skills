---
name: ui-design
description: Layouts, Komponenten, visuelle Hierarchie, Rastersysteme und Designsysteme fuer professionelle Web-Interfaces. Definiert Regeln fuer Grid-Systeme, Whitespace, Styleguides, Design Tokens und UI-Patterns.
---

# UI Design

> Professionelle Web-Interfaces durch systematische Layouts, klare visuelle Hierarchie und konsistente Komponenten.

## Anwendungsbereich

Verwende diesen Skill wenn: Du Layouts erstellst, UI-Komponenten gestaltest, visuelle Hierarchie aufbaust, Grid-Systeme definierst, Styleguides oder Design Tokens erstellst, oder bestehende Interfaces auf visuelle Konsistenz pruefst.

## Prinzipien

### 1. Nutzerzentriertes Design ueber Aesthetik
Jede Gestaltungsentscheidung orientiert sich an den Beduerfnissen der Zielgruppe. Ein Interface, das visuell beeindruckt aber schlecht bedienbar ist, hat versagt.

### 2. Visuelle Hierarchie bestimmt die Wahrnehmung
Groesse, Farbe, Kontrast und Position steuern, was Nutzer zuerst sehen. Jede Seite braucht genau EINEN primaeren Fokuspunkt.

### 3. Konsistenz erzeugt Vertrauen
Gleiche Elemente muessen ueberall gleich aussehen und sich gleich verhalten. Inkonsistenz erhoeht die kognitive Last.

### 4. Reduktion ist Staerke
Jedes Element ohne messbaren Zweck muss entfernt werden. Whitespace ist kein verschwendeter Platz -- er verbessert Lesbarkeit und Fokus.

### 5. Das Raster ist das Fundament
Ohne Grid-System kein professionelles Layout. Das Raster erzwingt Ausrichtung, schafft Rhythmus und ermoeglicht Responsive Design.

## Regeln

### Layout & Raster

- **DO**: 12-Spalten-Grid als Basis fuer Desktop (teilbar durch 2, 3, 4, 6).
- **DO**: 8px-Baseline-Grid fuer alle Abstaende (8, 16, 24, 32, 48, 64px).
- **DO**: Maximale Inhaltsbreite 1200-1440px setzen.
- **DON'T**: Verschiedene Grid-Systeme innerhalb einer Anwendung mischen.
- **DON'T**: Mehr als 3-4 Inhaltsbloecke nebeneinander auf Desktop, auf Mobile maximal 1-2.

### Visuelle Hierarchie

- **DO**: Mindestens 3 Hierarchie-Stufen: primaer (Hero), sekundaer (Features), tertiaer (Details).
- **DO**: Wichtigstes Element mindestens 1.5x groesser als das zweitwichtigste.
- **DON'T**: Mehr als 3 verschiedene Schriftgroessen in einem Viewport-Bereich.
- **DON'T**: Mehrere gleichwertige CTAs im selben Sichtbereich. Ein primaerer CTA pro Viewport.

### Komponenten

- **DO**: Etablierte UI-Patterns fuer Standardinteraktionen verwenden.
- **DO**: Alle Input-Elemente mit klaren Zustaenden: default, hover, focus, active, disabled, error.
- **DO**: Fortschrittsanzeigen bei mehrstufigen Prozessen einsetzen.
- **DON'T**: Neue Interaktionsmuster fuer Standardaufgaben erfinden.

### Whitespace & Abstaende

- **DO**: Grosszuegiger Whitespace zwischen Sektionen (min. 64-96px vertikal auf Desktop).
- **DO**: Zusammengehoerige Elemente eng, verschiedene Gruppen weit (Gestaltgesetz der Naehe).
- **DON'T**: Freien Raum mit dekorativen Elementen fuellen.

### Styleguide & Design Tokens

- **DO**: UI-Styleguide VOR der Implementierung erstellen: Farben, Typografie, Icons, Buttons, Spacing.
- **DO**: Design Tokens verwenden: `--color-primary`, `--spacing-lg`, `--font-heading`.
- **DON'T**: Magic Numbers (hart kodierte Pixel-Werte) statt Token-Referenzen verwenden.

## Patterns

Detaillierte Pattern-Beschreibungen: siehe `references/patterns.md`

### Hero-Section
Grossflaechiges Visual + praegnante Headline (max. 7 Woerter) + Subline + primaerer CTA in Kontrastfarbe. Muss in unter 3 Sekunden kommunizieren, worum es geht.

### Card-Layout (Bento Grid)
Modulare Karten im Grid. Jede Karte ist eine abgeschlossene Informationseinheit. Max. 6-9 Karten im initialen Viewport auf Desktop, 2-3 auf Mobile.

### Split-Screen
Zwei gleichwertige Haelften -- eine visuell, eine textlich. Auf Mobile untereinander stapeln.

### Sticky-Navigation
Header bleibt beim Scrollen sichtbar. Aktiver Bereich markiert. Max. Hoehe 64px.

### Modale & Overlays
Zentriertes Overlay mit abgedunkeltem Hintergrund. Klarer Schliessen-Button. Fokus-Trap. Escape schliesst.

## Anti-Patterns

### Ueberladene Interfaces
Zu viele Elemente, zu wenig Whitespace, konkurrierende CTAs. **Loesung**: Eine Seite = ein Hauptziel.

### Inkonsistente Stile
Buttons, die auf verschiedenen Seiten anders aussehen. **Loesung**: Styleguide erstellen und durchsetzen.

### Dark Patterns
Manipulative Gestaltung (versteckte Abmelde-Buttons, Confirm Shaming). **Loesung**: Jede Interaktion muss transparent und im Nutzerinteresse sein.

### Carousel als Content-Strategie
Auto-Karussells: nur Slide 1 wird wahrgenommen (< 1% Klickrate auf Slides 2+). **Loesung**: Statischer Hero oder manuelle Tabs.

### Scroll-Hijacking
Uebernahme des natuerlichen Scroll-Verhaltens. **Loesung**: Natuerliches Scrollen beibehalten, Animationen nur subtil.

## Checkliste

- [ ] 12-Spalten-Grid mit 8px-Baseline definiert?
- [ ] Maximale Inhaltsbreite gesetzt (1200-1440px)?
- [ ] Visuelle Hierarchie pruefbar: Primaer-, Sekundaer-, Tertiaer-Stufe?
- [ ] Nur EIN primaerer CTA pro Viewport?
- [ ] Alle Komponenten haben definierte Zustaende (default, hover, focus, active, disabled, error)?
- [ ] Whitespace zwischen Sektionen konsistent und grosszuegig (min. 64px)?
- [ ] Styleguide/Design Tokens vorhanden und angewendet?
- [ ] Keine Magic Numbers -- alle Werte referenzieren Tokens?
- [ ] Kein Scroll-Hijacking oder Auto-Carousel?
- [ ] Dark Patterns ausgeschlossen?
- [ ] Modale haben Fokus-Trap und Escape-Schliessen?

## Querverweise

- `web-typography` -- Schriftwahl und -groessen fuer die Hierarchie
- `color-theory` -- Farbsysteme und Kontrastregeln
- `accessibility` -- WCAG-Konformitaet aller UI-Komponenten
- `usability` -- Heuristiken fuer Benutzerfreundlichkeit
- `responsive-design` -- Grid-Verhalten ueber Breakpoints
- `design-trends` -- Aktuelle preisgekroente UI-Patterns
- `component-patterns` -- Technische Komponentenumsetzung
- `visual-direction` -- Visuelle Richtung und Stilentscheidungen
