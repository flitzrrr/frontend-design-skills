# Domain: Barrierefreiheit

> WCAG, BFSG, inklusives Design, assistive Technologien, Testing, rechtliche Anforderungen

## Prinzipien

### 1. Barrierefreiheit ist keine Sonderfunktion -- sie ist Grundvoraussetzung
Barrierefreies Design kommt ALLEN Nutzern zugute, nicht nur Menschen mit Behinderungen. Situative Einschraenkungen (Sonnenlicht, laute Umgebung, eine Hand belegt) betreffen jeden.

### 2. Barrierefreiheit von Anfang an -- nicht nachtraeglich
Barrierefreiheit nachzurueesten ist 10x teurer und 10x schlechter als sie von Beginn an einzuplanen. Sie gehoert in jede Phase: Konzept, Design, Entwicklung, Testing.

### 3. Die vier POUR-Prinzipien sind verbindlich
Wahrnehmbar (Perceivable), Bedienbar (Operable), Verstaendlich (Understandable), Robust (Robust) -- diese vier Saeulen der WCAG sind nicht verhandelbar.

### 4. Barrierefreiheit und Usability sind untrennbar
Eine barrierefreie Website ist automatisch benutzerfreundlicher fuer alle. Accessibility verbessert SEO, Performance und Nutzerzufriedenheit.

### 5. Technik und Design muessen zusammenarbeiten
Barrierefreiheit ist nicht nur ein Entwickler-Thema (semantisches HTML) und nicht nur ein Design-Thema (Kontraste). Beide Disziplinen muessen synchron arbeiten.

### 6. Rechtliche Pflicht ab Juni 2025 (BFSG)
Das Barrierefreiheitsstaerkungsgesetz (BFSG) verpflichtet ab dem 28. Juni 2025 viele Unternehmen zur digitalen Barrierefreiheit. Es ist nicht mehr optional.

## Regeln

### Semantisches HTML

- **DO**: Verwende native HTML-Elemente fuer ihre vorgesehene Funktion: `<button>` fuer Aktionen, `<a>` fuer Navigation, `<nav>` fuer Hauptnavigation, `<main>` fuer Hauptinhalt, `<article>` fuer eigenstaendige Inhalte.
- **DO**: Setze eine logische Heading-Hierarchie: Genau ein `<h1>` pro Seite. Keine Ebenen ueberspringen (h1 > h2 > h3, nicht h1 > h3).
- **DO**: Verwende `<ul>` / `<ol>` fuer Listen, `<table>` fuer tabellarische Daten (nicht fuer Layout).
- **DO**: Verwende Landmark-Elemente: `<header>`, `<nav>`, `<main>`, `<aside>`, `<footer>`. Screenreader nutzen diese zur Navigation.
- **DON'T**: Verwende `<div>` oder `<span>` fuer interaktive Elemente. Ein `<div onclick>` ist KEIN Button.
- **DON'T**: Verwende Headings fuer Styling-Zwecke (z.B. `<h3>` nur weil die Groesse passt). Headings sind Struktur, nicht Stil.

### ARIA-Attribute

- **DO**: Verwende ARIA nur, wenn kein natives HTML-Element die Aufgabe erfuellt. Erste Regel von ARIA: "Wenn du ein natives Element nutzen kannst, tu es."
- **DO**: Setze `aria-label` oder `aria-labelledby` auf interaktive Elemente ohne sichtbaren Text (z.B. Icon-Buttons: `<button aria-label="Menue oeffnen">`).
- **DO**: Verwende `aria-live="polite"` fuer dynamische Inhalte, die Screenreader ankuendigen sollen (Toast-Benachrichtigungen, Live-Updates).
- **DO**: Setze `role="alert"` fuer Fehlermeldungen, damit Screenreader sie sofort vorlesen.
- **DON'T**: Ueberlade Elemente mit ARIA-Attributen. Ueberfluessiges ARIA verschlechtert die Zugaenglichkeit.
- **DON'T**: Verwende `aria-hidden="true"` auf sichtbaren, interaktiven Elementen -- das macht sie fuer Screenreader unsichtbar.

### Tastaturnavigation

