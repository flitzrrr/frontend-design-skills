# Domain: Responsive Design

> Breakpoints, fluid layouts, mobile-first strategy, content choreography, and cross-device optimization.

## Principles

1. **Mobile First, Content First**: Start with the smallest viewport and the most important content. Progressively enhance for larger screens. What does not work at 320px has no place at 1920px.
2. **Content Determines Breakpoints**: Set breakpoints where the design breaks -- not at device widths. "Start with the small screen first, then expand until it looks like shit. Time for a breakpoint!" (Stephen Hay).
3. **Flexibility Over Perfection**: Websites do not need to be pixel-perfect. They must look good and be usable on every device.
4. **Three Building Blocks**: Responsive design consists of a flexible layout, media queries/breakpoints, and flexible media. Add flexible typography as a fourth building block.
5. **Content Choreography**: Content must adapt not only in size but in arrangement, prioritization, and presentation to the viewport.
6. **Progressive Enhancement**: Build a solid baseline for all devices and progressively enhance for more capable systems.

## Rules

### DO: Use a Fluid Grid
- USE percentage-based widths instead of fixed pixel values for columns.
- USE CSS Grid for complex two-dimensional layouts.
- USE Flexbox for one-dimensional arrangements (rows or columns).
- SET a max-width for the overall container to prevent infinite width on very large screens.
- PREFER a 12-column grid system as the starting basis.
- **Rationale**: Fluid grids optimally utilize available space and adapt seamlessly.

### DO: Implement Mobile-First in CSS
- WRITE base CSS for the smallest viewport.
- EXTEND with min-width media queries for larger screens.
- AVOID max-width media queries as the primary strategy (that is desktop-first).
- **Rationale**: Mobile-first enforces content prioritization and delivers better performance on low-powered devices.

```css
/* Base: Mobile */
.container { padding: 1rem; }

/* Tablet and up */
@media (min-width: 768px) {
  .container { padding: 2rem; }
}

/* Desktop and up */
@media (min-width: 1024px) {
  .container { max-width: 1200px; margin: 0 auto; }
}
```

### DO: Implement Responsive Images
- USE the srcset attribute with different image sizes.
- USE the picture element for art direction (different crops per viewport).
- SET width and height attributes for layout stability (avoid CLS).
- IMPLEMENT lazy loading with loading="lazy" for images below the fold.
- COMPRESS images in modern formats (WebP, AVIF).
- **Rationale**: Images are the largest performance factor. Incorrect image sizes waste bandwidth.

### DO: Set Breakpoints Sensibly
- DEFINE breakpoints based on content, not on specific devices.
- USE as guidance: 320-480px (smartphone), 768px (tablet), 1024px (desktop), 1440px+ (widescreen).
- TEST between breakpoints to ensure the layout remains stable.
- SET a maximum of 4-5 main breakpoints. Too many breakpoints increase complexity without added value.
- **Rationale**: The device landscape is too fragmented for device-specific breakpoints.

### DO: Ensure Touch Optimization
- SIZE touch targets to at least 44x44px.
- MAINTAIN sufficient spacing between tappable elements (at least 8px).
- REPLACE hover interactions with tap/click alternatives on touch devices.
- AVOID drag-and-drop as the sole interaction method.
- **Rationale**: Mobile users operate with their finger, not a mouse. Less precise input requires larger targets.

### DO: Use Responsive Typography
- USE relative units (rem, em, clamp()) instead of fixed pixel values.
- IMPLEMENT fluid typography with clamp() for seamless scaling.
- ADJUST line length to the viewport (optimal: 45-75 characters per line).
- **Rationale**: Readability depends on the ratio of font size to viewport.

```css
h1 { font-size: clamp(1.75rem, 4vw, 3rem); }
p  { font-size: clamp(1rem, 1.5vw, 1.25rem); }
```

### DON'T: Simply Hide Content for Mobile
- DO NOT hide content via display:none solely for mobile. If content is unnecessary on mobile, it is probably unnecessary on desktop too.
- INSTEAD, adapt the presentation: shorter text, different arrangement, more compact components.
- **Rationale**: Hidden content is still loaded and consumes bandwidth.

### DON'T: Force Horizontal Scrolling
- ENSURE that no element is wider than the viewport.
- TEST at 320px width as the minimum.
- USE overflow-x: hidden only as a last resort, not as a default.
- **Rationale**: Horizontal scrolling on mobile devices is extremely disruptive and indicates a broken layout.

### DON'T: Use Hamburger Menu on Desktop
- SHOW the main navigation visibly on large screens.
- RESERVE the hamburger icon for viewports where the navigation no longer fits horizontally.
- **Rationale**: Hidden navigation on desktop reduces discoverability and conversion.

## Patterns

### Pattern: Responsive Layout (Fluid Grid)
**When**: As the standard for every new web project.
**What**: 12-column grid with percentage-based widths. CSS Grid for page structure, Flexbox for component layout. Breakpoints at 768px and 1024px as a minimum.

