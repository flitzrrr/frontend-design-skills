# Agent-UI-Design: Implementierungs-Referenz

> Erweiterte Regeln und technische Details fuer Agent-UI-Komponenten.

## Chat-Architektur nach 21st.dev

### Thread-Sidebar (links, 240px)
- Scrollbare Liste vergangener Konversationen
- Suchfeld mit Fuzzy-Matching oben
- "Neue Konversation"-Button prominent
- Aktiver Thread visuell hervorgehoben
- Truncated Preview (erste Zeile der letzten Nachricht)
- Auf Mobil: Drawer von links, nicht permanent sichtbar

### Chat-Panel (mitte, flex)
- Nachrichten-Stream mit automatischem Scroll-to-Bottom
- Eingabefeld am unteren Rand, sticky
- Eingabefeld: Textarea mit Auto-Resize, Enter sendet, Shift+Enter Zeilenumbruch
- Optional: Attachment-Button, Slash-Commands, @-Mentions
- Waehrend Streaming: Stop-Button neben Eingabefeld

### Kontext-Panel (rechts, 320px)
- Zeigt erweiterte Tool-Ergebnisse, Previews, Dateien
- Collapsible (Toggle-Button am Rand)
- Tab-Interface fuer verschiedene Kontexttypen (Preview, Files, Settings)
- Auf Mobil: Bottom Sheet oder separater Screen

## Message-Typen im Detail

### User Message
```
[rechtsbuendig, Akzentfarbe als Hintergrund]
┌─────────────────────────┐
│ Nachrichtentext         │
│ 14:32                   │
└─────────────────────────┘
```
- Max-Breite: 70% des Chat-Panels
- Akzentfarbe als Hintergrund, weisser Text
- Timestamp dezent unter dem Text

### Assistant Message
```
[linksbuendig, neutrale Hintergrundfarbe]
┌─────────────────────────────────────┐
│ 🤖 Agent Name                       │
│ Markdown-formatierter Inhalt        │
│ mit **fett**, Listen, Code-Bloecke  │
│ 14:33                               │
└─────────────────────────────────────┘
```
- Max-Breite: 85% des Chat-Panels (breiter als User, da laengere Antworten)
- Neutraler Hintergrund (Surface-Farbe)
- Markdown-Rendering mit Syntax-Highlighting

### Tool Call
```
[linksbuendig, eingebettete Karte]
┌─────────────────────────────────────┐
│ 🔧 search_web          ⏳ Laeuft... │
│ ─────────────────────────────────── │
│ ▸ Parameter anzeigen                │
│ ─────────────────────────────────── │
│ Ergebnis:                           │
│ [Formatierte Ausgabe]               │
│                          0.8s  🔄   │
└─────────────────────────────────────┘
```

## Streaming-Rendering Technik

### SSE-Stream mit AI SDK
Der 21st.dev Agent SDK nutzt Server-Sent Events (SSE) mit dem AI SDK `useChat` Hook:
- Verbindung oeffnen bei User-Message-Submit
- Text-Chunks werden wort- oder zeichenweise empfangen
- Markdown wird inkrementell gerendert
- Bei Stream-Ende: finale Formatierung und Aktions-Buttons

### Cursor-Indikator
- Blinkender Block-Cursor am Ende des gestreamten Texts
- CSS: `animation: blink 1s step-end infinite`
- Verschwindet nach Stream-Ende
- Signalisiert: "Hier kommt noch mehr Text"

### Scroll-Verhalten waehrend Streaming
- Auto-Scroll wenn Nutzer am Ende ist
- Scroll-Stop wenn Nutzer manuell hochscrollt
- "Zum Ende springen"-Button wenn nicht am Ende
- Smooth-Scroll fuer neue Nachrichten

## Tool-Status-Visualisierung

### Status-Maschine
```
Pending → Running → Success
                  → Error → Retry → Running → ...
```

### Visuelle Zuordnung
| Status | Icon | Farbe | Animation |
|---|---|---|---|
| Pending | Uhr | Grau | Keine |
| Running | Spinner | Blau/Akzent | Rotation |
| Success | Haekchen | Gruen | Einblenden |
| Error | Ausrufezeichen | Rot | Shake |

### Collapsible Parameter
- Standard: eingeklappt (nur Tool-Name und Status sichtbar)
- Klick auf "Parameter anzeigen": JSON-formatierte Eingabedaten
- Klick auf "Ergebnis anzeigen": Formatierte Ausgabe
- Dreistufig: Zusammenfassung > Formatiert > Raw JSON

## Sandbox-Zustaende

Nach dem 21st.dev Modell durchlaufen Sandboxes diese Zustaende:

### Erstellt
- Grauer Badge mit "Bereit"
- File-Tree ist leer oder zeigt initiale Struktur

### Aktiv
- Gruener Status-Punkt
- File-Tree ist interaktiv, Dateien koennen geoeffnet werden

### Ausfuehrend
- Pulsierender blauer Indikator
- Terminal-Output wird gestreamt
- Fortschrittsbalken wenn moeglich

### Beendet
- Statischer Badge mit Ergebnis-Zusammenfassung
- Exit-Code sichtbar (0 = gruen, != 0 = rot)
- Output und Artefakte verfuegbar

## Quellen

- **21st.dev Agent SDK** -- 39 Dokumentationsseiten: Quickstart, Core Concepts (Agent, Tool, Skill, Sandbox, Thread, Relay), Chat API (SSE Streaming), Messages & History, Sandboxes & Infrastructure
- **21st.dev Templates** -- Next.js Starter (Chat UI + DuckDuckGo), Note Taker (Three-Panel), Form Autocomplete (React Hook Form + Zod), Slack Monitor (Real-Time), Docs Assistant, BrowserUse Agent
- **Behance** -- lifeOS AI Agents App UX/UI als Agent-UI-Referenz
- **Godly** -- Amie, Reflect, Linear als Produktivitaets-App-Referenz