- **DO**: Stelle sicher, dass ALLE interaktiven Elemente per Tastatur erreichbar und bedienbar sind (Tab, Enter, Space, Escape, Pfeiltasten).
- **DO**: Implementiere eine sichtbare Fokus-Anzeige (Focus Indicator). Mindestkontrast: 3:1. Empfohlen: 2-3px Outline in Kontrastfarbe.
- **DO**: Implementiere Fokus-Trap in Modalen: Tab-Reihenfolge bleibt innerhalb des Modals, bis es geschlossen wird.
- **DO**: Biete eine "Zum Inhalt springen"-Verknuepfung (Skip-to-Content-Link) als erstes fokussierbares Element.
- **DO**: Stelle sicher, dass die Tab-Reihenfolge der visuellen Lesereihenfolge entspricht. Verwende `tabindex` nur mit Werten 0 oder -1.
- **DON'T**: Verwende `tabindex` mit positiven Werten (> 0). Es bricht die natuerliche Tab-Reihenfolge.
- **DON'T**: Entferne `outline` von fokussierten Elementen ohne adaequaten Ersatz (`outline: none` ohne Alternative).

### Kontrast & Farben

- **DO**: Normaler Text: Mindestkontrast **4.5:1** (WCAG AA).
- **DO**: Grosser Text (>= 24px / >= 18.66px bold): Mindestkontrast **3:1** (WCAG AA).
- **DO**: UI-Komponenten und grafische Objekte: Mindestkontrast **3:1**.
- **DO**: Verwende Farbe NIEMALS als einziges Unterscheidungsmerkmal. Immer ein zweites Signal: Text, Icon, Muster oder Form.
- **DO**: Teste Designs mit Farbfehlsichtigkeits-Simulatoren (Chrome DevTools > Rendering > Emulate vision deficiencies).
- **DON'T**: Verlasse dich auf Rot-Gruen-Unterscheidungen fuer kritische Informationen (betrifft ca. 8% maennlicher Nutzer).

### Bilder & Medien

- **DO**: Setze auf jedes informative Bild ein beschreibendes `alt`-Attribut. Der Alt-Text beschreibt den INHALT, nicht das Aussehen.
- **DO**: Setze auf dekorative Bilder `alt=""` (leerer Alt-Text), damit Screenreader sie ueberspringen.
- **DO**: Biete Untertitel fuer Videos und Transkripte fuer Audio-Inhalte.
- **DO**: Stelle sicher, dass animierte Inhalte pausierbar sind (`prefers-reduced-motion` in CSS beachten).
- **DON'T**: Verwende Bilder als einziges Mittel zur Informationsvermittlung ohne Textalternative.
- **DON'T**: Verwende blinkende oder blitzende Inhalte (> 3 Blitze pro Sekunde loesen Anfaelle aus).

### Formulare

- **DO**: Verknuepfe jedes Eingabefeld mit einem sichtbaren `<label>` ueber `for`/`id`.
- **DO**: Markiere Pflichtfelder mit Text ("Pflichtfeld" oder *-Symbol MIT erklaerung) und `aria-required="true"`.
- **DO**: Zeige Fehlermeldungen direkt am betroffenen Feld an, nicht nur als Sammel-Meldung oben.
- **DO**: Verknuepfe Fehlermeldungen mit dem Feld ueber `aria-describedby`.
- **DO**: Nutze `autocomplete`-Attribute fuer Standardfelder (name, email, tel, address).
- **DON'T**: Verwende Placeholder-Text als Ersatz fuer Labels. Placeholder verschwindet beim Tippen und hat oft unzureichenden Kontrast.
- **DON'T**: Verwende CAPTCHAs ohne barrierefreie Alternative (Audio-CAPTCHA oder logische Aufgabe).

### Responsive & Touch

- **DO**: Touch-Targets mindestens **44x44px** (WCAG) besser **48x48px** (Google Material).
- **DO**: Abstand zwischen Touch-Targets mindestens **8px** um Fehlklicks zu vermeiden.
- **DO**: Teste auf echten Mobile-Geraeten mit VoiceOver (iOS) und TalkBack (Android).
- **DO**: Unterstuetze Zoom bis 200% ohne Funktionsverlust (`<meta name="viewport" content="width=device-width, initial-scale=1">` -- NICHT `maximum-scale=1` setzen).
- **DON'T**: Blockiere Zoomen mit `user-scalable=no` oder `maximum-scale=1`.

