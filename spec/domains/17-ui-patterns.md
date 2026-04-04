# Domain: UI Patterns

> Proven, real-world interaction patterns from shipped products. Derived from analysis of SiteInspire, CSSDA WOTD winners, Godly-featured sites, Lapa Ninja (7,300+ landing pages), and CSS Winner.

## Principles

1. **Patterns follow expectations** -- Users have mental models. A hamburger menu opens a navigation, a cart icon leads to checkout. Break expectations only when there is clear added value.
2. **Progressive disclosure** -- Show only what is relevant in the current context. Reveal details on interaction, not all at once.
3. **One primary CTA per viewport** -- Every visible area has exactly one primary action. Everything else is secondary or tertiary.
4. **Consistency over creativity** -- Within a product, identical actions must look identical. Creative variation between products, consistency within.
5. **Mobile-first is mandatory** -- Patterns must work at 375px before being extended to 1440px. Lapa Ninja shows: over 60% of traffic is mobile.

## Rules

### Hero Sections

- **DO** use one of the three proven hero variants:
  - **Statement Hero**: Large headline + subline + CTA. No image. For SaaS and tech. (Amie, Reflect on Godly)
  - **Split Hero**: Text left, visual right (or vice versa). For products requiring visual explanation.
  - **Immersive Hero**: Full-screen image/video with overlay text. For brands and portfolios. (SOM CSSDA 8.56)
- **DO** make the CTA visible above the fold. No scrolling required to find the primary action.
- **DO** establish a clear visual hierarchy: headline > subline > CTA > secondary elements.
- **AVOID** sliders/carousels in the hero. They have demonstrably low engagement rates. Not a single CSSDA WOTD winner (March/April 2026) uses hero sliders.
- **AVOID** more than 15 words in the hero headline. Brevity is strength.
- **AVOID** autoplay video with sound in the hero. Muted video or a static image instead.

### Navigation

- **DO** use one of the proven navigation forms:
  - **Sticky Top Bar**: Logo left, links center/right, CTA right. Standard for SaaS. (SiteInspire category "Agencies": 2,185 sites)
  - **Hamburger Overlay**: Full-screen navigation behind a hamburger icon. For portfolio and creative sites. (Godly: Lusion, Christopher Ireland)
  - **Minimal Header**: Logo + hamburger only. For immersive experiences.
- **DO** hide the navigation on scroll down and show it again on scroll up (auto-hide pattern).
- **DO** visually mark the active page in the navigation.
- **AVOID** more than 7 main navigation items. Cognitive load increases exponentially.
- **AVOID** mega menus on mobile devices. Use nested accordions instead.
- **AVOID** navigation without a skip link for keyboard users.

### Card Layouts

- **DO** use consistent card structures: image/visual at top, title, description, meta info, CTA at bottom.
- **DO** make the entire card clickable, not just the CTA text. Larger click area = better UX.
- **DO** use cards in responsive grids: 3 columns desktop, 2 tablet, 1 mobile. Or bento grid for visual tension.
- **DO** add hover states to cards: deeper shadow, slight scale (1.02), image zoom, or overlay.
- **AVOID** cards without a clear visual boundary. Shadow, border, or background color is required.
- **AVOID** cards of varying heights in the same row (unless deliberately using a masonry layout). CSS Winner shows: uniform height appears more professional.

### Pricing Tables

- **DO** offer 3 options: Basic, Pro (highlighted), Enterprise. Dribbble and Lapa Ninja show: 3-column pricing dominates.
- **DO** visually highlight the recommended option: elevated card, accent color, "Most Popular" badge.
- **DO** include a toggle for monthly/annual billing with visible savings.
- **DO** provide a feature comparison as an expandable table below the pricing cards.
- **AVOID** more than 4 pricing tiers. Decision paralysis sets in.
- **AVOID** hidden costs. Transparency builds trust.

### Testimonials and Social Proof

- **DO** use real quotes with name, role, company, and photo. Anonymous testimonials appear untrustworthy.
- **DO** use one of the proven formats:
  - **Logo Row**: Client logos in a horizontal row. For B2B credibility.
  - **Quote Cards**: Individual testimonials in cards. For emotional impact.
  - **Scroll Marquee**: Horizontally scrolling testimonials. Currently popular on Godly-featured sites.
- **DO** use numbers where possible: "10,000+ users", "4.8/5 stars", "97% satisfaction".
- **AVOID** more than 6 testimonials visible simultaneously. Quality over quantity.
- **AVOID** generic quotes without specifics. Concrete results are more convincing.

### Call-to-Action (CTA)

- **DO** style CTAs as filled buttons with a contrasting color. The primary CTA must stand out visually.
- **DO** use action-oriented labels: "Get started", "Try for free", "Book a demo". Not "Submit" or "Click here".
- **DO** style secondary CTAs as ghost buttons (outline) or text links.
- **DO** provide visual feedback: hover state, loading state, success state.
- **AVOID** more than 2 CTAs side by side. One primary, one secondary.
- **AVOID** CTAs that look disabled (gray color without a disabled state).

### Forms

