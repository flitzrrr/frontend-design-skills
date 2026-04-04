# Domain: Designprozess

> Briefing, Konzeption, Wireframing, Prototyping, Gestaltung, Review und Handoff -- der strukturierte Weg von der Anforderung zum fertigen Design.

## Prinzipien

1. **Struktur schafft Raum fuer Kreativitaet.** Ein systematischer Prozess ist kein Kreativitaetskiller -- er verhindert, dass kreative Energie in Orientierungslosigkeit verpufft.
2. **Das Briefing ist die halbe Miete.** Projekte scheitern selten in der Ausfuehrung. Sie scheitern an unklaren oder unvollstaendigen Briefings.
3. **Divergieren, dann konvergieren.** Jede Phase hat einen explorativen Teil (Optionen oeffnen) und einen evaluativen Teil (Optionen bewerten und reduzieren).
4. **Nutzerzentriertheit ist nicht verhandelbar.** Design, das nur dem Auftraggeber gefaellt, aber den Nutzer ignoriert, ist gescheitert.
5. **Differenzierung vor Konvention.** Der Status quo (gleiche Layouts, gleiche Farbpaletten) ist der einfache Weg. Gutes Design erfordert den Mut, Konventionen bewusst zu brechen, wo es dem Nutzer dient.
6. **Iteration ueber Perfektion.** Lieber frueh zeigen und Feedback einholen als zu lange im stillen Kaemmerlein feilen.
7. **Dokumentation ist kein Nachgedanke.** Designentscheidungen, die nicht dokumentiert sind, gehen bei der Umsetzung verloren.

## Regeln

### DO: Briefing systematisch erfassen und validieren
Ein vollstaendiges Briefing enthaelt:
- **Ausgangslage:** Was existiert bereits? Warum reicht es nicht mehr?
- **Ziele:** Was soll die Website/das Design konkret erreichen? (messbar formuliert)
- **Zielgruppe:** Wer sind die Nutzer? (Verweis auf Customer-Journey-Domain)
- **Rahmenbedingungen:** Budget, Zeitplan, technische Vorgaben, Corporate Design.
- **Wettbewerb:** Was machen Konkurrenten? Was soll bewusst anders sein?
- **Erfolgskriterien:** Woran wird der Erfolg gemessen?

Pruefe jedes Briefing auf Widersprueche, Luecken und implizite Annahmen, bevor die Konzeptphase beginnt.

### DO: Die 7 Schritte des Designprozesses einhalten
1. **Briefing & Recherche** -- Anforderungen klaeren, Daten sammeln, Wettbewerb analysieren.
2. **Strategie & Konzept** -- Positionierung, Informationsarchitektur, Content-Strategie festlegen.
3. **Wireframing** -- Strukturelle Layouts ohne visuelles Design. Fokus auf Hierarchie und Nutzerfluss.
4. **Visual Design** -- Farben, Typografie, Bildsprache, Gestaltungsraster anwenden.
5. **Prototyping** -- Interaktive Prototypen erstellen, die reale Nutzerflows simulieren.
6. **Review & Testing** -- Usability-Tests, Accessibility-Checks, Stakeholder-Feedback.
7. **Handoff & Dokumentation** -- Strukturierte Uebergabe an Entwicklung mit Styleguide und Spezifikationen.

### DO: Moodboards als Entscheidungswerkzeug nutzen
- Erstelle mindestens 2 visuell unterschiedliche Moodboard-Richtungen.
- Praesentiere sie dem Auftraggeber als Entscheidungsgrundlage, BEVOR du ins Visual Design gehst.
- Moodboards sind Diskussionsgrundlage, keine Endprodukte.

### DO: Wireframes vor dem Visual Design abnehmen lassen
- Wireframes klaeren Struktur, Hierarchie und Nutzerfluss.
- Eine Freigabe auf Wireframe-Ebene verhindert teure Strukturaenderungen im Visual Design.
- Wireframes bewusst ohne Farbe und Bilder halten, damit der Fokus auf der Struktur bleibt.

### DON'T: Vom Briefing direkt ins Visual Design springen
- Ohne Konzeptphase entstehen Designs, die huebsch aussehen, aber strategisch nicht funktionieren.
- Die Versuchung ist gross, vor allem bei Zeitdruck. Widerstehe ihr.

### DON'T: Design im stillen Kaemmerlein fertigstellen
- Zeige Zwischenergebnisse frueh und regelmaeessig.
- Je laenger du ohne Feedback arbeitest, desto groesser das Risiko einer Fehlentwicklung.

### DON'T: Trends blind uebernehmen
- Dribbble- und Behance-Trends sind Inspiration, keine Blaupause.
- Jedes Designelement muss durch Nutzerbeduernis oder Markenstrategie begruendet sein.
- Wenn ein Trend-Element keinen messbaren Mehrwert bringt, weglassen.

### DON'T: Handoff ohne Dokumentation
- Ein Figma-Link allein ist kein Handoff.
- Dokumentiere: Abstaende, Verhalten bei Interaktion, Responsiv-Verhalten, Edge Cases, Ladestaende.

## Patterns

### Pattern: Double-Diamond
**Wann:** Fuer jedes nicht-triviale Designprojekt.
**Aufbau:**
- **Diamant 1 (Problem verstehen):** Discover (breit recherchieren) → Define (Problem praezise formulieren).
- **Diamant 2 (Loesung entwickeln):** Develop (Ideen generieren) → Deliver (beste Loesung ausfuehren).
**Ergebnis:** Sicherheit, dass das richtige Problem geloest wird, bevor die Loesung ausgearbeitet wird.

