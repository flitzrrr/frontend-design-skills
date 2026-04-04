# Domain: KI-Design-Workflow

> Integration von KI-Tools in den Designprozess, Prompting fuer Designer, kreative KI-Nutzung und Grenzen der maschinellen Kreativitaet.

## Prinzipien

1. **KI ist Assistent, nicht Autopilot.** Du behaeeltst die Kontrolle ueber Richtung, Entscheidungen und Qualitaet. KI beschleunigt Teilschritte, ersetzt aber weder Strategie noch Urteilsvermoegen.
2. **Der Workflow entscheidet, nicht das Tool.** Wer KI ohne klaren Prozess einsetzt, bekommt zufaellige Ergebnisse. Definiere vorher, in welcher Phase KI hilft und in welcher nicht.
3. **Prompting ist Briefing.** Die gleichen Prinzipien, die fuer ein gutes Kunden-Briefing gelten, gelten fuer die Kommunikation mit KI: Kontext, Rolle, Aufgabe, Format, Ton.
4. **Kombinatorische Staerke, konzeptuelle Schwaeche.** KI interpoliert zwischen bekannten Mustern (kombinatorische Kreativitaet). Den bewussten Bruch mit Konventionen (konzeptuelle Kreativitaet) liefert der Mensch.
5. **Transparenz gegenueber Kunden.** Kommuniziere offen, wo und wie KI im Projekt eingesetzt wird. Verschleierter KI-Einsatz schadet dem Vertrauen.
6. **Jedes KI-Ergebnis ist ein Entwurf.** Kein KI-Output geht ungeprueft in die Produktion. Jedes Ergebnis durchlaeuft einen menschlichen Review.

## Regeln

### DO: KI pro Designphase gezielt einsetzen

| Phase | KI-Einsatz | Mensch entscheidet |
|---|---|---|
| Briefing | Briefing auf Luecken und Widersprueche analysieren, Fragen generieren | Welche Fragen relevant sind und gestellt werden |
| Recherche | Branchenmuster beschreiben, Wettbewerbsueberblick liefern | Welche Erkenntnisse relevant sind |
| Personas | Annahmen schaerfen, Plausibilitaet pruefen | Finale Persona-Definition |
| Konzept/Ideenfindung | Moodboard-Varianten generieren, Kreativtechniken (SCAMPER) anwenden | Welche Richtung weiterverfolgt wird |
| Visual Design | Farbpaletten vorschlagen, Schriftkombinationen generieren, Microcopy formulieren | Komposition, Konsistenz, finale Gestaltung |
| Review | Kritische Einschaetzung einholen, Accessibility pruefen, Texte gegenlesen | Ob Feedback umgesetzt wird |
| Handoff | Dokumentationsvorlagen generieren, Styleguide-Texte formulieren | Inhaltliche Korrektheit und Vollstaendigkeit |

### DO: Den Prompt wie ein Briefing strukturieren
Ein effektiver Prompt enthaelt 5 Elemente:
1. **Rolle:** Wer soll die KI sein? ("Du bist ein erfahrener UX-Designer...")
2. **Kontext:** Was ist die Ausgangslage? (Projekt, Branche, Zielgruppe)
3. **Aufgabe:** Was genau soll getan werden? (praezise, eine Aufgabe pro Prompt)
4. **Format:** In welcher Form soll das Ergebnis kommen? (Liste, Tabelle, Fliesstext)
5. **Constraints:** Was soll NICHT passieren? (Einschraenkungen, Stil-Vorgaben)

### DO: Iterativ prompten statt One-Shot
- Beginne mit einem groben Prompt, bewerte das Ergebnis, verfeinere.
- Nutze Follow-up-Prompts: "Mach es formeller", "Reduziere auf 3 Varianten", "Begruende deine Wahl".
- Kette von Prompts > ein perfekter Prompt.

