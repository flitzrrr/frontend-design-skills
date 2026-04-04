---
name: component-patterns
description: Modern UI component selection, composition, and theming patterns for web applications. Covers compound components, design tokens, variant systems, responsive patterns, and form architecture derived from 21st.dev SDK, Godly featured products, and current best practices.
---

# Component-Patterns

> Moderne UI-Komponentenmuster fuer Webapplikationen. Komponenten-Auswahl, Komposition, Theming und Token-Systeme nach aktuellem Standard (21st.dev SDK, Tailwind, Radix UI).

## Anwendungsbereich

Verwende diesen Skill wenn:
- Du UI-Komponenten entwirfst oder auswaehlst
- Du ein Design-Token-System aufbaust
- Du Theming (Dark/Light/Custom) implementierst
- Du Compound Components oder Variant-Systeme planst
- Du Formular-Architekturen entwirfst
- Du responsive Komponentenstrategien festlegst

## Prinzipien

### 1. Komposition ueber Vererbung
Komponenten durch Zusammenstecken kleiner, spezialisierter Teile bauen. Props fuer Konfiguration, Children fuer Inhalt, Slots fuer Variation.

### 2. Server-First, Client wo noetig
Server Components als Standard. Client Components nur fuer Interaktivitaet (State, Event Handlers, Browser APIs).

### 3. Token-basiertes Theming
Design Tokens (CSS Custom Properties) steuern alle visuellen Aspekte. Kein Hardcoding von Farben, Abstaenden oder Schriftgroessen.

### 4. Barrierefreiheit als Architektur
ARIA-Rollen, Keyboard-Navigation und Focus-Management sind Teil der Komponentendefinition, nicht nachtraegliche Ergaenzung.

### 5. Composable Primitives
Basis-Primitiven (Button, Input, Text, Box) sind unstyled und maximal flexibel. Design-System-Komponenten bauen darauf auf.

## Regeln

### Komponentenstruktur
- **DO**: Jede Komponente als einzelne Datei mit klarem Export. Eine Komponente = eine Verantwortung.
- **DO**: Props-Interface explizit typisieren (TypeScript). Zod-Schemas fuer validierte Inputs.
- **DO**: Compound Components fuer komplexe UI-Elemente:
  ```
  <Card>
    <Card.Header />
    <Card.Body />
    <Card.Footer />
  </Card>
  ```
- **DO**: Variants mit class-variance-authority (cva) statt bedingter Klassen.
- **DON'T**: Komponenten mit mehr als 10 Props. Aufteilen bei zu vielen Verantwortungen.
- **DON'T**: CSS-in-JS zur Laufzeit. Tailwind CSS oder CSS Modules fuer statische Styles.
- **DON'T**: div-Suppe. Semantische HTML-Elemente (section, article, nav, header, footer, main).

### Theming und Design Tokens
- **DO**: Dreistufiges Token-System:
  - **Globale Tokens**: Roh-Werte (`colors.blue.500`, `spacing.4`, `radius.md`)
  - **Semantische Tokens**: Zweckgebunden (`color.primary`, `color.surface`, `spacing.section`)
  - **Komponenten-Tokens**: Spezifisch (`button.bg`, `card.padding`, `input.border`)
- **DO**: Theme-Switching ueber CSS Custom Properties mit `data`-Attribut oder Klasse auf `html`/`body`.
- **DO**: Dark/Light als Minimum. Optional: High Contrast, Markenspezifische Themes.
- **DON'T**: Inline-Styles fuer thembare Werte. Immer Tokens referenzieren.
- **DON'T**: Token-Namen, die Farben beschreiben (`--blue-500`). Semantische Namen (`--color-primary`).

### Formular-Komponenten
- **DO**: Schema-getriebene Formulare: Zod-Schemas definieren Felder und Validierung.
- **DO**: React Hook Form oder aehnlich fuer Performance (uncontrolled Components).
- **DO**: Konsistente Feld-Anatomie: Label > Input > Helper Text > Error Message.
- **DON'T**: Custom-Selects ohne Keyboard-Support. Native Select oder Radix UI Select.
- **DON'T**: Formulare ohne Loading- und Success-States nach Submit.

