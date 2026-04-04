# Domain: Farbtheorie

> Farbmodelle, Paletten, Kontrast, Farbwirkung, Farbharmonien, Barrierefreiheit

## Prinzipien

### 1. Farben sind Kommunikation -- nicht Dekoration
Jede Farbe transportiert eine Botschaft: Vertrauen (Blau), Energie (Rot), Natur (Gruen), Premium (Schwarz/Gold). Farbwahl ist eine strategische Entscheidung, keine aesthetische Praeferenz.

### 2. Weniger Farben -- staerkere Wirkung
Ein funktionierendes Farbschema braucht 2-4 Farben, nicht 12. Primaerfarbe + Akzentfarbe + neutrale Toene reichen fuer 95% aller Projekte.

### 3. Kontrast ist koenig
Ohne ausreichenden Kontrast sind Farben wirkungslos. Kontrast bestimmt Lesbarkeit, Hierarchie und Barrierefreiheit. Er ist keine Option sondern Pflicht.

### 4. Konsistenz ueber alle Kanaele
Farben muessen auf allen Kanaelen (Web, App, Print, Social Media) identisch wirken. Das erfordert ein definiertes Farbsystem mit benannten Tokens.

### 5. Farbe fuer Funktion, nicht nur fuer Stimmung
Neben der emotionalen Wirkung haben Farben funktionale Aufgaben: Status anzeigen (Rot=Fehler, Gruen=Erfolg), Interaktivitaet signalisieren (CTAs), Zusammengehoerigkeit markieren.

## Regeln

### Farbschema aufbauen

- **DO**: Definiere ein minimales Farbschema: 1 Primaerfarbe + 1 Akzentfarbe + 3-5 neutrale Toene (Weiss bis Dunkelgrau/Schwarz).
- **DO**: Erstelle Abstufungen jeder Farbe in 9-11 Stufen (50-950 oder 100-900). Tools: HSL-Anpassung (Helligkeit variieren, Saettigung leicht anpassen).
- **DO**: Definiere semantische Farben: `success` (Gruen), `warning` (Orange/Gelb), `error` (Rot), `info` (Blau). Diese muessen unabhaengig vom Primaerfarbschema konsistent bleiben.
- **DO**: Verwende Farbharmonien als Ausgangspunkt: Komplementaer (gegenueeliegend im Farbkreis), Analog (benachbart), Triadisch (gleichmaessig verteilt).
- **DON'T**: Verwende rein zufaellig gewaeahlte Farben. Jede Farbe braucht eine Begruendung (Marke, Funktion, Emotion).
- **DON'T**: Setze mehr als 5 chromatische Farben ein (exkl. neutrale Toene). Mehr erzeugt visuelles Rauschen.

### Farbmodelle & Formate

- **DO**: Arbeite intern mit HSL (Hue-Saturation-Lightness) -- es ist intuitiver als HEX oder RGB fuer systematische Farbabstufungen.
- **DO**: Nutze `oklch()` in modernem CSS fuer perceptuell gleichmaessige Farbabstufungen (bessere Gamut-Abdeckung als HSL).
- **DO**: Konvertiere nach HEX oder RGB nur fuer Ausgabe-Formate und Kommunikation mit Entwicklern.
- **DON'T**: Verwende CMYK-Werte im Web. CMYK ist fuer Print -- im Web gilt RGB/HSL/OKLCH.

### Kontrast & Lesbarkeit

- **DO**: Pruefe ALLE Text-Hintergrund-Kombinationen gegen WCAG-Kontrastanforderungen:
  - Normaler Text (< 24px): Mindestens **4.5:1** (AA)
  - Grosser Text (>= 24px oder >= 18.66px bold): Mindestens **3:1** (AA)
  - Fuer AAA-Konformitaet: 7:1 (normal) bzw. 4.5:1 (gross)
