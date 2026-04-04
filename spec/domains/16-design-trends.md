# Domain: Design-Trends

> Aktuelle, preisgekroente Muster und aufkommende Techniken im Webdesign (Stand Q1/Q2 2026). Abgeleitet aus Analyse von Awwwards SOTD, CSSDA WOTD, CSS Winner, Godly und SiteInspire.

## Prinzipien

1. **Bewegung als Bedeutungstraeger** -- Animation ist kein Dekor, sondern vermittelt Hierarchie, Zustand und Narration. Preisgekroente Sites (CSSDA JPANEL 8.0+) setzen durchgehend auf scroll-getriebene und zustandsbasierte Motion.
2. **Typografie als Held** -- Uebergrosse, expressive Typografie dominiert Hero-Bereiche. Schrift IST das Layout, nicht nur Inhalt darin.
3. **Reduktion mit Tiefe** -- Minimalismus bleibt, aber mit subtiler Tiefe durch Schatten, Blur-Ebenen und Mikro-Texturen. Flat Design ist tot, Minimalismus lebt weiter.
4. **Dunkle Interfaces als Standard** -- Dark Mode ist nicht Option, sondern primaerer Designpfad. Helle Varianten sind Derivate.
5. **Scroll als Erzaehlform** -- Vertikales Scrollen ist die primaere Interaktion. Jeder Scroll-Abschnitt ist ein narrativer Beat.
6. **Authentizitaet ueber Stock** -- Echte Fotografie, handgemachte Elemente und Brand-spezifische Illustrationen ersetzen generische Assets.
7. **Performance als Feature** -- Schnelle Ladezeiten und fluessige 60fps-Animationen sind Voraussetzung fuer Awards, nicht Bonus.

## Regeln

### Motion und Animation

- **MACHE** scroll-getriggerte Animationen mit IntersectionObserver oder ScrollTimeline API. Awwwards-Gewinner wie SOM (SOTD Apr 2026) und Darknode (CSSDA 8.38) nutzen dies durchgehend.
- **MACHE** Uebergaenge zwischen Seitenzustaenden mit View Transitions API oder FLIP-Animationen. Kein harter Seitenwechsel.
- **MACHE** Ladeanimationen, die Markenidentitaet transportieren -- nicht generische Spinner.
- **VERMEIDE** Animation um der Animation willen. Jede Bewegung muss Zweck haben: Aufmerksamkeit lenken, Zustand zeigen, Hierarchie verdeutlichen.
- **VERMEIDE** parallax-Overload. Subtile Parallaxe (CSSDA-Tag "parallax") funktioniert, exzessive Ebenenverschiebung irritiert.
- **VERMEIDE** Animationen, die laenger als 400ms dauern, ausser bei narrativen Scroll-Sequenzen.

### Typografie-Trends

- **MACHE** Variable Fonts einsetzen fuer fliessende Gewichtsuebergaenge und responsive Typografie. Aktuelle Gewinner nutzen Woff2-Variable-Fonts.
- **MACHE** Display-Schriften in Hero-Bereichen gross (80px+) und kontrastreich. Portfolios wie Dave Holloway (CSSDA 8.04) und Carles Faus (CSSDA 8.13) zeigen dies.
- **MACHE** Schriftmischung: eine expressive Display-Schrift + eine neutrale Textschrift. Maximal 2 Familien.
- **VERMEIDE** mehr als 3 Schriftschnitte pro Seite. Performance und visuelle Kohaerenz leiden.
- **VERMEIDE** Systemschriften in Hero-Bereichen. Sie signalisieren mangelnde Gestaltungsabsicht.

### Farbe und Aesthetik

- **MACHE** monochrome oder stark reduzierte Paletten mit einem gezielten Akzent. Godly-Favoriten (Amie, Reflect, Status) arbeiten mit 2-3 Farben.
- **MACHE** Dunkle Hintergruende mit hohem Kontrast. Die Mehrheit der Godly-Featured-Sites und CSSDA-WOTD nutzt dunkle Themes.
- **MACHE** Farbe als funktionales Signal, nicht als Dekoration. Akzentfarbe = primaere Aktion.
- **VERMEIDE** Regenbogen-Paletten. Mehr als 4 chromatische Farben wirken unentschieden.
- **VERMEIDE** rein weisse Hintergruende ohne jede Textur oder Tiefe. Minimale Off-White-Toene oder subtile Gradienten sind zeitgemaesser.

### Layout-Innovationen

- **MACHE** asymmetrische Grid-Layouts. CSSDA-preisgekroente Sites wie Champion For Good Club (8.57) brechen bewusst das 12-Spalten-Raster.
- **MACHE** Bento-Grid-Layouts fuer Feature-Praesentationen. Dieses von Apple popularisierte Muster ist auf Godly und Awwwards allgegenwaertig.
- **MACHE** Full-Bleed-Sektionen im Wechsel mit eingeengten Inhalten fuer Rhythmus.
- **VERMEIDE** starre Bootstrap-Grids ohne visuelle Spannung. Gleichfoermige Spalten wirken generisch.
- **VERMEIDE** horizontales Scrollen als primaere Navigation (Ausnahme: Galerie-spezifische Kontexte).

