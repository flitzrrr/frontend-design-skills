# Domain: UI-Patterns

> Bewaehrte, reale Interaktionsmuster aus ausgelieferten Produkten. Abgeleitet aus Analyse von SiteInspire, CSSDA WOTD-Gewinnern, Godly-Featured Sites, Lapa Ninja (7.300+ Landing Pages) und CSS Winner.

## Prinzipien

1. **Patterns folgen Erwartungen** -- Nutzer haben mentale Modelle. Ein Hamburger-Menue oeffnet eine Navigation, ein Warenkorb-Icon fuehrt zum Checkout. Breche Erwartungen nur mit klarem Mehrwert.
2. **Progressive Offenlegung** -- Zeige nur, was im aktuellen Kontext relevant ist. Details auf Interaktion enthuellen, nicht alles gleichzeitig.
3. **Ein primaerer CTA pro Viewport** -- Jeder sichtbare Bereich hat genau eine Hauptaktion. Alles andere ist sekundaer oder tertiaer.
4. **Konsistenz ueber Kreativitaet** -- Innerhalb eines Produkts muessen gleiche Aktionen gleich aussehen. Kreative Variation zwischen Produkten, Konsistenz innerhalb.
5. **Mobile-First ist Pflicht** -- Patterns muessen auf 375px funktionieren, bevor sie auf 1440px erweitert werden. Lapa Ninja zeigt: ueber 60% des Traffics ist mobil.

## Regeln

### Hero-Sektionen

- **MACHE** eine der drei bewaehrten Hero-Varianten:
  - **Statement Hero**: Grosse Headline + Subline + CTA. Kein Bild. Fuer SaaS und Tech. (Amie, Reflect auf Godly)
  - **Split Hero**: Text links, Visual rechts (oder umgekehrt). Fuer Produkte mit visueller Erklaerung.
  - **Immersive Hero**: Vollbild-Bild/Video mit Overlay-Text. Fuer Brands und Portfolios. (SOM CSSDA 8.56)
- **MACHE** den CTA above-the-fold sichtbar. Kein Scrollen noetig, um die Hauptaktion zu finden.
- **MACHE** eine klare visuelle Hierarchie: Headline > Subline > CTA > sekundaere Elemente.
- **VERMEIDE** Slider/Karussells im Hero. Sie haben nachweislich niedrige Engagement-Raten. Kein einziger CSSDA-WOTD-Gewinner (Maerz/April 2026) nutzt Hero-Slider.
- **VERMEIDE** mehr als 15 Woerter in der Hero-Headline. Kuerze ist Staerke.
- **VERMEIDE** Auto-Play-Video mit Ton im Hero. Stummgeschaltetes Video oder statisches Bild.

### Navigation

- **MACHE** eine der bewaehrten Navigationsformen:
  - **Sticky Top Bar**: Logo links, Links mitte/rechts, CTA rechts. Standard fuer SaaS. (SiteInspire Kategorie "Agencies": 2.185 Sites)
  - **Hamburger Overlay**: Vollbild-Navigation hinter Hamburger-Icon. Fuer Portfolio und Kreativ-Sites. (Godly: Lusion, Christopher Ireland)
  - **Minimal Header**: Nur Logo + Hamburger. Fuer immersive Erlebnisse.
- **MACHE** die Navigation bei Scroll nach unten ausblenden und bei Scroll nach oben wieder einblenden (Auto-Hide-Pattern).
- **MACHE** aktive Seite in der Navigation visuell markieren.
- **VERMEIDE** mehr als 7 Hauptnavigationspunkte. Cognitive Load steigt exponentiell.
- **VERMEIDE** Mega-Menues auf mobilen Geraeten. Verschachtelte Akkordeons stattdessen.
- **VERMEIDE** Navigation ohne Skip-Link fuer Tastaturnutzer.

### Karten-Layouts

- **MACHE** konsistente Kartenstrukturen: Bild/Visual oben, Titel, Beschreibung, Meta-Info, CTA unten.
- **MACHE** die gesamte Karte klickbar, nicht nur den CTA-Text. Grosse Klickflaeche = bessere UX.
- **MACHE** Karten in responsiven Grids: 3 Spalten Desktop, 2 Tablet, 1 Mobil. Oder Bento-Grid fuer visuelle Spannung.
- **MACHE** Hover-States auf Karten: Schatten-Vertiefung, leichter Scale (1.02), Bild-Zoom oder Overlay.
- **VERMEIDE** Karten ohne klare visuelle Grenze. Schatten, Border oder Hintergrundfarbe noetig.
- **VERMEIDE** unterschiedlich hohe Karten in einer Reihe (ausser bewusst als Masonry-Layout). CSS Winner zeigt: einheitliche Hoehe wirkt professioneller.

### Pricing-Tabellen