### Responsive Komponenten
- **DO**: Container Queries fuer komponentenbasierte Responsiveness.
- **DO**: Mobile-Varianten als eigene Zustaende (Chat-Panel wird Vollbild, Sidebar wird Drawer).
- **DO**: Touch-Targets mindestens 44x44px auf Mobil.
- **DON'T**: Hover-abhaengige Interaktionen ohne Touch-Alternative.
- **DON'T**: Horizontales Scrollen in Komponenten auf Mobil (Ausnahme: Karussells).

Erweiterte Regeln und Code-Beispiele: siehe `references/implementation.md`

## Patterns

| Pattern | Einsatz | Kern-Idee |
|---|---|---|
| Three-Panel Layout | Dashboards, Chat-Apps | Navigation (240px) + Content (flex) + Kontext (320px) |
| Progressive Disclosure Card | Komplexe Daten, API-Responses | Summary > Details > Raw Data |
| Form-Agent Hybrid | Formular-Assistenten | Formular links, Chat rechts, Agent befuellt Felder |
| Real-Time Status Dashboard | Monitoring, DevOps | Live-Updates via WebSocket/SSE, farbkodierte Kacheln |
| Skill-Configuration Panel | Agent-Setup | System Prompt + Skill-Bibliothek + Deploy-Button |

Detaillierte Pattern-Beschreibungen: siehe `references/patterns.md`

## Anti-Patterns

1. **God Component** -- Eine Komponente fuer Chat, Tools, Formular und Navigation gleichzeitig. Aufteilen.
2. **Prop Drilling fuer Theme** -- Theme-Werte durch 5+ Ebenen. Context oder CSS Custom Properties nutzen.
3. **Client-Side Everything** -- Alles als Client Component. Server Components fuer statische Inhalte.
4. **Inline Styles fuer Layout** -- `style={{ marginTop: 20 }}` statt Token-basierter Utilities.
5. **Modal fuer Alles** -- Inline-Expansion, Drawers oder Panels bevorzugen.
6. **Unkontrollierte State-Explosion** -- Zentralen State-Store oder Server-State (React Query/SWR) nutzen.
7. **Hardcoded Breakpoints** -- Breakpoint-Tokens in der Theme-Konfiguration definieren.
8. **Fehlende Error Boundaries** -- React Error Boundaries um kritische Bereiche setzen.

## Checkliste

- [ ] Jede Komponente hat typisiertes Props-Interface (TypeScript)
- [ ] Compound Components fuer komplexe Elemente (Card, Dialog, Tabs)
- [ ] Variants mit cva oder aehnlichem System
- [ ] Design Tokens in drei Stufen: Global, Semantisch, Komponenten
- [ ] Theme-Switch ueber CSS Custom Properties, nicht JS-Runtime
- [ ] Formulare nutzen Zod-Schemas fuer Validierung
- [ ] Server Components als Standard, Client nur bei Bedarf
- [ ] Container Queries fuer komponentenbasierte Responsiveness
- [ ] Error Boundaries um kritische UI-Bereiche
- [ ] Mobile Touch-Targets mindestens 44x44px
- [ ] Keyboard-Navigation fuer alle interaktiven Elemente
- [ ] ARIA-Rollen und -Labels fuer Screen Reader
- [ ] Semantische HTML-Elemente statt div-Suppe

## Querverweise

- `design-trends` -- Trends, die Komponentendesign beeinflussen (Motion, Dark Mode)
- `ui-patterns` -- UI-Patterns, die als Komponenten implementiert werden
- `visual-direction` -- Visuelle Tokens (Farben, Typo, Spacing) fuer das Token-System
- `agent-ui-design` -- Agent-spezifische Komponenten (Chat, Tools, Streaming)
- `accessibility` -- Barrierefreiheits-Anforderungen
- `responsive-design` -- Breakpoint-Strategien und Container Queries
