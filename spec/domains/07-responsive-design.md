# Domain: Responsive Design

> Breakpoints, fluide Layouts, Mobile-First-Strategie, Content-Choreographie und geraeteuebergreifende Optimierung.

## Prinzipien

1. **Mobile First, Content First**: Beginne mit dem kleinsten Viewport und dem wichtigsten Inhalt. Erweitere progressiv fuer groessere Screens. Was auf 320px nicht funktioniert, hat auf 1920px nichts verloren.
2. **Inhalt bestimmt Breakpoints**: Setze Breakpoints dort, wo das Design bricht -- nicht bei Geraetebreiten. "Start with the small screen first, then expand until it looks like shit. Time for a breakpoint!" (Stephen Hay).
3. **Flexibilitaet ueber Perfektion**: Websites muessen nicht pixelgenau sein. Sie muessen auf jedem Geraet gut aussehen und gut bedienbar sein.
4. **Drei Bausteine**: Responsive Design besteht aus flexiblem Layout, Media Queries/Breakpoints und flexiblen Medien. Ergaenze flexible Typografie als vierten Baustein.
5. **Content-Choreographie**: Inhalte muessen sich nicht nur in der Groesse, sondern in Anordnung, Priorisierung und Praesentation an den Viewport anpassen.
6. **Progressive Enhancement**: Baue eine solide Basis fuer alle Geraete und erweitere progressiv fuer leistungsfaehigere Systeme.

## Regeln

### DO: Fluides Grid verwenden
- VERWENDE prozentuale Breiten statt fixer Pixelwerte fuer Spalten.
- NUTZE CSS Grid fuer komplexe zweidimensionale Layouts.
- NUTZE Flexbox fuer eindimensionale Anordnungen (Reihen oder Spalten).
- SETZE eine max-width fuer den Gesamtcontainer, um auf sehr grossen Screens keine endlose Breite zu erzeugen.
- BEVORZUGE ein 12-Spalten-Rastersystem als Ausgangsbasis.
- **Rationale**: Fluide Grids nutzen den verfuegbaren Platz optimal und passen sich stufenlos an.

### DO: Mobile-First im CSS umsetzen
- SCHREIBE Basis-CSS fuer den kleinsten Viewport.
- ERWEITERE mit min-width Media Queries fuer groessere Screens.
- VERMEIDE max-width Media Queries als primaere Strategie (das ist Desktop-First).
- **Rationale**: Mobile-First erzwingt Priorisierung der Inhalte und liefert bessere Performance auf schwachen Geraeten.

```css
/* Basis: Mobile */
.container { padding: 1rem; }

/* Tablet aufwaerts */
@media (min-width: 768px) {
  .container { padding: 2rem; }
}

/* Desktop aufwaerts */
@media (min-width: 1024px) {
  .container { max-width: 1200px; margin: 0 auto; }
}
```

### DO: Responsive Images implementieren
- VERWENDE das srcset-Attribut mit verschiedenen Bildgroessen.
- NUTZE das picture-Element fuer Art-Direction (verschiedene Bildausschnitte je Viewport).
- SETZE width und height Attribute fuer Layout-Stabilitaet (CLS vermeiden).
- IMPLEMENTIERE Lazy Loading mit loading="lazy" fuer Bilder unterhalb des Folds.
- KOMPRIMIERE Bilder in modernen Formaten (WebP, AVIF).
- **Rationale**: Bilder sind der groesste Performance-Faktor. Falsche Bildgroessen verschwenden Bandbreite.

### DO: Breakpoints sinnvoll setzen
- DEFINIERE Breakpoints anhand des Inhalts, nicht anhand spezifischer Geraete.
- NUTZE als Orientierung: 320-480px (Smartphone), 768px (Tablet), 1024px (Desktop), 1440px+ (Widescreen).
- TESTE zwischen den Breakpoints, ob das Layout stabil bleibt.
- SETZE maximal 4-5 Haupt-Breakpoints. Zu viele Breakpoints erhoehen Komplexitaet ohne Mehrwert.
- **Rationale**: Geraetelandschaft ist zu fragmentiert fuer geraetespezifische Breakpoints.

### DO: Touch-Optimierung sicherstellen
- DIMENSIONIERE Touch-Targets auf mindestens 44x44px.
- HALTE ausreichend Abstand zwischen klickbaren Elementen (mindestens 8px).
- ERSETZE Hover-Interaktionen durch Tap/Click-Alternativen auf Touch-Geraeten.
- VERMEIDE Drag-and-Drop als einzige Interaktion.
- **Rationale**: Mobile Nutzer bedienen mit dem Finger, nicht mit der Maus. Ungenauere Eingabe erfordert groessere Ziele.

