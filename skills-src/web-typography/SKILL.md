---
name: web-typography
description: Schriftwahl, Schriftpaarung, typografische Skalen, Zeilenhoehe, Zeilenlaenge und CSS-Umsetzung fuer Web-Typografie. Definiert Regeln fuer lesbare, performante und hierarchisch strukturierte Textgestaltung.
---

# Web-Typografie

> Lesbare, hierarchisch strukturierte und performante Textgestaltung fuer das Web.

## Anwendungsbereich

Verwende diesen Skill wenn: Du Schriften auswaehlst, Schriftpaarungen definierst, typografische Skalen aufbaust, Zeilenhoehen und -laengen festlegst, Fluid Typography implementierst, oder bestehende Typografie auf Qualitaet pruefst.

## Prinzipien

### 1. Typografie ist User Interface
Text ist die primaere Informationsschicht. Die typografische Gestaltung bestimmt, ob Inhalte gelesen, ueberflogen oder ignoriert werden.

### 2. Lesbarkeit vor Aesthetik
Eine Schrift muss zuerst gut lesbar sein. Wenn der Nutzer sich auf die Formatierung konzentriert statt auf den Inhalt, ist die Typografie gescheitert.

### 3. Hierarchie durch Typografie schaffen
Verschiedene Groessen, Gewichte und Stile bilden eine klare Informationsrangfolge. Der Blickverlauf wird typografisch gelenkt.

### 4. Weniger Schriften -- mehr Wirkung
Maximal 2-3 Schriftfamilien pro Projekt. Jede zusaetzliche Schrift erhoeht Ladezeit und reduziert Kohaerenz.

### 5. Emotionale Wirkung bewusst einsetzen
Serifenlose Grotesk = modern/neutral. Serifenschrift = klassisch/vertrauenswuerdig. Display-Schrift = expressiv/einzigartig.

## Regeln

### Schriftwahl

- **DO**: Schriften passend zur Markenidentitaet waehlen. Corporate: Inter, Geist, DM Sans. Kreativ: Display-Fonts.
- **DO**: Zeichensatzabdeckung pruefen: Umlaute, scharfes S, Sonderzeichen (deutschsprachige Pflicht).
- **DO**: Variable Fonts verwenden wenn verfuegbar (ein File statt 6+).
- **DO**: Self-hosted WOFF2 bevorzugen (DSGVO: kein Google Fonts CDN).
- **DON'T**: Mehr als 2 Schriftfamilien fuer Body + Headings. Dritte nur fuer Akzente.
- **DON'T**: Comic Sans, Papyrus oder Impact in professionellen Kontexten -- niemals.

### Schriftpaarung

- **DO**: Kontrast kombinieren: Serif fuer Headlines + Sans fuer Body (oder umgekehrt).
- **DO**: Aehnliche x-Hoehe der Paare fuer optische Harmonie.
- **DO**: Bewaehrte Kombinationen nutzen: Playfair Display + Source Sans Pro, Poppins + Inter.
- **DON'T**: Zwei aehnliche Serifenlose kombinieren. Fehlender Kontrast wirkt unentschlossen.

### Groessen & Skala

- **DO**: Typografische Skala verwenden: Major Third (1.250) oder Perfect Fourth (1.333).
- **DO**: Body mindestens 16px (besser 18px).
- **DO**: Headlines: Mobile min. 24px, Desktop min. 32px.
- **DO**: `clamp()` fuer fluid responsive Groessen: `font-size: clamp(1rem, 2.5vw, 2rem)`.
- **DON'T**: Schriftgroessen unter 14px fuer lesbaren Inhalt. Minimum 12px fuer Fusszeilen.

### Zeilenhoehe & Zeilenlaenge

- **DO**: Body line-height: 1.5 bis 1.75.
- **DO**: Headline line-height: 1.1 bis 1.3.
- **DO**: Zeilenlaenge 45-75 Zeichen (optimal: 65). CSS: `max-width: 65ch`.
- **DON'T**: Line-height 1.0 oder darunter fuer mehrzeiligen Text.
- **DON'T**: Textzeilen ueber volle Viewport-Breite laufen lassen (ab 80+ Zeichen sinkt Lesbarkeit drastisch).

