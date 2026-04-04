---
name: responsive-design
description: Mobile-First-Strategie, Breakpoints, fluide Layouts, Content-Choreographie und geraeteuebergreifende Optimierung mit CSS Grid, Flexbox und modernen responsive Techniken.
---

# Responsive Design

> Beginne mit dem kleinsten Viewport und dem wichtigsten Inhalt. Erweitere progressiv. Was auf 320px nicht funktioniert, hat auf 1920px nichts verloren.

## Anwendungsbereich

Verwende diesen Skill wenn du:
- Ein Layout fuer verschiedene Viewports und Geraete entwirfst
- Breakpoints definierst oder ueberpruefst
- Mobile-First CSS-Strategien umsetzt
- Responsive Images und Medien implementierst
- Touch-Optimierung sicherstellen musst
- Responsive Typografie einrichtest

## Prinzipien

### 1. Mobile First, Content First
Beginne mit dem kleinsten Viewport und dem wichtigsten Inhalt. Erweitere progressiv fuer groessere Screens.

### 2. Inhalt bestimmt Breakpoints
Setze Breakpoints dort, wo das Design bricht -- nicht bei Geraetebreiten. "Start with the small screen first, then expand until it looks like shit. Time for a breakpoint!" (Stephen Hay).

### 3. Flexibilitaet ueber Perfektion
Websites muessen nicht pixelgenau sein. Sie muessen auf jedem Geraet gut aussehen und gut bedienbar sein.

### 4. Vier Bausteine
Responsive Design besteht aus flexiblem Layout, Media Queries, flexiblen Medien und flexibler Typografie.

### 5. Content-Choreographie
Inhalte passen sich nicht nur in der Groesse, sondern in Anordnung, Priorisierung und Praesentation an den Viewport an.

### 6. Progressive Enhancement
Baue eine solide Basis fuer alle Geraete und erweitere progressiv fuer leistungsfaehigere Systeme.

## Regeln

### DO: Fluides Grid verwenden
- VERWENDE prozentuale Breiten statt fixer Pixelwerte.
- NUTZE CSS Grid fuer zweidimensionale Layouts, Flexbox fuer eindimensionale.
- SETZE eine max-width fuer den Gesamtcontainer (z.B. 1200-1440px).
- BEVORZUGE ein 12-Spalten-Rastersystem als Ausgangsbasis.

### DO: Mobile-First im CSS umsetzen
- SCHREIBE Basis-CSS fuer den kleinsten Viewport.
- ERWEITERE mit `min-width` Media Queries fuer groessere Screens.
- VERMEIDE `max-width` Media Queries als primaere Strategie (das ist Desktop-First).

### DO: Responsive Images implementieren
- VERWENDE `srcset` mit mindestens 3 Bildgroessen (400px, 800px, 1200px).
- NUTZE das `picture`-Element fuer Art-Direction.
- SETZE `width` und `height` Attribute fuer CLS-Vermeidung.
- IMPLEMENTIERE `loading="lazy"` fuer Bilder unterhalb des Folds.
- KOMPRIMIERE in WebP oder AVIF.

### DO: Breakpoints sinnvoll setzen
- DEFINIERE Breakpoints anhand des Inhalts, nicht anhand spezifischer Geraete.
- Orientierung: 320-480px (Smartphone), 768px (Tablet), 1024px (Desktop), 1440px+ (Widescreen).
- TESTE zwischen den Breakpoints, ob das Layout stabil bleibt.
- SETZE maximal 4-5 Haupt-Breakpoints.

### DO: Touch-Optimierung sicherstellen
- DIMENSIONIERE Touch-Targets auf mindestens 44x44px.
- HALTE mindestens 8px Abstand zwischen klickbaren Elementen.
- ERSETZE Hover-Interaktionen durch Tap/Click-Alternativen auf Touch-Geraeten.
- VERMEIDE Drag-and-Drop als einzige Interaktion.

### DO: Responsive Typografie einsetzen
- VERWENDE relative Einheiten (rem, em, `clamp()`).
- IMPLEMENTIERE fluid typography mit `clamp()` fuer stufenlose Skalierung.
- PASSE Zeilenlaenge an den Viewport an (optimal: 45-75 Zeichen pro Zeile).

### DON'T: Inhalte fuer Mobile einfach ausblenden
- VERSTECKE keine Inhalte per `display:none` nur fuer Mobile.
- PASSE stattdessen die Darstellung an: kuerzere Texte, andere Anordnung, kompaktere Komponenten.

### DON'T: Horizontal scrollen erzwingen
- STELLE SICHER, dass kein Element breiter als der Viewport ist.
- TESTE auf 320px Breite als Minimum.
- VERWENDE `overflow-x: hidden` nur als letzte Notloesung.

