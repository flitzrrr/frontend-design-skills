# Domain: Bilder & Medien

> Bildauswahl, visuelle Strategie, Optimierung, SVG, Icons, Lazy Loading und der strategische Einsatz von Bildern im UI-Design.

## Prinzipien

1. **Bilder sind Inhalt, nicht Dekoration**: Jedes Bild muss eine Funktion erfuellen -- Information vermitteln, Emotion wecken, Orientierung bieten oder die Marke staerken. Bilder ohne Zweck sind Ballast.
2. **Qualitaet schlaegt Quantitaet**: Wenige hochwertige, authentische Bilder wirken staerker als viele generische Stockfotos. Ein schlechtes Bild beschaedigt die wahrgenommene Qualitaet der gesamten Seite.
3. **Bildstrategie vor Bildauswahl**: Definiere zuerst das visuelle Konzept (Stil, Stimmung, Farbwelt, Bildsprache), dann waehle Bilder aus. Nicht umgekehrt.
4. **Performance ist nicht verhandelbar**: Bilder sind der groesste Performance-Faktor. Jedes Bild muss optimiert, komprimiert und im richtigen Format ausgeliefert werden.
5. **Zusammenspiel von Text und Bild**: Texte und Bilder ergaenzen sich. Sie transportieren gemeinsam eine klare Botschaft und unterstuetzen die Benutzerfuehrung.
6. **Authentizitaet ueber Perfektion**: Echte Menschen in echten Situationen ueberzeugen mehr als gestellte Stockfoto-Szenen. Authentische Portraits wirken immer.

## Regeln

### DO: Bildstrategie entwickeln
- FORMULIERE ein klares visuelles Konzept, bevor du Bilder auswaehlst.
- DEFINIERE Zielgruppe, gewuenschte Emotion und Markenimage als Auswahlkriterien.
- WAEHLE Bilder mit einheitlichem Stil (Farbwelt, Bildausschnitt, Beleuchtung, Stimmung).
- STELLE Kontinuitaet sicher: Bildsprache muss ueber die gesamte Website konsistent sein.
- **Rationale**: Eine kohaerente Bildstrategie schafft Vertrautheit und Wiedererkennungswert.

### DO: Bilder funktional einsetzen
- VERWENDE Bilder als Layoutelemente (Header-Bilder, Hintergruende, Pattern fuer Stimmung).
- VERWENDE Bilder als Orientierungselemente (Anker fuer neue Inhaltsabschnitte, Auflockerung von Textwuesten).
- VERWENDE Bilder als Inhaltselemente (Visualisierung komplexer Sachverhalte, Produktfotos).
- VERWENDE Bilder als emotionale Elemente (Markenbildung, Stimmungserzeugung, Wiedererkennbarkeit).
- **Rationale**: Jedes Bild muss mindestens eine dieser vier Funktionen erfuellen.

### DO: Hero-Bereich mit Bedacht gestalten
- DER Hero/Header ist der wichtigste Bildbereich der Website.
- WAEHLE ein Bild, das die Kernbotschaft der Seite visuell unterstuetzt.
- STELLE SICHER, dass Text auf dem Hero-Bild gut lesbar ist (Overlay, Kontrast).
- OPTIMIERE das Hero-Bild besonders, da es als erstes geladen wird.
- **Rationale**: Der Hero-Bereich entscheidet in Sekundenbruchteilen ueber den ersten Eindruck.

### DO: Menschen zeigen
- SETZE Bilder ein, auf denen echte Menschen in authentischen Situationen zu sehen sind.
- VERMEIDE gestellte, offensichtlich inszenierte Stockfoto-Szenen.
- ZEIGE Diversitaet in Alter, Geschlecht und Ethnizitaet, wo es dem Kontext entspricht.
- **Rationale**: Menschen fuehlen sich zu anderen Menschen hingezogen. Authentische Bilder schaffen Vertrauen und persoenliche Verbindung.

### DO: Bilder technisch optimieren
- KOMPRIMIERE Bilder mit modernen Formaten: WebP als Standard, AVIF als progressiver Schritt.
- LIEFERE verschiedene Groessen via srcset (mindestens 3 Varianten: 400px, 800px, 1200px Breite).
- NUTZE das picture-Element fuer Art-Direction (verschiedene Ausschnitte je Viewport).
- SETZE width und height Attribute fuer CLS-Vermeidung.
- IMPLEMENTIERE loading="lazy" fuer alle Bilder unterhalb des sichtbaren Bereichs.
- HALTE die Dateiroesse pro Bild unter 200KB (Hero-Bilder maximal 400KB).
- **Rationale**: Bilder machen typisch 50-70% des Seitengewichts aus. Optimierung hat den groessten Performance-Hebel.

### DO: Alt-Texte sinnvoll schreiben
- BESCHREIBE den Bildinhalt praeziese fuer Screenreader und SEO.
- VERMEIDE "Bild von..." als Alt-Text-Anfang.
- SETZE leere Alt-Texte (alt="") nur bei rein dekorativen Bildern.
- VERWENDE beschreibende Dateinamen (team-meeting-buero.webp statt IMG_4523.webp).
- **Rationale**: Alt-Texte sind Barrierefreiheit-Pflicht und SEO-Faktor.

