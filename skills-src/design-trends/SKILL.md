---
name: design-trends
description: Current award-winning design patterns and emerging techniques in web design (Q1/Q2 2026). Covers motion, typography, color, layout innovations, and interaction patterns derived from Awwwards, CSSDA, Godly, and SiteInspire analysis. Structured for periodic updates.
---

# Design-Trends

> Aktuelle, preisgekroente Muster und aufkommende Techniken im Webdesign (Stand Q1/Q2 2026). Dieser Skill ist fuer periodische Aktualisierungen strukturiert -- jede Sektion kann einzeln aktualisiert werden.

## Anwendungsbereich

Verwende diesen Skill wenn:
- Du ein neues Webdesign-Projekt startest und aktuelle Trends kennen musst
- Du ein bestehendes Design auf Zeitgemaessheit pruefen willst
- Du Hero-Bereiche, Animationen oder Layouts nach aktuellem Standard gestaltest
- Du Award-wuerdige Qualitaet anstrebst (Awwwards, CSSDA, Godly)

## Prinzipien

### 1. Bewegung als Bedeutungstraeger
Animation ist kein Dekor. Sie vermittelt Hierarchie, Zustand und Narration. Preisgekroente Sites (CSSDA JPANEL 8.0+) setzen durchgehend auf scroll-getriebene und zustandsbasierte Motion.

### 2. Typografie als Held
Uebergrosse, expressive Typografie dominiert Hero-Bereiche. Schrift IST das Layout, nicht nur Inhalt darin.

### 3. Reduktion mit Tiefe
Minimalismus bleibt, aber mit subtiler Tiefe durch Schatten, Blur-Ebenen und Mikro-Texturen. Flat Design ist tot, Minimalismus lebt weiter.

### 4. Dunkle Interfaces als Standard
Dark Mode ist nicht Option, sondern primaerer Designpfad. Helle Varianten sind Derivate.

### 5. Scroll als Erzaehlform
Vertikales Scrollen ist die primaere Interaktion. Jeder Scroll-Abschnitt ist ein narrativer Beat.

### 6. Performance als Feature
60fps-Animationen und schnelle Ladezeiten sind Voraussetzung fuer Awards, nicht Bonus.

## Regeln

### Motion und Animation
- **DO**: Scroll-getriggerte Animationen mit IntersectionObserver oder ScrollTimeline API einsetzen.
- **DO**: Uebergaenge zwischen Seitenzustaenden mit View Transitions API oder FLIP-Animationen umsetzen.
- **DO**: Ladeanimationen markenspezifisch gestalten -- keine generischen Spinner.
- **DON'T**: Animation ohne Zweck einsetzen. Jede Bewegung muss Aufmerksamkeit lenken, Zustand zeigen oder Hierarchie verdeutlichen.
- **DON'T**: Animationen laenger als 400ms (Ausnahme: narrative Scroll-Sequenzen).
- **DON'T**: Parallax uebertreiben. Subtile Parallaxe funktioniert, exzessive Ebenenverschiebung irritiert.

### Typografie-Trends
- **DO**: Variable Fonts fuer fliessende Gewichtsuebergaenge und responsive Typografie einsetzen.
- **DO**: Display-Schriften in Hero-Bereichen gross (80px+) und kontrastreich.
- **DO**: Eine expressive Display-Schrift + eine neutrale Textschrift. Maximal 2 Familien.
- **DON'T**: Mehr als 3 Schriftschnitte pro Seite laden.
- **DON'T**: Systemschriften in Hero-Bereichen -- sie signalisieren mangelnde Gestaltungsabsicht.

### Farbe und Aesthetik
- **DO**: Monochrome oder stark reduzierte Paletten mit gezieltem Akzent (2-3 Farben).
- **DO**: Dunkle Hintergruende mit hohem Kontrast als primaeres Theme.
- **DO**: Farbe als funktionales Signal -- Akzentfarbe = primaere Aktion.
- **DON'T**: Mehr als 4 chromatische Farben in einer Palette.
- **DON'T**: Rein weisse Hintergruende ohne Textur oder Tiefe. Off-White oder subtile Gradienten bevorzugen.

### Layout-Innovationen
- **DO**: Asymmetrische Grid-Layouts -- bewusst das 12-Spalten-Raster brechen.
- **DO**: Bento-Grid-Layouts fuer Feature-Praesentationen (Apple-Muster).
- **DO**: Full-Bleed-Sektionen im Wechsel mit eingeengten Inhalten fuer Rhythmus.
- **DON'T**: Starre Bootstrap-Grids ohne visuelle Spannung.
- **DON'T**: Horizontales Scrollen als primaere Navigation (Ausnahme: Galerie-Kontexte).

