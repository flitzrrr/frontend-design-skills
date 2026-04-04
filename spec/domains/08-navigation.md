# Domain: Navigation

> Menu patterns, breadcrumbs, search functionality, information architecture, and user flow as the backbone of every website.

## Principles

1. **Navigation Is Orientation**: Navigation is the table of contents for the website. It must always show users where they are, where they can go, and how to get back.
2. **Information Architecture Before Navigation**: Structure the content first, then derive the navigation from it. Never the reverse.
3. **Clarity Over Creativity**: When labeling navigation items, clarity takes precedence over originality. Users must be able to predict what lies behind a link.
4. **Visibility on Large Screens**: On desktop, never hide the navigation. The hamburger menu is a mobile pattern, not a universal pattern.
5. **3-Click Rule as a Guideline**: Users should be able to reach any important information in a maximum of 3 clicks. Not as dogma, but as a design benchmark.
6. **Navigation Drives Conversions**: Good navigation increases the conversion rate, reduces the bounce rate, and improves search engine rankings.

## Rules

### DO: Structure the Main Navigation Clearly
- LIMIT the main navigation to 5-7 items.
- PLACE the most important links at the beginning and end of the navigation list (Serial Position Effect).
- BEGIN with the core offering ("Services," "Products") and end with the primary CTA ("Contact," "Book a Demo").
- USE a horizontal main navigation in the header as the standard for corporate sites.
- **Rationale**: Users scan the beginning and end of a list more intensely than the middle.

### DO: Use Descriptive Menu Labels
- LABEL menu items precisely and descriptively rather than generically (e.g., "WordPress Tutorials" instead of just "Tutorials").
- USE the language of the target audience, not internal jargon.
- ANALYZE search field inputs, support inquiries, and usability tests for the right wording.
- INTEGRATE relevant keywords into menu items and URLs for SEO.
- **Rationale**: Users must be able to predict where a link leads before clicking.

### DO: Provide Multiple Navigation Paths
- COMBINE main navigation, meta navigation, footer navigation, and breadcrumbs.
- OFFER a search function from approximately 100 subpages onward (often useful even sooner).
- USE in-page links within the content area.
- INCLUDE a "Back to top" button on long pages.
- **Rationale**: Different users have different navigation strategies. Provide alternatives.

### DO: Use Meta Navigation
- PLACE the meta navigation in the top-right of the header (more understated than the main navigation).
- INCLUDE: search function, language selector, login, contact, legal notice.
- KEEP the meta navigation identical across all pages.
- **Rationale**: Orientation links must be globally and consistently available.

### DO: Use the Footer as Supplementary Navigation
- REPEAT the most important links in the footer.
- SUPPLEMENT with secondary links (terms, privacy policy, sitemap, social media).
- GROUP footer links thematically with clear headings.
- **Rationale**: Users who scroll to the footer are actively looking for more. Give them pathways.

### DO: Implement Accessible Navigation
- ENSURE complete keyboard operability.
- IMPLEMENT visible focus indicators.
- USE a logical tab order.
- PROVIDE skip links for screen readers ("Skip to content").
- SIZE touch targets to at least 44x44px.
- MAINTAIN minimum contrast: 4.5:1 for normal text, 3:1 for large text and icons.
- SET font size for menu items to at least 16px.
- **Rationale**: Navigation is the most frequently used interactive element. Barriers here affect every page visit.

### DO: Use Breadcrumbs Correctly
- USE breadcrumbs on websites with more than 2 hierarchy levels.
- BEGIN with a link to the home page.
- THE current page is the last element and not a link.
- SHOW the hierarchical position, not the session history.
- PLACE breadcrumbs directly below the global navigation.
- **Rationale**: Breadcrumbs require little space, are universally recognized, and are enormously helpful for deep structures.

### DON'T: Use Hamburger Menu on Desktop
- ALWAYS show the full main navigation on large screens.
- DO NOT hide navigation behind icons when sufficient space is available.
- **Rationale**: Hidden navigation measurably reduces usage. Visible links are clicked more often.

### DON'T: Build Excessively Deep Hierarchies
- AVOID more than 3 navigation levels.
- LIMIT dropdown menus to 2-3 levels.
- **Rationale**: Deep hierarchies require many clicks and impede orientation.

### DON'T: Creatively Hide Navigation
- AVOID unconventional navigation positions (e.g., bottom-right, within the content).
- DO NOT use icons without text labels for primary navigation items.
- **Rationale**: Users look for navigation where they expect it: top, left, or as a hamburger on mobile.

## Patterns

### Pattern: Horizontal Main Navigation
**When**: Standard for corporate sites, portfolio sites, blogs.
**What**: Navigation in the header, horizontally arranged. Logo on the left, menu items center or right, CTA button as the last element on the right. Active menu item visually highlighted.

### Pattern: Mega Menu
**When**: For e-commerce and large content portals with many categories.
**What**: Full-width dropdown with multi-column layout. Maximum 2-3 hierarchy levels. Visual previews (images) for categories. Most important categories placed on the left (eye tracking). Whitespace for scannability. Lazy loading for images in the menu.