### DO: Icons konsistent einsetzen
- VERWENDE Icons zur Orientierung und Strukturierung, nicht als Selbstzweck.
- KOMBINIERE Icons immer mit Textlabels, da ihre Bedeutung erlernt werden muss.
- NUTZE ein einheitliches Icon-Set ueber die gesamte Website.
- BEVORZUGE SVG-Icons fuer Schaerfe auf allen Aufloeesungen und geringe Dateigroesse.
- **Rationale**: Icons bieten Orientierung und erleichtern die Informationsaufnahme, aber nur wenn sie konsistent und verstaendlich sind.

### DO: SVGs bevorzugen
- NUTZE SVG fuer Logos, Icons, Illustrationen und einfache Grafiken.
- INLINE SVGs fuer Interaktivitaet (Hover-Farbaenderung, Animation).
- VERWENDE SVG-Sprites fuer haeufig genutzte Icons.
- **Rationale**: SVGs sind aufloeungsunabhaengig, winzig klein und per CSS steuerbar.

### DON'T: Generische Stockfotos verwenden
- VERMEIDE Klischee-Bilder (laechelnde Business-Menschen am Laptop, Handschlag, Gluehbirne fuer Innovation).
- VERMEIDE Bilder, die der Nutzer bereits auf anderen Websites gesehen haben koennte.
- INVESTIERE in eigene Fotoshootings oder hochwertige, individuelle Bildquellen.
- **Rationale**: Generische Stockfotos wirken unpersoenlich, austauschbar und beschaedigen die Glaubwuerdigkeit.

### DON'T: Bilder unoptimiert einbinden
- LIEFERE keine Bilder in Originalaufloesung aus (z.B. 5000px breit fuer eine 400px-Anzeige).
- VERWENDE kein JPEG/PNG, wenn WebP/AVIF verfuegbar ist.
- LADE keine Bilder im sichtbaren Bereich lazy (Hero-Bild, Logo muessen sofort laden).
- **Rationale**: Unoptimierte Bilder sind der haeufigste Grund fuer langsame Websites.

### DON'T: Text in Bildern platzieren ohne Fallback
- BETTE keine wichtigen Textinformationen ausschliesslich in Bilder ein.
- STELLE SICHER, dass Text auf Bildern immer auch als HTML-Text verfuegbar ist.
- **Rationale**: Text in Bildern ist nicht zugaenglich (Screenreader), nicht durchsuchbar und nicht responsiv.

## Patterns

### Pattern: Hero-Image mit Overlay
**Wann**: Auf Startseiten und Landing Pages als visueller Einstieg.
**Was**: Grossflaechiges, hochwertiges Bild mit semi-transparentem Overlay fuer Textlesbarkeit. Headline, Subline und CTA-Button darueber. Bild wird als erstes geladen (kein Lazy Loading).

### Pattern: Bildergalerie / Projekt-Showcase
**Wann**: Fuer Portfolio-Seiten, Produktuebersichten, Team-Seiten.
**Was**: Gleichmaessiges Grid mit konsistenten Bildverhaeltnissen (z.B. 16:9 oder 4:3). Hover-Effekt zeigt Zusatzinfo (Titel, Kategorie). Lightbox fuer Detailansicht. Lazy Loading fuer Bilder unterhalb des Folds.

### Pattern: Bildkarten (Image Cards)
**Wann**: Fuer Blog-Teasers, Produktkarten, Teamvorstellungen.
**Was**: Karte mit Bild (obere Haelfte), Titel, Kurztext und CTA (untere Haelfte). Einheitliches Seitenverhaeltnis. Bild hat immer objektfit: cover fuer konsistente Darstellung.

### Pattern: Hintergrund-Video/-Animation
**Wann**: Sparsam, fuer markante Markenauftritte oder Produktpraesentationen.
**Was**: Kurzes, stummes Loop-Video (max. 15 Sekunden). Reduzierte Bewegung bei prefers-reduced-motion. Fallback-Bild fuer langsame Verbindungen. Niemals Autoplay mit Ton.

### Pattern: Responsive Image mit Art-Direction
**Wann**: Wenn ein Bild auf Mobile einen anderen Ausschnitt braucht als auf Desktop.
**Was**: picture-Element mit verschiedenen source-Elementen. Auf Mobile: enger Portraet-Ausschnitt. Auf Desktop: voller Querformat-Ausschnitt. Verschiedene Bildgroessen pro Breakpoint.

```html
<picture>
  <source media="(min-width: 1024px)" srcset="hero-wide.webp">
  <source media="(min-width: 640px)" srcset="hero-medium.webp">
  <img src="hero-mobile.webp" alt="Beschreibung" width="400" height="300" loading="eager">
</picture>
```

### Pattern: Icon-System
**Wann**: Ab 10+ Icons auf einer Website.
**Was**: Einheitliches Icon-Set (Linienstil oder gefuellt, nicht gemischt). SVG-Sprite fuer Performance. Einheitliche Groesse (z.B. 24px Baseline). Icons immer mit Textlabel oder aria-label.

