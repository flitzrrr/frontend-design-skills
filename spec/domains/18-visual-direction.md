# Domain: Visual-Direction

> Aktuelle visuelle Richtung: Farbpaletten, Schriftpaarungen, Layout-Kompositionen und Bildsprache. Abgeleitet aus Dribbble-Trending, Behance-Top-Projekte, Land-book-Kuratierung und Godly-Featured Sites (Q1/Q2 2026).

## Prinzipien

1. **Farbe kommuniziert Marke, nicht Trend** -- Paletten muessen aus der Markenidentitaet abgeleitet werden, nicht aus Dribbble-Trends. Trends informieren den Rahmen, die Marke bestimmt die Ausfuehrung.
2. **Typografie erzeugt Stimmung** -- Die Wahl der Schrift definiert den emotionalen Ton staerker als jedes andere visuelle Element. Eine Grotesk sagt "Modern", eine Serif sagt "Vertrauen", eine Display-Schrift sagt "Kreativ".
3. **Weissraum ist Gestaltung** -- Leerer Raum ist nicht verschwendeter Raum. Er lenkt den Blick, schafft Hierarchie und signalisiert Premium-Qualitaet.
4. **Konsistenz schlaegt Kreativitaet** -- Ein durchgaengiges visuelles System wirkt professioneller als punktuelle Brillanz. Jedes Element muss zum System passen.
5. **Kontrast treibt Hierarchie** -- Visueller Kontrast (Groesse, Farbe, Gewicht, Raum) ist das primaere Werkzeug fuer Informationshierarchie.

## Regeln

### Farbpaletten

- **MACHE** eine strukturierte Palette mit klaren Rollen:
  - **Primaer**: Markenfarbe, sparsam eingesetzt (CTAs, aktive Zustaende)
  - **Neutral**: Grauabstufungen fuer Text, Hintergruende, Borders (mindestens 5 Stufen)
  - **Semantisch**: Erfolg (Gruen), Warnung (Gelb/Orange), Fehler (Rot), Info (Blau)
  - **Akzent**: Optional, fuer Hervorhebungen und Illustrationen