- **MACHE** 3 Optionen: Basic, Pro (hervorgehoben), Enterprise. Dribbble und Lapa Ninja zeigen: 3-Spalten-Pricing dominiert.
- **MACHE** die empfohlene Option visuell hervorheben: erhoehte Karte, Akzentfarbe, "Beliebteste"-Badge.
- **MACHE** einen Toggle fuer monatlich/jaehrlich mit sichtbarer Ersparnis.
- **MACHE** Feature-Vergleich als expandierbare Tabelle unter den Pricing-Karten.
- **VERMEIDE** mehr als 4 Pricing-Stufen. Decision Paralysis tritt ein.
- **VERMEIDE** versteckte Kosten. Transparenz baut Vertrauen auf.

### Testimonials und Social Proof

- **MACHE** echte Zitate mit Name, Rolle, Unternehmen und Foto. Anonyme Testimonials wirken unglaubwuerdig.
- **MACHE** eine der bewaehrten Formen:
  - **Logo-Leiste**: Kundenlogos in horizontaler Reihe. Fuer B2B-Vertrauen.
  - **Zitat-Karten**: Einzelne Testimonials in Karten. Fuer emotionale Wirkung.
  - **Scroll-Marquee**: Horizontal scrollende Testimonials. Aktuell beliebt auf Godly-Featured Sites.
- **MACHE** Zahlen wo moeglich: "10.000+ Nutzer", "4.8/5 Sterne", "97% Zufriedenheit".
- **VERMEIDE** mehr als 6 Testimonials sichtbar gleichzeitig. Qualitaet ueber Quantitaet.
- **VERMEIDE** generische Zitate ohne Spezifik. Konkrete Ergebnisse sind ueberzeugender.

### Call-to-Action (CTA)

- **MACHE** CTAs als gefuellte Buttons mit Kontrastfarbe. Primaer-CTA muss sich visuell abheben.
- **MACHE** aktionsorientierte Labels: "Jetzt starten", "Kostenlos testen", "Demo buchen". Nicht "Absenden" oder "Klick hier".
- **MACHE** sekundaere CTAs als Ghost-Buttons (Outline) oder Text-Links.
- **MACHE** visuelles Feedback: Hover-State, Loading-State, Success-State.
- **VERMEIDE** mehr als 2 CTAs nebeneinander. Ein primaerer, ein sekundaerer.
- **VERMEIDE** CTAs, die wie deaktiviert aussehen (graue Farbe ohne disabled-State).

### Formulare

- **MACHE** einspaltiges Layout. Lapa Ninja und CSSDA-Gewinner zeigen: einspaltige Formulare haben hoehere Completion-Rates.
- **MACHE** inline Validierung bei Fokusverlust, nicht erst bei Submit.
- **MACHE** Labels ueber dem Input-Feld, nicht als Placeholder. Placeholder verschwinden bei Eingabe.
- **MACHE** Fehler direkt am betroffenen Feld anzeigen, nicht in einer Sammel-Meldung oben.
- **MACHE** Fortschrittsanzeige bei mehrstufigen Formularen.
- **VERMEIDE** mehr als 5 Felder pro sichtbarem Abschnitt. Progressive Disclosure fuer laengere Formulare.
- **VERMEIDE** Captchas als Standard. Honeypot-Felder und Rate-Limiting zuerst.

### Footer

- **MACHE** strukturierte Footer mit klaren Spalten: Produkt, Unternehmen, Ressourcen, Legal.
- **MACHE** einen sekundaeren CTA oder Newsletter-Signup im Footer.
- **MACHE** Social-Media-Links als Icon-Reihe, nicht als Text-Links.
- **VERMEIDE** Footer ohne Impressum/Datenschutz-Links (rechtlich notwendig in DE/EU).
- **VERMEIDE** Footer, die laenger als 2 Viewports sind. Komprimieren durch Akkordeon auf Mobil.

## Patterns

### Feature-Showcase mit Tabs
**Wann:** SaaS-Landing-Pages mit mehreren Kernfeatures.
**Was:** Horizontale Tab-Leiste, darunter wechselnder Content (Bild + Text). Jeder Tab zeigt ein Feature. Dribbble-Designs und Behance-Projekte zeigen dies als dominantes SaaS-Pattern.

### Sticky-Section mit Scroll-Wechsel
**Wann:** Produkt-Erklaerungen mit mehreren Aspekten.
**Was:** Linke Spalte bleibt sticky, rechte Spalte scrollt und wechselt Inhalte. Apple-inspiriert, auf Godly und Awwwards verbreitet.

### Marquee-Social-Proof
**Wann:** B2B-SaaS, Plattformen mit bekannten Kunden.
**Was:** Horizontal auto-scrollende Logo-Reihe. Endlos-Loop ohne sichtbaren Anfang/Ende. CSS-only mit animation: translateX.

### Command Palette
**Wann:** Power-User-Tools, Developer-Produkte, Dashboards.
**Was:** Cmd+K oeffnet Suchfeld mit Fuzzy-Matching. Reflect, Linear und Notion (alle Godly-featured) nutzen dies.

