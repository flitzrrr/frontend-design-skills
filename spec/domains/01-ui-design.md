# Domain: UI Design

> Layouts, components, visual hierarchy, grids, design systems

## Principles

### 1. User-Centered Design Over Aesthetics
Every design decision must be guided by the needs of the target audience. An interface that is visually impressive but poorly usable has failed.

### 2. Visual Hierarchy Determines Perception
Size, color, contrast, and position control what users see first. Without deliberate hierarchy, visual chaos ensues. Every page requires exactly ONE primary focal point.

### 3. Consistency Builds Trust
Identical elements must look and behave identically everywhere. Inconsistency increases cognitive load and undermines user trust.

### 4. Reduction Is Strength
Every element that serves no measurable purpose must be removed. Whitespace is not wasted space -- it improves readability, focus, and breathing room in the layout.

### 5. The Grid Is the Foundation
Without a grid system, there is no professional layout. The grid enforces alignment, creates rhythm, and makes responsive design possible.

### 6. Contrast Directs Attention
Contrasts in color, size, shape, and position are the primary tools for steering attention and signaling interactivity.

## Rules

### Layout & Grid

- **DO**: Use a 12-column grid as the basis for desktop layouts. It offers maximum flexibility (divisible by 2, 3, 4, 6).
- **DO**: Apply consistent spacing with an 8px baseline grid (8, 16, 24, 32, 48, 64px). All spacing, padding, and margins must be multiples of 8px.
- **DO**: Define a maximum content width (1200-1440px). Full width without constraints overwhelms the eye.
- **DON'T**: Mix different grid systems within a single application.
- **DON'T**: Place more than 3-4 primary content blocks side by side on desktop. On mobile, limit to 1-2.

### Visual Hierarchy

- **DO**: Use at least 3 hierarchy levels: primary (headline/hero), secondary (subheadline/features), tertiary (body/details).
- **DO**: Create contrast through size ratios: the most important element should be at least 1.5x larger than the second most important.
- **DON'T**: Use more than 3 different font sizes within a single viewport area. It creates visual noise.
- **DON'T**: Place multiple equally weighted call-to-actions in the same viewport area. One primary CTA per viewport.

### Components

- **DO**: Use established UI patterns for standard interactions (login, search, navigation, forms). Users expect familiar patterns.
- **DO**: Design input elements (buttons, fields, dropdowns) with clearly defined states: default, hover, focus, active, disabled, error.
- **DO**: Use progress indicators for multi-step processes. They demonstrably reduce abandonment rates.
- **DO**: Use accordion menus to make lengthy content on landing pages accessible in a structured way without overwhelming the user.
- **DON'T**: Invent new interaction patterns for standard tasks (e.g., unconventional checkboxes or nested dropdowns).
- **DON'T**: Limit lazy registration to e-commerce only. Registration barriers should appear as late as possible in the user flow.

### Whitespace & Spacing

- **DO**: Use generous whitespace between sections (at least 64-96px vertically on desktop).
- **DO**: Group related elements with tight spacing and separate different groups with large spacing (Gestalt Law of Proximity).
- **DON'T**: Fill empty space with decorative elements. Whitespace is an intentional design tool.

### Styleguide & Design Tokens

- **DO**: Create a UI styleguide before implementation. It defines: colors, typography, icons, buttons, spacing, shapes.
- **DO**: Use design tokens (named variables) for all reusable values: `--color-primary`, `--spacing-lg`, `--font-heading`.
- **DON'T**: Use magic numbers (hard-coded pixel values) instead of token references.

## Patterns

### Hero Section
**When**: Home pages, landing pages, product pages.
**Structure**: Large-scale visual (image/video/illustration) + concise headline + subline + primary CTA. Maximum 7 words in the headline. CTA button in a contrasting color.
**Note**: The hero is the first and strongest impression -- it must communicate the core message in under 3 seconds.