### Textgestaltung

- **DO**: Blocksatz nur mit Silbentrennung (`hyphens: auto`).
- **DO**: Flattersatz (text-align: left) fuer Web-Content bevorzugen.
- **DO**: `text-wrap: balance` fuer Headlines.
- **DO**: Hervorhebung mit `font-weight: 600-700`, nicht mit Unterstrichen oder CAPSLOCK.
- **DON'T**: Unterstreichung als Textauszeichnung -- im Web bedeutet Unterstrich immer "Link".
- **DON'T**: Laengere Texte in Versalien. Nur fuer kurze Labels/Buttons (max. 3-4 Woerter).

### Performance

- **DO**: WOFF2-Format (beste Komprimierung).
- **DO**: `font-display: swap` verwenden.
- **DO**: Wichtigste Schrift preloaden: `<link rel="preload" href="font.woff2" as="font" type="font/woff2" crossorigin>`.
- **DO**: Fonts subsetten wenn nur lateinische Zeichen benoetigt (60-80% Ersparnis).
- **DON'T**: Mehr als 4 Font-Dateien laden (inkl. Gewichte).

## Patterns

Detaillierte Pattern-Beschreibungen: siehe `references/patterns.md`

### Typografische Hierarchie (Standard-Setup)
H1: 40-56px Bold, H2: 32-40px SemiBold, H3: 24-28px SemiBold, Body: 16-18px Regular, Small: 14px, Eyebrow: 12-14px SemiBold Uppercase.

### Fluid Typography
`clamp()` auf allen Textebenen. Keine Media-Query-Breakpoints fuer Schriftgroessen noetig.

### Editorial Typography
Serifenschrift fuer Body (18-20px). Engere Zeilenlaenge (max 60ch). Drop-Caps. Pull-Quotes mit Display-Schrift.

## Anti-Patterns

### Textwueste
Langer Fliesstext ohne Struktur. **Loesung**: Alle 2-3 Absaetze eine Zwischenueberschrift. Aufzaehlungen und Zitate als Rhythmusgeber.

### Schriften-Overload
Mehr als 3 Familien, uneinheitliche Gewichte, zufaellige Groessen. **Loesung**: 2 Familien, definierte Skala, dokumentierte Regeln.

### Zu kleine Schrift
Body unter 16px, besonders auf Mobile. **Loesung**: Body min. 16px, auf Mobile eher 18px. Auf echten Geraeten testen.

### Mangelnder Kontrast
Hellgrauer Text auf weissem Hintergrund. **Loesung**: Min. 4.5:1 fuer Body-Text (WCAG AA). Fuer grosse Headlines (>= 24px): min. 3:1.

## Checkliste

- [ ] Max. 2-3 Schriftfamilien?
- [ ] Typografische Skala definiert und konsequent angewendet?
- [ ] Body mindestens 16px?
- [ ] Zeilenhoehe Body 1.5-1.75, Headlines 1.1-1.3?
- [ ] Zeilenlaenge 45-75 Zeichen (ideal 65ch)?
- [ ] Fonts als WOFF2 mit `font-display: swap`?
- [ ] Max. 4 Font-Dateien geladen?
- [ ] Kontrast Body-Text mindestens 4.5:1?
- [ ] Keine Unterstreichung als Textauszeichnung?
- [ ] Kein Blocksatz ohne Silbentrennung?
- [ ] `clamp()` fuer responsive Groessen?
- [ ] Abstand vor Headlines groesser als nach Headlines?
- [ ] Umlaute und Sonderzeichen in der Schrift vorhanden?
- [ ] Fonts self-hosted (DSGVO)?

## Querverweise

- `ui-design` -- Typografie als Kernelement der visuellen Hierarchie
- `color-theory` -- Schriftfarbe und Kontrastverhaeltnisse
- `accessibility` -- WCAG-Kontrastvorgaben fuer Text
- `responsive-design` -- Fluid Typography ueber Breakpoints
- `branding-identity` -- Schrift als Markenelement
- `visual-direction` -- Aktuelle typografische Trends