- **DO** use a single-column layout. Lapa Ninja and CSSDA winners show: single-column forms have higher completion rates.
- **DO** validate inline on blur, not only on submit.
- **DO** place labels above the input field, not as placeholders. Placeholders disappear on input.
- **DO** display errors directly at the affected field, not in a summary message at the top.
- **DO** show a progress indicator for multi-step forms.
- **AVOID** more than 5 fields per visible section. Use progressive disclosure for longer forms.
- **AVOID** captchas as default. Try honeypot fields and rate limiting first.

### Footer

- **DO** create structured footers with clear columns: Product, Company, Resources, Legal.
- **DO** include a secondary CTA or newsletter signup in the footer.
- **DO** display social media links as an icon row, not as text links.
- **AVOID** footers without legal notice/privacy policy links (legally required in DE/EU).
- **AVOID** footers longer than 2 viewports. Compress using accordions on mobile.

## Patterns

### Feature Showcase with Tabs
**When:** SaaS landing pages with multiple core features.
**What:** Horizontal tab bar with alternating content below (image + text). Each tab displays one feature. Dribbble designs and Behance projects show this as the dominant SaaS pattern.

### Sticky Section with Scroll Swap
**When:** Product explanations with multiple aspects.
**What:** Left column stays sticky, right column scrolls and swaps content. Apple-inspired, prevalent on Godly and Awwwards.

### Marquee Social Proof
**When:** B2B SaaS, platforms with well-known clients.
**What:** Horizontally auto-scrolling logo row. Infinite loop with no visible start/end. CSS-only with animation: translateX.

### Command Palette
**When:** Power-user tools, developer products, dashboards.
**What:** Cmd+K opens a search field with fuzzy matching. Reflect, Linear, and Notion (all Godly-featured) use this.

### Mega Footer as Conversion Zone
**When:** SaaS products, as a last conversion opportunity before exit.
**What:** Footer area begins with a large CTA block ("Ready to get started?"), followed by a traditional footer with links.

### Comparison Table
**When:** Products differentiating from competitors.
**What:** Column comparison with checkmarks/crosses. Own product highlighted. Lapa Ninja shows this on SaaS landing pages.

### Onboarding Wizard
**When:** Complex products with a setup process.
**What:** Multi-step guided process with a progress bar. Each step has a clear goal. Dribbble dashboard designs show: 5 steps maximum.

## Anti-Patterns

1. **Carousel as primary navigation** -- Users rarely interact with slides beyond the first. Static content converts better.
2. **Infinite scroll without orientation** -- Without a page end, there is no closure. A "Back to top" button and loading indicators are mandatory.
3. **Modal on modal** -- Nested modals confuse users. Maximum one overlay level.
4. **Hidden primary CTA** -- When the most important button is only visible after scrolling, conversions are lost.
5. **Toast notification flood** -- More than one notification at a time is noise. Use a queue with timeout.
6. **Tooltip as sole explanation** -- Mobile devices have no hover. Tooltips are supplements, not substitutes for labels.
7. **Fake chat widgets** -- Pop-ups that simulate real chat but are just forms. Users feel deceived.
8. **Dropdown for fewer than 5 options** -- Radio buttons or segmented controls are faster to process.

## Checklist

- [ ] Hero uses one of the three proven variants (Statement, Split, Immersive)
- [ ] Exactly one primary CTA visible per viewport
- [ ] Navigation has a maximum of 7 main items
- [ ] Active page is marked in the navigation
- [ ] All cards are fully clickable
- [ ] Forms are single-column with labels above fields
- [ ] Inline validation on blur implemented
- [ ] Pricing shows 3 options with a highlighted recommendation
- [ ] Testimonials have real names, roles, and photos
- [ ] Footer contains legal notice and privacy policy links
- [ ] Mobile navigation is designed as an independent pattern
- [ ] Skip link for keyboard navigation present
- [ ] Loading states defined for all asynchronous actions
- [ ] Error states defined for all forms and data loading
- [ ] Empty states designed for lists and dashboards

## Cross-References

- `16-design-trends.md` -- Overarching trends that shape these patterns
- `18-visual-direction.md` -- Visual execution of the patterns (colors, typography, spacing)
- `19-component-architecture.md` -- Technical component structure for these patterns
- `04-layout.md` -- Grid system and spacing rules (if available)

## Sources

- **SiteInspire** (siteinspire.com) -- Curated gallery with categories: Agencies (2,185), Typographic (2,052), Portfolio (1,291). Analysis of the most popular categories and styles.
- **CSSDA WOTD** (cssdesignawards.com) -- March/April 2026 winners with UI/UX/Innovation scores. Sites like Sirnik (8.13), Champion For Good (8.57), SOM Power (8.56).
- **Godly** (godly.website) -- Featured sites with style tags: Motion, Clean, Dark, Minimal, Portfolio, SaaS. 80+ sites analyzed.
- **CSS Winner** (csswinner.com) -- Design/Functionality/Usability/Content scoring. SOTD analysis March/April 2026.
- **Lapa Ninja** (lapa.ninja) -- 7,300+ landing pages since 2015, 15,000+ full-page screenshots. Categories incl. SaaS, Portfolio, Ecommerce.
- **Dribbble** (dribbble.com) -- Dashboard designs (Education Product Filko), Email Marketing Platform UI, Restaurant Management Dashboard, SaaS landing pages.
- **Behance** (behance.net) -- Top projects: lifeOS AI Agents App, SmileCare Web Platform, Lifestyle App Design, Charging Stations App, Qupid Protocol.
