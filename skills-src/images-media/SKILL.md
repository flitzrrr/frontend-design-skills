---
name: images-media
description: Bildstrategie, visuelle Konzepte, technische Optimierung, SVG, Icons, Lazy Loading und der strategische Einsatz von Bildern und Medien im Webdesign.
---

# Bilder und Medien

> Jedes Bild muss eine Funktion erfuellen -- Information vermitteln, Emotion wecken, Orientierung bieten oder die Marke staerken. Bilder ohne Zweck sind Ballast.

## Anwendungsbereich

Verwende diesen Skill wenn du:
- Eine Bildstrategie fuer eine Website entwickelst
- Hero-Bereiche oder Bildergalerien gestaltest
- Bilder technisch optimierst (Formate, Komprimierung, srcset)
- Icons und SVGs einsetzt oder ein Icon-System aufbaust
- Alt-Texte schreibst oder pruefst
- Entscheidungen zwischen Stockfotos und eigenen Bildern triffst

## Prinzipien

### 1. Bilder sind Inhalt, nicht Dekoration
Jedes Bild erfuellt eine Funktion. Bilder ohne Zweck sind Ballast und verlangsamen die Seite.

### 2. Qualitaet schlaegt Quantitaet
Wenige hochwertige, authentische Bilder wirken staerker als viele generische Stockfotos.

### 3. Bildstrategie vor Bildauswahl
Definiere zuerst das visuelle Konzept (Stil, Stimmung, Farbwelt), dann waehle Bilder aus.

### 4. Performance ist nicht verhandelbar
Bilder machen 50-70% des Seitengewichts aus. Optimierung hat den groessten Performance-Hebel.

### 5. Authentizitaet ueber Perfektion
Echte Menschen in echten Situationen ueberzeugen mehr als gestellte Stockfoto-Szenen.

## Regeln

### DO: Bildstrategie entwickeln
- FORMULIERE ein visuelles Konzept, bevor du Bilder auswaehlst.
- DEFINIERE Zielgruppe, gewuenschte Emotion und Markenimage als Auswahlkriterien.
- WAEHLE Bilder mit einheitlichem Stil (Farbwelt, Bildausschnitt, Beleuchtung).
- STELLE Kontinuitaet sicher: Bildsprache konsistent ueber die gesamte Website.

### DO: Bilder funktional einsetzen
Jedes Bild erfuellt mindestens eine dieser vier Funktionen:
- **Layoutelement:** Header-Bilder, Hintergruende, Pattern fuer Stimmung.
- **Orientierungselement:** Anker fuer neue Abschnitte, Auflockerung von Textwuesten.
- **Inhaltselement:** Visualisierung komplexer Sachverhalte, Produktfotos.
- **Emotionales Element:** Markenbildung, Stimmungserzeugung, Wiedererkennbarkeit.

### DO: Menschen zeigen
- SETZE authentische Menschen in realen Situationen ein.
- VERMEIDE gestellte, offensichtlich inszenierte Szenen.
- ZEIGE Diversitaet in Alter, Geschlecht und Ethnizitaet, wo es dem Kontext entspricht.

### DO: Bilder technisch optimieren
- KOMPRIMIERE in WebP (Standard) oder AVIF (progressiv).
- LIEFERE via `srcset` mindestens 3 Varianten (400px, 800px, 1200px).
- NUTZE `picture` fuer Art-Direction (verschiedene Ausschnitte je Viewport).
- SETZE `width` und `height` Attribute fuer CLS-Vermeidung.
- IMPLEMENTIERE `loading="lazy"` unterhalb des Folds.
- HALTE Dateigroesse unter 200KB (Hero max. 400KB).

### DO: Alt-Texte sinnvoll schreiben
- BESCHREIBE den Bildinhalt praezise fuer Screenreader und SEO.
- VERMEIDE "Bild von..." als Anfang.
- SETZE `alt=""` nur bei rein dekorativen Bildern.
- VERWENDE beschreibende Dateinamen (team-meeting-buero.webp statt IMG_4523.webp).

### DO: Icons konsistent einsetzen
- KOMBINIERE Icons immer mit Textlabels.
- NUTZE ein einheitliches Icon-Set ueber die gesamte Website.
- BEVORZUGE SVG-Icons fuer Schaerfe und geringe Dateigroesse.

### DO: SVGs bevorzugen
- NUTZE SVG fuer Logos, Icons, Illustrationen und einfache Grafiken.
- INLINE SVGs fuer Interaktivitaet (Hover-Farbaenderung, Animation).
- VERWENDE SVG-Sprites fuer haeufig genutzte Icons.

### DON'T: Generische Stockfotos verwenden
- VERMEIDE Klischee-Bilder (laechelnde Business-Menschen, Handschlag, Gluehbirne).
- INVESTIERE in eigene Fotoshootings oder hochwertige individuelle Bildquellen.

