# Domain: Component-Architecture

> Moderne UI-Komponentenmuster fuer Agent-basierte Anwendungen. Abgeleitet aus 21st.dev Agent SDK Dokumentation, deren Template-Bibliothek und preisgekroenten Produkten auf Godly/Dribbble/Behance.

## Prinzipien

1. **Komposition ueber Vererbung** -- Komponenten werden durch Zusammenstecken kleiner, spezialisierter Teile gebaut, nicht durch Erweiterung grosser Basisklassen. Props fuer Konfiguration, Children fuer Inhalt, Slots fuer Variation.
2. **Server-First, Client wo noetig** -- Server Components als Standard. Client Components nur fuer Interaktivitaet (State, Event Handlers, Browser APIs). 21st.dev SDK nutzt Next.js mit dieser Trennung.
3. **Agent-Ready Design** -- Komponenten muessen Streaming-Inhalte, Tool-Aufrufe und asynchrone Zustandswechsel nativ unterstuetzen. Chat-UIs sind nicht optional, sondern Kern-Pattern.
4. **Token-basiertes Theming** -- Design Tokens (CSS Custom Properties) steuern alle visuellen Aspekte. Kein Hardcoding von Farben, Abstaenden oder Schriftgroessen in Komponenten.
5. **Barrierefreiheit als Architektur** -- ARIA-Rollen, Keyboard-Navigation und Focus-Management sind Teil der Komponentendefinition, nicht nachtraegliche Ergaenzung.
6. **Composable Primitives** -- Basis-Primitiven (Button, Input, Text, Box) sind unstyled und maximal flexibel. Design-System-Komponenten bauen darauf auf.

## Regeln

### Komponentenstruktur

- **MACHE** jede Komponente als einzelne Datei mit klarem Export. Eine Komponente = eine Verantwortung.
- **MACHE** Props-Interface explizit typisieren. TypeScript-Interfaces fuer alle oeffentlichen Props. Zod-Schemas fuer validierte Inputs (21st.dev Muster).
- **MACHE** Compound Components fuer komplexe UI-Elemente:
  ```
  <Card>
    <Card.Header />
    <Card.Body />
    <Card.Footer />
  </Card>
  ```
- **MACHE** Variants mit class-variance-authority (cva) oder aehnlichen Bibliotheken statt bedingter Klassen.
- **VERMEIDE** Komponenten mit mehr als 10 Props. Zu viele Props = zu viele Verantwortungen. Aufteilen.
- **VERMEIDE** CSS-in-JS zur Laufzeit. Tailwind CSS oder CSS Modules fuer statische Styles. 21st.dev und Godly-Featured Produkte nutzen Tailwind.
- **VERMEIDE** div-Suppe. Semantische HTML-Elemente (section, article, nav, header, footer, main) verwenden.

### Chat-UI-Architektur

- **MACHE** eine dreispaltige Chat-Architektur nach 21st.dev-Muster:
  - **Thread-Sidebar**: Liste vergangener Konversationen. Scrollbar, mit Suchfunktion.
  - **Chat-Panel**: Nachrichten-Stream mit Eingabefeld. Hauptinteraktionsbereich.
  - **Kontext-Panel**: Optional, fuer Ergebnisse, Previews, Formulare.
- **MACHE** Message-Komponenten nach Rolle differenzieren:
  - **User Message**: Rechtsbuendig, Akzentfarbe, kompaktes Layout.
  - **Assistant Message**: Linksbuendig, neutral, erweiterbar fuer Tool-Ergebnisse.
  - **System Message**: Zentriert, dezent, informativ.
  - **Tool Call**: Visuell abgesetzt mit Status-Indikator (ausfuehrend/erfolgreich/fehlgeschlagen).
- **MACHE** Streaming-Rendering: Text zeichenweise oder wortweise einblenden. Cursor-Indikator waehrend Generierung. 21st.dev nutzt SSE-Streaming mit AI SDK.
- **MACHE** Message-History lazy laden. Nur die letzten N Nachrichten initial rendern, aeltere bei Scroll nach oben nachladen.
- **VERMEIDE** gesamte Nachrichtenhistorie im Client-State. Server-seitige Persistenz nutzen, Client zeigt nur aktive Ansicht.
- **VERMEIDE** blockierendes Rendering waehrend Tool-Ausfuehrung. Progress-Indikatoren zeigen, dass das System arbeitet.