### Interaktionsmuster

- **MACHE** Cursor-Interaktionen: Custom Cursor, Hover-Reveals, magnetische Buttons. Godly-Featured Sites (Lusion, Phantom, Metalab) setzen dies ein.
- **MACHE** Mikro-Interaktionen auf jedem interaktiven Element. Buttons, Links, Karten brauchen Hover/Focus/Active-States.
- **MACHE** Smooth-Scroll mit Lenis oder nativem CSS scroll-behavior.
- **VERMEIDE** Hijacking des natuerlichen Scroll-Verhaltens ohne klaren Mehrwert.
- **VERMEIDE** Click-Targets unter 44x44px. Preisgekroente UX (CSSDA UX-Score 8.0+) setzt auf grosszuegige Interaktionsflaechen.

## Patterns

### Immersive Hero
**Wann:** Landing Pages, Portfolios, Brand Sites.
**Was:** Vollbild-Hero mit grosser Typografie, subtiler Animation und einem einzigen CTA. Kein visuelles Rauschen. Beispiele: SOM Power (CSSDA 8.56), Detroit Paris (8.41).

### Scroll-Storytelling
**Wann:** Produkt-Launches, Case Studies, Markenerzaehlungen.
**Was:** Sequenzielle Abschnitte, die durch Scrollen aktiviert werden. Jeder Abschnitt enthuellt Content progressiv. Animationen sind an Scroll-Position gebunden.

### Bento-Grid Dashboard
**Wann:** Feature-Uebersichten, SaaS-Landing-Pages, Produkt-Highlights.
**Was:** Ungleichmaessig grosse Karten in Grid-Anordnung. Grosse Karte fuer Hauptfeature, kleinere fuer Nebenfeatures. Vercel Ship und Notion nutzen dieses Muster.

