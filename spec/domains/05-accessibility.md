# Domain: Accessibility

> WCAG, BFSG, inclusive design, assistive technologies, testing, legal requirements

## Principles

### 1. Accessibility Is Not a Special Feature -- It Is a Prerequisite
Accessible design benefits ALL users, not just people with disabilities. Situational limitations (sunlight, noisy environment, one hand occupied) affect everyone.

### 2. Accessibility From the Start -- Not Retrofitted
Retrofitting accessibility is 10x more expensive and 10x worse than planning for it from the beginning. It belongs in every phase: concept, design, development, testing.

### 3. The Four POUR Principles Are Non-Negotiable
Perceivable, Operable, Understandable, Robust -- these four pillars of WCAG are not up for debate.

### 4. Accessibility and Usability Are Inseparable
An accessible website is automatically more user-friendly for everyone. Accessibility improves SEO, performance, and user satisfaction.

### 5. Technology and Design Must Work Together
Accessibility is not solely a developer concern (semantic HTML) nor solely a design concern (contrasts). Both disciplines must work in sync.

### 6. Legal Obligation From June 2025 (BFSG)
The Barrierefreiheitsstaerkungsgesetz (BFSG, German Accessibility Strengthening Act) requires many companies to ensure digital accessibility from June 28, 2025. It is no longer optional.

## Rules

### Semantic HTML

- **DO**: Use native HTML elements for their intended purpose: `<button>` for actions, `<a>` for navigation, `<nav>` for main navigation, `<main>` for main content, `<article>` for self-contained content.
- **DO**: Maintain a logical heading hierarchy: exactly one `<h1>` per page. Do not skip levels (h1 > h2 > h3, not h1 > h3).
- **DO**: Use `<ul>` / `<ol>` for lists, `<table>` for tabular data (not for layout).
- **DO**: Use landmark elements: `<header>`, `<nav>`, `<main>`, `<aside>`, `<footer>`. Screen readers use these for navigation.
- **DON'T**: Use `<div>` or `<span>` for interactive elements. A `<div onclick>` is NOT a button.
- **DON'T**: Use headings for styling purposes (e.g., `<h3>` just because the size fits). Headings are structure, not style.

### ARIA Attributes

- **DO**: Use ARIA only when no native HTML element can fulfill the task. First rule of ARIA: "If you can use a native element, do so."
- **DO**: Set `aria-label` or `aria-labelledby` on interactive elements without visible text (e.g., icon buttons: `<button aria-label="Open menu">`).
- **DO**: Use `aria-live="polite"` for dynamic content that screen readers should announce (toast notifications, live updates).
- **DO**: Set `role="alert"` for error messages so screen readers read them immediately.
- **DON'T**: Overload elements with ARIA attributes. Redundant ARIA degrades accessibility.
- **DON'T**: Use `aria-hidden="true"` on visible, interactive elements -- it makes them invisible to screen readers.

### Keyboard Navigation

- **DO**: Ensure ALL interactive elements are reachable and operable via keyboard (Tab, Enter, Space, Escape, Arrow keys).
- **DO**: Implement a visible focus indicator. Minimum contrast: 3:1. Recommended: 2-3px outline in a contrasting color.
- **DO**: Implement focus trap in modals: tab order stays within the modal until it is closed.
- **DO**: Provide a "Skip to content" link as the first focusable element.
- **DO**: Ensure the tab order matches the visual reading order. Use `tabindex` only with values 0 or -1.
- **DON'T**: Use `tabindex` with positive values (> 0). It breaks the natural tab order.
- **DON'T**: Remove `outline` from focused elements without an adequate replacement (`outline: none` without an alternative).

### Contrast & Colors

- **DO**: Normal text: minimum contrast **4.5:1** (WCAG AA).
- **DO**: Large text (>= 24px / >= 18.66px bold): minimum contrast **3:1** (WCAG AA).
- **DO**: UI components and graphical objects: minimum contrast **3:1**.
- **DO**: NEVER use color as the sole differentiator. Always provide a second signal: text, icon, pattern, or shape.
- **DO**: Test designs with color vision deficiency simulators (Chrome DevTools > Rendering > Emulate vision deficiencies).
- **DON'T**: Rely on red-green distinctions for critical information (affects approximately 8% of male users).