### DO: Responsive Typografie einsetzen
- VERWENDE relative Einheiten (rem, em, clamp()) statt fixer Pixelwerte.
- IMPLEMENTIERE fluid typography mit clamp() fuer stufenlose Skalierung.
- PASSE Zeilenlaenge an den Viewport an (optimal: 45-75 Zeichen pro Zeile).
- **Rationale**: Lesbarkeit haengt vom Verhaeltnis von Schriftgroesse zu Viewport ab.

```css
h1 { font-size: clamp(1.75rem, 4vw, 3rem); }
p  { font-size: clamp(1rem, 1.5vw, 1.25rem); }
```

### DON'T: Inhalte fuer Mobile einfach ausblenden
- VERSTECKE keine Inhalte per display:none nur fuer Mobile. Wenn Inhalte auf Mobile nicht noetig sind, sind sie vermutlich auch auf Desktop unnoetig.
- PASSE stattdessen die Darstellung an: kuerzere Texte, andere Anordnung, kompaktere Komponenten.
- **Rationale**: Ausgeblendete Inhalte werden trotzdem geladen und verbrauchen Bandbreite.

### DON'T: Horizontal scrollen erzwingen
- STELLE SICHER, dass kein Element breiter als der Viewport ist.
- TESTE auf 320px Breite als Minimum.
- VERWENDE overflow-x: hidden nur als letzte Notloesung, nicht als Standard.
- **Rationale**: Horizontales Scrollen ist auf Mobilgeraeten extrem stoerend und ein Zeichen fuer ein defektes Layout.

### DON'T: Hamburger-Menu auf Desktop verwenden
- ZEIGE die Hauptnavigation auf grossen Bildschirmen sichtbar an.
- RESERVIERE das Hamburger-Icon fuer Viewports, wo die Navigation nicht mehr horizontal passt.
- **Rationale**: Versteckte Navigation auf Desktop senkt die Auffindbarkeit und die Conversion.

## Patterns

### Pattern: Responsive Layout (Fluid Grid)
**Wann**: Fuer jedes neue Webprojekt als Standard.
**Was**: 12-Spalten-Grid mit prozentualen Breiten. CSS Grid fuer Seitenstruktur, Flexbox fuer Komponentenlayout. Breakpoints bei 768px und 1024px als Minimum.

### Pattern: Content-Choreographie
**Wann**: Wenn Inhalte auf verschiedenen Viewports unterschiedlich priorisiert werden muessen.
**Was**: Definiere fuer jede Seite die Inhaltsreihenfolge pro Viewport. Mobile zeigt das Wichtigste zuerst. Desktop kann Spalten-Layouts nutzen, um Sekundaerinhalte neben Primaerinhalt zu zeigen.

### Pattern: Responsive Navigation (Hamburger + Full)
**Wann**: Bei jeder Website mit mehr als 3 Hauptnavigationspunkten.
**Was**: Volle horizontale Navigation auf Desktop. Hamburger-Icon mit Slide-in oder Fullscreen-Overlay auf Mobile. Breakpoint bei dem die Navigation umbricht, nicht bei einer festen Geraetebreite.

### Pattern: Card-Layout
**Wann**: Fuer gleichwertige Inhaltseinheiten (Blog-Beitraege, Produkte, Team-Mitglieder).
**Was**: Cards in einem flexiblen Grid, das automatisch von 3+ Spalten auf 1 Spalte umbricht. Jede Card hat identische Struktur (Bild, Titel, Kurztext, CTA).

### Pattern: Adaptive Images (Art Direction)
**Wann**: Wenn ein Bild auf Mobile einen anderen Ausschnitt zeigen soll als auf Desktop.
**Was**: Nutze das picture-Element mit source-Elementen fuer verschiedene Viewports. Zeige auf Mobile z.B. einen engen Portraet-Ausschnitt, auf Desktop das volle Querformat-Bild.

### Pattern: Sticky Header mit Scroll-Verhalten
**Wann**: Bei Seiten mit viel Scroll-Tiefe.
**Was**: Header wird bei Scroll nach unten ausgeblendet, bei Scroll nach oben wieder eingeblendet. Auf Mobile: kompakte Version des Headers (nur Logo + Hamburger). Auf Desktop: volle Navigation.

## Anti-Patterns

### Anti-Pattern: Device-Targeting statt Content-Breakpoints
**Problem**: Breakpoints auf exakte Geraetebreiten (375px fuer iPhone, 768px fuer iPad).
**Warum schlecht**: Die Geraetelandschaft ist zu fragmentiert. Neue Geraete passen nicht ins Schema.
**Loesung**: Breakpoints dort setzen, wo das Layout bricht, unabhaengig vom Geraet.