### Pattern: Sidebar Navigation
**When**: For complex web applications, dashboards, documentation.
**What**: Vertical navigation on the left. In collapsed state, icons only; on hover or click, full labels. Context-sensitive menu items depending on the page section.

### Pattern: Scroll Navigation (One-Page)
**When**: Portfolio sites, event landing pages, product microsites, SaaS presentations.
**What**: Navigation items scroll to the respective page section rather than separate pages. Active item highlights automatically on scroll. Include a "Back to top" button from a defined scroll depth. On mobile: compact hamburger menu.

### Pattern: Hybrid Navigation
**When**: For complex websites with different user groups.
**What**: Visible main links in the menu bar plus an additional menu button for the complete link list. Footer with its own supplementary navigation for secondary links.

### Pattern: Website Search
**When**: From approximately 100 subpages onward (often useful even sooner).
**What**: Search field in the header, clearly visible. Results must be relevant and sensibly sorted. Autocomplete and search suggestions for large websites. Zero-results page with alternative suggestions.

### Pattern: Navigation Concept by Website Type

| Website Type | Recommended Navigation |
|---|---|
| Corporate | Horizontal main nav + footer + breadcrumbs |
| E-Commerce | Mega menu + search with filters + breadcrumbs |
| Blog | Main nav + category/tag navigation + pagination |
| Portfolio | Minimalist, filter by category, understated |
| Content Portal | Multi-level + tags + robust search + breadcrumbs |
| One-Page | Scroll navigation + back-to-top button |

## Anti-Patterns

### Anti-Pattern: Generic Menu Labels
**Problem**: "Services," "Products," "More" as menu items without specificity.
**Why it's bad**: Users cannot predict what to expect behind the click.
**Solution**: Precise labels: "Web Design Packages," "WordPress Themes," "Pricing & Consultation."

### Anti-Pattern: Too Many Menu Items on One Level
**Problem**: 10+ menu items in the main navigation.
**Why it's bad**: Overwhelms users, slows decision-making, looks unprofessional.
**Solution**: Maximum 7 items. Move secondary links to meta navigation or footer.

### Anti-Pattern: Icon-Only Navigation Without Labels
**Problem**: Navigation consists solely of icons without text labels.
**Why it's bad**: Icons are ambiguous. Not all users know all icon conventions.
**Solution**: Always combine icons with text labels, at minimum as a tooltip.

### Anti-Pattern: Broken Back Function
**Problem**: The browser back button does not work correctly (e.g., due to SPA routing errors).
**Why it's bad**: The back function is the most frequently used navigation in the web.
**Solution**: Implement the History API correctly. The back button must work on every page.

### Anti-Pattern: Dropdown on Hover for Touch
**Problem**: Dropdown menus open on mouse hover and do not work on touch devices.
**Why it's bad**: Touch devices have no hover. Users cannot reach the sub-items.
**Solution**: Hover menus with a toggle option for touch. First tap opens, second tap navigates.

## Checklist

### Structure
- [ ] Information architecture developed before navigation
- [ ] Maximum 5-7 main navigation items
- [ ] Maximum 3 hierarchy levels
- [ ] Most important links at the beginning and end of navigation

### Labeling
- [ ] Menu items descriptive and in target audience language
- [ ] No internal jargon
- [ ] Keywords integrated into menu items and URLs
- [ ] Consistent labeling across all pages

### Elements
- [ ] Logo linked to home page (top-left)
- [ ] Visible main navigation on desktop
- [ ] Hamburger icon only on mobile
- [ ] Meta navigation present (search, language, contact)
- [ ] Footer navigation with grouped secondary links
- [ ] Breadcrumbs for more than 2 levels
- [ ] Search function for more than 100 subpages

### Visual Feedback
- [ ] Active menu item visually highlighted
- [ ] Visited links marked
- [ ] Links recognizable as such (color, underline)
- [ ] Visible focus indicator for keyboard navigation

### Responsive
- [ ] Navigation tested and functional on mobile
- [ ] Touch targets at least 44x44px
- [ ] Hover menus have touch alternative
- [ ] Navigation adapts to viewport width

### Accessibility
- [ ] Full keyboard operability
- [ ] Logical tab order
- [ ] Skip links present
- [ ] ARIA labels for navigation regions
- [ ] Minimum contrast of 4.5:1 met

## Cross-References

- [06-usability.md](06-usability.md) -- Navigation as a central usability element
- [07-responsive-design.md](07-responsive-design.md) -- Responsive navigation (hamburger, breakpoints)
- [05-accessibility.md](05-accessibility.md) -- Accessible navigation (WCAG, keyboard, ARIA)
- [01-ui-design.md](01-ui-design.md) -- Visual design of navigation elements
- [10-branding.md](10-branding.md) -- Navigation as a brand touchpoint

## Sources

- webdesign-journal.de: "Optimizing Website Navigation: How to Guide Your Users Intuitively to Their Goal" (primary source for patterns, tips, website type matrix)
- webdesign-journal.de: "Usability -- How to Design a User-Friendly Website" (information architecture, breadcrumbs, meta navigation, navigation conventions)
- webdesign-journal.de: "Usability & UX Methods" (card sorting, information architecture methods)
- WCAG 2.1 (referenced in WDJ: contrasts, keyboard navigation, touch targets)
