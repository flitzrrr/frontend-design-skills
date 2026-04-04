---
name: agent-ui-design
description: Design patterns for chat interfaces, agent UX, streaming UI, and tool visualization. Covers chat architecture, message types, streaming rendering, tool execution cards, and sandbox UI derived from 21st.dev Agents SDK documentation and templates.
---

# Agent-UI-Design

> Designmuster fuer Chat-Interfaces, Agent-UX, Streaming-UI und Tool-Visualisierung. Basierend auf 21st.dev Agents SDK und preisgekroenten Agent-Produkten.

## Anwendungsbereich

Verwende diesen Skill wenn:
- Du ein Chat-Interface fuer eine KI-Anwendung gestaltest
- Du Agent-Tool-Aufrufe visuell darstellen musst
- Du Streaming-Rendering fuer Echtzeit-Textausgabe implementierst
- Du Sandbox-Zustaende und Ausfuehrungsumgebungen visualisierst
- Du ein Three-Panel-Layout fuer Agent-Dashboards entwirfst

## Prinzipien

### 1. Agent-Ready Design
Komponenten muessen Streaming-Inhalte, Tool-Aufrufe und asynchrone Zustandswechsel nativ unterstuetzen. Chat-UIs sind Kern-Pattern, nicht Zusatz.

### 2. Transparenz ueber Magie
Der Nutzer muss jederzeit wissen, was das System tut. Kein stilles Arbeiten im Hintergrund -- jeder Agent-Schritt ist sichtbar.

### 3. Progressive Komplexitaet
Standard-Ansicht zeigt das Wesentliche. Details (Tool-Parameter, Raw-Daten, Logs) sind auf Nachfrage verfuegbar.

### 4. Streaming als Erlebnis
Echtzeit-Textausgabe ist kein technisches Detail, sondern bewusst gestaltetes UX-Element. Die Geschwindigkeit, mit der Text erscheint, beeinflusst die wahrgenommene Intelligenz.

### 5. Fehler als Designfall
Tool-Fehler, Timeouts und unerwartete Ergebnisse sind normale Zustaende, nicht Ausnahmen. Sie brauchen eigenes visuelles Design.

## Regeln

### Chat-Architektur
- **DO**: Dreispaltige Chat-Architektur nach 21st.dev-Muster:
  - **Thread-Sidebar** (links): Liste vergangener Konversationen, scrollbar, mit Suche.
  - **Chat-Panel** (mitte): Nachrichten-Stream mit Eingabefeld. Hauptinteraktion.
  - **Kontext-Panel** (rechts): Optional, fuer Ergebnisse, Previews, Formulare.
- **DO**: Message-History lazy laden. Nur letzte N Nachrichten initial, aeltere bei Scroll-up.
- **DON'T**: Gesamte Nachrichtenhistorie im Client-State. Server-seitige Persistenz nutzen.
- **DON'T**: Chat-Panel ohne sichtbares Eingabefeld. Es muss immer klar sein, wo man tippt.

### Message-Typen
- **DO**: Nachrichten nach Rolle differenzieren:
  - **User Message**: Rechtsbuendig, Akzentfarbe, kompaktes Layout.
  - **Assistant Message**: Linksbuendig, neutral, erweiterbar fuer Tool-Ergebnisse.
  - **System Message**: Zentriert, dezent, informativ.
  - **Tool Call**: Visuell abgesetzt mit Status-Indikator.
- **DO**: Markdown-Rendering in Assistant-Messages (Ueberschriften, Listen, Code-Bloecke).
- **DO**: Code-Bloecke mit Syntax-Highlighting und Copy-Button.
- **DON'T**: Alle Nachrichten-Typen gleich stylen. Visuelle Differenzierung ist Orientierung.

### Streaming-Rendering
- **DO**: Text zeichen- oder wortweise einblenden mit Cursor-Indikator.
- **DO**: AI SDK `useChat` Hook oder SSE-Streaming fuer Echtzeit-Rendering.
- **DO**: Waehrend Streaming: Scroll-to-Bottom automatisch, Stop-Button sichtbar.
- **DON'T**: Blockierendes Rendering waehrend Generierung. Der Nutzer muss jederzeit scrollen koennen.
- **DON'T**: Streaming ohne visuellen Cursor. Der Nutzer muss sehen, dass Text noch kommt.

### Tool-Visualisierung
- **DO**: Tool-Aufrufe im Chat-Verlauf darstellen:
  - **Tool-Name**: Als Label/Badge vor dem Ergebnis.
  - **Input-Parameter**: Collapsible, fuer Power-User einsehbar.
  - **Ergebnis**: Formatiert je nach Typ (Text, Tabelle, Code, Bild).
  - **Status**: Loading-Spinner > Erfolg-Haekchen > Fehler-Icon.