- **DO**: Pruefe Kontrast fuer UI-Komponenten (Icons, Rahmen, Fokus-Indikatoren): Mindestens **3:1** gegen den Hintergrund.
- **DO**: Teste Farben mit Simulationswerkzeugen fuer Farbfehlsichtigkeit (Protanopie, Deuteranopie, Tritanopie).
- **DON'T**: Verwende Farbe als EINZIGES Unterscheidungsmerkmal (z.B. Rot/Gruen fuer Fehler/Erfolg). Immer ein zweites Signal (Icon, Text, Form) hinzufuegen.
- **DON'T**: Verwende helle Pastell-Toene auf weissem Hintergrund fuer Text oder interaktive Elemente.

### Farbwirkung & Psychologie

- **DO**: Waehle die Primaerfarbe passend zur Branche und Zielgruppe:
  - **Blau**: Vertrauen, Serioesitaet (Finanzen, Tech, Healthcare)
  - **Gruen**: Natur, Wachstum, Gesundheit (Bio, Nachhaltigkeit, Wellness)
  - **Rot**: Energie, Dringlichkeit, Leidenschaft (Food, Sale, Entertainment)
  - **Schwarz**: Premium, Eleganz, Autoritaet (Luxus, Mode, Automotive)
  - **Orange/Gelb**: Optimismus, Kreativitaet, Jugendlichkeit (Startups, Bildung)
  - **Violett**: Kreativitaet, Fantasie, Spiritualitaet (Kreativbranche, Wellness)
- **DO**: Beachte kulturelle Unterschiede bei internationalen Projekten. Weiss = Reinheit (westlich) vs. Trauer (ostasiatisch).
- **DON'T**: Waehle Farben gegen die etablierten Branchenerwartungen, ohne bewusste Differenzierungsstrategie.

### Dark Mode