### Card Layout (Bento Grid)
**When**: Feature overviews, portfolios, blog listings, dashboards.
**Structure**: Modular cards in a grid. Each card is a self-contained information unit with an optional image, title, short text, and CTA. Cards can vary in size (Bento style) for visual dynamism.
**Note**: Maximum number of cards in the initial viewport: 6-9 on desktop, 2-3 on mobile.

### Split Screen
**When**: Product presentations, comparisons, storytelling.
**Structure**: Two equally weighted halves -- one visual (image/video), one textual. Stack vertically on mobile.

### Sticky Navigation
**When**: Long pages with multiple sections.
**Structure**: Header or sub-navigation remains visible on scroll. Active section is highlighted. Maximum height of 64px to avoid consuming content area.

### Modals & Overlays
**When**: Confirmation of critical actions, detail views, forms.
**Structure**: Centered overlay with a dimmed background. Clear close button (X in the top right). Focus trap for accessibility. Escape key closes the modal.

## Anti-Patterns

### Overloaded Interfaces
Too many elements, too little whitespace, competing CTAs. Result: decision paralysis for the user (Paradox of Choice). **Solution**: Prioritize. One page = one primary goal.

### Inconsistent Styles
Buttons that look different across pages. Varying spacing without a system. Mixed icon styles. **Solution**: Create and enforce a styleguide.

### Dark Patterns
Manipulative design (hidden unsubscribe buttons, confirm shaming, forced upsells). **Solution**: Ethical design -- every interaction must be transparent and in the user's interest.

### Carousel as Content Strategy
Auto-rotating carousels on home pages. Studies show: only the first slide is noticed (< 1% click rate on slides 2+). **Solution**: Use a static hero or manually controlled tabs.

### Scroll Hijacking
Overriding the natural scroll behavior (e.g., horizontal scrolling, animated section transitions). Disorients users. **Solution**: Preserve natural scroll behavior. Scroll animations should be subtle and never remove user control.

## Checklist

- [ ] Grid defined: 12-column grid with 8px baseline?
- [ ] Maximum content width set (1200-1440px)?
- [ ] Visual hierarchy verifiable: primary, secondary, and tertiary levels discernible?
- [ ] Only ONE primary CTA per viewport?
- [ ] All components have defined states (default, hover, focus, active, disabled, error)?
- [ ] Whitespace between sections consistent and generous (min. 64px)?
- [ ] Styleguide/design tokens established and applied?
- [ ] No magic numbers -- all values reference tokens?
- [ ] No scroll hijacking or auto-carousel?
- [ ] Dark patterns excluded?
- [ ] Progress indicator present for multi-step processes?
- [ ] Modals have focus trap and Escape-to-close?
- [ ] Lazy registration: registration deferred as late as possible in the user flow?

## Cross-References

- [03-Typography](03-typography.md) -- Font selection and sizing for hierarchy
- [04-Color Theory](04-color-theory.md) -- Color systems and contrast rules
- [05-Accessibility](05-accessibility.md) -- WCAG compliance for all UI components
- [06-Usability](06-usability.md) -- Heuristics for user-friendliness
- [07-Responsive Design](07-responsive-design.md) -- Grid behavior across breakpoints
- [16-Design Trends](16-design-trends.md) -- Current award-winning UI patterns
- [19-Component Architecture](19-component-architecture.md) -- Technical component implementation

## Sources

- webdesign-journal.de: "UI Design -- The Guide to Modern User Interface Design" (primary source: elements, workflow, principles, patterns)
- webdesign-journal.de: Referenced articles on styleguides, visual hierarchy, UX laws, design contrasts
- Awwwards: Current award-winning websites (hero patterns, split screens, Bento grids from award winners such as clay.global, antinomy.studio, doubleplay.studio)
- Dribbble: Trending UI designs (dashboard patterns, SaaS layouts, card systems)
- Behance: Current UI/UX projects (corporate websites, e-commerce patterns)