### DO: KI als Sparringspartner im Review nutzen
- Beschreibe ein fertiges Design in Worten und bitte um kritische Einschaetzung.
- Frage nach: Missverstaendnissen, unklaren Elementen, Zugangsbarrieren, fehlenden Informationen.
- Das Formulieren der Beschreibung allein deckt oft Schwaechen auf.

### DO: KI-generierte Bilder kontextabhaengig bewerten
- **Geeignet:** Abstrakte Hintergruende, generische Illustrationen, Konzeptvisualisierungen, Praesentationen.
- **Ungeeignet:** Authentische Unternehmensfotos, Portraets, markenspezifische Bildsprache.
- Kommuniziere dem Kunden klar, was Platzhalter und was finales Material ist.

### DON'T: KI als Notloesung bei Ideenlosigkeit einsetzen
- Wenn alle KI-generierten Varianten generisch wirken, liegt das Problem nicht an der KI, sondern am fehlenden Konzept.
- Geh zurueck zur Strategiephase und schaerfe die Richtung, bevor du weiter generierst.

### DON'T: KI-Output ohne Kontextpruefung uebernehmen
- KI kennt keine Unternehmensgeschichte, keinen Marktkontext und kein gewuenschtes Kundengefuehl.
- Jedes KI-Ergebnis muss gegen Briefing, Marke und Zielgruppe geprueft werden.

### DON'T: Prompt-Recycling ueber Projekte hinweg
- Gleiche Prompts in unterschiedlichen Projekten fuehren zu austauschbaren Ergebnissen.
- Passe Prompts immer an den spezifischen Projektkontext an.

### DON'T: KI als Ersatz fuer Nutzertests verwenden
- KI kann Hypothesen generieren, aber keine echten Nutzerreaktionen simulieren.
- Usability-Tests mit realen Menschen bleiben Pflicht.

## Patterns

### Pattern: Briefing-Analyse-Prompt
**Wann:** Zu Projektbeginn, nach Erhalt des Kundenbriefings.
**Prompt-Struktur:** "Hier ist ein Projektbriefing fuer [Projekttyp]. Identifiziere offene Fragen, unklare Anforderungen und Punkte, die vor dem Start geklaert werden muessen."
**Ergebnis:** Strukturierte Fragenliste fuer das naechste Kundengespraech.

### Pattern: Moodboard-Divergenz
**Wann:** Fruehe Konzeptphase, wenn visuelle Richtungen sondiert werden.
**Vorgehen:**
1. Generiere mit Bildgeneratoren (Midjourney, Firefly) 15-20 visuelle Varianten entlang unterschiedlicher Stimmungen.
2. Kuratiere auf 2-3 Richtungen.
3. Praesentiere als Entscheidungsgrundlage, nicht als Endergebnis.
**Ergebnis:** Schnellere Positionierung, breiteres Spektrum an Optionen.

### Pattern: SCAMPER-Prompt-Kette
**Wann:** Wenn eine bestehende Idee weiterentwickelt werden soll.
**Vorgehen:** Bitte die KI, eine Idee durch jede SCAMPER-Linse zu betrachten: Substituieren, Kombinieren, Anpassen, Modifizieren, Anders verwenden, Eliminieren, Umkehren.
**Ergebnis:** Unerwartete Variationen und neue Denkrichtungen.

### Pattern: Copy-Refinement-Loop
**Wann:** Fuer Microcopy, Button-Texte, Fehlermeldungen, Ueberschriften.
**Vorgehen:**
1. Beschreibe Kontext, Ton und Funktion des Elements.
2. Lass 5 Varianten generieren.
3. Waehle die beste, verfeinere in einem Follow-up.
**Ergebnis:** Konsistente, durchdachte Texte ohne grossen Zeitaufwand.

### Pattern: KI-Review-Session
**Wann:** Nach Abschluss des Visual Designs, vor dem Handoff.
**Vorgehen:**
1. Beschreibe das Design detailliert in Worten (Struktur, Farbwahl, Typografie, Nutzerfluss).
2. Bitte um kritische Einschaetzung bezueglich Klarheit, Zugaenglichkeit und Konsistenz.
3. Nutze die Antwort als Checkliste fuer finale Anpassungen.
**Ergebnis:** Frischer Blick auf das eigene Design, Aufdeckung blinder Flecken.