### Dark Canvas
**Wann:** Tech-Produkte, Developer Tools, Premium Brands.
**Was:** Dunkler Hintergrund (#0a0a0a bis #1a1a1a), helle Typografie, farbige Akzente nur fuer CTAs und aktive Zustaende. Godly zeigt: Majority der Featured Sites nutzt Dark Canvas.

### Editorial Scroll
**Wann:** Magazine, Blogs, Content-reiche Sites.
**Was:** Grosszuegiger Weissraum, typografische Hierarchie, Bild-Text-Wechsel im vertikalen Fluss. SiteInspire-Kategorie "Typographic" (2.052 Sites) zeigt dieses Muster als staerkstes.

### Magnetic Interaction
**Wann:** Portfolios, Creative Agencies, Experimental Sites.
**Was:** Elemente, die auf Mausbewegung reagieren -- magnetische Buttons, Cursor-Following, Parallax auf Hover. Awwwards-Nominees wie Studio X und Ibrahem Ghareib nutzen dies.

### Kinetic Typography
**Wann:** Brand-Sites, Event-Pages, kreative Portfolios.
**Was:** Animierte Typografie, die auf Scroll oder Mausbewegung reagiert. Buchstaben, die sich aufloesen, rotieren oder transformieren. CSSDA-Gewinner Darknode (8.38) und The Cosmic Stage (8.11) setzen auf kinetische Typografie als Hauptelement.

### Horizontal Scroll Gallery
**Wann:** Portfolio-Showcase, Produktgalerien, Case-Study-Praesentationen.
**Was:** Horizontaler Scroll-Bereich innerhalb vertikaler Seite. Mousewheel mapped auf horizontale Bewegung. Godly Featured Sites wie Christopher Ireland und Pedro Duarte nutzen dieses Pattern fuer Bildergalerien.

### AI-Native Interface
**Wann:** SaaS-Produkte mit KI-Features, Agent-Anwendungen, Produktivitaetstools.
**Was:** Chat-Interface als primaere Interaktion neben oder statt klassischer UI. Behance-Top-Projekte lifeOS AI Agents und Dribbble-Dashboard-Designs zeigen: KI-Interfaces werden zum Standard-Pattern. Command-Palette (Cmd+K) als Zugang zur KI-Funktionalitaet.

### Micro-Animation System
**Wann:** Jede professionelle Web-Anwendung.
**Was:** Systematische Mikro-Animationen fuer alle Zustandswechsel. Nicht einzeln gestaltet, sondern als Motion-Token-System: duration.fast (150ms), duration.normal (300ms), duration.slow (500ms). Easing-Kurven als Design-Tokens. CSSDA-Gewinner mit Score 8.0+ setzen alle auf konsistente Mikro-Animationen.

## Anti-Patterns

1. **Ueberladene Animationen** -- Wenn alles animiert ist, ist nichts hervorgehoben. Priorisiere: Hero-Eintritt > Scroll-Reveals > Hover-States > Dekorative Motion.
2. **Generischer Gradient-Hintergrund** -- Der lila-blau-Gradient ist ausgereizt. Markenspezifische Farbgebung statt Trend-Kopie.
3. **Fake-3D ohne Zweck** -- WebGL-Szenen, die keinen inhaltlichen Mehrwert bieten, verschwenden Ladezeit und Batterie. Nur einsetzen, wenn 3D das Produkt erklaert (z.B. Architektur-Visualisierung wie MERSI CSSDA 8.18).
4. **Copy-Paste von Awwwards-Gewinnern** -- Trends adaptieren, nicht kopieren. Ein Portfolio, das wie Lusion aussieht, wird nicht wie Lusion bewertet. Eigene Interpretation finden.
5. **Barrierefreiheit ignorieren** -- Kein Award-Gewinner sollte ohne Tastatur-Navigation und Screen-Reader-Kompatibilitaet auskommen. CSSDA bewertet UX separat (Scores bis 8.5+).
6. **Mobile als Nachgedanke** -- Responsive ist Pflicht. Sites, die nur auf Desktop beeindrucken, scheitern bei CSSDA-UX-Bewertung. CSS Winner bewertet Usability separat.
7. **Autoplay-Video mit Ton** -- Sofort abschreckend. Stummgeschaltetes Hintergrundvideo oder nutzerinitiiertes Playback.
8. **Loading ohne Fortschritt** -- Leere Bildschirme waehrend des Ladens. Skeleton-Screens oder animierte Platzhalter zeigen, dass Content kommt.
9. **Uebermaessige Scroll-Entfuehrung** -- Wenn natuerliches Scroll-Verhalten komplett ueberschrieben wird. Nutzer verlieren Orientierung und Kontrolle. Sanfte Ergaenzung statt Uebernahme.
10. **Cookie-Banner als Design-Brecher** -- Cookie-Consent muss ins Design-System integriert sein, nicht als generisches Overlay. Farbgebung und Typografie muessen zum Rest passen.

## Checkliste

- [ ] Hero-Bereich hat eine klare Animation mit narrativem Zweck
- [ ] Typografie nutzt maximal 2 Familien, davon eine expressive Display-Schrift
- [ ] Farbpalette hat maximal 4 chromatische Farben plus Neutraltoene
- [ ] Dark Mode ist implementiert oder bewusst als Primaer-Theme gewaehlt
- [ ] Scroll-Animationen nutzen IntersectionObserver oder ScrollTimeline
- [ ] Alle interaktiven Elemente haben sichtbare Hover/Focus/Active-States
- [ ] Ladezeit unter 3 Sekunden bei 3G-Simulation
- [ ] Animationen respektieren prefers-reduced-motion
- [ ] Layout bricht bewusst Raster fuer visuelle Spannung
- [ ] Custom Cursor oder Mikro-Interaktionen auf CTAs vorhanden
- [ ] Mobile-Version ist eigenstaendig gestaltet, nicht nur responsive geschrumpft
- [ ] Keine Stock-Fotografie in Hero-Bereichen
- [ ] View Transitions oder FLIP-Animationen fuer Seitenwechsel
- [ ] Bento-Grid oder asymmetrisches Layout fuer Feature-Sektionen
- [ ] Cookie-Banner ist ins Design-System integriert
- [ ] Skeleton-Screens fuer asynchrone Ladezustaende
- [ ] Kinetische Typografie oder Scroll-getriggerte Textanimation in mindestens einer Sektion
- [ ] Kein WebGL/3D ohne direkten inhaltlichen Bezug zum Produkt
- [ ] Alle Animationen laufen mit 60fps (kein Layout-Thrashing)

## Querverweise

- `17-ui-patterns.md` -- Konkrete UI-Patterns, die diese Trends umsetzen
- `18-visual-direction.md` -- Farbpaletten, Schriftpaarungen, Kompositionsdetails
- `05-animation.md` -- Technische Animation-Implementierung (falls vorhanden)
- `03-typography.md` -- Typografie-System und Skalierung (falls vorhanden)
- `02-color.md` -- Farbsystem-Grundlagen und Token-Struktur (falls vorhanden)
- `06-accessibility.md` -- Barrierefreiheit als Voraussetzung fuer Award-Wuerdigkeit (falls vorhanden)

## Quellen

- **Awwwards** (awwwards.com) -- SOTD Apr 2026, Nominee-Galerie, Kurs-Plattform. 40+ analysierte Seiten.
- **CSSDA** (cssdesignawards.com) -- WOTD Maerz/April 2026 mit JPANEL-Scores (6.2-8.6). 80+ analysierte Sites inkl. Tags (animated, parallax, colorful, minimal, typographic, scroll, photographic, grid, fullscreen).
- **CSS Winner** (csswinner.com) -- SOTD mit Design/Functionality/Usability/Content-Scores. Sites wie Workers Harmony (7.6), Marimba Design (7.6), 4WIDE (7.8).
- **Godly** (godly.website) -- Kuratierte Galerie mit Style-Tags (Motion, Clean, Dark, Minimal, Brutalist, Colorful). 80+ Featured Sites inkl. Lusion, Amie, Vercel Ship, Notion, Metalab.
- **SiteInspire** (siteinspire.com) -- Kategorien: Agencies (2.185), Typographic (2.052), Design & Art Direction (1.790), Portfolio (1.291).
