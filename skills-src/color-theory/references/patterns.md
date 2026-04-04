# Farbtheorie -- Patterns (Referenz)

## 60-30-10-Regel

**Wann**: Jedes Farbschema anwenden.

**Aufteilung**:
- **60% dominante Farbe**: Hintergrund, grosse Flaechen (meist Weiss/Hellgrau oder im Dark Mode Dunkelgrau)
- **30% sekundaere Farbe**: Karten, Sektionen, Navigation, Seitenbereiche
- **10% Akzentfarbe**: CTAs, Highlights, interaktive Elemente, Links

**Vorteil**: Erzeugt visuelles Gleichgewicht und klare Hierarchie ohne explizite Regeln.

## Monochromatisches Schema

**Wann**: Minimalistische Designs, Corporate Websites, Content-fokussierte Seiten.

**Umsetzung**:
- Eine Grundfarbe in 5-7 Helligkeitsstufen
- Beispiel Blau: #EFF6FF, #BFDBFE, #60A5FA, #3B82F6, #2563EB, #1E40AF, #1E3A8A
- Akzent: eine einzige Kontrastfarbe nur fuer CTAs und Highlights
- Neutrale Toene (Grau-Skala) fuer Text und Strukturelemente

**Vorteil**: Visuell beruhigend, fokussiert auf Inhalt, schwer falsch umzusetzen.

## Komplementaerkontrast

**Wann**: Energetische, auffaellige Designs. E-Commerce, Aktionsseiten.

**Umsetzung**:
- Zwei gegenueberliegende Farben im Farbkreis (z.B. Blau + Orange)
- WICHTIG: Nie gleichwertig einsetzen -- 60-30-10 beachten
- Die dominante Farbe beruhigt, die Akzentfarbe aktiviert
- Fuer grosse Flaechen: gedaempfte Variante der Komplementaerfarbe

## Analoges Schema

**Wann**: Harmonische, natuerliche Farbwelten. Wellness, Natur, Lifestyle.

**Umsetzung**:
- 2-3 benachbarte Farben im Farbkreis (z.B. Blaugruen + Blau + Blauviolett)
- Weniger Kontrast als Komplementaer -- dafuer harmonischer
- Akzent von ausserhalb des analogen Bereichs waehlen

## Triadisches Schema

**Wann**: Vielseitige, dynamische Designs. Kinder, Kreativ, Bildung.

**Umsetzung**:
- 3 gleichmaessig im Farbkreis verteilte Farben (120 Grad Abstand)
- Eine Farbe dominiert, die anderen zwei als Akzente
- Saettigung aller drei Farben aufeinander abstimmen

## Semantische Farbcodierung

**Wann**: Dashboards, Formulare, Systeme mit Statusanzeigen.

**Zuordnungen** (kulturuebergreifend etabliert, NICHT umdeutbar):

| Bedeutung | Farbe | HEX-Beispiel | Verwendung |
|-----------|-------|--------------|------------|
| Erfolg | Gruen | #22C55E | Bestaetigung, Abschluss, positiver Status |
| Fehler | Rot | #EF4444 | Fehlermeldung, ungueltige Eingabe, Loeschen |
| Warnung | Orange | #F59E0B | Hinweis, Aenderungsbedarf, Attention |
| Information | Blau | #3B82F6 | Hinweis, Tipp, neutrale Mitteilung |

**Regeln**:
- Immer ein zweites Signal neben Farbe (Icon, Text)
- Semantische Farben NICHT als dekorative Farben missbrauchen
- Bei Farbfehlsichtigkeit muessen die Signale trotzdem erkennbar sein

## Design Tokens -- Zwei-Ebenen-System

### Primitive Tokens (Rohwerte)
```css
:root {
  --blue-50: #EFF6FF;
  --blue-500: #3B82F6;
  --blue-900: #1E3A8A;
  --red-500: #EF4444;
  --green-500: #22C55E;
  --gray-50: #F9FAFB;
  --gray-100: #F3F4F6;
  --gray-900: #111827;
}
```

### Semantische Tokens (Bedeutung)
```css
:root {
  --color-primary: var(--blue-500);
  --color-primary-light: var(--blue-50);
  --color-error: var(--red-500);
  --color-success: var(--green-500);
  --color-bg-page: var(--gray-50);
  --color-bg-surface: white;
  --color-text-primary: var(--gray-900);
  --color-text-secondary: var(--gray-500);
}
```

### Dark Mode Tokens
```css
[data-theme="dark"] {
  --color-bg-page: #121212;
  --color-bg-surface: #1E1E1E;
  --color-text-primary: #E0E0E0;
  --color-text-secondary: #A0A0A0;
  --color-primary: var(--blue-400); /* gedaempfter */
}
```

Regel: In Komponenten-CSS AUSSCHLIESSLICH semantische Tokens verwenden. Niemals primitive Werte direkt referenzieren.

## Dark Mode -- Eigenstaendiges Schema

**Regeln**:
- Hintergrund: #121212 bis #1E1E1E (NICHT reines Schwarz #000)
- Text: #E0E0E0 (NICHT reines Weiss #FFF)
- Primaerfarben: Saettigung reduzieren, Helligkeit anpassen
- Elevation durch hellere Graustufen statt Schatten darstellen
- Gesaettigte Farben auf dunklem Hintergrund wirken "gluehend" -- abschwaechen
- Kontraste separat pruefen (andere Verhaeltnisse als im Light Mode)