- **MACHE** Deep Darks als Hintergrund fuer Tech/SaaS: Nicht #000000, sondern #0A0A0A bis #1A1A1A. Behance-Trend: Pure Black wirkt billig, Deep Dark wirkt premium.
- **MACHE** Warm Neutrals fuer Lifestyle/Brand: Off-Whites (#FAFAF5 bis #F5F0EB) statt reinem Weiss. Land-book zeigt dies bei Ecommerce, Fashion und Food.
- **MACHE** monochrome Akzente: Eine starke Farbe genuegt. Godly-Featured Sites wie Amie (Violett), Vercel (Weiss/Schwarz-Akzent), Reflect (Blau) zeigen Einfarben-Systeme.
- **VERMEIDE** mehr als 2 chromatische Farben in der Hauptpalette. Neutrale zaehlen nicht.
- **VERMEIDE** gesaettigte Farben auf grossen Flaechen. Hohe Saettigung fuer kleine Akzente, reduzierte Saettigung fuer Hintergruende.
- **VERMEIDE** Farbkombinationen mit Kontrastverhaeeltnis unter 4.5:1 fuer Text (WCAG AA).

#### Aktuelle Paletten-Archetypen (2026)

**Tech Minimal**: #0A0A0A (bg) / #FAFAFA (text) / #3B82F6 (accent) / #27272A (surface)
Referenz: Godly-Sites wie Status, Reflect, Height.

**Warm Premium**: #F5F0EB (bg) / #1A1A1A (text) / #C4956A (accent) / #E8E0D5 (surface)
Referenz: Land-book Ecommerce und Fashion-Kategorien, CSSDA-Gewinner wie Springs.

**Bold Creative**: #1A1A2E (bg) / #FFFFFF (text) / #FF6B35 (accent) / #16213E (surface)
Referenz: Awwwards-Portfolios, Godly Creative Sites wie KidSuper World, UNVEIL.

**Clean SaaS**: #FFFFFF (bg) / #111827 (text) / #6366F1 (accent) / #F9FAFB (surface)
Referenz: Dribbble SaaS-Designs, Behance lifeOS, SmileCare.

**Nature/Wellness**: #F7F5F0 (bg) / #2D3436 (text) / #00B894 (accent) / #EBE5DA (surface)
Referenz: CSSDA-Gewinner Springs (Wellness), Land-book Lifestyle-Kategorie.

### Schriftpaarungen

- **MACHE** maximal 2 Schriftfamilien pro Projekt:
  - **Option A**: Geometrische Grotesk (Display) + Humanistische Sans (Text). Beispiel: Inter + DM Sans.
  - **Option B**: Moderne Serif (Display) + Neutrale Sans (Text). Beispiel: Fraunces + Inter.
  - **Option C**: Monospace (Display/Code) + Sans (Text). Fuer Developer-Tools. Beispiel: JetBrains Mono + Inter.
- **MACHE** starken Groessenkontrast: Display mindestens 3x groesser als Body-Text. Dribbble-Trending zeigt: 72-120px Headlines bei 16-18px Body.
- **MACHE** Variable Fonts wo moeglich. Ein Font-File, viele Gewichte. Performance-Vorteil und fliessende Gewichtsuebergaenge.
- **VERMEIDE** Schriften mit aehnlichem Charakter zu paaren. Kontrast ist noetig: Serif + Sans, nicht Sans + Sans (es sei denn, bewusst minimalistisch).
- **VERMEIDE** mehr als 4 Gewichtsstufen pro Schrift im Einsatz. Regular, Medium, Semibold, Bold reichen.
- **VERMEIDE** Schriftgroessen unter 16px fuer Body-Text auf Screens. 16-18px ist Standard 2026.

#### Aktuelle Typografie-Trends (2026)

1. **Editorial Serif Renaissance**: Display-Serifen erleben Comeback. Playfair Display, Fraunces, Newsreader in Hero-Bereichen. Behance Top-Projekte nutzen dies fuer Premium-Wirkung.
2. **Mono als Design-Statement**: JetBrains Mono, Geist Mono, Berkeley Mono nicht nur fuer Code, sondern als Design-Element in CTAs und Labels. Godly: Vercel, Linear.
3. **Ultra-Condensed Headlines**: Enge Laufweiten in grossen Groessen. Beispiel: Aeonik Condensed, Instrument Sans Condensed. CSS Winner SOTD-Gewinner zeigen diesen Trend.
4. **Handschrift-Akzente**: Vereinzelte handschriftliche Elemente als Kontrast zu sauberer Typografie. Nicht ganze Bloecke, sondern einzelne Woerter oder Annotationen.

### Layout-Komposition

- **MACHE** asymmetrische Balance: Nicht alles zentriert. Visuelles Gewicht gleichmaessig verteilen, aber nicht spiegelsymmetrisch.
- **MACHE** grosszuegige vertikale Rhythmen: Sektionsabstaende von 120-200px auf Desktop. Behance und Dribbble Top-Designs zeigen: Mehr Raum = mehr Wertigkeit.
- **MACHE** ein 12- oder 16-Spalten-Grid als Basis, dann bewusst brechen. CSSDA-WOTD wie Champion For Good (8.57) nutzen Grid-Brueche als Stilmittel.
- **MACHE** volle Breite fuer Bilder/Visuals, eingeengte Breite (max 720px) fuer Text. Lesbarkeit bei 65-75 Zeichen pro Zeile.
- **VERMEIDE** gleichmaessige Spalten ohne jede Variation. 50/50-Splits wirken statisch.
- **VERMEIDE** mehr als 3 verschiedene Container-Breiten pro Seite. Maximal: schmal (Text), mittel (Content), breit (Full-Bleed).

#### Aktuelle Layout-Archetypen (2026)

**Bento Grid**: Ungleichmaessig grosse Karten in Grid-Formation. Grosse Karte links, kleinere rechts. Vercel Ship, Notion und Apple nutzen dies. Godly-Liebling.

**Stacked Sections**: Volle Breite, vertikal gestapelt, jede Sektion eigenes Farbschema. Klare Trennung durch Farbe/Spacing. Dominantes Pattern auf Land-book.

**Split Panel**: 50/50 oder 60/40 horizontale Teilung. Bild + Text oder zwei Contentbloecke. CSSDA-Portfolios wie Carles Faus, Artem Shcherban.

**Masonry Flow**: Pinterest-artiges Layout mit variablen Hoehen. Fuer Galerien und Portfolio-Grids. SiteInspire zeigt dies in der Portfolio-Kategorie.

### Bildsprache und Visuals

- **MACHE** konsistente Bild-Behandlung innerhalb eines Projekts: Gleiche Filter, gleiche Perspektive, gleicher Stil.
- **MACHE** 3D-Elemente gezielt: Abstrakte 3D-Formen als Dekoration, nicht als Ersatz fuer Inhalt. Behance zeigt: Glasmorphe und 3D-Orbs sind weiterhin praesent, aber subtiler geworden.
- **MACHE** Illustrationen markenspezifisch. Generische Illustrations-Libraries (unDraw etc.) wirken 2026 veraltet.
- **MACHE** Fotografie mit authentischem Charakter. Lifestyle-Shots mit natuerlichem Licht, keine ueberbelichteten Stock-Fotos.
- **VERMEIDE** KI-generierte Bilder als Hauptvisuals. Sie sind erkennbar und untergraben Authentizitaet.
- **VERMEIDE** unkomprimierte Bilder. WebP/AVIF mit Lazy Loading ist Standard.
- **VERMEIDE** Bilder ohne alt-Text. Barrierefreiheit und SEO erfordern beschreibende Alternativtexte.

#### Aktuelle Visual-Trends (2026)

1. **Gradient Mesh als Hintergrund**: Weiche, mehrfarbige Gradienten mit Mesh-Effekt. Subtiler als flaechige Gradienten. Dribbble-Top-Designs nutzen dies extensiv.
2. **Glasmorphismus 2.0**: Weiterentwicklung mit subtileren Effekten. backdrop-filter: blur(8-16px) mit niedriger Opazitaet. Nicht mehr plakativ, sondern als Tiefenebene.
3. **Grain/Noise-Texturen**: Feines Rauschen (2-5% Opazitaet) auf Hintergruenden fuer haptische Qualitaet. CSSDA-Gewinner nutzen dies in Dark-Theme-Designs.
4. **Duotone-Fotografie**: Zweifarbige Bildbehandlung fuer konsistente Bildsprache. Starker Markeneffekt.
5. **Abstract Blobs**: Organische, amorphe Formen als Hintergrund-Dekoration. Weicher als geometrische Shapes.

## Patterns

### Dark Mode First
**Wann:** Tech-Produkte, Developer Tools, Premium Brands.
**Was:** Design beginnt mit Dark Mode. Heller Modus wird davon abgeleitet. Godly-Analyse zeigt: 70%+ der Featured Sites sind Dark-Mode-First. Farbsystem mit CSS Custom Properties aufbauen, Theme-Switch ueber class oder data-attribute.

### Typographic Hero
**Wann:** Statement-Landing-Pages, Agency-Sites, Portfolios.
**Was:** Kein Bild im Hero, nur Typografie. Uebergrosse Headline (100px+), kontrastierende Subline. Negative Space als Design-Element. CSSDA-WOTD Sirnik (8.13), Artem Shcherban (8.26).

### Visual Rhythm Section
**Wann:** Lange Landing-Pages mit mehreren Sektionen.
**Was:** Alternierende Hintergrundfarben: Dunkel > Hell > Dunkel oder Surface > Background > Surface. Jede Sektion hat eigene Farbtemperatur, aber gleiche Palette.

### Monochrome + Accent
**Wann:** Minimalistische Produkte, Luxury Brands.
**Was:** Gesamtes Design in Schwarzweiss/Graustufen, eine einzige Akzentfarbe fuer CTAs und Highlights. Godly: Reflect (Blau-Akzent), Status (Gruen-Akzent).

### Oversized Typography Grid
**Wann:** Portfolios, Kreativ-Agenturen, Editorial.
**Was:** Grosse Typografie als Grid-Element. Buchstaben brechen Spalten, Text wird zum visuellen Muster. Awwwards und CSSDA Portfolio-Gewinner.

## Anti-Patterns

1. **Trend-Collage** -- Glassmorphismus + Neubrutalism + Neumorphism auf einer Seite. Ein visueller Stil pro Projekt.
2. **Uebersaettigte Gradienten** -- Der lila-pink-orange Gradient von 2023 wirkt 2026 generisch. Subtile, monochrome Gradienten bevorzugen.
3. **Stock-Foto-Mix** -- Bilder von verschiedenen Stock-Quellen mit unterschiedlicher Aesthetik. Konsistenz erfordert einheitliche Bildsprache.
4. **Schrift-Overload** -- 4+ verschiedene Schriftfamilien. Wirkt chaotisch statt kreativ.
5. **Icon-Inkonsistenz** -- Verschiedene Icon-Sets (Outlined + Filled + Duotone) gemischt. Ein Stil, ein Set.
6. **Shadow-Overkill** -- Zu viele Schattenstufen und -richtungen. Ein konsistentes Schatten-System mit 3-5 Stufen genuegt.
7. **Rein dekorative Elemente** -- Shapes und Linien, die keinen Zweck haben. Jedes visuelle Element muss Hierarchie, Gruppierung oder Stimmung unterstuetzen.
8. **Kontrast-Armut** -- Text auf Bildern ohne Overlay, helle Farben auf hellem Grund. Automatisierte Kontrast-Pruefung einsetzen.

## Checkliste

- [ ] Farbpalette hat definierte Rollen: Primaer, Neutral (5+ Stufen), Semantisch, Akzent
- [ ] Alle Text-Hintergrund-Kombinationen erfuellen WCAG AA (4.5:1)
- [ ] Maximal 2 Schriftfamilien im gesamten Projekt
- [ ] Body-Text ist mindestens 16px
- [ ] Display-Text ist mindestens 3x groesser als Body
- [ ] Sektionsabstaende sind konsistent (z.B. 120px Desktop, 64px Mobil)
- [ ] Bilder haben konsistente Behandlung (Filter, Perspektive, Stil)
- [ ] Alle Bilder sind als WebP/AVIF mit Lazy Loading eingebunden
- [ ] Icon-Set ist stilistisch einheitlich (ein Stil: Outlined ODER Filled)
- [ ] Schatten-System hat maximal 5 definierte Stufen
- [ ] Dark Mode ist implementiert oder als Primaer-Theme gewaehlt
- [ ] Weissraum ist bewusst gestaltet, nicht zufaellig
- [ ] Farbsystem nutzt CSS Custom Properties fuer Theme-Switching
- [ ] Gradient oder Textur ist subtil (< 5% Noise-Opazitaet)
- [ ] Kein Stock-Foto in Hero oder Feature-Bereichen

## Querverweise

- `16-design-trends.md` -- Uebergeordnete Trends, die diese visuelle Richtung praegen
- `17-ui-patterns.md` -- Patterns, die mit dieser visuellen Richtung gestaltet werden
- `03-typography.md` -- Typografie-System und Skalierung (falls vorhanden)
- `02-color.md` -- Farbsystem und Token-Struktur (falls vorhanden)

## Quellen

- **Dribbble** (dribbble.com) -- Trending Shots April 2026: Email Marketing Platform UI (Fahema Yesmin), Restaurant Management Dashboard (Josim), Dashboard for Education Product Filko (HALO LAB), Luxury Furniture E-Commerce. Analyse von Farbpaletten, Typografie und Layout-Komposition.
- **Behance** (behance.net) -- Top-Projekte nach Anerkennungen: lifeOS AI Agents App UX/UI, SmileCare Web Platform (243 Anerkennungen), Lifestyle App Design (177), Charging Stations App (176), Qupid Protocol (276). Deutsche Lokalisierung ("Meiste Anerkennungen").
- **Land-book** (land-book.com) -- Kuratierte Galerie mit Filtern: Industry (Ecommerce, Fashion, Finance, Food, Design), Style (Minimal, Colorful, Dark). Desktop- und Mobile-Ansichten. Featured Studios wie Flowfye (Webflow-spezialisiert).
- **Godly** (godly.website) -- Style-Tags-Analyse: Clean, Dark, Minimal, Colorful, Brutalist, Black & White. Featured Sites: Amie, Reflect, Status, Vercel Ship, Notion, Lusion, Phantom, Metalab. View-Counts als Popularitaets-Indikator.
- **CSSDA** (cssdesignawards.com) -- Feature-Tags der WOTD-Gewinner: animated, parallax, colorful, minimal, typographic, scroll, photographic, grid, fullscreen, one page, responsive.
