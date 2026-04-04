# Domain: Typografie

> Schriftwahl, Schriftpaarung, Groessen, Zeilenhoehe, Web-Typografie-Regeln, CSS-Umsetzung

## Prinzipien

### 1. Typografie ist User Interface
Text ist die primaere Informationsschicht. Die typografische Gestaltung bestimmt, ob Inhalte gelesen, ueberflogen oder ignoriert werden. Typografie IST das Interface -- nicht Dekoration.

### 2. Lesbarkeit vor Aesthetik
Eine Schrift darf schoen sein, muss aber zuerst gut lesbar sein. Wenn der Nutzer sich auf die Formatierung konzentriert statt auf den Inhalt, ist die Typografie gescheitert.

### 3. Hierarchie durch Typografie schaffen
Verschiedene Schriftgroessen, -gewichte und -stile muessen eine klare Informationsrangfolge bilden. Der Blickverlauf muss typografisch gelenkt werden.

### 4. Weniger Schriften -- mehr Wirkung
Maximal 2-3 Schriftfamilien pro Projekt. Jede zusaetzliche Schrift erhoht Ladezeit, Komplexitaet und reduziert visuelle Kohaerenz.

### 5. Emotionale Wirkung bewusst einsetzen
Schriften transportieren Stimmung und Markenidentitaet. Eine serifenlose Grotesk wirkt modern und neutral, eine Serifenschrift klassisch und vertrauenswuerdig, eine Display-Schrift expressiv und einzigartig.

## Regeln

### Schriftwahl

- **DO**: Waehle Schriften, die zur Markenidentitaet passen. Fuer Corporate-Websites: neutrale Grotesk (Inter, Geist, DM Sans). Fuer kreative Projekte: Display-Fonts mit Charakter.
- **DO**: Pruefe die Zeichensatzabdeckung vor der Wahl: Umlaute (ae, oe, ue), scharfes S, Sonderzeichen. Fuer deutschsprachige Projekte unverzichtbar.
- **DO**: Verwende Variable Fonts, wenn verfuegbar. Ein Font-File statt 6+ reduziert Ladezeit und bietet feinstufige Gewichtskontrolle.
- **DO**: Bevorzuge Systemschriften oder gehoste Web-Fonts (WOFF2) gegenueber Google Fonts CDN (DSGVO-Problematik bei externem Hosting).
- **DON'T**: Verwende mehr als 2 Schriftfamilien fuer Body-Text und Headings. Eine dritte nur fuer Akzente (Code, Zitate).
- **DON'T**: Waehle Schriften nur nach persoenlichem Geschmack. Teste die Lesbarkeit auf verschiedenen Geraeten und Groessen.
- **DON'T**: Verwende Comic Sans, Papyrus oder Impact in professionellen Kontexten -- niemals.

### Schriftpaarung

- **DO**: Kombiniere Kontrast: Serifenschrift fuer Headlines + Serifenlose fuer Body-Text (oder umgekehrt). Kontrast zwischen Paaren erzeugt Dynamik.
- **DO**: Halte die x-Hoehe der Paare aehnlich fuer optische Harmonie.
- **DO**: Nutze bewaehrte Kombinationen: Playfair Display + Source Sans Pro, Merriweather + Open Sans, Poppins + Inter.
- **DON'T**: Kombiniere zwei aehnliche Serifenlose (z.B. Helvetica + Arial). Fehlender Kontrast wirkt unentschlossen.
- **DON'T**: Kombiniere mehr als 3 Schriftfamilien. Es entsteht visuelles Chaos.

### Groessen & Skala

- **DO**: Verwende eine typografische Skala basierend auf einem Verhaeltnis. Empfohlen: Major Third (1.250) oder Perfect Fourth (1.333).
  - Beispiel (Basis 16px, Major Third): 16 / 20 / 25 / 31 / 39 / 49px
- **DO**: Setze die Body-Schriftgroesse auf mindestens 16px (besser 18px) fuer Bildschirmtext.
- **DO**: Headlines auf Mobile mindestens 24px, auf Desktop mindestens 32px.
- **DO**: Verwende `clamp()` in CSS fuer fluid responsive Schriftgroessen: `font-size: clamp(1rem, 2.5vw, 2rem)`.
- **DON'T**: Verwende Schriftgroessen unter 14px fuer lesbaren Inhalt. Fusszeilen und rechtliche Hinweise: Minimum 12px.
- **DON'T**: Springe zwischen Groessen ohne System. Jede verwendete Groesse muss Teil der definierten Skala sein.