### Agent-Tool-Visualisierung

- **MACHE** Tool-Aufrufe visuell im Chat-Verlauf darstellen:
  - **Tool-Name**: Als Label/Badge vor dem Ergebnis.
  - **Input-Parameter**: Collapsible, fuer Power-User einsehbar.
  - **Ergebnis**: Formatiert je nach Tool-Typ (Text, Tabelle, Code, Bild).
  - **Status**: Loading-Spinner > Erfolg-Haekchen > Fehler-Icon.
- **MACHE** Tool-Ergebnisse als eingebettete Karten im Nachrichtenstrom. Nicht als separate Ansicht.
- **MACHE** Fehler-Zustaende fuer Tools explizit: Was ging schief, was kann der Nutzer tun.
- **VERMEIDE** Tool-Aufrufe ohne visuelles Feedback. Der Nutzer muss jederzeit wissen, was das System tut.
- **VERMEIDE** rohe JSON-Ausgabe fuer Tool-Ergebnisse. Immer formatiert und menschenlesbar.

### Sandbox-UI-Patterns

- **MACHE** Sandbox-Zustand visuell kommunizieren (nach 21st.dev Modell):
  - **Erstellt**: Visueller Indikator, dass Umgebung bereit ist.
  - **Aktiv**: Gruener Status-Punkt oder -Balken.
  - **Ausfuehrend**: Animierter Zustand mit Fortschrittsindikation.
  - **Beendet**: Finaler Zustand mit Ergebnis-Zusammenfassung.
- **MACHE** File-Trees fuer Sandbox-Inhalte als interaktive Baumstruktur. Klick oeffnet Datei-Vorschau.
- **VERMEIDE** Sandbox-Details in der Standard-Ansicht. Progressive Disclosure: Details nur auf Nachfrage.

### Theming und Design Tokens

- **MACHE** ein dreistufiges Token-System:
  - **Globale Tokens**: Roh-Werte (colors.blue.500, spacing.4, radius.md).
  - **Semantische Tokens**: Zweckgebunden (color.primary, color.surface, spacing.section).
  - **Komponenten-Tokens**: Spezifisch (button.bg, card.padding, input.border).
- **MACHE** Theme-Switching ueber CSS Custom Properties mit data-Attribut oder Klasse auf html/body.
- **MACHE** Tokens in einer zentralen Datei definieren und von dort importieren. Keine verteilten Magic Numbers.
- **MACHE** Dark/Light als Minimum, optional: High Contrast, Markenspezifische Themes.
- **VERMEIDE** Inline-Styles fuer thembare Werte. Immer Tokens referenzieren.
- **VERMEIDE** Token-Namen, die Farben beschreiben (--blue-500). Semantische Namen (--color-primary).

### Formular-Komponenten

- **MACHE** Formulare nach dem 21st.dev Form-Autocomplete-Pattern:
  - **Tabbed Forms**: Mehrstufige Formulare mit Tab-Navigation.
  - **Schema-getrieben**: Zod-Schemas definieren Felder und Validierung.
  - **Agent-befuellbar**: Formulare koennen von einem Agent via Tool-Call befuellt werden.
- **MACHE** React Hook Form oder aehnliche Libraries fuer Performance (uncontrolled Components).
- **MACHE** konsistente Feld-Anatomie: Label > Input > Helper Text > Error Message.
- **VERMEIDE** Custom-Selects ohne Keyboard-Support. Native Select oder Radix UI Select.
- **VERMEIDE** Formulare ohne Loading- und Success-States nach Submit.

### Responsive Komponenten