### Mega-Footer als Conversion-Zone
**Wann:** SaaS-Produkte, die letzte Conversion-Chance vor Verlassen.
**Was:** Footer-Bereich beginnt mit grossem CTA-Block ("Bereit zu starten?"), gefolgt von klassischem Footer mit Links.

### Comparison-Table
**Wann:** Produkte, die sich von Wettbewerbern differenzieren.
**Was:** Spaltenvergleich mit Haekchen/Kreuzen. Eigenes Produkt hervorgehoben. Lapa Ninja zeigt dies bei SaaS-Landing-Pages.

### Onboarding-Wizard
**Wann:** Komplexe Produkte mit Setup-Prozess.
**Was:** Mehrstufiger, gefuehrter Prozess mit Fortschrittsbalken. Jeder Schritt hat ein klares Ziel. Dribbble-Dashboard-Designs zeigen: maximal 5 Schritte.

## Anti-Patterns

1. **Karussell als Hauptnavigation** -- Nutzer interagieren selten mit Slides nach dem ersten. Statischer Content konvertiert besser.
2. **Infinite Scroll ohne Orientierung** -- Ohne Seitenende fehlt der Abschluss. "Zurueck nach oben"-Button und Lade-Indikatoren sind Pflicht.
3. **Modal auf Modal** -- Verschachtelte Modals verwirren. Maximal eine Ebene Overlay.
4. **Versteckter Primaer-CTA** -- Wenn der wichtigste Button erst nach Scrollen sichtbar wird, gehen Conversions verloren.
5. **Toast-Notification-Flut** -- Mehr als eine Benachrichtigung gleichzeitig ist Rauschen. Queue mit Timeout nutzen.
6. **Tooltip als einzige Erklaerung** -- Mobile Geraete haben kein Hover. Tooltips sind Ergaenzung, nicht Ersatz fuer Labels.
7. **Fake-Chat-Widgets** -- Pop-ups, die echten Chat simulieren, aber nur Formulare sind. Nutzer fuehlen sich getaeuscht.
8. **Dropdown fuer weniger als 5 Optionen** -- Radio-Buttons oder Segmented-Controls sind schneller zu erfassen.

## Checkliste

- [ ] Hero hat eine der drei bewaehrten Varianten (Statement, Split, Immersive)
- [ ] Genau ein primaerer CTA pro Viewport sichtbar
- [ ] Navigation hat maximal 7 Hauptpunkte
- [ ] Aktive Seite ist in der Navigation markiert
- [ ] Alle Karten sind vollstaendig klickbar
- [ ] Formulare sind einspaltig mit Labels ueber Feldern
- [ ] Inline-Validierung bei Fokusverlust implementiert
- [ ] Pricing zeigt 3 Optionen mit hervorgehobener Empfehlung
- [ ] Testimonials haben echte Namen, Rollen und Fotos
- [ ] Footer enthaelt Impressum und Datenschutz-Links
- [ ] Mobile Navigation ist als eigenstaendiges Pattern gestaltet
- [ ] Skip-Link fuer Tastatur-Navigation vorhanden
- [ ] Loading-States fuer alle asynchronen Aktionen definiert
- [ ] Error-States fuer alle Formulare und Datenladungen definiert
- [ ] Empty-States fuer Listen und Dashboards gestaltet

## Querverweise

- `16-design-trends.md` -- Uebergeordnete Trends, die diese Patterns praegen
- `18-visual-direction.md` -- Visuelle Ausfuehrung der Patterns (Farben, Typo, Spacing)
- `19-component-architecture.md` -- Technische Komponentenstruktur fuer diese Patterns
- `04-layout.md` -- Grid-System und Spacing-Regeln (falls vorhanden)

## Quellen

- **SiteInspire** (siteinspire.com) -- Kuratierte Galerie mit Kategorien: Agencies (2.185), Typographic (2.052), Portfolio (1.291). Analyse der populaersten Kategorien und Styles.
- **CSSDA WOTD** (cssdesignawards.com) -- Maerz/April 2026 Gewinner mit UI/UX/Innovation-Scores. Sites wie Sirnik (8.13), Champion For Good (8.57), SOM Power (8.56).
- **Godly** (godly.website) -- Featured Sites mit Style-Tags: Motion, Clean, Dark, Minimal, Portfolio, SaaS. 80+ analysierte Sites.
- **CSS Winner** (csswinner.com) -- Design/Functionality/Usability/Content-Scoring. SOTD-Analyse Maerz/April 2026.
- **Lapa Ninja** (lapa.ninja) -- 7.300+ Landing Pages seit 2015, 15.000+ Vollseiten-Screenshots. Kategorien inkl. SaaS, Portfolio, Ecommerce.
- **Dribbble** (dribbble.com) -- Dashboard-Designs (Education Product Filko), Email Marketing Platform UI, Restaurant Management Dashboard, SaaS-Landing-Pages.
- **Behance** (behance.net) -- Top-Projekte: lifeOS AI Agents App, SmileCare Web Platform, Lifestyle App Design, Charging Stations App, Qupid Protocol.