### DON'T: Bilder unoptimiert einbinden
- LIEFERE keine Bilder in Originalaufloesung aus.
- VERWENDE kein JPEG/PNG, wenn WebP/AVIF verfuegbar ist.
- LADE Hero-Bilder und Logos NICHT lazy (muessen sofort laden).

### DON'T: Text in Bildern ohne Fallback
- BETTE keine wichtigen Textinformationen ausschliesslich in Bilder ein.
- Text in Bildern ist nicht zugaenglich, nicht durchsuchbar, nicht responsiv.

## Patterns

### Hero-Image mit Overlay
Auf Startseiten und Landing Pages: Grossflaechiges Bild mit semi-transparentem Overlay fuer Textlesbarkeit. Headline, Subline und CTA darueber. Kein Lazy Loading fuer Hero.

### Bildergalerie / Projekt-Showcase
Gleichmaessiges Grid mit konsistenten Bildverhaeltnissen (16:9 oder 4:3). Hover-Effekt mit Zusatzinfo. Lightbox fuer Detailansicht. Lazy Loading unterhalb des Folds.

### Bildkarten (Image Cards)
Karte mit Bild (obere Haelfte), Titel, Kurztext und CTA (untere Haelfte). Einheitliches Seitenverhaeltnis. `object-fit: cover` fuer konsistente Darstellung.

### Responsive Image mit Art-Direction
`picture`-Element mit verschiedenen `source`-Elementen. Mobile: enger Portraet-Ausschnitt. Desktop: voller Querformat-Ausschnitt. Code-Beispiel siehe `references/responsive-images.md`.

### Icon-System
Ab 10+ Icons: Einheitliches Set (Linienstil oder gefuellt, nicht gemischt). SVG-Sprite fuer Performance. Einheitliche Groesse (z.B. 24px Baseline). Icons immer mit Textlabel oder `aria-label`.

## Anti-Patterns

### Stockfoto-Einheitsbrei
Alle Bilder von der gleichen Plattform, generisch und austauschbar. Nutzer erkennen Stockfotos sofort. **Loesung:** Eigene Fotos oder kuratierte Premium-Stockfotos mit einheitlicher Bearbeitung.

### Riesige unoptimierte Bilder
Original-Kamerafotos (3-10MB) direkt eingebunden. **Loesung:** Build-Pipeline mit automatischer Komprimierung, Resize und Format-Konvertierung.

### Dekorative Bilderfluet
Zu viele Bilder ohne Informationswert. **Loesung:** Jedes Bild muss den "Wozu?"-Test bestehen. Weissraum ist oft wirkungsvoller.

### Fehlende Alt-Texte
Bilder ohne `alt`-Attribut oder mit "image1.jpg". Barrierefreiheit-Verstoss und SEO-Nachteil. **Loesung:** Beschreibende Alt-Texte fuer inhaltliche Bilder, `alt=""` fuer Dekoratives.

### Inkonsistente Bildsprache
Fotos mit verschiedenen Stilen und Qualitaetsstufen gemischt. **Loesung:** Bildstrategie mit definierter Farbbearbeitung, Stil und Qualitaetsstandard.

## Checkliste

### Strategie
- [ ] Bildstrategie mit Stil, Stimmung und Farbwelt definiert
- [ ] Bildsprache konsistent ueber alle Seiten
- [ ] Jedes Bild erfuellt mindestens eine Funktion
- [ ] Generische Stockfotos vermieden

### Technische Optimierung
- [ ] WebP oder AVIF als primaeres Format
- [ ] srcset mit mindestens 3 Groessen
- [ ] loading="lazy" unterhalb des Folds
- [ ] Hero-Bild ohne Lazy Loading
- [ ] width und height Attribute gesetzt
- [ ] Dateien unter 200KB (Hero max. 400KB)
- [ ] SVG fuer Logos, Icons, Illustrationen

### Barrierefreiheit
- [ ] Alt-Texte fuer alle inhaltlichen Bilder
- [ ] alt="" fuer rein dekorative Bilder
- [ ] Kein wichtiger Text ausschliesslich in Bildern
- [ ] Ausreichender Kontrast bei Text auf Bildern

### Rechtliches
- [ ] Nutzungsrechte und Lizenzen geprueft
- [ ] Bildnachweise korrekt angegeben

## Querverweise

- `responsive-design` -- Responsive Images, srcset, picture-Element
- `ui-design` -- Visuelle Hierarchie und Bildplatzierung
- `branding-identity` -- Bildsprache als Teil der Markenidentitaet
- `accessibility` -- Alt-Texte, Kontrast, Text in Bildern
- `color-theory` -- Farbwelt der Bilder im Kontext des Farbkonzepts