- **DO**: Tool-Ergebnisse als eingebettete Karten im Nachrichtenstrom.
- **DO**: Fehler-Zustaende explizit: Was ging schief, was kann der Nutzer tun.
- **DON'T**: Tool-Aufrufe ohne visuelles Feedback. Kein stilles Arbeiten.
- **DON'T**: Rohe JSON-Ausgabe. Immer menschenlesbar formatieren.

### Sandbox-UI
- **DO**: Sandbox-Zustand visuell kommunizieren:
  - **Erstellt**: Indikator, dass Umgebung bereit ist.
  - **Aktiv**: Gruener Status-Punkt.
  - **Ausfuehrend**: Animierter Zustand mit Fortschrittsindikation.
  - **Beendet**: Finaler Zustand mit Ergebnis-Zusammenfassung.
- **DO**: File-Trees als interaktive Baumstruktur mit Datei-Vorschau.
- **DON'T**: Sandbox-Details in der Standard-Ansicht. Progressive Disclosure.

Erweiterte Regeln und Beispiele: siehe `references/implementation.md`

## Patterns

| Pattern | Einsatz | Kern-Idee |
|---|---|---|
| Streaming Chat Message | Jede KI-Chat-App | SSE-Stream, Cursor, Markdown-Rendering |
| Tool-Execution-Card | Agent fuehrt Aktion aus | Badge + Collapsible Params + Status |
| Three-Panel Layout | Agent-Dashboards | Threads + Chat + Kontext |
| Form-Agent Hybrid | Formular-Assistenten | Formular + Chat, Agent befuellt Felder |
| Real-Time Status Dashboard | Monitoring-Agents | Live-Updates, farbkodierte Kacheln |

Detaillierte Patterns: siehe `references/patterns.md`

## Anti-Patterns

1. **Chatbot ohne Kontext-Panel** -- Ergebnisse nur inline im Chat. Komplexe Outputs brauchen eigenen Raum.
2. **Tool-Ergebnisse als JSON-Dump** -- Rohe API-Responses. Immer menschenlesbar aufbereiten.
3. **Unsichtbare Agent-Arbeit** -- Keine Rueckmeldung waehrend Tool-Ausfuehrung. Der Nutzer denkt, das System haengt.
4. **Einzel-Message-Design** -- Alle Nachrichten gleich. Rollen-Differenzierung ist Pflicht.
5. **Endlos-Streaming ohne Stop** -- Kein Abbruch-Button waehrend Generierung.
6. **Modale Tool-Ergebnisse** -- Tool-Outputs als Modal statt inline. Unterbricht den Konversationsfluss.
7. **Thread-Sidebar ohne Suche** -- Bei mehr als 10 Konversationen braucht man Suche und Filter.
8. **Fehlende Retry-Option** -- Tool-Fehler ohne Moeglichkeit, erneut zu versuchen.

## Checkliste

- [ ] Chat-Messages differenzieren nach Rolle (User, Assistant, System, Tool)
- [ ] Streaming-Rendering mit sichtbarem Cursor implementiert
- [ ] Stop-Button waehrend Generierung sichtbar
- [ ] Tool-Aufrufe haben Loading/Success/Error-States
- [ ] Tool-Ergebnisse formatiert, nicht rohe JSON-Ausgabe
- [ ] Tool-Parameter als Collapsible verfuegbar
- [ ] Three-Panel-Layout: Threads + Chat + Kontext
- [ ] Message-History lazy geladen (nicht alles im Client)
- [ ] Code-Bloecke mit Syntax-Highlighting und Copy-Button
- [ ] Markdown-Rendering in Assistant-Messages
- [ ] Sandbox-Zustaende visuell kommuniziert
- [ ] Retry-Button bei Tool-Fehlern
- [ ] Mobile: Chat-Panel als Vollbild, Sidebar als Drawer
- [ ] Keyboard-Shortcuts: Enter zum Senden, Shift+Enter fuer Zeilenumbruch

## Querverweise

- `component-patterns` -- Basis-Komponentenarchitektur und Token-System
- `design-trends` -- AI-Native Interface als aktueller Trend
- `ui-patterns` -- Command Palette und allgemeine UI-Patterns
- `visual-direction` -- Farbpaletten und Typografie fuer Agent-Interfaces
- `usability` -- Usability-Grundlagen fuer Chat-Interfaces
- `accessibility` -- Screen-Reader-Kompatibilitaet fuer Chat-UIs
- `responsive-design` -- Mobile-Strategien fuer Three-Panel-Layouts