### Anti-Pattern: Desktop-Design nachtraeglich responsive machen (Retrofitting)
**Problem**: Ein Desktop-Design wird nachtraeglich mit Media Queries fuer Mobile angepasst.
**Warum schlecht**: Fuehrt zu versteckten Inhalten, schlechter Performance und Kompromiss-Loesungen.
**Loesung**: Von Anfang an responsive und Mobile-First denken.

### Anti-Pattern: Fixe Pixel-Layouts
**Problem**: Spaltenbreiten und Abstaende in fixen Pixelwerten.
**Warum schlecht**: Layout bricht bei unerwarteten Viewportgroessen.
**Loesung**: Prozentuale Breiten, rem/em fuer Abstaende, clamp() fuer Schriftgroessen.

### Anti-Pattern: Viewport-Meta-Tag fehlt
**Problem**: Kein `<meta name="viewport" content="width=device-width, initial-scale=1">`.
**Warum schlecht**: Mobile Browser rendern die Seite in Desktop-Breite und skalieren herunter.
**Loesung**: Viewport-Meta-Tag in jedes HTML-Dokument.

## Checkliste

### Layout
- [ ] 12-Spalten-Grid oder gleichwertig flexibles Rastersystem
- [ ] Prozentuale Spaltenbreiten, keine fixen Pixel
- [ ] max-width fuer Container gesetzt (z.B. 1200-1440px)
- [ ] CSS Grid und/oder Flexbox statt Float-Layouts
- [ ] Kein horizontales Scrollen auf irgendeinem Viewport

### Breakpoints
- [ ] Mobile-First-Ansatz (min-width Media Queries)
- [ ] Mindestens 3 Breakpoints definiert (Mobile, Tablet, Desktop)
- [ ] Breakpoints vom Inhalt bestimmt, nicht von Geraeten
- [ ] Layout zwischen Breakpoints getestet und stabil

### Bilder & Medien
- [ ] srcset mit mindestens 3 Groessen fuer jedes wichtige Bild
- [ ] WebP oder AVIF als primaeres Bildformat
- [ ] loading="lazy" fuer Bilder unterhalb des Folds
- [ ] width und height Attribute gesetzt (CLS-Vermeidung)
- [ ] Videos und iframes responsive eingebettet (aspect-ratio oder padding-top-Trick)

### Typografie
- [ ] Schriftgroessen in rem oder clamp()
- [ ] Zeilenlaenge auf allen Viewports zwischen 45-75 Zeichen
- [ ] Zeilenhoehe angemessen (1.4-1.6 fuer Fliesstext)

### Navigation
- [ ] Sichtbare Navigation auf Desktop
- [ ] Hamburger-Icon auf Mobile mit zugaenglichem Overlay
- [ ] Touch-Targets mindestens 44x44px
- [ ] Ausreichend Abstand zwischen klickbaren Elementen

### Performance
- [ ] Lighthouse Mobile-Score ueber 90
- [ ] Keine Desktop-Assets auf Mobile geladen
- [ ] Critical CSS inline im Head
- [ ] Viewport-Meta-Tag vorhanden

### Testing
- [ ] Getestet auf 320px, 768px, 1024px, 1440px Breite
- [ ] Getestet im Quer- und Hochformat
- [ ] Getestet mit echten Geraeten (nicht nur Browser-DevTools)
- [ ] Touch-Interaktionen auf echtem Touchscreen geprueft

## Querverweise

- [06-usability.md](06-usability.md) -- Usability-Anforderungen, die responsive erfuellt werden muessen
- [08-navigation.md](08-navigation.md) -- Responsive Navigation im Detail
- [09-images-media.md](09-images-media.md) -- Bildoptimierung und responsive Bildstrategien
- [03-typography.md](03-typography.md) -- Responsive Typografie-Regeln
- [05-accessibility.md](05-accessibility.md) -- Touch-Optimierung und mobile Barrierefreiheit

## Quellen

- webdesign-journal.de: "Responsive Webdesign -- Die umfassende Anleitung fuer eine responsive Website" (Hauptquelle fuer Workflow, Techniken, Breakpoints, Layout-Ansaetze)
- webdesign-journal.de: "Website-Navigation optimieren" (Responsive Navigation-Patterns)
- SiteInspire: Award-winning responsive Layouts als Pattern-Referenz
- Godly: Moderne responsive Animationskonzepte
- Ethan Marcotte: "Responsive Web Design" (A List Apart, 2010 -- referenziert als Ursprungskonzept)
