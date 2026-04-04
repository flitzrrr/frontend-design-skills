# Design-Trends: Pattern-Referenz

> Detaillierte Beschreibungen der aktuellen Design-Patterns (Q1/Q2 2026).

## Immersive Hero

**Wann:** Landing Pages, Portfolios, Brand Sites.
**Was:** Vollbild-Hero mit grosser Typografie, subtiler Animation und einem einzigen CTA. Kein visuelles Rauschen.
**Referenz:** SOM Power (CSSDA 8.56), Detroit Paris (8.41).
**Umsetzung:**
- Viewport-fuellender Container mit overflow: hidden
- Headline 80-120px, Variable Font, animiert beim Eintritt
- Einzelner CTA-Button mit Mikro-Animation
- Hintergrundbild/Video mit object-fit: cover und prefers-reduced-motion-Fallback

## Scroll-Storytelling

**Wann:** Produkt-Launches, Case Studies, Markenerzaehlungen.
**Was:** Sequenzielle Abschnitte, durch Scrollen aktiviert. Jeder Abschnitt enthuellt Content progressiv. Animationen an Scroll-Position gebunden.
**Umsetzung:**
- ScrollTimeline API oder IntersectionObserver mit Threshold-Arrays
- Pinned Sections mit position: sticky fuer narrative Beats
- Fortschrittsindikator am Seitenrand

## Bento-Grid Dashboard

**Wann:** Feature-Uebersichten, SaaS-Landing-Pages, Produkt-Highlights.
**Was:** Ungleichmaessig grosse Karten in Grid-Anordnung. Grosse Karte fuer Hauptfeature, kleinere fuer Nebenfeatures.
**Referenz:** Vercel Ship, Notion.
**Umsetzung:**
- CSS Grid mit grid-template-areas oder span-Werten
- Hover-Effekt: leichter Scale (1.02) + Schatten-Vertiefung
- Responsive: 1 Spalte Mobil, 2-3 Spalten Tablet, volles Grid Desktop

## Dark Canvas

**Wann:** Tech-Produkte, Developer Tools, Premium Brands.
**Was:** Dunkler Hintergrund (#0a0a0a bis #1a1a1a), helle Typografie, farbige Akzente nur fuer CTAs und aktive Zustaende.
**Referenz:** Godly Featured Sites Majority.
**Umsetzung:**
- Background: var(--color-surface-dark) mit CSS Custom Properties
- Text: #FAFAFA oder #E5E5E5
- Akzentfarbe nur auf CTAs, aktive States, und Badges
- Subtile Grain-Textur (2-5% Opazitaet) fuer Tiefe

## Editorial Scroll

**Wann:** Magazine, Blogs, Content-reiche Sites.
**Was:** Grosszuegiger Weissraum, typografische Hierarchie, Bild-Text-Wechsel im vertikalen Fluss.
**Referenz:** SiteInspire Kategorie "Typographic" (2.052 Sites).

## Magnetic Interaction

**Wann:** Portfolios, Creative Agencies, Experimental Sites.
**Was:** Elemente, die auf Mausbewegung reagieren -- magnetische Buttons, Cursor-Following, Parallax auf Hover.
**Referenz:** Awwwards-Nominees wie Studio X, Ibrahem Ghareib.
**Umsetzung:**
- Mouse-Position relativ zum Element tracken
- Transform mit translate3d fuer GPU-Beschleunigung
- Federnde Rueckstellung mit cubic-bezier oder spring-Physik
- Touch-Fallback: kein magnetischer Effekt auf Mobil

## Kinetic Typography

**Wann:** Brand-Sites, Event-Pages, kreative Portfolios.
**Was:** Animierte Typografie auf Scroll oder Mausbewegung. Buchstaben, die sich aufloesen, rotieren oder transformieren.
**Referenz:** CSSDA-Gewinner Darknode (8.38), The Cosmic Stage (8.11).

## Horizontal Scroll Gallery

**Wann:** Portfolio-Showcase, Produktgalerien, Case-Study-Praesentationen.
**Was:** Horizontaler Scroll-Bereich innerhalb vertikaler Seite. Mousewheel auf horizontale Bewegung gemappt.
**Referenz:** Godly Featured Sites Christopher Ireland, Pedro Duarte.

## AI-Native Interface

**Wann:** SaaS-Produkte mit KI-Features, Agent-Anwendungen, Produktivitaetstools.
**Was:** Chat-Interface als primaere Interaktion neben oder statt klassischer UI. Command-Palette (Cmd+K) als Zugang zur KI-Funktionalitaet.
**Referenz:** Behance lifeOS AI Agents, Dribbble Dashboard-Designs.

## Micro-Animation System

**Wann:** Jede professionelle Web-Anwendung.
**Was:** Systematische Mikro-Animationen fuer alle Zustandswechsel als Motion-Token-System:
- `duration.fast`: 150ms (Hover, Fokus)
- `duration.normal`: 300ms (Oeffnen, Schliessen)
- `duration.slow`: 500ms (Seitenuebergaenge)
- Easing-Kurven als Design-Tokens definiert

## Quellen

- **Awwwards** -- SOTD Apr 2026, 40+ analysierte Seiten
- **CSSDA** -- WOTD Maerz/April 2026 mit JPANEL-Scores (6.2-8.6), 80+ Sites
- **CSS Winner** -- SOTD mit Design/Functionality/Usability/Content-Scores
- **Godly** -- 80+ Featured Sites inkl. Lusion, Amie, Vercel Ship, Notion, Metalab
- **SiteInspire** -- Kategorien: Agencies (2.185), Typographic (2.052), Portfolio (1.291)