## Anti-Patterns

### Anti-Pattern: Stockfoto-Einheitsbrei
**Problem**: Alle Bilder stammen von der gleichen Stockfoto-Plattform und wirken generisch und austauschbar.
**Warum schlecht**: Nutzer erkennen Stockfotos sofort. Vertrauen und Authentizitaet sinken.
**Loesung**: Eigene Fotos, individuelle Illustrationen oder kuratierte Premium-Stockfotos mit einheitlicher Bearbeitung.

### Anti-Pattern: Riesige unoptimierte Bilder
**Problem**: Original-Kamerafotos (3-10MB) werden direkt eingebunden.
**Warum schlecht**: Massive Performance-Einbussen, besonders auf Mobile mit schwacher Verbindung.
**Loesung**: Build-Pipeline mit automatischer Komprimierung, Resize und Format-Konvertierung.

### Anti-Pattern: Dekorative Bilderfluet
**Problem**: Zu viele Bilder ohne Informationswert, nur zur "Aufhuebschung".
**Warum schlecht**: Laengere Ladezeiten, visuelle Ueberladung, kein inhaltlicher Mehrwert.
**Loesung**: Jedes Bild muss den "Wozu?"-Test bestehen. Weissraum ist oft wirkungsvoller als ein weiteres Bild.

### Anti-Pattern: Fehlende Alt-Texte
**Problem**: Bilder ohne alt-Attribut oder mit "image1.jpg" als Alt-Text.
**Warum schlecht**: Barrierefreiheit-Verstoss, SEO-Nachteil, schlechte Erfahrung bei Bildern, die nicht laden.
**Loesung**: Beschreibende Alt-Texte fuer alle inhaltlichen Bilder, alt="" nur fuer rein Dekoratives.

### Anti-Pattern: Inkonsistente Bildsprache
**Problem**: Fotos mit verschiedenen Stilen, Farbwelten und Qualitaetsstufen gemischt.
**Warum schlecht**: Wirkt unprofessionell und zerstoert die visuelle Identitaet.
**Loesung**: Bildstrategie mit definierter Farbbearbeitung, Bildstil und Qualitaetsstandard.

## Checkliste

### Strategie
- [ ] Bildstrategie mit Stil, Stimmung und Farbwelt definiert
- [ ] Bildsprache konsistent ueber alle Seiten
- [ ] Jedes Bild erfuellt mindestens eine Funktion (Layout, Orientierung, Inhalt, Emotion)
- [ ] Generische Stockfotos vermieden oder individuell nachbearbeitet

### Qualitaet & Auswahl
- [ ] Hochaufloesende, scharfe Bilder verwendet
- [ ] Authentische Darstellungen bevorzugt
- [ ] Passender Bildausschnitt gewaehlt
- [ ] Menschen in authentischen Situationen gezeigt (wo passend)
- [ ] Einheitliches Icon-Set verwendet

### Technische Optimierung
- [ ] WebP oder AVIF als primaeres Format
- [ ] srcset mit mindestens 3 Groessen
- [ ] loading="lazy" fuer Bilder unterhalb des Folds
- [ ] Hero-Bild ohne Lazy Loading (loading="eager")
- [ ] width und height Attribute gesetzt
- [ ] Dateien unter 200KB (Hero max. 400KB)
- [ ] SVG fuer Logos, Icons, Illustrationen

### Barrierefreiheit
- [ ] Alt-Texte fuer alle inhaltlichen Bilder
- [ ] alt="" fuer rein dekorative Bilder
- [ ] Kein wichtiger Text ausschliesslich in Bildern
- [ ] Beschreibende Dateinamen
- [ ] Ausreichender Kontrast bei Text auf Bildern

### Rechtliches
- [ ] Nutzungsrechte und Lizenzen geprueft
- [ ] Urheberrechtsbestimmungen eingehalten
- [ ] Bildnachweise korrekt angegeben (wenn erforderlich)

## Querverweise

- [07-responsive-design.md](07-responsive-design.md) -- Responsive Images, srcset, picture-Element
- [01-ui-design.md](01-ui-design.md) -- Visuelle Hierarchie und Bildplatzierung im Layout
- [10-branding.md](10-branding.md) -- Bildsprache als Teil der Markenidentitaet
- [05-accessibility.md](05-accessibility.md) -- Alt-Texte, Kontrast, Text in Bildern
- [04-color-theory.md](04-color-theory.md) -- Farbwelt der Bilder im Kontext des Farbkonzepts

## Quellen

- webdesign-journal.de: "Bilder im UI-Design: Die besten Strategien und Tipps" (Hauptquelle fuer Bildstrategie, Einsatzbereiche, Tipps, Bildquellen)
- webdesign-journal.de: "Usability -- So gestaltest du eine benutzerfreundliche Website" (Bilder als Usability-Element, Icons, Weissraum)
- webdesign-journal.de: "Responsive Webdesign" (Responsive Images, flexible Medien)
