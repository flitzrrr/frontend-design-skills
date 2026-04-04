# Web-Typografie -- Patterns (Referenz)

## Typografische Hierarchie (Standard-Setup)

Fuer jedes Webprojekt verbindlich:

| Ebene | Groesse | Gewicht | Line-Height | Zusatz |
|-------|---------|---------|-------------|--------|
| H1 | 40-56px | Bold (700) | 1.1 | Primaere Schrift |
| H2 | 32-40px | SemiBold (600) | 1.2 | Primaere Schrift |
| H3 | 24-28px | SemiBold (600) | 1.3 | Primaere oder sekundaere Schrift |
| Body | 16-18px | Regular (400) | 1.6 | Sekundaere Schrift |
| Small/Caption | 14px | Regular (400) | 1.5 | Sekundaere Schrift |
| Eyebrow/Label | 12-14px | SemiBold (600) | 1.5 | Uppercase, `letter-spacing: 0.05em` |

## Typografische Skalen

### Major Third (1.250)
Basis 16px: 16 / 20 / 25 / 31 / 39 / 49px

### Perfect Fourth (1.333)
Basis 16px: 16 / 21 / 28 / 38 / 50 / 67px

### Minor Third (1.200)
Basis 16px: 16 / 19 / 23 / 28 / 33 / 40px

Regel: Jede verwendete Groesse muss Teil der definierten Skala sein. Keine willkuerlichen Zwischenwerte.

## Fluid Typography

**CSS-Implementierung**:

```css
:root {
  --font-body: clamp(1rem, 0.5vw + 0.875rem, 1.125rem);
  --font-h3: clamp(1.25rem, 1vw + 1rem, 1.75rem);
  --font-h2: clamp(1.5rem, 2vw + 1rem, 2.5rem);
  --font-h1: clamp(2rem, 3vw + 1rem, 3.5rem);
}
```

**Vorteile**:
- Keine Media-Query-Breakpoints fuer Schriftgroessen noetig
- Fliessender Uebergang zwischen Mobile und Desktop
- Eine Zeile CSS pro Groessenstufe

## Editorial Typography

**Wann**: Blogs, Magazine, Long-Form-Content.

**Umsetzung**:
- Serifenschrift fuer Body: Georgia, Lora, Merriweather
- Groessere Schrift: 18-20px
- Engere Zeilenlaenge: max 60ch
- Drop-Caps fuer Artikelanfaenge
- Pull-Quotes mit Display-Schrift
- Grosszuegige Absatzabstaende

**CSS Drop-Cap**:
```css
.article p:first-of-type::first-letter {
  font-size: 3.5em;
  float: left;
  line-height: 0.8;
  margin-right: 0.1em;
  font-family: var(--font-display);
}
```

## Bewaehrte Schriftpaarungen

| Headline | Body | Stil |
|----------|------|------|
| Playfair Display | Source Sans Pro | Klassisch-elegant |
| Merriweather | Open Sans | Editorial |
| Poppins | Inter | Modern-sauber |
| DM Serif Display | DM Sans | Harmonisch (gleiche Familie) |
| Fraunces | Work Sans | Kreativ-professionell |

## Abstaende & Rhythmus

- Abstand zwischen Absaetzen: 1-1.5x der Zeilenhoehe
- Abstand VOR Headline: groesser als Abstand NACH Headline (Headline gehoert zum folgenden Absatz)
- Letter-spacing Uppercase: +0.02em bis +0.05em
- Letter-spacing grosse Headlines: -0.01em bis -0.02em
- Kein identischer Abstand ueberall: Vertikaler Rhythmus braucht hierarchische Variation

## Font-Loading-Strategie

```html
<!-- Preload der wichtigsten Schrift -->
<link rel="preload" href="/fonts/inter-var.woff2" as="font" type="font/woff2" crossorigin>

<!-- Font-Face mit swap -->
<style>
@font-face {
  font-family: 'Inter';
  src: url('/fonts/inter-var.woff2') format('woff2');
  font-weight: 100 900;
  font-display: swap;
}
</style>
```

Regeln:
- Maximal 4 Font-Dateien laden
- WOFF2-Format (beste Komprimierung)
- Variable Fonts wenn moeglich (ein File fuer alle Gewichte)
- Subsetting fuer nicht benoetigte Zeichen
