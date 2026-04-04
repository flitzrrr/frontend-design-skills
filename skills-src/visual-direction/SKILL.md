---
name: visual-direction
description: Current visual direction for web projects covering color palettes, font pairings, layout compositions, and imagery (Q1/Q2 2026). Derived from Dribbble trending, Behance top projects, Land-book curation, and Godly featured sites. Structured for periodic updates.
---

# Visual-Direction

> Aktuelle visuelle Richtung: Farbpaletten, Schriftpaarungen, Layout-Kompositionen und Bildsprache (Stand Q1/Q2 2026). Strukturiert fuer periodische Aktualisierungen.

## Anwendungsbereich

Verwende diesen Skill wenn:
- Du eine Farbpalette fuer ein neues Projekt definierst
- Du Schriftpaarungen auswaehlst
- Du Layout-Kompositionen und visuelle Rhythmen planst
- Du eine konsistente Bildsprache festlegst
- Du Dark/Light-Theming implementierst

## Prinzipien

### 1. Farbe kommuniziert Marke, nicht Trend
Paletten aus der Markenidentitaet ableiten. Trends informieren den Rahmen, die Marke bestimmt die Ausfuehrung.

### 2. Typografie erzeugt Stimmung
Schriftwahl definiert den emotionalen Ton staerker als jedes andere Element. Grotesk = Modern, Serif = Vertrauen, Display = Kreativ.

### 3. Weissraum ist Gestaltung
Leerer Raum lenkt den Blick, schafft Hierarchie und signalisiert Premium-Qualitaet.

### 4. Konsistenz schlaegt Kreativitaet
Ein durchgaengiges visuelles System wirkt professioneller als punktuelle Brillanz.

### 5. Kontrast treibt Hierarchie
Visueller Kontrast (Groesse, Farbe, Gewicht, Raum) ist das primaere Werkzeug fuer Informationshierarchie.

## Regeln

### Farbpaletten
- **DO**: Strukturierte Palette mit klaren Rollen definieren:
  - **Primaer**: Markenfarbe, sparsam (CTAs, aktive Zustaende)
  - **Neutral**: Grauabstufungen (mindestens 5 Stufen)
  - **Semantisch**: Erfolg (Gruen), Warnung (Gelb/Orange), Fehler (Rot), Info (Blau)
  - **Akzent**: Optional, fuer Hervorhebungen