### Interaktionsmuster
- **DO**: Cursor-Interaktionen: Custom Cursor, Hover-Reveals, magnetische Buttons.
- **DO**: Mikro-Interaktionen auf jedem interaktiven Element (Hover/Focus/Active-States).
- **DO**: Smooth-Scroll mit Lenis oder nativem CSS scroll-behavior.
- **DON'T**: Natuerliches Scroll-Verhalten hijacken ohne klaren Mehrwert.
- **DON'T**: Click-Targets unter 44x44px.

## Patterns

Detaillierte Pattern-Beschreibungen: siehe `references/patterns.md`

| Pattern | Einsatz | Referenz |
|---|---|---|
| Immersive Hero | Landing Pages, Portfolios, Brand Sites | SOM CSSDA 8.56, Detroit Paris 8.41 |
| Scroll-Storytelling | Produkt-Launches, Case Studies | Scroll-Position-gebundene Animationen |
| Bento-Grid Dashboard | Feature-Uebersichten, SaaS-Landing-Pages | Vercel Ship, Notion |
| Dark Canvas | Tech-Produkte, Developer Tools | #0a0a0a bis #1a1a1a Hintergrund |
| Kinetic Typography | Brand-Sites, Event-Pages | Darknode CSSDA 8.38 |
| AI-Native Interface | SaaS mit KI, Agent-Anwendungen | Cmd+K als KI-Zugang |
| Micro-Animation System | Jede professionelle Web-App | Motion-Token-System |

## Anti-Patterns

1. **Ueberladene Animationen** -- Wenn alles animiert ist, ist nichts hervorgehoben. Priorisiere: Hero-Eintritt > Scroll-Reveals > Hover-States > Dekorative Motion.
2. **Generischer Gradient-Hintergrund** -- Der lila-blau-Gradient ist ausgereizt. Markenspezifische Farbgebung statt Trend-Kopie.
3. **Fake-3D ohne Zweck** -- WebGL-Szenen ohne inhaltlichen Mehrwert verschwenden Ladezeit und Batterie.
4. **Copy-Paste von Awwwards-Gewinnern** -- Trends adaptieren, nicht kopieren.
5. **Barrierefreiheit ignorieren** -- Kein Award-Gewinner ohne Tastatur-Navigation und Screen-Reader-Kompatibilitaet.
6. **Mobile als Nachgedanke** -- Responsive ist Pflicht. Sites, die nur auf Desktop beeindrucken, scheitern bei UX-Bewertung.
7. **Autoplay-Video mit Ton** -- Stummgeschaltetes Hintergrundvideo oder nutzerinitiiertes Playback.
8. **Uebermaessige Scroll-Entfuehrung** -- Natuerliches Scroll-Verhalten komplett ueberschreiben kostet Orientierung und Kontrolle.

## Checkliste

- [ ] Hero-Bereich hat klare Animation mit narrativem Zweck
- [ ] Typografie: maximal 2 Familien, davon eine expressive Display-Schrift
- [ ] Farbpalette: maximal 4 chromatische Farben plus Neutraltoene
- [ ] Dark Mode implementiert oder bewusst als Primaer-Theme gewaehlt
- [ ] Scroll-Animationen nutzen IntersectionObserver oder ScrollTimeline
- [ ] Alle interaktiven Elemente haben Hover/Focus/Active-States
- [ ] Animationen respektieren prefers-reduced-motion
- [ ] Layout bricht bewusst Raster fuer visuelle Spannung
- [ ] Mobile-Version eigenstaendig gestaltet, nicht nur responsive geschrumpft
- [ ] Keine Stock-Fotografie in Hero-Bereichen
- [ ] Alle Animationen laufen mit 60fps (kein Layout-Thrashing)
- [ ] Skeleton-Screens fuer asynchrone Ladezustaende
- [ ] Ladezeit unter 3 Sekunden bei 3G-Simulation

## Querverweise

- `ui-patterns` -- Konkrete UI-Patterns, die diese Trends umsetzen
- `visual-direction` -- Farbpaletten, Schriftpaarungen, Kompositionsdetails
- `component-patterns` -- Technische Komponentenstruktur (21st.dev SDK)
- `agent-ui-design` -- KI-Interface-Trends und Agent-UX
- `web-typography` -- Typografie-System und Skalierung
- `color-theory` -- Farbsystem-Grundlagen und Token-Struktur
- `accessibility` -- Barrierefreiheit als Voraussetzung fuer Award-Wuerdigkeit
- `responsive-design` -- Mobile-Strategien und Breakpoint-Systeme
