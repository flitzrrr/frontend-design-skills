---
name: ai-design-workflow
description: Integration von KI-Tools in den Designprozess, strukturiertes Prompting fuer Designer, kreative KI-Nutzung mit klaren Grenzen und Review-Workflows.
---

# KI-Design-Workflow

> KI ist Assistent, nicht Autopilot. Du behaeeltst die Kontrolle ueber Richtung, Entscheidungen und Qualitaet. KI beschleunigt Teilschritte, ersetzt aber weder Strategie noch Urteilsvermoegen.

## Anwendungsbereich

Verwende diesen Skill wenn du:
- KI-Tools gezielt in Designphasen einsetzt
- Prompts fuer Designaufgaben strukturierst
- KI-generierte Inhalte (Texte, Bilder) bewertest und einordnest
- KI als Sparringspartner im Review nutzt
- Kunden ueber KI-Einsatz informierst
- Die eigene gestalterische Handschrift trotz KI-Nutzung bewahren willst

## Prinzipien

### 1. KI ist Assistent, nicht Autopilot
Du behaeeltst die Kontrolle. KI beschleunigt Teilschritte, ersetzt aber weder Strategie noch Urteilsvermoegen.

### 2. Der Workflow entscheidet, nicht das Tool
Definiere vorher, in welcher Phase KI hilft und in welcher nicht. Ohne klaren Prozess entstehen zufaellige Ergebnisse.

### 3. Prompting ist Briefing
Die gleichen Prinzipien, die fuer ein gutes Kunden-Briefing gelten, gelten fuer KI: Kontext, Rolle, Aufgabe, Format, Ton.

### 4. Kombinatorische Staerke, konzeptuelle Schwaeche
KI interpoliert zwischen bekannten Mustern (kombinatorische Kreativitaet). Den bewussten Bruch mit Konventionen liefert der Mensch.

### 5. Transparenz gegenueber Kunden
Kommuniziere offen, wo und wie KI im Projekt eingesetzt wird. Verschleierter Einsatz schadet dem Vertrauen.

### 6. Jedes KI-Ergebnis ist ein Entwurf
Kein KI-Output geht ungeprueft in die Produktion. Jedes Ergebnis durchlaeuft einen menschlichen Review.

## Regeln

### DO: KI pro Designphase gezielt einsetzen

| Phase | KI-Einsatz | Mensch entscheidet |
|---|---|---|
| Briefing | Luecken und Widersprueche analysieren | Welche Fragen relevant sind |
| Recherche | Branchenmuster beschreiben, Wettbewerb | Welche Erkenntnisse relevant sind |
| Personas | Annahmen schaerfen, Plausibilitaet | Finale Persona-Definition |
| Konzept | Moodboard-Varianten, Kreativtechniken | Welche Richtung weiterverfolgt wird |
| Visual Design | Farbpaletten, Schriftkombinationen, Microcopy | Komposition, Konsistenz, finale Gestaltung |
| Review | Kritische Einschaetzung, Accessibility-Pruefung | Ob Feedback umgesetzt wird |
| Handoff | Dokumentationsvorlagen, Styleguide-Texte | Inhaltliche Korrektheit |

### DO: Den Prompt wie ein Briefing strukturieren
Ein effektiver Prompt enthaelt 5 Elemente:
1. **Rolle:** Wer soll die KI sein? ("Du bist ein erfahrener UX-Designer...")
2. **Kontext:** Ausgangslage (Projekt, Branche, Zielgruppe)
3. **Aufgabe:** Was genau soll getan werden? (eine Aufgabe pro Prompt)
4. **Format:** In welcher Form? (Liste, Tabelle, Fliesstext)
5. **Constraints:** Was soll NICHT passieren? (Einschraenkungen, Stil-Vorgaben)

### DO: Iterativ prompten statt One-Shot
- BEGINNE mit einem groben Prompt, bewerte, verfeinere.
- NUTZE Follow-up-Prompts: "Mach es formeller", "Reduziere auf 3 Varianten", "Begruende deine Wahl".
- Kette von Prompts ist besser als ein perfekter Prompt.

### DO: KI als Sparringspartner im Review nutzen
- BESCHREIBE ein fertiges Design in Worten und bitte um kritische Einschaetzung.
- FRAGE nach Missverstaendnissen, unklaren Elementen, Zugangsbarrieren.
- Das Formulieren der Beschreibung allein deckt oft Schwaechen auf.

### DO: KI-generierte Bilder kontextabhaengig bewerten
- **Geeignet:** Abstrakte Hintergruende, generische Illustrationen, Konzeptvisualisierungen.
- **Ungeeignet:** Authentische Unternehmensfotos, Portraets, markenspezifische Bildsprache.
- Kommuniziere dem Kunden klar, was Platzhalter und was finales Material ist.