- **MACHE** Container Queries fuer komponentenbasierte Responsiveness. Nicht nur Viewport-Breakpoints.
- **MACHE** Mobile-Varianten als eigene Zustaende, nicht als CSS-Overrides. Chat-Panel wird auf Mobil zum Vollbild, Sidebar wird zum Drawer.
- **MACHE** Touch-Targets mindestens 44x44px auf mobilen Geraeten.
- **VERMEIDE** horizontales Scrollen in Komponenten auf Mobil (Ausnahme: explizite Karussells).
- **VERMEIDE** Hover-abhaengige Interaktionen ohne Touch-Alternative.

## Patterns

### Streaming Chat Message
**Wann:** Jede KI-gesteuerte Chat-Anwendung.
**Was:** Nachricht wird zeichenweise gerendert waehrend SSE-Stream. Blinkender Cursor am Ende. Markdown-Rendering fuer formatierte Antworten. Code-Bloecke mit Syntax-Highlighting. 21st.dev nutzt AI SDK mit `useChat` Hook fuer dieses Pattern.

### Tool-Execution-Card
**Wann:** Agent fuehrt eine Aktion aus (Datei lesen, API aufrufen, Berechnung).
**Was:** Eingebettete Karte im Chat-Stream:
- Header: Tool-Name + Status-Badge (running/success/error)
- Body: Collapsible Input-Parameter + formatiertes Ergebnis
- Footer: Dauer, optional Retry-Button bei Fehler

### Three-Panel Layout
**Wann:** Agent-Dashboards, Chat-Anwendungen mit Kontext.
**Was:** Drei Spalten: Navigation/Threads (240px) | Chat (flex) | Kontext/Preview (320px). Mittlere Spalte ist flexibel. Seitenpanels sind collapsible. 21st.dev Note Taker und Next.js Starter nutzen dieses Pattern.

### Skill-Configuration Panel
**Wann:** Agent-Setup, System-Prompt-Konfiguration.
**Was:** Sidebar oder Modal mit:
- Textfeld fuer System Prompt (max 4.000 Zeichen nach 21st.dev)
- Skill-Bibliothek mit Drag-and-Drop-Zuweisung
- Umgebungsvariablen-Editor (Key-Value-Paare)
- Deploy-Button mit Status-Feedback

### Progressive Disclosure Card
**Wann:** Komplexe Datensaetze, API-Responses, Debug-Informationen.
**Was:** Kompakte Zusammenfassung als Standard-Ansicht. Klick/Toggle zeigt volle Details. Dreistufig: Summary > Details > Raw Data.

### Form-Agent Hybrid
**Wann:** Formular-Assistenten, Daten-Eingabe mit KI-Unterstuetzung.
**Was:** Split-Screen: Formular links, Chat rechts. Agent kann Formularfelder via Tool-Call befuellen. Nutzer kann manuell ueberschreiben. 21st.dev Form Autocomplete Template zeigt dieses Pattern mit React Hook Form + Zod + discriminated union Schemas.

### Real-Time Status Dashboard
**Wann:** Monitoring-Agents, DevOps-Tools.
**Was:** Dashboard mit Live-Updates via WebSocket/SSE. Farbkodierte Status-Kacheln (gruen/gelb/rot). Log-Stream als scrollbare Liste. 21st.dev Slack Monitor Template als Referenz.

## Anti-Patterns

1. **God Component** -- Eine Komponente, die Chat, Tool-Visualisierung, Formular und Navigation gleichzeitig handhabt. Aufteilen in spezialisierte Subkomponenten.
2. **Prop Drilling fuer Theme** -- Theme-Werte durch 5+ Ebenen weiterreichen. Context oder CSS Custom Properties nutzen.
3. **Client-Side Everything** -- Alles als Client Component markieren. Server Components fuer statische Inhalte, Client Components nur fuer Interaktivitaet.
4. **Inline Styles fuer Layout** -- style={{ marginTop: 20 }} statt konsistenter Spacing-Tokens. Tailwind-Klassen oder Token-basierte Utilities nutzen.
5. **Modal fuer Alles** -- Jede Zusatzinfo als Modal. Inline-Expansion, Drawers oder Panels bevorzugen. Modals nur fuer unterbrechende Aktionen.
6. **Unkontrollierte State-Explosion** -- Jede Komponente hat eigenen lokalen State fuer globale Daten. Zentralen State-Store oder Server-State (React Query/SWR) nutzen.
7. **Hardcoded Breakpoints** -- Pixel-Werte direkt in Komponenten. Breakpoint-Tokens in der Theme-Konfiguration definieren.
8. **Fehlende Error Boundaries** -- Ein Fehler in einer Subkomponente crasht die gesamte Anwendung. React Error Boundaries um kritische Bereiche setzen.
9. **Tool-Ergebnisse als JSON-Dump** -- Rohe API-Responses ohne Formatierung anzeigen. Immer menschenlesbar aufbereiten.