- **DO**: Entwirf Dark Mode als eigenstaendiges Farbschema, nicht als simples Invertieren.
- **DO**: Verwende im Dark Mode gedaempfte Versionen der Primaerfarben (weniger Saettigung, mittlere Helligkeit).
- **DO**: Setze den Hintergrund auf dunkles Grau (#121212 bis #1E1E1E), nicht auf reines Schwarz (#000000). Reines Schwarz erzeugt unangenehmen Kontrast.
- **DO**: Reduziere die Helligkeit weisser Flaechen (Text: #E0E0E0 statt #FFFFFF).
- **DON'T**: Verwende gesaettigte helle Farben auf dunklem Hintergrund -- sie "gluehen" und ermueden die Augen.

### Design Tokens

- **DO**: Definiere Farben als Token in zwei Ebenen:
  - **Primitive Tokens**: `--blue-500: #3B82F6`, `--gray-100: #F3F4F6`
  - **Semantische Tokens**: `--color-primary: var(--blue-500)`, `--color-error: var(--red-500)`, `--color-bg-surface: var(--gray-100)`
- **DO**: Verwende ausschliesslich semantische Tokens in Komponenten. Niemals primitive Werte direkt referenzieren.
- **DON'T**: Verwende HEX-Werte direkt im CSS von Komponenten. Immer ueber Tokens referenzieren.

## Patterns

### 60-30-10-Regel
**Wann**: Jedes Farbschema anwenden.
**Umsetzung**: 60% dominante Farbe (Hintergrund, grosse Flaechen) + 30% sekundaere Farbe (Karten, Sektionen, Navigation) + 10% Akzentfarbe (CTAs, Highlights, interaktive Elemente).
**Vorteil**: Erzeugt visuelles Gleichgewicht und klare Hierarchie.

### Monochromatisches Schema
**Wann**: Minimalistische Designs, Corporate Websites, Content-fokussierte Seiten.
**Umsetzung**: Eine Farbe in 5-7 Abstufungen (Hell bis Dunkel). Akzent durch eine einzige Kontrastfarbe fuer CTAs.

### Komplementaerkontrast
**Wann**: Energetische, auffaellige Designs. E-Commerce, Aktionsseiten.
**Umsetzung**: Zwei gegenueberliegende Farben im Farbkreis. Vorsicht: Nie gleichwertig einsetzen -- eine dominiert (60-30-10).

### Semantische Farbcodierung
**Wann**: Dashboards, Formulare, Systeme mit Statusanzeigen.
**Umsetzung**: Gruen = Erfolg/Positiv, Rot = Fehler/Negativ, Orange = Warnung, Blau = Information. Diese Zuordnungen sind kulturuegbergreifend etabliert und duerfen NICHT umgedeutet werden.

## Anti-Patterns

### Regenbogen-Design
Zu viele Farben ohne System. Jede Sektion in einer anderen Farbe. **Loesung**: 60-30-10-Regel. Maximal 5 chromatische Farben.

### Farbe als einziges Signal
Rot = Fehler ohne Icon oder Text. Farb-codierte Navigation ohne Labels. **Loesung**: Immer ein redundantes Signal (Text, Icon, Form) neben Farbe.

### Trend-Farben blind uebernehmen
Trendfarbe des Jahres als Primaerfarbe waehlen, ohne Passung zu pruefen. **Loesung**: Trends als Inspiration, Markenwerte als Entscheidungsgrundlage.

### Kontrast-Verstoesse ignorieren
"Das sieht doch gut aus" statt objektive Kontrastpruefung. **Loesung**: Jede Text-Hintergrund-Kombination mit Tool pruefen (WebAIM Contrast Checker, Chrome DevTools).

### Dark Mode als Invertierung
Einfach Schwarz und Weiss tauschen. **Loesung**: Eigenstaendiges Dark-Scheme mit angepasster Saettigung, Helligkeit und Kontrastverhaeltnissen.

## Checkliste

- [ ] Farbschema definiert: Primaer + Akzent + Neutrale + Semantische Farben?
- [ ] Maximal 5 chromatische Farben im Schema?
- [ ] 60-30-10-Regel angewendet?
- [ ] Alle Text-Hintergrund-Kombinationen WCAG AA-konform (4.5:1 normal, 3:1 gross)?
- [ ] UI-Komponenten-Kontrast mindestens 3:1?
- [ ] Farbfehlsichtigkeit getestet (Protanopie, Deuteranopie)?
- [ ] Farbe nie als einziges Unterscheidungsmerkmal?
- [ ] Design Tokens definiert (primitiv + semantisch)?
- [ ] Keine HEX-Werte direkt in Komponenten-CSS?
- [ ] Dark Mode als eigenstaendiges Schema (kein simples Invertieren)?
- [ ] Dark-Mode-Hintergrund #121212-#1E1E1E (nicht reines Schwarz)?
- [ ] Farbpsychologie zur Branche/Zielgruppe passend?
- [ ] Kulturelle Farbassoziation bei internationalen Projekten geprueft?

## Querverweise

- [01-UI-Design](01-ui-design.md) -- Farbe als Hierarchie-Werkzeug im Layout
- [03-Typografie](03-typography.md) -- Textfarbe und Kontrastverhaeltnisse
- [05-Barrierefreiheit](05-accessibility.md) -- WCAG-Kontrastanforderungen im Detail
- [10-Branding](10-branding.md) -- Farbe als Markenidentitaet
- [18-Visuelle Richtung](18-visual-direction.md) -- Aktuelle Farbtrends

## Quellen

- webdesign-journal.de: "Farbenlehre 2026 -- Alle Infos zu Farbe und ihren Einsatz" (Hauptquelle: Farbtheorie, Farbkreise, Farbmodelle, Farbkomponenten, Harmonien, Schemata, Wirkung)
- webdesign-journal.de: Verlinkte Artikel zu Komplementaerfarben, Designkontrasten, Farbverlaeufen, Farbkombinationen, Farbtrends, Farbharmonien, Farbpaletten
- Dribbble: Trending Farbpaletten (gedaempfte Toene, Monochrom-Trends, Gradient-Einsatz in SaaS/Landing Pages)
- Behance: Aktuelle Farbwelten aus UI/UX-Projekten (Corporate-Paletten, E-Commerce-Farben, Klinik/Wellness-Schemata)
- Awwwards: Farbnutzung in preisgekroenten Websites (Dark-Mode-Trends, monochromatische Ansaetze, Neon-Akzente)