### DON'T: Hamburger-Menu auf Desktop verwenden
- ZEIGE die Hauptnavigation auf grossen Bildschirmen sichtbar an.
- RESERVIERE das Hamburger-Icon fuer Viewports, wo die Navigation nicht horizontal passt.

## Patterns

### Responsive Layout (Fluid Grid)
12-Spalten-Grid mit prozentualen Breiten. CSS Grid fuer Seitenstruktur, Flexbox fuer Komponentenlayout. Breakpoints bei 768px und 1024px als Minimum. Details und Code-Beispiele siehe `references/fluid-grid.md`.

### Content-Choreographie
Definiere fuer jede Seite die Inhaltsreihenfolge pro Viewport. Mobile zeigt das Wichtigste zuerst. Desktop nutzt Spalten-Layouts fuer Sekundaerinhalte neben Primaerinhalt.

### Card-Layout
Fuer gleichwertige Inhaltseinheiten (Blog-Beitraege, Produkte, Team). Cards in flexiblem Grid, das automatisch von 3+ Spalten auf 1 Spalte umbricht. Jede Card hat identische Struktur (Bild, Titel, Kurztext, CTA).

### Sticky Header mit Scroll-Verhalten
Bei Seiten mit viel Scroll-Tiefe: Header bei Scroll nach unten ausblenden, bei Scroll nach oben wieder einblenden. Auf Mobile: kompakte Version (Logo + Hamburger). Auf Desktop: volle Navigation.

### Responsive Navigation
Volle horizontale Navigation auf Desktop. Hamburger-Icon mit Slide-in oder Fullscreen-Overlay auf Mobile. Breakpoint dort, wo die Navigation umbricht.

## Anti-Patterns

### Device-Targeting statt Content-Breakpoints
Breakpoints auf exakte Geraetebreiten (375px fuer iPhone, 768px fuer iPad). Die Geraetelandschaft ist zu fragmentiert. **Loesung:** Breakpoints dort setzen, wo das Layout bricht.

### Desktop-Design nachtraeglich responsive machen
Ein Desktop-Design wird nachtraeglich mit Media Queries angepasst. Fuehrt zu versteckten Inhalten und Kompromiss-Loesungen. **Loesung:** Von Anfang an responsive und Mobile-First denken.

### Fixe Pixel-Layouts
Spaltenbreiten und Abstaende in fixen Pixelwerten. Layout bricht bei unerwarteten Viewports. **Loesung:** Prozentuale Breiten, rem/em, `clamp()`.

### Viewport-Meta-Tag fehlt
Kein `<meta name="viewport" content="width=device-width, initial-scale=1">`. Mobile Browser rendern in Desktop-Breite. **Loesung:** Viewport-Meta-Tag in jedes HTML-Dokument.

## Checkliste

### Layout
- [ ] Flexibles Rastersystem (12-Spalten oder gleichwertig)
- [ ] Prozentuale Spaltenbreiten, keine fixen Pixel
- [ ] max-width fuer Container gesetzt
- [ ] Kein horizontales Scrollen auf irgendeinem Viewport

### Breakpoints
- [ ] Mobile-First-Ansatz (min-width Media Queries)
- [ ] Mindestens 3 Breakpoints (Mobile, Tablet, Desktop)
- [ ] Breakpoints vom Inhalt bestimmt, nicht von Geraeten
- [ ] Layout zwischen Breakpoints stabil

### Bilder und Medien
- [ ] srcset mit mindestens 3 Groessen
- [ ] WebP oder AVIF als primaeres Format
- [ ] loading="lazy" unterhalb des Folds
- [ ] width und height Attribute gesetzt

### Typografie
- [ ] Schriftgroessen in rem oder clamp()
- [ ] Zeilenlaenge 45-75 Zeichen auf allen Viewports

### Navigation und Touch
- [ ] Sichtbare Navigation auf Desktop
- [ ] Touch-Targets mindestens 44x44px
- [ ] Ausreichend Abstand zwischen klickbaren Elementen

### Performance und Testing
- [ ] Lighthouse Mobile-Score ueber 90
- [ ] Viewport-Meta-Tag vorhanden
- [ ] Getestet auf 320px, 768px, 1024px, 1440px
- [ ] Getestet mit echten Geraeten

## Querverweise

- `usability` -- Usability-Anforderungen, die responsive erfuellt werden muessen
- `navigation-design` -- Responsive Navigation im Detail
- `images-media` -- Bildoptimierung und responsive Bildstrategien
- `web-typography` -- Responsive Typografie-Regeln
- `accessibility` -- Touch-Optimierung und mobile Barrierefreiheit
