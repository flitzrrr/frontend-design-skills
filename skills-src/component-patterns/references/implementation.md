# Component-Patterns: Implementierungs-Referenz

> Erweiterte Regeln und Konzepte fuer Komponentenarchitektur.

## Compound Component Muster

Compound Components teilen impliziten State ueber Context:

```tsx
// Anatomie einer Compound Component
<Tabs defaultValue="tab1">
  <Tabs.List>
    <Tabs.Trigger value="tab1">Tab 1</Tabs.Trigger>
    <Tabs.Trigger value="tab2">Tab 2</Tabs.Trigger>
  </Tabs.List>
  <Tabs.Content value="tab1">Inhalt 1</Tabs.Content>
  <Tabs.Content value="tab2">Inhalt 2</Tabs.Content>
</Tabs>
```

**Regeln:**
- Jede Sub-Komponente ist einzeln exportiert
- State wird ueber React Context geteilt
- Children-Reihenfolge definiert Layout
- Props auf der Wurzel-Komponente steuern globales Verhalten

## Variant-System mit cva

```tsx
import { cva } from "class-variance-authority";

const button = cva("rounded font-medium transition-colors", {
  variants: {
    intent: {
      primary: "bg-primary text-white hover:bg-primary/90",
      secondary: "bg-surface text-foreground border hover:bg-surface/80",
      ghost: "hover:bg-surface/50",
    },
    size: {
      sm: "h-8 px-3 text-sm",
      md: "h-10 px-4 text-base",
      lg: "h-12 px-6 text-lg",
    },
  },
  defaultVariants: {
    intent: "primary",
    size: "md",
  },
});
```

## Design-Token-Hierarchie

### Stufe 1: Globale Tokens (Roh-Werte)
```css
:root {
  --blue-500: #3B82F6;
  --gray-100: #F3F4F6;
  --gray-900: #111827;
  --space-4: 1rem;
  --radius-md: 0.5rem;
}
```

### Stufe 2: Semantische Tokens (Zweckgebunden)
```css
:root {
  --color-primary: var(--blue-500);
  --color-background: var(--gray-100);
  --color-foreground: var(--gray-900);
  --spacing-section: 7.5rem; /* 120px */
}

[data-theme="dark"] {
  --color-background: #0A0A0A;
  --color-foreground: #FAFAFA;
}
```

### Stufe 3: Komponenten-Tokens (Spezifisch)
```css
:root {
  --button-bg: var(--color-primary);
  --button-text: white;
  --card-padding: var(--space-4);
  --card-radius: var(--radius-md);
  --input-border: var(--color-border);
}
```

## Schema-getriebene Formulare

```tsx
import { z } from "zod";

const contactSchema = z.object({
  name: z.string().min(2, "Name muss mindestens 2 Zeichen haben"),
  email: z.string().email("Ungueltige E-Mail-Adresse"),
  message: z.string().min(10, "Nachricht zu kurz"),
});

// React Hook Form + Zod Resolver
const form = useForm({
  resolver: zodResolver(contactSchema),
});
```

**Feld-Anatomie:**
1. Label (ueber dem Feld, nicht als Placeholder)
2. Input (mit aria-describedby fuer Helper/Error)
3. Helper Text (unter dem Feld, dezent)
4. Error Message (unter dem Feld, rot, ersetzt Helper bei Fehler)

## Server vs. Client Components

| Server Component | Client Component |
|---|---|
| Daten laden (fetch, DB) | Event Handler (onClick, onChange) |
| Statische Inhalte rendern | useState, useEffect |
| Backend-Zugriff | Browser APIs (localStorage, etc.) |
| Grosse Dependencies serverseitig | Animationen mit Framer Motion |
| Kein JS an den Client | Interaktive Formulare |

**Faustregel:** Server Component als Standard. `"use client"` nur hinzufuegen, wenn der Build es verlangt.

## Quellen

- **21st.dev Agent SDK** -- 39 Dokumentationsseiten, 11 Templates analysiert
- **Godly Featured Products** -- Amie, Reflect, Status, Notion, Linear, Vercel
- **Dribbble/Behance** -- Dashboard- und SaaS-Designs