### DON'T: KI als Notloesung bei Ideenlosigkeit
- Wenn alle Varianten generisch wirken, fehlt das Konzept, nicht ein besserer Prompt.
- Geh zurueck zur Strategiephase.

### DON'T: KI-Output ohne Kontextpruefung uebernehmen
- KI kennt keine Unternehmensgeschichte, keinen Marktkontext, kein Kundengefuehl.
- Jedes Ergebnis gegen Briefing, Marke und Zielgruppe pruefen.

### DON'T: Prompt-Recycling ueber Projekte hinweg
- Gleiche Prompts in verschiedenen Projekten fuehren zu austauschbaren Ergebnissen.
- Passe Prompts immer an den Projektkontext an.

### DON'T: KI als Ersatz fuer Nutzertests
- KI generiert Hypothesen, simuliert aber keine echten Reaktionen.
- Usability-Tests mit realen Menschen bleiben Pflicht.

## Patterns

### Briefing-Analyse-Prompt
Zu Projektbeginn: "Hier ist ein Projektbriefing fuer [Projekttyp]. Identifiziere offene Fragen, unklare Anforderungen und Punkte, die vor dem Start geklaert werden muessen." Ergebnis: Strukturierte Fragenliste. Details und Prompt-Vorlagen siehe `references/prompt-patterns.md`.

### Moodboard-Divergenz
Fruehe Konzeptphase: 1. Mit Bildgeneratoren 15-20 Varianten generieren, 2. Auf 2-3 Richtungen kuratieren, 3. Als Entscheidungsgrundlage praesentieren.

### SCAMPER-Prompt-Kette
Zur Weiterentwicklung bestehender Ideen: KI betrachtet eine Idee durch jede SCAMPER-Linse (Substituieren, Kombinieren, Anpassen, Modifizieren, Anders verwenden, Eliminieren, Umkehren).

### Copy-Refinement-Loop
Fuer Microcopy, Button-Texte, Fehlermeldungen: 1. Kontext, Ton und Funktion beschreiben, 2. 5 Varianten generieren lassen, 3. Beste waehlen und verfeinern.

### KI-Review-Session
Nach Visual Design, vor Handoff: 1. Design detailliert in Worten beschreiben, 2. Kritische Einschaetzung zu Klarheit, Zugaenglichkeit und Konsistenz einholen, 3. Antwort als Checkliste nutzen.

### Dokumentations-Beschleuniger
In der Handoff-Phase: Design-Entscheidungen beschreiben und strukturierte Dokumentationsvorlage generieren lassen. Grundgeruest in Minuten statt Stunden.

## Anti-Patterns

### Der KI-Einheitsbrei
Alle Projekte sehen gleich aus, weil gleiche Tools mit aehnlichen Prompts genutzt werden. **Loesung:** KI-Output als Rohstoff, nie als Endergebnis. Eigene Handschrift muss erkennbar bleiben.

### Der Prompt-Perfektionist
Stundenlang am perfekten Prompt feilen statt iterativ zu arbeiten. **Loesung:** Mit 80%-Prompt starten, in 2-3 Iterationen verfeinern.

### KI als Ausrede fuer fehlende Expertise
"Das hat die KI so gemacht" als Begruendung. **Loesung:** Jede Entscheidung muss vom Designer begruendet werden koennen.

### Feature-Hype-Getriebener Einsatz
Jedes neue KI-Feature sofort integrieren ohne Mehrwertpruefung. **Loesung:** In Testprojekt evaluieren vor Produktionseinsatz.

## Checkliste

- [ ] KI-Einsatz pro Designphase explizit geplant (wo JA, wo NEIN)
- [ ] Prompts enthalten Rolle, Kontext, Aufgabe, Format und Constraints
- [ ] KI-generierte Inhalte intern dokumentiert
- [ ] Jeder KI-Output gegen Briefing und Markenwerte geprueft
- [ ] KI-generierte Bilder als Konzeptmaterial oder final gekennzeichnet
- [ ] Kunde ueber KI-Einsatz informiert
- [ ] KI-Review-Session vor dem Handoff durchgefuehrt
- [ ] Usability-Tests mit echten Nutzern geplant (nicht durch KI ersetzt)
- [ ] Eigene gestalterische Handschrift im Endergebnis erkennbar

## Querverweise

- `design-process` -- KI-Workflow ist Erweiterung, kein Ersatz fuer den Designprozess
- `customer-journey` -- KI kann Persona-Entwicklung und Touchpoint-Analyse beschleunigen
- `landing-pages` -- KI-generierte Texte und Bilder muessen Landing-Page-Standards erfuellen
- `website-audit` -- KI-Tools koennen bei der Website-Analyse unterstuetzen
- `branding-identity` -- KI-Output muss zur Markenidentitaet passen
