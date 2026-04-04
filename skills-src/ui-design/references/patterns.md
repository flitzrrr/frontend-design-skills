# UI Design -- Patterns (Referenz)

## Hero-Section

**Wann**: Startseiten, Landing Pages, Produktseiten.

**Aufbau**:
- Grossflaechiges Visual (Bild/Video/Illustration)
- Praegnante Headline: maximal 7 Woerter
- Subline mit Nutzenversprechen
- Primaerer CTA-Button in Kontrastfarbe

**Regeln**:
- Der Hero muss in unter 3 Sekunden kommunizieren, worum es geht
- Kein zweiter gleichwertiger CTA im Hero-Bereich
- Auf Mobile: Visual und Text vertikal stapeln

## Card-Layout (Bento Grid)

**Wann**: Feature-Uebersichten, Portfolios, Blog-Listen, Dashboards.

**Aufbau**:
- Modulare Karten in einem Grid
- Jede Karte: abgeschlossene Informationseinheit mit optionalem Bild, Titel, Kurztext und CTA
- Karten koennen unterschiedliche Groessen haben (Bento-Stil) fuer visuelle Dynamik

**Regeln**:
- Max. 6-9 Karten im initialen Viewport auf Desktop
- Max. 2-3 Karten auf Mobile
- Konsistente Innenabstaende und Kartenhoehe innerhalb einer Reihe

## Split-Screen

**Wann**: Produkt-Darstellung, Vergleiche, Storytelling.

**Aufbau**:
- Zwei gleichwertige Haelften: eine visuell (Bild/Video), eine textlich
- Auf Mobile untereinander stapeln
- Abwechselnde Seiten (Bild links/rechts) fuer Rhythmus bei mehreren Sektionen

## Sticky-Navigation

**Wann**: Lange Seiten mit mehreren Sektionen.

**Aufbau**:
- Header oder Sub-Navigation bleibt beim Scrollen sichtbar
- Aktiver Bereich wird markiert
- Max. Hoehe 64px, um Inhaltsflaeche nicht zu beschneiden
- Auf Mobile: kompakte Version oder Hamburger-Menue

## Modale & Overlays

**Wann**: Bestaetigung kritischer Aktionen, Detail-Ansichten, Formulare.

**Aufbau**:
- Zentriertes Overlay mit abgedunkeltem Hintergrund
- Klarer Schliessen-Button (X oben rechts)
- Fokus-Trap fuer Barrierefreiheit
- Escape-Taste schliesst das Modal
- Fokus kehrt nach Schliessen zum Ausloeser-Element zurueck

## Styleguide-Aufbau

Ein UI-Styleguide definiert mindestens:
- **Farben**: Primaer, Sekundaer, Akzent, Neutrale, Semantische (Erfolg, Warnung, Fehler)
- **Typografie**: Schriftfamilien, Groessen-Skala, Gewichte, Zeilenhoehen
- **Icons**: Stil (Outline/Filled/Duotone), Groessen, Konsistenz
- **Buttons**: Primaer, Sekundaer, Tertiaer, Ghost -- jeweils mit allen Zustaenden
- **Spacing**: 8px-Grid-Werte als Token-System
- **Formen**: Border-Radius, Schatten, Trennlinien

## Design Tokens

Zwei-Ebenen-System:

**Primitive Tokens** (Rohwerte):
```
--blue-500: #3B82F6
--gray-100: #F3F4F6
--spacing-4: 32px
```

**Semantische Tokens** (Bedeutung):
```
--color-primary: var(--blue-500)
--color-bg-surface: var(--gray-100)
--spacing-section: var(--spacing-4)
```

Regel: In Komponenten-CSS ausschliesslich semantische Tokens verwenden.