### Zeilenhoehe & Zeilenlaenge

- **DO**: Setze die Zeilenhoehe (line-height) fuer Body-Text auf 1.5 bis 1.75 (relativ zur Schriftgroesse).
- **DO**: Setze die Zeilenhoehe fuer Headlines auf 1.1 bis 1.3 (enger als Body).
- **DO**: Halte die Zeilenlaenge (Measure) zwischen 45-75 Zeichen pro Zeile. Optimal: 65 Zeichen. In CSS: `max-width: 65ch` auf Textcontainern.
- **DON'T**: Verwende Zeilenhoehe 1.0 oder darunter fuer mehrzeiligen Text. Es entsteht eine unlesbare Textwand.
- **DON'T**: Lasse Textzeilen ueber die volle Viewport-Breite laufen. Ab 80+ Zeichen pro Zeile sinkt die Lesbarkeit drastisch.

### Abstaaende & Rhythmus

- **DO**: Setze den Abstand zwischen Absaetzen auf das 1-1.5-fache der Zeilenhoehe.
- **DO**: Setze den Abstand VOR einer Headline groesser als den Abstand NACH einer Headline. Die Headline gehoert zum folgenden, nicht zum vorherigen Absatz.
- **DO**: Verwende `letter-spacing` (Laufweite) sparsam: Leicht positiv (+0.02em) fuer Uppercase-Text und kleine Groessen. Negativ (-0.01em) fuer sehr grosse Headlines.
- **DON'T**: Verwende identische Abstaende ueberall. Vertikaler Rhythmus braucht Variation basierend auf Hierarchie.

### Textgestaltung

- **DO**: Verwende Blocksatz nur mit aktivierter Silbentrennung (`hyphens: auto`). Ohne Silbentrennung entstehen haeessliche Luecken.
- **DO**: Bevorzuge Flattersatz (text-align: left) fuer Web-Content. Er ist leichter lesbar als Blocksatz.
- **DO**: Nutze `text-wrap: balance` fuer Headlines, um optisch gleichmaessige Zeilenumbrueche zu erzwingen.
- **DO**: Hebe Wichtiges hervor mit `font-weight: 600-700`, nicht mit Unterstrichen (verwechselbar mit Links) oder CAPSLOCK (wirkt aggressiv, schlechte Lesbarkeit).
- **DON'T**: Verwende Unterstreichung als Textauszeichnung -- im Web bedeutet Unterstrich immer "Link".
- **DON'T**: Setze laengere Texte in Versalien (Grossbuchstaben). Versalien nur fuer kurze Labels, Buttons oder Eyebrow-Texte (maximal 3-4 Woerter).

### Performance

- **DO**: Lade Fonts im WOFF2-Format (beste Komprimierung).
- **DO**: Nutze `font-display: swap` um unsichtbaren Text waehrend des Font-Ladens zu vermeiden.
- **DO**: Preloade die wichtigste Schrift: `<link rel="preload" href="font.woff2" as="font" type="font/woff2" crossorigin>`.
- **DO**: Subsette Fonts, wenn nur lateinische Zeichen benoetigt werden (kann 60-80% Dateigroesse sparen).
- **DON'T**: Lade mehr als 4 Font-Dateien (inkl. Gewichte). Jede Datei verzoegert das Rendering.

## Patterns

### Typografische Hierarchie (Standard-Setup)
**Wann**: Jedes Webprojekt.
**Umsetzung**:
- H1: 40-56px, Bold, primaere Schrift, `line-height: 1.1`
- H2: 32-40px, SemiBold, primaere Schrift, `line-height: 1.2`
- H3: 24-28px, SemiBold, primaere oder sekundaere Schrift, `line-height: 1.3`
- Body: 16-18px, Regular, sekundaere Schrift, `line-height: 1.6`
- Small/Caption: 14px, Regular, sekundaere Schrift, `line-height: 1.5`
- Eyebrow/Label: 12-14px, SemiBold, Uppercase, `letter-spacing: 0.05em`

