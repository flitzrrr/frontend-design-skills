# Component-Patterns: Pattern-Referenz

> Detaillierte Komponentenmuster fuer moderne Webapplikationen.

## Three-Panel Layout

**Wann:** Agent-Dashboards, Chat-Anwendungen mit Kontext.
**Was:** Drei Spalten: Navigation/Threads (240px) | Chat (flex) | Kontext/Preview (320px). Mittlere Spalte flexibel, Seitenpanels collapsible.
**Referenz:** 21st.dev Note Taker, Next.js Starter.
**Umsetzung:**
- CSS Grid mit `grid-template-columns: auto 1fr auto`
- Sidebar-Toggle mit Transition (width 0 <-> 240px)
- Auf Mobil: Hauptinhalt fullscreen, Panels als Drawer

## Progressive Disclosure Card

**Wann:** Komplexe Datensaetze, API-Responses, Debug-Informationen.
**Was:** Kompakte Zusammenfassung als Standard. Klick/Toggle zeigt Details. Dreistufig: Summary > Details > Raw Data.
**Umsetzung:**
- Collapsible Sections mit `<details>`/`<summary>` oder Radix Accordion
- Erste Stufe: 2-3 Zeilen Zusammenfassung
- Zweite Stufe: Formatierte Daten in Tabelle oder Liste
- Dritte Stufe: Raw JSON/Code in Monospace

## Form-Agent Hybrid

**Wann:** Formular-Assistenten, Daten-Eingabe mit KI-Unterstuetzung.
**Was:** Split-Screen: Formular links, Chat rechts. Agent kann Formularfelder via Tool-Call befuellen. Nutzer kann manuell ueberschreiben.
**Referenz:** 21st.dev Form Autocomplete Template (React Hook Form + Zod + discriminated union Schemas).
**Umsetzung:**
- Zwei-Spalten-Layout mit unabhaengigem Scroll
- Zod-Schema als Single Source of Truth fuer Validierung
- Agent-Befuellung markiert Felder visuell (z.B. blaue Umrandung)
- Nutzer-Aenderungen ueberschreiben Agent-Werte ohne Warnung

## Real-Time Status Dashboard

**Wann:** Monitoring-Agents, DevOps-Tools.
**Was:** Dashboard mit Live-Updates via WebSocket/SSE. Farbkodierte Status-Kacheln (gruen/gelb/rot). Log-Stream als scrollbare Liste.
**Referenz:** 21st.dev Slack Monitor Template.
**Umsetzung:**
- SSE-Verbindung fuer Live-Updates
- Status-Kacheln mit Transition bei Farbwechsel
- Auto-Scroll im Log-Stream mit "Pause"-Option bei manuellem Scroll

## Skill-Configuration Panel

**Wann:** Agent-Setup, System-Prompt-Konfiguration.
**Was:** Sidebar oder Modal mit:
- Textfeld fuer System Prompt (max 4.000 Zeichen)
- Skill-Bibliothek mit Zuweisungs-UI
- Umgebungsvariablen-Editor (Key-Value-Paare)
- Deploy-Button mit Status-Feedback
**Referenz:** 21st.dev Agent SDK Dokumentation.

## Quellen

- **21st.dev Agent SDK** -- Quickstart, Core Concepts, Templates
- **21st.dev Templates** -- Next.js Starter, Note Taker, Form Autocomplete, Slack Monitor
- **Godly Featured Products** -- Amie, Reflect, Notion, Linear, Vercel
