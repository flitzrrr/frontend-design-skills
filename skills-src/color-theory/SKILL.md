---
name: color-theory
description: Farbmodelle, Paletten, Kontrast, Farbwirkung, Farbharmonien und Dark Mode fuer Web-Projekte. Definiert die 60-30-10-Regel, semantische Farbcodierung, Design Tokens und WCAG-Kontrastanforderungen.
---

# Farbtheorie

> Systematische Farbgestaltung -- von der strategischen Farbwahl bis zum barrierefreien Dark Mode.

## Anwendungsbereich

Verwende diesen Skill wenn: Du Farbschemata definierst, Paletten aufbaust, Kontraste pruefst, Dark Mode gestaltest, semantische Farben festlegst, Design Tokens fuer Farben erstellst, oder bestehende Farbkonzepte auf Qualitaet pruefst.

## Prinzipien

### 1. Farben sind Kommunikation -- nicht Dekoration
Jede Farbe transportiert eine Botschaft. Farbwahl ist eine strategische Entscheidung.

### 2. Weniger Farben -- staerkere Wirkung
2-4 Farben reichen fuer 95% aller Projekte. Primaerfarbe + Akzentfarbe + neutrale Toene.

### 3. Kontrast ist Pflicht
Ohne ausreichenden Kontrast sind Farben wirkungslos. Kontrast bestimmt Lesbarkeit, Hierarchie und Barrierefreiheit.

### 4. Konsistenz ueber alle Kanaele
Farben muessen ueberall identisch wirken. Das erfordert ein definiertes Farbsystem mit benannten Tokens.

### 5. Farbe fuer Funktion, nicht nur fuer Stimmung
Farben zeigen Status an (Rot=Fehler, Gruen=Erfolg), signalisieren Interaktivitaet und markieren Zusammengehoerigkeit.

## Regeln

### Farbschema aufbauen

- **DO**: Minimales Schema: 1 Primaerfarbe + 1 Akzentfarbe + 3-5 neutrale Toene.
- **DO**: Abstufungen jeder Farbe in 9-11 Stufen (50-950).
- **DO**: Semantische Farben definieren: `success` (Gruen), `warning` (Orange), `error` (Rot), `info` (Blau).
- **DO**: Farbharmonien als Ausgangspunkt: Komplementaer, Analog oder Triadisch.
- **DON'T**: Zufaellig gewaehlte Farben. Jede braucht Begruendung (Marke, Funktion, Emotion).
- **DON'T**: Mehr als 5 chromatische Farben (exkl. neutrale Toene).

### Farbmodelle & Formate

- **DO**: Intern mit HSL arbeiten (intuitiver fuer systematische Abstufungen).
- **DO**: `oklch()` in modernem CSS fuer perceptuell gleichmaessige Abstufungen.
- **DON'T**: CMYK im Web. CMYK ist fuer Print.

### Kontrast & Lesbarkeit

- **DO**: Normaler Text (< 24px): mindestens **4.5:1** (WCAG AA).
- **DO**: Grosser Text (>= 24px / >= 18.66px bold): mindestens **3:1** (WCAG AA).
- **DO**: UI-Komponenten (Icons, Rahmen, Fokus): mindestens **3:1**.
- **DO**: Farbfehlsichtigkeit simulieren und testen (Protanopie, Deuteranopie, Tritanopie).
- **DON'T**: Farbe als EINZIGES Unterscheidungsmerkmal. Immer zweites Signal (Icon, Text, Form).
- **DON'T**: Helle Pastell-Toene auf weissem Hintergrund fuer Text oder interaktive Elemente.

### Farbwirkung & Psychologie

- **DO**: Primaerfarbe passend zur Branche waehlen:
  - Blau: Vertrauen (Finanzen, Tech, Healthcare)
  - Gruen: Natur, Wachstum (Bio, Nachhaltigkeit)
  - Rot: Energie, Dringlichkeit (Food, Sale)
  - Schwarz: Premium (Luxus, Mode)
  - Orange/Gelb: Optimismus (Startups, Bildung)
  - Violett: Kreativitaet (Kreativbranche, Wellness)
