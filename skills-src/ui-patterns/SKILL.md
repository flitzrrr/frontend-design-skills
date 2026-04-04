---
name: ui-patterns
description: Proven, real-world UI interaction patterns from shipped products. Covers hero sections, navigation, cards, pricing, testimonials, CTAs, forms, and footer patterns derived from SiteInspire, CSSDA, Godly, Lapa Ninja, and CSS Winner analysis.
---

# UI-Patterns

> Bewaehrte Interaktionsmuster aus ausgelieferten Produkten. Keine Theorie, sondern reale Patterns von preisgekroenten Sites und erfolgreichen Produkten.

## Anwendungsbereich

Verwende diesen Skill wenn:
- Du konkrete UI-Elemente gestaltest (Hero, Navigation, Karten, Formulare, Footer)
- Du Landing-Pages strukturierst und Conversion-relevante Patterns brauchst
- Du Pricing-Tabellen, Testimonials oder CTAs entwirfst
- Du sicherstellen willst, dass deine Patterns bewaehrten Standards entsprechen

## Prinzipien

### 1. Patterns folgen Erwartungen
Nutzer haben mentale Modelle. Ein Hamburger-Menue oeffnet eine Navigation, ein Warenkorb-Icon fuehrt zum Checkout. Breche Erwartungen nur mit klarem Mehrwert.

### 2. Progressive Offenlegung
Zeige nur, was im aktuellen Kontext relevant ist. Details auf Interaktion enthuellen, nicht alles gleichzeitig.

### 3. Ein primaerer CTA pro Viewport
Jeder sichtbare Bereich hat genau eine Hauptaktion. Alles andere ist sekundaer oder tertiaer.

### 4. Konsistenz ueber Kreativitaet
Innerhalb eines Produkts muessen gleiche Aktionen gleich aussehen. Kreative Variation zwischen Produkten, Konsistenz innerhalb.

### 5. Mobile-First ist Pflicht
Patterns muessen auf 375px funktionieren, bevor sie auf 1440px erweitert werden.

## Regeln

### Hero-Sektionen
- **DO**: Eine der drei bewaehrten Hero-Varianten waehlen:
  - **Statement Hero**: Grosse Headline + Subline + CTA. Kein Bild. Fuer SaaS/Tech.
  - **Split Hero**: Text links, Visual rechts. Fuer Produkte mit visueller Erklaerung.
  - **Immersive Hero**: Vollbild-Bild/Video mit Overlay-Text. Fuer Brands/Portfolios.
- **DO**: CTA above-the-fold sichtbar halten.
- **DO**: Klare visuelle Hierarchie: Headline > Subline > CTA > sekundaere Elemente.
- **DON'T**: Slider/Karussells im Hero. Nachweislich niedrige Engagement-Raten.
- **DON'T**: Mehr als 15 Woerter in der Hero-Headline.
- **DON'T**: Auto-Play-Video mit Ton.

### Navigation
- **DO**: Bewaehrte Navigationsform waehlen:
  - **Sticky Top Bar**: Logo links, Links mitte/rechts, CTA rechts. Standard fuer SaaS.
  - **Hamburger Overlay**: Vollbild-Navigation hinter Hamburger-Icon. Fuer Kreativ-Sites.
  - **Minimal Header**: Nur Logo + Hamburger. Fuer immersive Erlebnisse.
- **DO**: Auto-Hide bei Scroll nach unten, Einblenden bei Scroll nach oben.
- **DO**: Aktive Seite in der Navigation visuell markieren.
- **DON'T**: Mehr als 7 Hauptnavigationspunkte.
- **DON'T**: Mega-Menues auf Mobil. Akkordeons stattdessen.
- **DON'T**: Navigation ohne Skip-Link fuer Tastaturnutzer.

### Karten-Layouts
- **DO**: Konsistente Kartenstruktur: Bild oben, Titel, Beschreibung, Meta, CTA unten.
- **DO**: Gesamte Karte klickbar machen, nicht nur den CTA-Text.
- **DO**: Hover-States: Schatten-Vertiefung, leichter Scale (1.02), Bild-Zoom oder Overlay.
- **DON'T**: Karten ohne visuelle Grenze (Schatten, Border oder Hintergrundfarbe noetig).
- **DON'T**: Unterschiedlich hohe Karten in einer Reihe (Ausnahme: bewusstes Masonry).

