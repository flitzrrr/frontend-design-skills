# UX Design -- Patterns (Referenz)

## Progressive Disclosure

**Wann**: Komplexe Inhalte, lange Formulare, umfangreiche Einstellungen.

**Umsetzung**:
- Zeige nur das Wesentliche auf der ersten Ebene
- Biete "Mehr erfahren"-Optionen fuer Details
- Mehrstufige Formulare statt einem langen Formular
- Akkordeons fuer optionale Zusatzinformationen

**Vorteil**: Reduziert kognitive Ueberlastung und senkt die Einstiegshuerde.

**Beispiel**: Checkout in 3 Schritten (Adresse > Versand > Zahlung) statt einem langen Formular.

## Onboarding-Flow

**Wann**: Neue Nutzer, komplexe Anwendungen, SaaS-Produkte.

**Umsetzung**:
- Maximal 3-5 Schritte
- Fortschrittsanzeige sichtbar
- Jeder Schritt hat eine klare Aktion
- Ueberspringen-Option anbieten
- Nach Abschluss: direkter Zugang zum Kernwert des Produkts

**Regeln**:
- Kein Onboarding ohne Fortschrittsanzeige
- Nie mehr als eine Entscheidung pro Schritt
- "Spaeter einrichten"-Option fuer optionale Schritte

## Suchzentriertes Design

**Wann**: Content-lastige Websites, E-Commerce, Wissensdatenbanken.

**Umsetzung**:
- Prominente Suchleiste (kein verstecktes Lupen-Icon)
- Autocomplete mit Sofortergebnissen
- Filteroptionen nach Kategorien
- Null-Ergebnis-Seite mit alternativen Vorschlaegen

**Regeln**:
- Suchfeld mindestens 30 Zeichen breit
- Ergebnisse nach Relevanz sortiert
- Tippfehler-Toleranz implementieren
- Letzte Suchen merken und vorschlagen

## Feedback-Loop

**Wann**: Jede Nutzerinteraktion.

**Umsetzung**:
- Visuelles Feedback: Hover-State, Active-State, Animationen
- System-Feedback: Ladeanzeige, Fortschrittsbalken
- Ergebnis-Feedback: Erfolgsmeldung, Bestaetigung
- Taktiles Feedback auf Mobile: Vibration bei kritischen Aktionen

**Zeitrahmen**:
- 0-100ms: Sofort (Hover, Tap-Feedback)
- 100-400ms: Uebergang/Animation
- 400ms+: Ladeindikator erforderlich (Doherty-Schwelle)

## Empty States

**Wann**: Leere Listen, neue Accounts, keine Suchergebnisse.

**Umsetzung**:
- Niemals leere Flaechen zeigen
- Immer: Erklaerung + Handlungsaufforderung
- Beispiel: "Du hast noch keine Projekte. Erstelle dein erstes Projekt."
- Passendes Illustration/Icon hinzufuegen

**Varianten**:
- Erster Besuch: Willkommen + Einstiegshandlung
- Leere Suche: Alternative Vorschlaege + breitere Suche
- Geloeschte Inhalte: Bestaetigung + Undo-Option

## Das 5-Ebenen-Modell (Garrett)

1. **Strategie**: Nutzerziele + Geschaeftsziele definieren
2. **Umfang**: Funktionen und Inhalte nach Nutzerbedarf priorisieren
3. **Struktur**: Informationsarchitektur und Interaktionsdesign
4. **Raster**: Wireframes, Layouts, Interface-Design
5. **Oberflaeche**: Visual Design, Farben, Typografie

Regel: Immer von unten nach oben arbeiten. Nie die Oberflaeche gestalten, bevor Strategie und Struktur stehen.

## UX-Gesetze -- Kurzreferenz

| Gesetz | Kernaussage | Anwendung |
|--------|------------|-----------|
| Fitts' Law | Groesse + Naehe = schnellere Interaktion | Touch-Targets min. 44x44px |
| Hick's Law | Mehr Optionen = langsamere Entscheidung | Max. 7 Optionen pro Gruppe |
| Miller's Law | 7 +/- 2 Informationseinheiten | Chunking, Navigationsgruppen |
| Jakob's Law | Nutzer erwarten bekannte Muster | Konventionen einhalten |
| Doherty-Schwelle | < 400ms fuehlt sich sofortig an | Ladeindikator ab 400ms |
| Postel-Gesetz | Grosszuegig akzeptieren, streng ausgeben | Flexible Input-Validierung |
