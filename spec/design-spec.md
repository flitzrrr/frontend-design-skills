# Enterprise Design Specification

> Version 1.0 | Stand: 2026-04-04
> Sprache: Deutsch | Zielgruppe: KI-Agenten und Design-Teams

## Zweck

Diese Spezifikation kodifiziert Webdesign-Wissen aus 12 kuratierten Quellen (809 Seiten, 8.1 MB) in verbindliche, maschinenlesbare Gestaltungsregeln. Sie dient als **Single Source of Truth** fuer KI-Agenten, die Frontends bauen, Designs bewerten oder UX/UI-Entscheidungen treffen.

## Nutzungsanleitung fuer KI-Agenten

1. **Einstieg**: Lies dieses Dokument als Index. Jede Domain hat eine eigene Datei unter `domains/`.
2. **Aufgabentyp bestimmen**: Identifiziere, welche Domains fuer deine Aufgabe relevant sind (siehe Abhaengigkeitskarte).
3. **Domain-Dateien lesen**: Jede Domain-Datei folgt einer einheitlichen Struktur: Prinzipien, Regeln, Patterns, Anti-Patterns, Checkliste, Querverweise, Quellen.
4. **Regeln anwenden**: Regeln sind als DO/DON'T formuliert. Sie sind verbindlich, nicht optional.
5. **Checklisten nutzen**: Vor Abschluss einer Aufgabe die relevanten Checklisten durchgehen.
6. **Querverweise folgen**: Design-Entscheidungen betreffen fast immer mehrere Domains gleichzeitig.

## Domain-Index

| Nr. | Domain | Datei | Schwerpunkt |
|-----|--------|-------|-------------|
| 01 | UI Design | [domains/01-ui-design.md](domains/01-ui-design.md) | Layouts, Komponenten, visuelle Hierarchie, Raster |
| 02 | UX Design | [domains/02-ux-design.md](domains/02-ux-design.md) | Nutzerforschung, Interaktionsmuster, Informationsarchitektur |
| 03 | Typografie | [domains/03-typography.md](domains/03-typography.md) | Schriftwahl, Paarung, Groessen, Web-Typografie-Regeln |
| 04 | Farbtheorie | [domains/04-color-theory.md](domains/04-color-theory.md) | Farbmodelle, Paletten, Kontrast, Barrierefreiheit |
| 05 | Barrierefreiheit | [domains/05-accessibility.md](domains/05-accessibility.md) | WCAG, BFSG, inklusives Design, Testing |
| 06 | Usability | domains/06-usability.md | Heuristiken, Testmethoden, Conversion-Optimierung |
| 07 | Responsive Design | domains/07-responsive-design.md | Breakpoints, Fluid Layouts, Mobile-First |
| 08 | Navigation | domains/08-navigation.md | Patterns, IA, Menuetypen, User Flows |
| 09 | Bilder & Medien | domains/09-images-media.md | Auswahl, Optimierung, SVG, Icons |
| 10 | Branding | domains/10-branding.md | Identitaet, Positionierung, Stimme, Konsistenz |
| 11 | Customer Journey | domains/11-customer-journey.md | Touchpoints, Personas, Onboarding |
| 12 | Designprozess | domains/12-design-process.md | Briefing, Konzept, Wireframing, Prototyping, Handoff |
| 13 | KI im Design | domains/13-ai-design-workflow.md | Workflow-Integration, Prompting, kreative KI |
| 14 | Landing Pages | domains/14-landing-pages.md | Conversion, Struktur, CTA, Above-the-Fold |
| 15 | Website-Analyse & Relaunch | domains/15-website-audit-relaunch.md | Audit, Migration, Performance |
| 16 | Design-Trends | domains/16-design-trends.md | Preisgekroente Patterns, neue Techniken |
| 17 | UI-Patterns | domains/17-ui-patterns.md | Bewaeahrte Interaktionsmuster aus realen Produkten |
| 18 | Visuelle Richtung | domains/18-visual-direction.md | Farb-/Typo-/Layout-Trends aus der Community |
| 19 | Komponentenarchitektur | domains/19-component-architecture.md | Moderne UI-Komponenten, Theming, Komposition |

## Abhaengigkeitskarte (Domains)