- **DO**: Kulturelle Unterschiede bei internationalen Projekten beachten.
- **DON'T**: Gegen Branchenerwartungen arbeiten ohne bewusste Differenzierungsstrategie.

### Dark Mode

- **DO**: Dark Mode als eigenstaendiges Farbschema entwerfen, nicht invertieren.
- **DO**: Gedaempfte Primaerfarben (weniger Saettigung, mittlere Helligkeit).
- **DO**: Hintergrund: dunkles Grau (#121212 bis #1E1E1E), NICHT reines Schwarz (#000).
- **DO**: Text: #E0E0E0 statt #FFFFFF.
- **DON'T**: Gesaettigte helle Farben auf dunklem Hintergrund -- sie "gluehen".

### Design Tokens

- **DO**: Zwei-Ebenen-System: Primitive Tokens (`--blue-500`) + Semantische Tokens (`--color-primary`).
- **DO**: Ausschliesslich semantische Tokens in Komponenten verwenden.
- **DON'T**: HEX-Werte direkt im Komponenten-CSS.

## Patterns

Detaillierte Pattern-Beschreibungen: siehe `references/patterns.md`

### 60-30-10-Regel
60% dominante Farbe (Hintergrund) + 30% sekundaere (Karten, Navigation) + 10% Akzent (CTAs, Highlights).

### Monochromatisches Schema
Eine Farbe in 5-7 Abstufungen. Akzent durch eine einzige Kontrastfarbe fuer CTAs.

### Komplementaerkontrast
Zwei gegenueberliegende Farben. Nie gleichwertig -- eine dominiert (60-30-10).

### Semantische Farbcodierung
Gruen = Erfolg, Rot = Fehler, Orange = Warnung, Blau = Information. Diese Zuordnungen sind kulturuebergreifend etabliert und NICHT umdeutbar.

## Anti-Patterns

### Regenbogen-Design
Zu viele Farben ohne System. **Loesung**: 60-30-10-Regel. Max. 5 chromatische Farben.

### Farbe als einziges Signal
Rot = Fehler ohne Icon oder Text. **Loesung**: Immer redundantes Signal neben Farbe.

### Trend-Farben blind uebernehmen
Trendfarbe als Primaerfarbe ohne Passung. **Loesung**: Trends als Inspiration, Markenwerte als Entscheidungsgrundlage.

### Kontrast-Verstoesse ignorieren
"Sieht doch gut aus" statt objektive Pruefung. **Loesung**: Jede Kombination mit Tool pruefen (WebAIM, Chrome DevTools).

### Dark Mode als Invertierung
Schwarz und Weiss tauschen. **Loesung**: Eigenstaendiges Schema mit angepasster Saettigung und Helligkeit.

## Checkliste

- [ ] Farbschema definiert: Primaer + Akzent + Neutrale + Semantische?
- [ ] Max. 5 chromatische Farben?
- [ ] 60-30-10-Regel angewendet?
- [ ] Alle Text-Hintergrund-Kombinationen WCAG AA (4.5:1 normal, 3:1 gross)?
- [ ] UI-Komponenten-Kontrast mindestens 3:1?
- [ ] Farbfehlsichtigkeit getestet?
- [ ] Farbe nie als einziges Signal?
- [ ] Design Tokens definiert (primitiv + semantisch)?
- [ ] Keine HEX-Werte direkt in Komponenten?
- [ ] Dark Mode als eigenstaendiges Schema?
- [ ] Dark-Mode-Hintergrund #121212-#1E1E1E (nicht #000)?
- [ ] Farbpsychologie zur Branche passend?

## Querverweise

- `ui-design` -- Farbe als Hierarchie-Werkzeug im Layout
- `web-typography` -- Textfarbe und Kontrastverhaeltnisse
- `accessibility` -- WCAG-Kontrastanforderungen im Detail
- `branding-identity` -- Farbe als Markenidentitaet
- `visual-direction` -- Aktuelle Farbtrends
- `design-trends` -- Farbtrends aus preisgekroenten Websites