### Bewegung & Animation

- **DO**: Respektiere `prefers-reduced-motion`: Reduziere oder entferne Animationen fuer Nutzer, die es eingestellt haben.
  ```css
  @media (prefers-reduced-motion: reduce) {
    * { animation-duration: 0.001ms !important; transition-duration: 0.001ms !important; }
  }
  ```
- **DO**: Biete eine Moeglichkeit, automatische Bewegung (Karussells, Videos) zu pausieren.
- **DON'T**: Verwende Parallax-Scrolling oder grosse Bewegungseffekte ohne `prefers-reduced-motion`-Fallback.

### Recht & Compliance (BFSG / EAA)

- **DO**: Pruefe, ob das BFSG (Barrierefreiheitsstaerkungsgesetz, ab 28.06.2025) fuer dein Angebot gilt. Betroffen sind u.a. E-Commerce, Bankdienstleistungen, E-Books, Personenbefoerderung.
- **DO**: Orientiere dich an WCAG 2.1 Level AA als Mindeststandard. Die EN 301 549 referenziert WCAG als technische Norm.
- **DO**: Erstelle eine Erklaerung zur Barrierefreiheit (Accessibility Statement) auf der Website.
- **DO**: Plane regelmaessige Audits (mindestens jaaehrlich) und nach jedem Major Release.

## Patterns

### Skip-Navigation
**Wann**: Jede mehrseitige Website.
**Umsetzung**: Erster fokussierbarer Link auf der Seite: "Zum Inhalt springen". Visuell versteckt, aber bei Fokus sichtbar. Verlinkt zu `<main>` oder `#content`.

### Accessible Modal
**Wann**: Dialoge, Bestaetigungen, Formulare im Overlay.
**Umsetzung**: `role="dialog"` + `aria-modal="true"` + `aria-labelledby` (Titel). Fokus-Trap: Tab bleibt im Modal. Escape schliesst. Fokus kehrt zum Ausloeser zurueck.

### Error Summary
**Wann**: Formularvalidierung.
**Umsetzung**: Fehlerzusammenfassung oben im Formular mit Links zu den betroffenen Feldern. Zusaetzlich Inline-Fehler an jedem Feld. `role="alert"` auf der Zusammenfassung.

### Accessible Accordion
**Wann**: FAQ-Bereiche, lange Inhaltslisten.
**Umsetzung**: `<button>` als Trigger mit `aria-expanded="true/false"`. Content-Panel mit `aria-labelledby`. Pfeiltasten fuer Navigation zwischen Panels.

### Responsive Tables
**Wann**: Tabellarische Daten auf Mobile.
**Umsetzung**: Horizontales Scrollen mit `overflow-x: auto`. ODER Umwandlung in Karten-Layout auf Mobile mit `data-label`-Attributen fuer Spaltenheader.

## Anti-Patterns

### Div-Suppe
Alles aus `<div>` und `<span>` gebaut, keine semantischen Elemente. **Loesung**: Native HTML-Elemente verwenden. `<button>`, `<nav>`, `<main>`, `<article>`, `<aside>`.

### Unsichtbare Fokus-Anzeige
`outline: none` ohne Ersatz. Tastaturnutzer verlieren die Orientierung. **Loesung**: Sichtbare Focus-Styles mit mindestens 3:1 Kontrast.

### Placeholder als Label
Eingabefelder ohne `<label>`, nur mit Placeholder-Text. **Loesung**: Immer ein sichtbares Label. Placeholder nur als Ergaenzung (Beispielformat).

### Automatisch startende Medien
Videos oder Audio, die beim Laden automatisch abspielen. **Loesung**: Medien nur auf Nutzeraktion starten. Autoplay nur stumm und mit sichtbarer Pause-Option.

### ARIA-Ueberladung
Zu viel ARIA auf Elementen, die es nicht brauchen (z.B. `role="button"` auf einem `<button>`). **Loesung**: Natives HTML bevorzugen. ARIA nur als letzte Option.