```
01-UI-Design ──────> 03-Typografie, 04-Farbtheorie, 05-Barrierefreiheit,
                     06-Usability, 07-Responsive, 16-Trends, 19-Komponenten
02-UX-Design ──────> 01-UI-Design, 05-Barrierefreiheit, 06-Usability,
                     08-Navigation, 11-Customer-Journey, 12-Designprozess
03-Typografie ─────> 01-UI-Design, 04-Farbtheorie, 05-Barrierefreiheit,
                     07-Responsive, 10-Branding
04-Farbtheorie ────> 01-UI-Design, 03-Typografie, 05-Barrierefreiheit,
                     10-Branding, 18-Visuelle-Richtung
05-Barrierefreiheit > 01-UI-Design, 03-Typografie, 04-Farbtheorie,
                     06-Usability, 07-Responsive, 08-Navigation
06-Usability ──────> 02-UX-Design, 03-Typografie, 05-Barrierefreiheit,
                     07-Responsive, 08-Navigation
07-Responsive ─────> 03-Typografie, 05-Barrierefreiheit, 06-Usability,
                     08-Navigation, 09-Bilder-Medien
08-Navigation ─────> 05-Barrierefreiheit, 06-Usability, 07-Responsive
09-Bilder-Medien ──> 01-UI-Design, 04-Farbtheorie, 05-Barrierefreiheit,
                     07-Responsive, 10-Branding
10-Branding ───────> 01-UI-Design, 03-Typografie, 04-Farbtheorie,
                     06-Usability, 09-Bilder-Medien
11-Customer-Journey > 12-Designprozess, 14-Landing-Pages,
                     15-Audit-Relaunch
12-Designprozess ──> 11-Customer-Journey, 13-KI-Workflow,
                     14-Landing-Pages, 15-Audit-Relaunch
13-KI-Workflow ────> 12-Designprozess, 11-Customer-Journey,
                     14-Landing-Pages, 15-Audit-Relaunch
14-Landing-Pages ──> 11-Customer-Journey, 12-Designprozess,
                     13-KI-Workflow, 15-Audit-Relaunch
15-Audit-Relaunch ─> 11-Customer-Journey, 12-Designprozess,
                     13-KI-Workflow, 14-Landing-Pages
16-Trends ─────────> 03-Typografie, 05-Barrierefreiheit,
                     17-UI-Patterns, 18-Visuelle-Richtung
17-UI-Patterns ────> 16-Trends, 18-Visuelle-Richtung,
                     19-Komponenten
18-Visuelle-Richtung > 03-Typografie, 16-Trends, 17-UI-Patterns
19-Komponenten ────> 05-Barrierefreiheit, 16-Trends,
                     17-UI-Patterns, 18-Visuelle-Richtung
```

## Glossar

| Begriff | Definition |
|---------|------------|
| Above-the-Fold | Sichtbarer Bereich einer Seite ohne Scrollen |
| ARIA | Accessible Rich Internet Applications -- Attribute fuer Screenreader |
| BFSG | Barrierefreiheitsstaerkungsgesetz (DE, ab 28.06.2025) |
| Breakpoint | CSS-Schwellenwert fuer Responsive-Layout-Wechsel |
| CTA | Call-to-Action -- Handlungsaufforderung an den Nutzer |
| Customer Journey | Gesamtweg eines Nutzers von Erstkontakt bis Conversion |
| Design Token | Benannte Werte (Farben, Groessen, Spacing) fuer konsistentes Design |
| Fluid Typography | Schriftgroesse, die sich stufenlos zwischen Breakpoints skaliert |
| Hero Section | Grosser, visuell dominanter Bereich oben auf einer Seite |
| IA | Informationsarchitektur -- Strukturierung von Inhalten und Navigation |
| Mobile-First | Designansatz, der beim kleinsten Viewport beginnt |
| POUR | Perceivable, Operable, Understandable, Robust (WCAG-Prinzipien) |
| Persona | Fiktive Nutzerprofile basierend auf Zielgruppenforschung |
| Touchpoint | Kontaktpunkt zwischen Nutzer und Marke/Produkt |
| UI Pattern | Erprobtes Interaktionsmuster (z.B. Bento Grid, Split Screen) |
| Viewport | Sichtbarer Anzeigebereich des Browsers |
| Visual Hierarchy | Visuelle Gewichtung von Elementen nach Wichtigkeit |
| WCAG | Web Content Accessibility Guidelines (aktuell 2.1/2.2) |
| Whitespace | Bewusst leerer Raum zwischen Gestaltungselementen |

## Datengrundlage

Diese Spezifikation basiert auf:

- **webdesign-journal.de**: 30+ Fach-Guides zu allen Design-Domains (primaere Wissensquelle)
- **Awwwards, CSSDA, CSS Winner, Godly**: Preisgekroente Websites und aktuelle Patterns
- **Dribbble, Behance**: Visuelle Trends und Community-Richtungen
- **SiteInspire, Lapa.ninja, Land-book**: Kuratierte Website-Galerien
- **Mobbin**: Reale UI-Patterns aus ausgelieferten Produkten
- **21st.dev**: Moderne Komponentenarchitektur und Agent-UI-Patterns

---

*Generiert am 2026-04-04. Naechste Aktualisierung nach Phase-5-Evolution-Pipeline.*