### Images & Media

- **DO**: Provide a descriptive `alt` attribute on every informative image. The alt text describes the CONTENT, not the appearance.
- **DO**: Set `alt=""` (empty alt text) on decorative images so screen readers skip them.
- **DO**: Provide captions for videos and transcripts for audio content.
- **DO**: Ensure animated content is pausable (respect `prefers-reduced-motion` in CSS).
- **DON'T**: Use images as the sole means of conveying information without a text alternative.
- **DON'T**: Use blinking or flashing content (> 3 flashes per second can trigger seizures).

### Forms

- **DO**: Associate every input field with a visible `<label>` via `for`/`id`.
- **DO**: Mark required fields with text ("Required" or * symbol WITH explanation) and `aria-required="true"`.
- **DO**: Display error messages directly at the affected field, not only as a summary at the top.
- **DO**: Associate error messages with the field via `aria-describedby`.
- **DO**: Use `autocomplete` attributes for standard fields (name, email, tel, address).
- **DON'T**: Use placeholder text as a substitute for labels. Placeholders disappear on input and often have insufficient contrast.
- **DON'T**: Use CAPTCHAs without an accessible alternative (audio CAPTCHA or logical task).

### Responsive & Touch

- **DO**: Touch targets at least **44x44px** (WCAG), preferably **48x48px** (Google Material).
- **DO**: Spacing between touch targets at least **8px** to prevent accidental taps.
- **DO**: Test on real mobile devices with VoiceOver (iOS) and TalkBack (Android).
- **DO**: Support zoom up to 200% without loss of functionality (`<meta name="viewport" content="width=device-width, initial-scale=1">` -- do NOT set `maximum-scale=1`).
- **DON'T**: Block zooming with `user-scalable=no` or `maximum-scale=1`.

### Motion & Animation

- **DO**: Respect `prefers-reduced-motion`: reduce or remove animations for users who have enabled this setting.
  ```css
  @media (prefers-reduced-motion: reduce) {
    * { animation-duration: 0.001ms !important; transition-duration: 0.001ms !important; }
  }
  ```
- **DO**: Provide a way to pause automatic motion (carousels, videos).
- **DON'T**: Use parallax scrolling or large motion effects without a `prefers-reduced-motion` fallback.

### Legal & Compliance (BFSG / EAA)

- **DO**: Verify whether the BFSG (Barrierefreiheitsstaerkungsgesetz, effective June 28, 2025) applies to your offering. Affected sectors include e-commerce, banking services, e-books, passenger transportation, among others.
- **DO**: Target WCAG 2.1 Level AA as the minimum standard. EN 301 549 references WCAG as the technical norm.
- **DO**: Publish an accessibility statement on the website.
- **DO**: Plan regular audits (at least annually) and after every major release.

## Patterns

### Skip Navigation
**When**: Every multi-page website.
**Implementation**: First focusable link on the page: "Skip to content." Visually hidden but visible on focus. Links to `<main>` or `#content`.

### Accessible Modal
**When**: Dialogs, confirmations, forms in overlays.
**Implementation**: `role="dialog"` + `aria-modal="true"` + `aria-labelledby` (title). Focus trap: Tab stays within the modal. Escape closes it. Focus returns to the trigger element.

### Error Summary
**When**: Form validation.
**Implementation**: Error summary at the top of the form with links to the affected fields. Additionally, inline errors at each field. `role="alert"` on the summary.

### Accessible Accordion
**When**: FAQ sections, long content lists.
**Implementation**: `<button>` as trigger with `aria-expanded="true/false"`. Content panel with `aria-labelledby`. Arrow keys for navigation between panels.

### Responsive Tables
**When**: Tabular data on mobile.
**Implementation**: Horizontal scrolling with `overflow-x: auto`. OR conversion to a card layout on mobile with `data-label` attributes for column headers.

## Anti-Patterns