### Formulare
- **DO**: Einspaltiges Layout -- hoehere Completion-Rates.
- **DO**: Inline-Validierung bei Fokusverlust, nicht erst bei Submit.
- **DO**: Labels ueber dem Input-Feld, nicht als Placeholder.
- **DO**: Fehler direkt am betroffenen Feld, nicht in Sammel-Meldung.
- **DON'T**: Mehr als 5 Felder pro sichtbarem Abschnitt.
- **DON'T**: Captchas als Standard. Honeypot und Rate-Limiting zuerst.

### CTAs
- **DO**: Gefuellte Buttons mit Kontrastfarbe fuer primaere CTAs.
- **DO**: Aktionsorientierte Labels: "Jetzt starten", "Kostenlos testen", "Demo buchen".
- **DO**: Visuelles Feedback: Hover-State, Loading-State, Success-State.
- **DON'T**: Mehr als 2 CTAs nebeneinander.
- **DON'T**: "Absenden" oder "Klick hier" als Button-Label.

Weitere Regeln (Pricing, Testimonials, Footer): siehe `references/extended-rules.md`

## Patterns

Detaillierte Pattern-Beschreibungen: siehe `references/patterns.md`

| Pattern | Einsatz | Kern-Idee |
|---|---|---|
| Feature-Showcase Tabs | SaaS-Landing-Pages | Horizontale Tabs, wechselnder Content |
| Sticky-Section Scroll | Produkt-Erklaerungen | Links sticky, rechts scrollt |
| Marquee-Social-Proof | B2B-SaaS, Plattformen | Auto-scrollende Logo-Reihe |
| Command Palette | Power-User-Tools, Dashboards | Cmd+K Fuzzy-Matching |
| Mega-Footer Conversion | SaaS, letzte Conversion-Chance | CTA-Block + klassischer Footer |
| Comparison-Table | Wettbewerbs-Differenzierung | Spaltenvergleich mit Haekchen/Kreuzen |
| Onboarding-Wizard | Komplexe Produkte | Mehrstufiger Prozess, max. 5 Schritte |

## Anti-Patterns

1. **Karussell als Hauptnavigation** -- Nutzer interagieren selten mit Slides nach dem ersten.
2. **Infinite Scroll ohne Orientierung** -- Ohne Seitenende fehlt Abschluss. "Zurueck nach oben" ist Pflicht.
3. **Modal auf Modal** -- Verschachtelte Modals verwirren. Maximal eine Ebene Overlay.
4. **Versteckter Primaer-CTA** -- Wenn der wichtigste Button erst nach Scrollen sichtbar wird.
5. **Toast-Notification-Flut** -- Mehr als eine gleichzeitig ist Rauschen. Queue mit Timeout.
6. **Tooltip als einzige Erklaerung** -- Mobile hat kein Hover. Tooltips sind Ergaenzung, nicht Ersatz.
7. **Fake-Chat-Widgets** -- Pop-ups, die Chat simulieren, aber nur Formulare sind.
8. **Dropdown fuer weniger als 5 Optionen** -- Radio-Buttons oder Segmented-Controls sind schneller.

## Checkliste

- [ ] Hero nutzt eine der drei bewaehrten Varianten (Statement, Split, Immersive)
- [ ] Genau ein primaerer CTA pro Viewport sichtbar
- [ ] Navigation hat maximal 7 Hauptpunkte
- [ ] Aktive Seite in Navigation markiert
- [ ] Alle Karten vollstaendig klickbar
- [ ] Formulare einspaltig mit Labels ueber Feldern
- [ ] Inline-Validierung bei Fokusverlust implementiert
- [ ] Pricing zeigt 3 Optionen mit hervorgehobener Empfehlung
- [ ] Testimonials mit echten Namen, Rollen und Fotos
- [ ] Footer enthaelt Impressum und Datenschutz-Links
- [ ] Mobile Navigation als eigenstaendiges Pattern
- [ ] Skip-Link fuer Tastatur-Navigation vorhanden
- [ ] Loading-States fuer alle asynchronen Aktionen
- [ ] Error-States fuer Formulare und Datenladungen
- [ ] Empty-States fuer Listen und Dashboards

## Querverweise

- `design-trends` -- Uebergeordnete Trends, die diese Patterns praegen
- `visual-direction` -- Visuelle Ausfuehrung der Patterns (Farben, Typo, Spacing)
- `component-patterns` -- Technische Komponentenstruktur fuer diese Patterns
- `agent-ui-design` -- KI-spezifische UI-Patterns
- `navigation-design` -- Vertiefte Navigations-Patterns
- `landing-pages` -- Landing-Page-spezifische Pattern-Anwendung
- `responsive-design` -- Mobile-Varianten der Patterns
- `accessibility` -- Barrierefreiheits-Anforderungen
