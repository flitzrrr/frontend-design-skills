# Domain: UI Design

> Layouts, Komponenten, visuelle Hierarchie, Raster, Designsysteme

## Prinzipien

### 1. Nutzerzentriertes Design ueber Aesthetik
Jede Gestaltungsentscheidung muss sich an den Beduerfnissen der Zielgruppe orientieren. Ein Interface, das visuell beeindruckt aber schlecht bedienbar ist, hat versagt.

### 2. Visuelle Hierarchie bestimmt die Wahrnehmung
Groesse, Farbe, Kontrast und Position steuern, was Nutzer zuerst sehen. Ohne bewusste Hierarchie entsteht visuelles Chaos. Jede Seite braucht genau EINEN primaeren Fokuspunkt.

### 3. Konsistenz erzeugt Vertrauen
Gleiche Elemente muessen ueberall gleich aussehen und sich gleich verhalten. Inkonsistenz erhoet die kognitive Last und untergreabt das Nutzervertrauen.

### 4. Reduktion ist Staerke
Jedes Element, das keinen messbaren Zweck erfuellt, muss entfernt werden. Whitespace ist kein verschwendeter Platz -- er verbessert Lesbarkeit, Fokus und Atemraum im Layout.

### 5. Das Raster ist das Fundament
Ohne Grid-System kein professionelles Layout. Das Raster erzwingt Ausrichtung, schafft Rhythmus und macht Responsive Design moeglich.

### 6. Kontrastte lenken den Blick
Kontraste in Farbe, Groesse, Form und Position sind das primaere Werkzeug fuer Aufmerksamkeitssteuerung und Interaktions-Signalisierung.

## Regeln

### Layout & Raster

- **DO**: Verwende ein 12-Spalten-Grid als Basis fuer Desktop-Layouts. Es bietet maximale Flexibilitaet (teilbar durch 2, 3, 4, 6).
- **DO**: Setze konsistente Abstaende mit einem 8px-Baseline-Grid (8, 16, 24, 32, 48, 64px). Alle Abstaende, Paddings und Margins muessen Vielfache von 8px sein.
- **DO**: Definiere eine maximale Inhaltsbreite (1200-1440px). Vollbreite ohne Begrenzung ueberfordert das Auge.
- **DON'T**: Mische verschiedene Grid-Systeme innerhalb einer Anwendung.
- **DON'T**: Platziere mehr als 3-4 primaere Inhaltsbloecke nebeneinander auf Desktop. Auf Mobile maximal 1-2.

### Visuelle Hierarchie

- **DO**: Nutze mindestens 3 Hierarchie-Stufen: primaer (Headline/Hero), sekundaer (Subheadline/Features), tertiaer (Body/Details).
- **DO**: Schaffe Kontraste durch Groessenverhaeltnisse: Das wichtigste Element sollte mindestens 1.5x groesser sein als das zweitwichtigste.
- **DON'T**: Verwende mehr als 3 verschiedene Schriftgroessen in einem Viewport-Bereich. Das erzeugt Unruhe.
- **DON'T**: Setze mehrere gleichwertige Call-to-Actions in denselben Sichtbereich. Ein primaerer CTA pro Viewport.

### Komponenten

- **DO**: Verwende etablierte UI-Patterns fuer Standardinteraktionen (Login, Suche, Navigation, Formulare). Nutzer erwarten bekannte Muster.
- **DO**: Gestalte Input-Elemente (Buttons, Felder, Dropdowns) mit klaren Zustaenden: default, hover, focus, active, disabled, error.
- **DO**: Nutze Fortschrittsanzeigen bei mehrstufigen Prozessen. Sie reduzieren Abbruchraten nachweislich.
- **DO**: Setze Akkordeon-Menues ein, um lange Inhalte auf Landingpages strukturiert zugaenglich zu machen, ohne den Nutzer zu ueberfordern.
- **DON'T**: Erfinde neue Interaktionsmuster fuer Standardaufgaben (z.B. unkonventionelle Checkboxen oder verschachtelte Dropdowns).
- **DON'T**: Verwende Lazy Registration nur fuer E-Commerce. Registrierungs-Huerden gehoeren so spaet wie moeglich in den Nutzerfluss.

### Whitespace & Abstaende

- **DO**: Verwende grosszuegigen Whitespace zwischen Sektionen (mindestens 64-96px vertikal auf Desktop).
- **DO**: Gruppiere zusammengehoerige Elemente mit engem Abstand und trenne verschiedene Gruppen mit grossem Abstand (Gestaltgesetz der Naehe).
- **DON'T**: Fuelle freien Raum mit dekorativen Elementen. Whitespace ist ein bewusstes Gestaltungsmittel.

### Styleguide & Design Tokens

- **DO**: Erstelle einen UI-Styleguide vor der Implementierung. Er definiert: Farben, Typografie, Icons, Buttons, Spacing, Formen.
- **DO**: Verwende Design Tokens (benannte Variablen) fuer alle wiederverwendbaren Werte: `--color-primary`, `--spacing-lg`, `--font-heading`.
- **DON'T**: Verwende Magic Numbers (hart kodierte Pixel-Werte) statt Token-Referenzen.

## Patterns

### Hero-Section
**Wann**: Startseiten, Landing Pages, Produktseiten.
**Aufbau**: Grossflaechiges Visual (Bild/Video/Illustration) + praegnante Headline + Subline + primaerer CTA. Maximal 7 Woerter in der Headline. CTA-Button in Kontrastfarbe.
**Hinweis**: Der Hero ist der erste und staerkste Eindruck -- er muss in unter 3 Sekunden kommunizieren, worum es geht.