### Pattern: Content Choreography
**When**: When content needs different prioritization across viewports.
**What**: Define the content order per viewport for each page. Mobile shows the most important content first. Desktop can use column layouts to display secondary content alongside primary content.

### Pattern: Responsive Navigation (Hamburger + Full)
**When**: For every website with more than 3 main navigation items.
**What**: Full horizontal navigation on desktop. Hamburger icon with slide-in or fullscreen overlay on mobile. Breakpoint where the navigation wraps, not at a fixed device width.

### Pattern: Card Layout
**When**: For equivalent content units (blog posts, products, team members).
**What**: Cards in a flexible grid that automatically wraps from 3+ columns to 1 column. Each card has an identical structure (image, title, short text, CTA).

### Pattern: Adaptive Images (Art Direction)
**When**: When an image needs a different crop on mobile than on desktop.
**What**: Use the picture element with source elements for different viewports. On mobile, show e.g., a tight portrait crop; on desktop, the full landscape image.

### Pattern: Sticky Header with Scroll Behavior
**When**: For pages with significant scroll depth.
**What**: Header hides on scroll down, reappears on scroll up. On mobile: compact header version (logo + hamburger only). On desktop: full navigation.

## Anti-Patterns

### Anti-Pattern: Device Targeting Instead of Content Breakpoints
**Problem**: Breakpoints at exact device widths (375px for iPhone, 768px for iPad).
**Why it's bad**: The device landscape is too fragmented. New devices do not fit the schema.
**Solution**: Set breakpoints where the layout breaks, regardless of device.

### Anti-Pattern: Retrofitting Desktop Designs for Responsive (Retrofitting)
**Problem**: A desktop design is retrofitted with media queries for mobile after the fact.
**Why it's bad**: Leads to hidden content, poor performance, and compromise solutions.
**Solution**: Think responsive and mobile-first from the start.

### Anti-Pattern: Fixed Pixel Layouts
**Problem**: Column widths and spacing in fixed pixel values.
**Why it's bad**: Layout breaks at unexpected viewport sizes.
**Solution**: Percentage-based widths, rem/em for spacing, clamp() for font sizes.

### Anti-Pattern: Missing Viewport Meta Tag
**Problem**: No `<meta name="viewport" content="width=device-width, initial-scale=1">`.
**Why it's bad**: Mobile browsers render the page at desktop width and scale down.
**Solution**: Include the viewport meta tag in every HTML document.

## Checklist

### Layout
- [ ] 12-column grid or equivalent flexible grid system
- [ ] Percentage-based column widths, no fixed pixels
- [ ] max-width set for container (e.g., 1200-1440px)
- [ ] CSS Grid and/or Flexbox instead of float layouts
- [ ] No horizontal scrolling on any viewport

### Breakpoints
- [ ] Mobile-first approach (min-width media queries)
- [ ] At least 3 breakpoints defined (mobile, tablet, desktop)
- [ ] Breakpoints determined by content, not by devices
- [ ] Layout tested and stable between breakpoints

### Images & Media
- [ ] srcset with at least 3 sizes for every important image
- [ ] WebP or AVIF as primary image format
- [ ] loading="lazy" for images below the fold
- [ ] width and height attributes set (CLS prevention)
- [ ] Videos and iframes responsively embedded (aspect-ratio or padding-top technique)

### Typography
- [ ] Font sizes in rem or clamp()
- [ ] Line length between 45-75 characters on all viewports
- [ ] Line height appropriate (1.4-1.6 for body text)

### Navigation
- [ ] Visible navigation on desktop
- [ ] Hamburger icon on mobile with accessible overlay
- [ ] Touch targets at least 44x44px
- [ ] Sufficient spacing between tappable elements

### Performance
- [ ] Lighthouse mobile score above 90
- [ ] No desktop assets loaded on mobile
- [ ] Critical CSS inlined in the head
- [ ] Viewport meta tag present

### Testing
- [ ] Tested at 320px, 768px, 1024px, 1440px widths
- [ ] Tested in landscape and portrait orientation
- [ ] Tested on real devices (not just browser DevTools)
- [ ] Touch interactions verified on a real touchscreen

## Cross-References

- [06-usability.md](06-usability.md) -- Usability requirements that must be met responsively
- [08-navigation.md](08-navigation.md) -- Responsive navigation in detail
- [09-images-media.md](09-images-media.md) -- Image optimization and responsive image strategies
- [03-typography.md](03-typography.md) -- Responsive typography rules
- [05-accessibility.md](05-accessibility.md) -- Touch optimization and mobile accessibility

## Sources

- webdesign-journal.de: "Responsive Web Design -- The Comprehensive Guide to Building a Responsive Website" (primary source for workflow, techniques, breakpoints, layout approaches)
- webdesign-journal.de: "Optimizing Website Navigation" (responsive navigation patterns)
- SiteInspire: Award-winning responsive layouts as pattern reference
- Godly: Modern responsive animation concepts
- Ethan Marcotte: "Responsive Web Design" (A List Apart, 2010 -- referenced as the originating concept)