### Pattern: Design-Sprint (5 Tage)
**Wann:** Wenn schnell eine validierte Loesung fuer ein konkretes Problem benoetigt wird.
**Aufbau:** Mo: Verstehen, Di: Skizzieren, Mi: Entscheiden, Do: Prototypen, Fr: Testen.
**Ergebnis:** Validierter Prototyp in einer Woche.

### Pattern: Styleguide-First
**Wann:** Bei umfangreichen Projekten mit mehreren Seiten oder Komponenten.
**Aufbau:** Zuerst das Design-System (Farben, Typografie, Spacing, Komponenten) definieren, dann Seiten daraus zusammensetzen.
**Ergebnis:** Konsistenz, Skalierbarkeit, schnellerer Seitenaufbau.

### Pattern: Content-First Design
**Wann:** Immer. Kein Design ohne reale oder realistische Inhalte.
**Aufbau:** Texte und Bildkonzepte VOR dem Layout erstellen. Design reagiert auf Inhalte, nicht umgekehrt.
**Ergebnis:** Layouts, die tatsaechlich mit realen Inhalten funktionieren, statt mit Lorem Ipsum.

### Pattern: Stakeholder-Alignment-Workshop
**Wann:** Zu Projektbeginn, wenn mehrere Entscheider involviert sind.
**Aufbau:** 90-Minuten-Workshop mit Zielen, Zielgruppen, Erwartungen, No-Gos. Ergebnis schriftlich fixieren.
**Ergebnis:** Alle Entscheider haben das gleiche Verstaendnis. Spaetere Konflikte werden minimiert.

## Anti-Patterns

### Anti-Pattern: Das Frankenstein-Design
**Problem:** Elemente verschiedener Trends, Referenzen und Stakeholder-Wuensche werden zusammengewuerfelt.
**Folge:** Ein Design ohne klare Identitaet und Konsistenz.
**Loesung:** Eine visuelle Richtung definieren und konsequent durchhalten.

### Anti-Pattern: Design by Committee
**Problem:** Jeder Stakeholder darf gleichberechtigt mitgestalten.
**Folge:** Kompromiss-Design, das niemandem dient.
**Loesung:** Klare Entscheidungsstruktur definieren. Feedback sammeln, aber eine Person entscheidet.

### Anti-Pattern: Pixel-Perfect-Wasserfall
**Problem:** Jede Seite wird pixelgenau ausgestaltet, bevor die naechste beginnt.
**Folge:** Kein Raum fuer Iteration, spaete Erkenntnisse koennen nicht mehr einfliessen.
**Loesung:** Erst das System (Komponenten, Raster, Regeln) bauen, dann Seiten assemblieren.

### Anti-Pattern: Das vernachlaessigte Mobile
**Problem:** Desktop-Design wird zuerst erstellt, Mobile als Nachgedanke heruntergebrochen.
**Folge:** Mobile Nutzererfahrung leidet. Inhalte passen nicht, Interaktionen funktionieren nicht.
**Loesung:** Mobile-First oder zumindest gleichzeitiges Responsive-Design.

### Anti-Pattern: Lorem-Ipsum-Design
**Problem:** Layouts werden mit Platzhaltertexten gestaltet.
**Folge:** Das Design funktioniert nur mit idealisierten Textlaengen. Reale Inhalte sprengen Layouts.
**Loesung:** Content-First: Reale oder realistische Texte verwenden. Wenn Inhalte noch nicht vorliegen, repraesentative Ersatztexte mit realistischen Laengen nutzen.

### Anti-Pattern: Der Feature-Creep
**Problem:** Waehrend des Designprozesses werden laufend neue Anforderungen hinzugefuegt.
**Folge:** Zeitplan explodiert, Fokus geht verloren, Qualitaet sinkt.
**Loesung:** Scope in Phase 1 (Briefing) fixieren. Neue Anforderungen kommen in den Backlog fuer Version 2.

## Checkliste

- [ ] Briefing vollstaendig und auf Widersprueche geprueft
- [ ] Zielgruppen/Personas definiert (Verweis auf Domain 11)
- [ ] Wettbewerbsanalyse durchgefuehrt
- [ ] Informationsarchitektur und Seitenstruktur festgelegt
- [ ] Mindestens 2 Moodboard-Richtungen praesentiert
- [ ] Wireframes erstellt und abgenommen
- [ ] Design-System (Farben, Typografie, Spacing, Komponenten) definiert
- [ ] Visual Design auf Basis des Systems erstellt
- [ ] Responsives Verhalten fuer alle Breakpoints definiert
- [ ] Interaktiver Prototyp fuer Kern-Nutzerflows erstellt
- [ ] Usability-Test mit mindestens 3 Nutzern durchgefuehrt
- [ ] Accessibility-Check bestanden (siehe Domain Accessibility)
- [ ] Handoff-Dokumentation erstellt (Abstaende, Verhalten, Edge Cases)
- [ ] Styleguide/Design-System-Dokumentation aktuell

## Querverweise

- `11-customer-journey.md` -- Die Journey definiert, welche Nutzerflows das Design abbilden muss.
- `13-ai-design-workflow.md` -- KI-Tools unterstuetzen mehrere Phasen des Prozesses.
- `14-landing-pages.md` -- Landingpages folgen dem gleichen Prozess mit Fokus auf Conversion.
- `15-website-audit-relaunch.md` -- Audit und Relaunch starten den Designprozess mit Analyse.

## Quellen

- WDJ: Der Designprozess neu gedacht (webdesign-journal.de)
- WDJ: Briefing richtig erstellen (webdesign-journal.de)
- WDJ: Website-Konzept -- 8 Schritte (webdesign-journal.de)
- WDJ: Usability- & UX-Methoden (webdesign-journal.de)