### Zoom-Blockade
`maximum-scale=1` oder `user-scalable=no` im Viewport-Meta-Tag. **Loesung**: Viewport ohne Zoom-Einschraenkung: `width=device-width, initial-scale=1`.

## Checkliste

### Struktur & Semantik
- [ ] Genau ein `<h1>` pro Seite?
- [ ] Heading-Hierarchie lueckenlos (h1 > h2 > h3)?
- [ ] Landmark-Elemente vorhanden (`<header>`, `<nav>`, `<main>`, `<footer>`)?
- [ ] Skip-to-Content-Link als erstes fokussierbares Element?
- [ ] Keine interaktiven `<div>` oder `<span>` (nur `<button>`, `<a>`, `<input>`)?

### Kontrast & Farben
- [ ] Normaler Text mindestens 4.5:1 Kontrast?
- [ ] Grosser Text mindestens 3:1 Kontrast?
- [ ] UI-Komponenten mindestens 3:1 Kontrast?
- [ ] Farbe nie als einziges Signal?
- [ ] Farbfehlsichtigkeit getestet?

### Tastatur & Interaktion
- [ ] Alle Elemente per Tastatur erreichbar?
- [ ] Sichtbare Fokus-Anzeige auf allen interaktiven Elementen?
- [ ] Focus-Trap in Modalen implementiert?
- [ ] Tab-Reihenfolge entspricht visueller Reihenfolge?
- [ ] Kein `tabindex > 0`?

### Bilder & Medien
- [ ] Informative Bilder mit beschreibendem `alt`-Text?
- [ ] Dekorative Bilder mit `alt=""`?
- [ ] Videos mit Untertiteln?
- [ ] `prefers-reduced-motion` beachtet?
- [ ] Keine Inhalte mit > 3 Blitzen/Sekunde?

### Formulare
- [ ] Jedes Feld mit sichtbarem `<label>` verknuepft?
- [ ] Pflichtfelder markiert und mit `aria-required`?
- [ ] Inline-Fehlermeldungen mit `aria-describedby`?
- [ ] Kein Placeholder als Label-Ersatz?
- [ ] `autocomplete` auf Standardfeldern?

### Mobile & Responsive
- [ ] Touch-Targets mindestens 44x44px?
- [ ] Zoom bis 200% moeglich (kein `maximum-scale=1`)?
- [ ] Auf echten Geraeten mit Screenreader getestet?

### Rechtlich
- [ ] BFSG-Relevanz geprueft?
- [ ] WCAG 2.1 AA als Mindeststandard angestrebt?
- [ ] Accessibility Statement auf der Website?

## Querverweise

- [01-UI-Design](01-ui-design.md) -- Barrierefreie UI-Komponenten und Zustaende
- [03-Typografie](03-typography.md) -- Lesbare Schriftgroessen und Kontrastanforderungen
- [04-Farbtheorie](04-color-theory.md) -- WCAG-Kontrastvorgaben, Farbfehlsichtigkeit
- [06-Usability](06-usability.md) -- Ueberschneidung Barrierefreiheit und Benutzerfreundlichkeit
- [07-Responsive Design](07-responsive-design.md) -- Touch-Targets, Zoom, Mobile Screenreader
- [08-Navigation](08-navigation.md) -- Tastaturnavigation, Skip-Links, Landmark-Elemente

## Quellen

- webdesign-journal.de: "Barrierefreie Websites -- der Leitfaden fuer inklusives Webdesign" (Hauptquelle: POUR-Prinzipien, Barrieren-Typen, Mythen, Testing-Methoden, Tools, BFSG/EAA-Informationen, umfangreiche Accessibility-Checkliste)
- webdesign-journal.de: "Usability -- So gestaltest du eine benutzerfreundliche Website" (Ueberschneidung Accessibility/Usability)
- WCAG 2.1 (referenziert in WDJ-Artikel): Kontrastvorgaben, Prinzipien, Erfolgskriterien
- BFSG / EN 301 549 (referenziert in WDJ-Artikel): Rechtliche Anforderungen ab 28.06.2025
- Awwwards: Barrierefreiheits-Niveau preisgekroenter Websites (teilweise mangelhaft -- als Negativbeispiele nuetzlich)