## Checkliste

- [ ] Jede Komponente hat ein typisiertes Props-Interface (TypeScript)
- [ ] Compound Components fuer komplexe UI-Elemente (Card, Dialog, Tabs)
- [ ] Variants mit cva oder aehnlichem System, nicht bedingte Klassen
- [ ] Chat-Messages differenzieren nach Rolle (User, Assistant, System, Tool)
- [ ] Streaming-Rendering fuer Agent-Antworten implementiert
- [ ] Tool-Aufrufe haben visuelles Feedback (Loading, Success, Error)
- [ ] Tool-Ergebnisse sind formatiert, nicht rohe JSON-Ausgabe
- [ ] Design Tokens in drei Stufen: Global, Semantisch, Komponenten
- [ ] Theme-Switch ueber CSS Custom Properties, nicht JS-Runtime
- [ ] Formulare nutzen Zod-Schemas fuer Validierung
- [ ] Server Components als Standard, Client Components nur bei Bedarf
- [ ] Container Queries fuer komponentenbasierte Responsiveness
- [ ] Error Boundaries um kritische UI-Bereiche
- [ ] Mobile Touch-Targets mindestens 44x44px
- [ ] Keyboard-Navigation fuer alle interaktiven Elemente
- [ ] ARIA-Rollen und -Labels fuer Screen Reader

## Querverweise

- `16-design-trends.md` -- Trends, die Komponentendesign beeinflussen (Motion, Dark Mode)
- `17-ui-patterns.md` -- UI-Patterns, die als Komponenten implementiert werden
- `18-visual-direction.md` -- Visuelle Tokens (Farben, Typo, Spacing) fuer das Token-System
- `06-accessibility.md` -- Barrierefreiheits-Anforderungen (falls vorhanden)

## Quellen

- **21st.dev Agent SDK** (21st.dev/agents/docs) -- Vollstaendige Dokumentation analysiert: Quickstart, Core Concepts (Agent, Tool, Skill, Sandbox, Thread, Relay), Agents-Konfiguration, Tools und MCPs, System Prompts, Skills, Chat API (SSE Streaming), Backend Integration, Messages & History, Deploy (CLI), Sandboxes & Infrastructure, API Keys, Logs. 39 Dokumentationsseiten.
- **21st.dev Templates** -- 11 analysierte Templates: Next.js Starter (Chat UI mit DuckDuckGo-Tool), Note Taker (Convex-Integration, Three-Panel), Lead Research Agent (Slack-Integration), Slack Monitor, BrowserUse Agent, Form Autocomplete (React Hook Form + Zod), Docs Assistant (llms.txt), Support Agent (Resend), Python Starter, Go Starter, Nia Chat (GitHub-Analyse).
- **Godly Featured Products** (godly.website) -- UI-Architektur von: Amie (Kalender), Reflect (Notizen), Status (Monitoring), Notion (Docs), Linear (Project Management), Vercel (Deploy). Style-Tags: Clean, Dark, Minimal, Motion.
- **Dribbble** (dribbble.com) -- Dashboard-Designs: Education Product Filko, Email Marketing Platform, Restaurant Management. Komponentenmuster fuer Dashboards und SaaS.
- **Behance** (behance.net) -- UX/UI-Projekte: lifeOS AI Agents App (Agent-UI-Referenz), SmileCare Web Platform (Medical Dashboard), Lifestyle App, Charging Stations App. Komponentenstruktur und Layout-Patterns.