### Fluid Typography
**Wann**: Responsive Websites, die zwischen Mobile und Desktop skalieren.
**Umsetzung**: `font-size: clamp(min, preferred, max)` auf allen Textebenen. Keine Media-Query-Breakpoints fuer Schriftgroessen noetig.
**Beispiel**: `clamp(2rem, 5vw, 4rem)` fuer Headlines.

### Editorial Typography
**Wann**: Blogs, Magazine, Long-Form-Content.
**Umsetzung**: Serifenschrift fuer Body (Georgia, Lora, Merriweather). Groessere Schrift (18-20px). Engere Zeilenlaenge (max 60ch). Drop-Caps fuer Artikelanfaenge. Pull-Quotes mit Display-Schrift.

## Anti-Patterns

### Textwueste
Langer Fliesstext ohne Struktur, Zwischenueberschriften oder visuelle Pausen. **Loesung**: Alle 2-3 Absaetze eine Zwischenueberschrift. Aufzaehlungen, Zitate und visuelle Elemente als Rhythmusgeber.

### Schriften-Overload
Mehr als 3 verschiedene Schriftfamilien. Uneinheitliche Gewichte. Zufaellige Groessen. **Loesung**: 2 Schriftfamilien, definierte Skala, dokumentierte Anwendungsregeln.

### Zu kleine Schrift
Body unter 16px, Buttons unter 14px, Labels unter 12px. Besonders auf Mobile problematisch. **Loesung**: Body mindestens 16px, auf Mobile eher 18px. Readability-Test auf echten Geraeten.

### Mangelnder Kontrast
Hellgrauer Text auf weissem Hintergrund (z.B. #999 auf #fff). **Loesung**: Minimum 4.5:1 Kontrastverhaeelltnis fuer Body-Text (WCAG AA). Fuer grosse Headlines (>= 24px): mindestens 3:1.

## Checkliste

- [ ] Maximal 2-3 Schriftfamilien im Einsatz?
- [ ] Typografische Skala definiert und konsequent angewendet?
- [ ] Body-Schriftgroesse mindestens 16px?
- [ ] Zeilenhoehe Body 1.5-1.75, Headlines 1.1-1.3?
- [ ] Zeilenlaenge 45-75 Zeichen (ideal 65ch)?
- [ ] Fonts als WOFF2 geladen mit `font-display: swap`?
- [ ] Maximal 4 Font-Dateien geladen?
- [ ] Kontrastverhaeeltnis Body-Text mindestens 4.5:1?
- [ ] Keine Unterstreichung als Textauszeichnung (nur fuer Links)?
- [ ] Kein Blocksatz ohne Silbentrennung?
- [ ] `clamp()` oder fluid Scaling fuer responsive Groessen?
- [ ] Abstand vor Headlines groesser als nach Headlines?
- [ ] Umlaute und Sonderzeichen in der gewaehlten Schrift vorhanden?
- [ ] Fonts self-hosted (nicht Google Fonts CDN) fuer DSGVO?

## Querverweise

- [01-UI-Design](01-ui-design.md) -- Typografie als Kernelement der visuellen Hierarchie
- [04-Farbtheorie](04-color-theory.md) -- Schriftfarbe und Kontrastverhaeeltnisse
- [05-Barrierefreiheit](05-accessibility.md) -- WCAG-Kontrastvorgaben fuer Text
- [07-Responsive Design](07-responsive-design.md) -- Fluid Typography ueber Breakpoints
- [10-Branding](10-branding.md) -- Schrift als Markenelement

## Quellen

- webdesign-journal.de: "Typo-Guide 2024 -- Typografie verstehen & gestalten" (Hauptquelle: Grundregeln, Readability, CSS-Eigenschaften, Best Practices, umfangreiche Beispiele)
- webdesign-journal.de: Verlinkte Artikel zu Schriftarten, typographischer Hierarchie, Leseverhalten, Typographie-Trends, UI-Schriften, serifenlosen Schriftarten
- Awwwards: Typografische Trends aus preisgekroenten Websites (grosse Display-Headlines, Variable Fonts, experimentelle Typo bei artefakt.mov, fluid.glass)
- Dribbble: Trending Typo-Patterns (SaaS-Typo-Systeme, Dashboard-Typografie)
- Behance: Aktuelle Schrift- und Layout-Trends aus UI/UX-Projekten
