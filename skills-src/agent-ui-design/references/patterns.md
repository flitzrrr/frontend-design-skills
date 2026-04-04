# Agent-UI-Design: Pattern-Referenz

> Detaillierte Agent-UI-Patterns basierend auf 21st.dev SDK und Templates.

## Streaming Chat Message

**Wann:** Jede KI-gesteuerte Chat-Anwendung.
**Was:** Nachricht wird zeichenweise gerendert waehrend SSE-Stream. Blinkender Cursor am Ende. Markdown-Rendering fuer formatierte Antworten. Code-Bloecke mit Syntax-Highlighting.
**Referenz:** 21st.dev AI SDK mit `useChat` Hook.
**Design-Details:**
- Text erscheint wortweise (nicht zeichenweise -- wirkt natuerlicher)
- Cursor: `|` blinkend, 1s Interval
- Markdown-Elemente rendern sobald vollstaendig (z.B. `**fett**` wird fett sobald schliessende `**` eintreffen)
- Code-Bloecke: Syntax-Highlighting erst nach schliessendem ` ``` `

## Tool-Execution-Card

**Wann:** Agent fuehrt eine Aktion aus (Datei lesen, API aufrufen, Berechnung).
**Was:** Eingebettete Karte im Chat-Stream:
- **Header**: Tool-Name als Badge + Status-Indikator (Spinner/Haekchen/Fehler)
- **Body**: Collapsible Input-Parameter (JSON) + formatiertes Ergebnis
- **Footer**: Ausfuehrungsdauer + optional Retry-Button bei Fehler
**Design-Details:**
- Karte hat dezenten Border und leicht abweichende Hintergrundfarbe
- Tool-Name in Monospace-Schrift
- Status-Badge mit Farbkodierung: Blau (Running), Gruen (Success), Rot (Error)
- Ergebnis-Formatierung haengt vom Tool-Typ ab:
  - Text-Tools: Markdown-gerendert
  - Daten-Tools: Tabelle
  - Code-Tools: Syntax-Highlighted Code-Block
  - Bild-Tools: Inline-Preview

## Three-Panel Layout

**Wann:** Agent-Dashboards, Chat-Anwendungen mit Kontext.
**Was:** Drei Spalten: Navigation/Threads (240px) | Chat (flex) | Kontext/Preview (320px).
**Referenz:** 21st.dev Note Taker, Next.js Starter.
**Design-Details:**
- CSS Grid: `grid-template-columns: auto 1fr auto`
- Linke Sidebar: Thread-Liste mit Suchfeld
- Mittlere Spalte: Chat mit sticky Eingabefeld unten
- Rechte Sidebar: Kontext-Panel mit Tabs (Preview, Files, Settings)
- Beide Sidebars collapsible mit Transition
- Responsive:
  - Desktop (1024px+): Alle drei Panels
  - Tablet (768-1023px): Chat + eine Sidebar
  - Mobil (<768px): Nur Chat, Sidebars als Drawer/Bottom Sheet

## Form-Agent Hybrid

**Wann:** Formular-Assistenten, Daten-Eingabe mit KI-Unterstuetzung.
**Was:** Split-Screen: Formular links, Chat rechts. Agent kann Formularfelder via Tool-Call befuellen.
**Referenz:** 21st.dev Form Autocomplete Template.
**Design-Details:**
- 60/40 Split (Formular bekommt mehr Platz)
- Agent-befuellte Felder: kurzer Highlight-Effekt (blaue Umrandung, 500ms Fade)
- Nutzer-Aenderungen ueberschreiben Agent-Werte sofort
- Chat zeigt: "Ich habe [Feld] mit [Wert] ausgefuellt" als System-Message
- Zod-Schema als Single Source of Truth

## Real-Time Status Dashboard

**Wann:** Monitoring-Agents, DevOps-Tools, Slack-Bots.
**Was:** Dashboard mit Live-Updates via WebSocket/SSE.
**Referenz:** 21st.dev Slack Monitor Template.
**Design-Details:**
- Status-Kacheln: Gruen (OK), Gelb (Warning), Rot (Critical)
- Transition bei Farbwechsel (300ms ease)
- Log-Stream: Scrollbare Liste mit Auto-Scroll
- Pause-Button: Haelt Auto-Scroll an bei manuellem Scrollen
- Timestamp fuer jeden Log-Eintrag
- Filter: Nach Severity (Info, Warning, Error)

## Quellen

- **21st.dev Agent SDK** -- Vollstaendige Dokumentation (39 Seiten)
- **21st.dev Templates** -- 11 Templates analysiert
- **Behance** -- lifeOS AI Agents App als Agent-UI-Referenz
- **Dribbble** -- Dashboard-Designs fuer Monitoring-UIs