### Div Soup
Everything built from `<div>` and `<span>`, no semantic elements. **Solution**: Use native HTML elements. `<button>`, `<nav>`, `<main>`, `<article>`, `<aside>`.

### Invisible Focus Indicator
`outline: none` without replacement. Keyboard users lose orientation. **Solution**: Visible focus styles with at least 3:1 contrast.

### Placeholder as Label
Input fields without `<label>`, only with placeholder text. **Solution**: Always provide a visible label. Placeholder only as a supplement (example format).

### Auto-Playing Media
Videos or audio that play automatically on load. **Solution**: Start media only on user action. Autoplay only muted and with a visible pause option.

### ARIA Overload
Too much ARIA on elements that do not need it (e.g., `role="button"` on a `<button>`). **Solution**: Prefer native HTML. Use ARIA only as a last resort.

### Zoom Blocking
`maximum-scale=1` or `user-scalable=no` in the viewport meta tag. **Solution**: Viewport without zoom restrictions: `width=device-width, initial-scale=1`.

## Checklist

### Structure & Semantics
- [ ] Exactly one `<h1>` per page?
- [ ] Heading hierarchy unbroken (h1 > h2 > h3)?
- [ ] Landmark elements present (`<header>`, `<nav>`, `<main>`, `<footer>`)?
- [ ] Skip-to-content link as the first focusable element?
- [ ] No interactive `<div>` or `<span>` (only `<button>`, `<a>`, `<input>`)?

### Contrast & Colors
- [ ] Normal text at least 4.5:1 contrast?
- [ ] Large text at least 3:1 contrast?
- [ ] UI components at least 3:1 contrast?
- [ ] Color never used as the sole signal?
- [ ] Color vision deficiency tested?

### Keyboard & Interaction
- [ ] All elements reachable via keyboard?
- [ ] Visible focus indicator on all interactive elements?
- [ ] Focus trap implemented in modals?
- [ ] Tab order matches visual order?
- [ ] No `tabindex > 0`?

### Images & Media
- [ ] Informative images with descriptive `alt` text?
- [ ] Decorative images with `alt=""`?
- [ ] Videos with captions?
- [ ] `prefers-reduced-motion` respected?
- [ ] No content with > 3 flashes per second?

### Forms
- [ ] Every field associated with a visible `<label>`?
- [ ] Required fields marked and with `aria-required`?
- [ ] Inline error messages with `aria-describedby`?
- [ ] No placeholder as label substitute?
- [ ] `autocomplete` on standard fields?

### Mobile & Responsive
- [ ] Touch targets at least 44x44px?
- [ ] Zoom up to 200% possible (no `maximum-scale=1`)?
- [ ] Tested on real devices with screen reader?

### Legal
- [ ] BFSG relevance verified?
- [ ] WCAG 2.1 AA targeted as minimum standard?
- [ ] Accessibility statement on the website?

## Cross-References

- [01-UI Design](01-ui-design.md) -- Accessible UI components and states
- [03-Typography](03-typography.md) -- Readable font sizes and contrast requirements
- [04-Color Theory](04-color-theory.md) -- WCAG contrast specifications, color vision deficiency
- [06-Usability](06-usability.md) -- Overlap between accessibility and user-friendliness
- [07-Responsive Design](07-responsive-design.md) -- Touch targets, zoom, mobile screen readers
- [08-Navigation](08-navigation.md) -- Keyboard navigation, skip links, landmark elements

## Sources

- webdesign-journal.de: "Accessible Websites -- The Guide to Inclusive Web Design" (primary source: POUR principles, barrier types, myths, testing methods, tools, BFSG/EAA information, comprehensive accessibility checklist)
- webdesign-journal.de: "Usability -- How to Design a User-Friendly Website" (overlap between accessibility and usability)
- WCAG 2.1 (referenced in WDJ article): Contrast specifications, principles, success criteria
- BFSG / EN 301 549 (referenced in WDJ article): Legal requirements effective June 28, 2025
- Awwwards: Accessibility level of award-winning websites (partially deficient -- useful as negative examples)