### Pattern: Dokumentations-Beschleuniger
**Wann:** In der Handoff-Phase.
**Vorgehen:** Beschreibe die Design-Entscheidungen und lass eine strukturierte Dokumentationsvorlage generieren (Abstaende, Farbsystem, Schrifthierarchie, Komponentenverhalten).
**Ergebnis:** Grundgeruest der Dokumentation in Minuten statt Stunden.

## Anti-Patterns

### Anti-Pattern: Der KI-Einheitsbrei
**Problem:** Alle Projekte sehen gleich aus, weil die gleichen KI-Tools mit aehnlichen Prompts genutzt werden.
**Folge:** Austauschbare Designs ohne Differenzierung.
**Loesung:** KI-Output immer als Rohstoff behandeln, nie als Endergebnis. Die eigene gestalterische Handschrift muss erkennbar bleiben.

### Anti-Pattern: Der Prompt-Perfektionist
**Problem:** Stundenlang am perfekten Prompt feilen, statt iterativ zu arbeiten.
**Folge:** Zeitverlust, Frustration, kein besseres Ergebnis.
**Loesung:** Starte mit einem 80%-Prompt und verfeinere in 2-3 Iterationen.

### Anti-Pattern: KI als Ausrede fuer fehlende Expertise
**Problem:** "Das hat die KI so gemacht" als Begruendung fuer Designentscheidungen.
**Folge:** Verlust von Fachkompetenz und Kundenvertrauen.
**Loesung:** Jede Entscheidung muss vom Designer begruendet werden koennen, unabhaengig davon, ob KI beteiligt war.

### Anti-Pattern: Feature-Hype-Getriebener Einsatz
**Problem:** Jedes neue KI-Feature sofort in den Workflow integrieren, ohne zu pruefen, ob es Mehrwert bringt.
**Folge:** Unnoetiger Toolwechsel, Ablenkung, inkonsistente Prozesse.
**Loesung:** Neue Features in einem Testprojekt evaluieren, bevor sie in den Produktionsprozess einfliessen.

## Checkliste

- [ ] KI-Einsatz pro Designphase explizit geplant (wo JA, wo NEIN)
- [ ] Prompts enthalten Rolle, Kontext, Aufgabe, Format und Constraints
- [ ] KI-generierte Inhalte sind als solche intern dokumentiert
- [ ] Jeder KI-Output wurde gegen Briefing und Markenwerte geprueft
- [ ] KI-generierte Bilder sind klar als Konzeptmaterial oder final gekennzeichnet
- [ ] Kunde ist ueber KI-Einsatz informiert
- [ ] KI-Review-Session vor dem Handoff durchgefuehrt
- [ ] Usability-Tests mit echten Nutzern geplant (nicht durch KI ersetzt)
- [ ] Design-Dokumentation mit KI-Unterstuetzung erstellt und manuell geprueft
- [ ] Eigene gestalterische Handschrift im Endergebnis erkennbar

## Querverweise

- `12-design-process.md` -- KI-Workflow ist eine Erweiterung, kein Ersatz fuer den Designprozess.
- `11-customer-journey.md` -- KI kann Persona-Entwicklung und Touchpoint-Analyse beschleunigen.
- `14-landing-pages.md` -- KI-generierte Texte und Bilder muessen auf Landing-Page-Standards geprueft werden.
- `15-website-audit-relaunch.md` -- KI-Tools koennen bei der Analyse bestehender Websites unterstuetzen.

## Quellen

- WDJ: KI-Workflow fuer Designer (webdesign-journal.de)
- WDJ: Prompting fuer Kreative (webdesign-journal.de)
- WDJ: Kann KI kreativ sein? (webdesign-journal.de)
- WDJ: KI im Webdesign (webdesign-journal.de)