### Card-Layout (Bento Grid)
**Wann**: Feature-Uebersichten, Portfolios, Blog-Listen, Dashboards.
**Aufbau**: Modulare Karten in einem Grid. Jede Karte ist eine abgeschlossene Informationseinheit mit optionalem Bild, Titel, Kurztext und CTA. Karten koennen unterschiedliche Groessen haben (Bento-Stil) fuer visuelle Dynamik.
**Hinweis**: Maximale Anzahl Karten im initialen Viewport: 6-9 auf Desktop, 2-3 auf Mobile.

### Split-Screen
**Wann**: Produkt-Darstellung, Vergleiche, Storytelling.
**Aufbau**: Zwei gleichwertige Haelften -- eine visuell (Bild/Video), eine textlich. Auf Mobile untereinander stapeln.

### Sticky-Navigation
**Wann**: Lange Seiten mit mehreren Sektionen.
**Aufbau**: Header oder Sub-Navigation bleibt beim Scrollen sichtbar. Aktiver Bereich wird markiert. Hoeehe maximal 64px um Inhaltsflaeche nicht zu beschneiden.

### Modale & Overlays
**Wann**: Bestaetigung kritischer Aktionen, Detail-Ansichten, Formulare.
**Aufbau**: Zentriertes Overlay mit abgedunkeltem Hintergrund. Klarer Schliessen-Button (X oben rechts). Fokus-Trap fuer Barrierefreiheit. Escape-Taste schliesst das Modal.

## Anti-Patterns

### Ueberladene Interfaces
Zu viele Elemente, zu wenig Whitespace, konkurrierende CTAs. Ergebnis: Entscheidungslaaehmung beim Nutzer (Paradox of Choice). **Loesung**: Priorisiere. Eine Seite = ein Hauptziel.

### Inkonsistente Stile
Buttons, die auf verschiedenen Seiten anders aussehen. Unterschiedliche Abstaende ohne System. Verschiedene Icon-Stile gemischt. **Loesung**: Styleguide erstellen und durchsetzen.

### Dark Patterns
Manipulative Gestaltung (versteckte Abmelde-Buttons, Confirm Shaming, erzwungene Upsells). **Loesung**: Ethisches Design -- jede Interaktion muss transparent und im Nutzerinteresse sein.

### Carousel als Content-Strategie
Automatisch rotierende Karussells auf Startseiten. Studien zeigen: Nur das erste Slide wird wahrgenommen (< 1% Klickrate auf Slides 2+). **Loesung**: Statischen Hero oder manuell gesteuerte Tabs verwenden.

### Scroll-Hijacking
Uebernahme des natuerlichen Scroll-Verhaltens (z.B. horizontales Scrollen, animierte Sektionswechsel). Desorientiert Nutzer. **Loesung**: Natuerliches Scroll-Verhalten beibehalten. Scroll-Animationen nur subtil und ohne Steuerungsentzug.

## Checkliste

- [ ] Raster definiert: 12-Spalten-Grid mit 8px-Baseline?
- [ ] Maximale Inhaltsbreite gesetzt (1200-1440px)?
- [ ] Visuelle Hierarchie pruefbar: Primaer-, Sekundaer-, Tertiaer-Stufe erkennbar?
- [ ] Nur EIN primaerer CTA pro Viewport?
- [ ] Alle Komponenten haben definierte Zustaende (default, hover, focus, active, disabled, error)?
- [ ] Whitespace zwischen Sektionen konsistent und grosszuegig (min. 64px)?
- [ ] Styleguide/Design Tokens vorhanden und angewendet?
- [ ] Keine Magic Numbers -- alle Werte referenzieren Tokens?
- [ ] Kein Scroll-Hijacking oder Auto-Carousel?
- [ ] Dark Patterns ausgeschlossen?
- [ ] Fortschrittsanzeige bei mehrstufigen Prozessen vorhanden?
- [ ] Modale haben Fokus-Trap und Escape-Schliessen?
- [ ] Lazy Registration: Registrierung erst so spaet wie moeglich im Nutzerfluss?

## Querverweise

- [03-Typografie](03-typography.md) -- Schriftwahl und -groessen fuer die Hierarchie
- [04-Farbtheorie](04-color-theory.md) -- Farbsysteme und Kontrastregeln
- [05-Barrierefreiheit](05-accessibility.md) -- WCAG-Konformitaet aller UI-Komponenten
- [06-Usability](06-usability.md) -- Heuristiken fuer Benutzerfreundlichkeit
- [07-Responsive Design](07-responsive-design.md) -- Grid-Verhalten ueber Breakpoints
- [16-Design-Trends](16-design-trends.md) -- Aktuelle preisgekroente UI-Patterns
- [19-Komponentenarchitektur](19-component-architecture.md) -- Technische Komponentenumsetzung

## Quellen

- webdesign-journal.de: "UI Design -- Der Leitfaden fuer ein modernes User Interface Design" (Hauptquelle: Elemente, Workflow, Prinzipien, Patterns)
- webdesign-journal.de: Verlinkungen zu Styleguide, visuelle Hierarchie, UX-Gesetze, Designkontraste
- Awwwards: Aktuelle preisgekroente Websites (Hero-Patterns, Split-Screens, Bento Grids aus Award-Winnern wie clay.global, antinomy.studio, doubleplay.studio)
- Dribbble: Trending UI-Designs (Dashboard-Patterns, SaaS-Layouts, Card-Systeme)
- Behance: Aktuelle UI/UX-Projekte (Corporate Websites, E-Commerce-Patterns)