- **DO**: Deep Darks fuer Tech/SaaS: #0A0A0A bis #1A1A1A (nicht #000000).
- **DO**: Warm Neutrals fuer Lifestyle/Brand: Off-Whites (#FAFAF5 bis #F5F0EB).
- **DO**: Monochrome Akzente -- eine starke Farbe genuegt.
- **DON'T**: Mehr als 2 chromatische Farben in der Hauptpalette.
- **DON'T**: Gesaettigte Farben auf grossen Flaechen. Hohe Saettigung nur fuer kleine Akzente.
- **DON'T**: Kontrastverhaeeltnis unter 4.5:1 fuer Text (WCAG AA).

### Schriftpaarungen
- **DO**: Maximal 2 Schriftfamilien:
  - **Option A**: Geometrische Grotesk + Humanistische Sans (z.B. Inter + DM Sans)
  - **Option B**: Moderne Serif + Neutrale Sans (z.B. Fraunces + Inter)
  - **Option C**: Monospace + Sans fuer Developer-Tools (z.B. JetBrains Mono + Inter)
- **DO**: Starken Groessenkontrast: Display mindestens 3x groesser als Body (72-120px vs. 16-18px).
- **DO**: Variable Fonts wo moeglich -- ein File, viele Gewichte.
- **DON'T**: Schriften mit aehnlichem Charakter paaren. Kontrast noetig.
- **DON'T**: Mehr als 4 Gewichtsstufen pro Schrift.
- **DON'T**: Body-Text unter 16px.

### Layout-Komposition
- **DO**: Asymmetrische Balance -- nicht alles zentriert.
- **DO**: Grosszuegige vertikale Rhythmen: 120-200px Sektionsabstaende auf Desktop.
- **DO**: 12- oder 16-Spalten-Grid als Basis, dann bewusst brechen.
- **DO**: Volle Breite fuer Bilder, eingeengt (max 720px) fuer Text (65-75 Zeichen/Zeile).
- **DON'T**: Gleichmaessige Spalten ohne Variation. 50/50-Splits wirken statisch.
- **DON'T**: Mehr als 3 Container-Breiten pro Seite.

### Bildsprache
- **DO**: Konsistente Bild-Behandlung: gleiche Filter, Perspektive, Stil.
- **DO**: 3D-Elemente gezielt und subtil.
- **DO**: Markenspezifische Illustrationen (keine generischen Libraries).
- **DO**: Authentische Fotografie mit natuerlichem Licht.
- **DON'T**: KI-generierte Bilder als Hauptvisuals.
- **DON'T**: Unkomprimierte Bilder. WebP/AVIF mit Lazy Loading.
- **DON'T**: Bilder ohne alt-Text.

Paletten-Archetypen und Typografie-Trends: siehe `references/archetypen.md`

## Patterns

### Dark Mode First
**Wann:** Tech-Produkte, Developer Tools, Premium Brands.
**Was:** Design beginnt mit Dark Mode. Heller Modus abgeleitet. CSS Custom Properties fuer Theme-Switch.

### Typographic Hero
**Wann:** Statement-Landing-Pages, Agency-Sites, Portfolios.
**Was:** Kein Bild, nur Typografie. 100px+ Headline, Negative Space als Design-Element.

### Visual Rhythm Section
**Wann:** Lange Landing-Pages mit mehreren Sektionen.
**Was:** Alternierende Hintergrundfarben: Dunkel > Hell > Dunkel. Gleiche Palette, unterschiedliche Temperatur.

### Monochrome + Accent
**Wann:** Minimalistische Produkte, Luxury Brands.
**Was:** Schwarzweiss/Graustufen + eine einzige Akzentfarbe fuer CTAs und Highlights.

### Oversized Typography Grid
**Wann:** Portfolios, Kreativ-Agenturen, Editorial.
**Was:** Grosse Typografie als Grid-Element. Buchstaben brechen Spalten, Text wird visuelles Muster.

## Anti-Patterns

1. **Trend-Collage** -- Glassmorphismus + Neubrutalism + Neumorphism auf einer Seite. Ein Stil pro Projekt.
2. **Uebersaettigte Gradienten** -- Lila-pink-orange von 2023 wirkt 2026 generisch. Subtile monochrome Gradienten.
3. **Stock-Foto-Mix** -- Bilder verschiedener Quellen mit unterschiedlicher Aesthetik.
4. **Schrift-Overload** -- 4+ Schriftfamilien wirkt chaotisch.
5. **Icon-Inkonsistenz** -- Outlined + Filled + Duotone gemischt. Ein Stil, ein Set.
6. **Shadow-Overkill** -- Zu viele Stufen und Richtungen. 3-5 Stufen genuegen.
7. **Rein dekorative Elemente** -- Shapes ohne Zweck. Jedes Element muss Hierarchie oder Stimmung stuetzen.
8. **Kontrast-Armut** -- Text auf Bildern ohne Overlay. Automatisierte Kontrast-Pruefung einsetzen.

## Checkliste

- [ ] Farbpalette hat definierte Rollen: Primaer, Neutral (5+ Stufen), Semantisch, Akzent
- [ ] Alle Text-Hintergrund-Kombinationen erfuellen WCAG AA (4.5:1)
- [ ] Maximal 2 Schriftfamilien im Projekt
- [ ] Body-Text mindestens 16px
- [ ] Display-Text mindestens 3x groesser als Body
- [ ] Sektionsabstaende konsistent (z.B. 120px Desktop, 64px Mobil)
- [ ] Bilder konsistent behandelt (Filter, Perspektive, Stil)
- [ ] Alle Bilder als WebP/AVIF mit Lazy Loading
- [ ] Icon-Set stilistisch einheitlich
- [ ] Schatten-System maximal 5 Stufen
- [ ] Dark Mode implementiert oder als Primaer-Theme
- [ ] Farbsystem nutzt CSS Custom Properties
- [ ] Kein Stock-Foto in Hero oder Feature-Bereichen

## Querverweise

- `design-trends` -- Uebergeordnete Trends, die diese visuelle Richtung praegen
- `ui-patterns` -- Patterns, die mit dieser visuellen Richtung gestaltet werden
- `component-patterns` -- Token-System fuer Komponenten-Theming
- `color-theory` -- Farbsystem-Grundlagen und Token-Struktur
- `web-typography` -- Typografie-System und Skalierung
- `branding-identity` -- Markenidentitaet als Grundlage der visuellen Richtung
- `images-media` -- Bildoptimierung und Formate
