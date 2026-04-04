# Barrierefreiheit -- Patterns (Referenz)

## Skip-Navigation

**Wann**: Jede mehrseitige Website.

**HTML**:
```html
<body>
  <a href="#main-content" class="skip-link">Zum Inhalt springen</a>
  <header>...</header>
  <nav>...</nav>
  <main id="main-content">...</main>
</body>
```

**CSS**:
```css
.skip-link {
  position: absolute;
  top: -100%;
  left: 0;
  padding: 0.75rem 1.5rem;
  background: var(--color-primary);
  color: white;
  z-index: 1000;
}
.skip-link:focus {
  top: 0;
}
```

## Accessible Modal

**Wann**: Dialoge, Bestaetigungen, Formulare im Overlay.

**HTML**:
```html
<div role="dialog" aria-modal="true" aria-labelledby="modal-title">
  <h2 id="modal-title">Bestaetigung</h2>
  <p>Moechtest du diesen Eintrag loeschen?</p>
  <button>Loeschen</button>
  <button>Abbrechen</button>
</div>
```

**Regeln**:
- Fokus-Trap: Tab bleibt innerhalb des Modals
- Escape schliesst das Modal
- Fokus kehrt nach Schliessen zum ausloesenden Element zurueck
- Hintergrund erhaelt `aria-hidden="true"` waehrend Modal offen
- Erster fokussierbarer Button oder das Modal selbst erhaelt initialen Fokus

## Error Summary

**Wann**: Formularvalidierung.

**HTML**:
```html
<div role="alert" aria-labelledby="error-heading">
  <h2 id="error-heading">3 Fehler gefunden</h2>
  <ul>
    <li><a href="#email">E-Mail-Adresse ist ungueltig</a></li>
    <li><a href="#password">Passwort muss mindestens 8 Zeichen haben</a></li>
    <li><a href="#terms">Nutzungsbedingungen muessen akzeptiert werden</a></li>
  </ul>
</div>

<!-- Inline-Fehler am Feld -->
<div class="field">
  <label for="email">E-Mail</label>
  <input id="email" type="email" aria-describedby="email-error" aria-invalid="true">
  <span id="email-error" class="error">E-Mail-Adresse ist ungueltig</span>
</div>
```

## Accessible Accordion

**Wann**: FAQ-Bereiche, lange Inhaltslisten.

**HTML**:
```html
<div class="accordion">
  <h3>
    <button aria-expanded="false" aria-controls="panel-1" id="trigger-1">
      Wie kann ich mein Passwort zuruecksetzen?
    </button>
  </h3>
  <div id="panel-1" role="region" aria-labelledby="trigger-1" hidden>
    <p>Klicke auf "Passwort vergessen" auf der Login-Seite...</p>
  </div>
</div>
```

**Tastaturinteraktion**:
- Enter/Space: Panel oeffnen/schliessen
- Pfeiltasten: Navigation zwischen Accordion-Triggern
- Home/End: Zum ersten/letzten Trigger springen

## Responsive Tables

**Wann**: Tabellarische Daten auf Mobile.

**Variante 1 -- Horizontales Scrollen**:
```html
<div style="overflow-x: auto;" role="region" aria-label="Preisliste" tabindex="0">
  <table>...</table>
</div>
```

**Variante 2 -- Karten-Layout auf Mobile**:
```css
@media (max-width: 768px) {
  table, thead, tbody, tr, td { display: block; }
  thead { position: absolute; clip: rect(0 0 0 0); }
  td::before {
    content: attr(data-label);
    font-weight: 600;
    display: block;
  }
}
```

## Accessible Icon-Button

```html
<button aria-label="Menue oeffnen">
  <svg aria-hidden="true" ...><!-- Hamburger Icon --></svg>
</button>
```

Regeln:
- `aria-label` beschreibt die Aktion, nicht das Icon
- SVG erhaelt `aria-hidden="true"` (redundant zum Label)
- Mindestgroesse 44x44px Touch-Target

## prefers-reduced-motion

```css
/* Standard: mit Animationen */
.element {
  transition: transform 0.3s ease, opacity 0.3s ease;
}

/* Nutzer bevorzugt weniger Bewegung */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
    scroll-behavior: auto !important;
  }
}
```

## Fokus-Anzeige

```css
/* Sichtbare Fokus-Anzeige fuer alle interaktiven Elemente */
:focus-visible {
  outline: 3px solid var(--color-primary);
  outline-offset: 2px;
  border-radius: 2px;
}

/* Fokus nur bei Tastaturnavigation anzeigen */
:focus:not(:focus-visible) {
  outline: none;
}
```

Regeln:
- Mindestkontrast der Outline: 3:1 gegen den Hintergrund
- `outline-offset` fuer visuellen Abstand zum Element
- `:focus-visible` statt `:focus` fuer tastaturspezifische Anzeige

## BFSG/WCAG Compliance Checkliste (Kurzreferenz)

| Kriterium | Level | Pruefmethode |
|-----------|-------|-------------|
| Textalternativen | A | Alt-Text-Audit |
| Kontrast 4.5:1 | AA | Contrast Checker |
| Kontrast 3:1 (gross) | AA | Contrast Checker |
| Tastaturzugang | A | Tab-Through-Test |
| Fokus sichtbar | AA | Visuell pruefen |
| Heading-Hierarchie | A | DOM-Inspektion |
| Labels vorhanden | A | Form-Audit |
| Zoom 200% | AA | Browser-Zoom testen |
| prefers-reduced-motion | AAA | CSS-Audit |
| ARIA korrekt | A | Screenreader-Test |
