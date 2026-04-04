# Domain: Visual Direction

> Current visual direction: color palettes, font pairings, layout compositions, and visual language. Derived from Dribbble trending, Behance top projects, Land-book curation, and Godly-featured sites (Q1/Q2 2026).

## Principles

1. **Color communicates brand, not trend** -- Palettes must be derived from brand identity, not from Dribbble trends. Trends inform the framework; the brand determines the execution.
2. **Typography creates mood** -- The choice of typeface defines the emotional tone more strongly than any other visual element. A grotesk says "modern", a serif says "trust", a display font says "creative".
3. **Whitespace is design** -- Empty space is not wasted space. It directs the eye, creates hierarchy, and signals premium quality.
4. **Consistency beats creativity** -- A coherent visual system looks more professional than sporadic brilliance. Every element must fit the system.
5. **Contrast drives hierarchy** -- Visual contrast (size, color, weight, space) is the primary tool for information hierarchy.

## Rules

### Color Palettes

- **DO** build a structured palette with clearly defined roles:
  - **Primary**: Brand color, used sparingly (CTAs, active states)
  - **Neutral**: Gray scale for text, backgrounds, borders (minimum 5 steps)
  - **Semantic**: Success (green), warning (yellow/orange), error (red), info (blue)
  - **Accent**: Optional, for highlights and illustrations
- **DO** use deep darks as backgrounds for tech/SaaS: Not #000000 but #0A0A0A to #1A1A1A. Behance trend: pure black looks cheap, deep dark looks premium.
- **DO** use warm neutrals for lifestyle/brand: Off-whites (#FAFAF5 to #F5F0EB) instead of pure white. Land-book shows this for ecommerce, fashion, and food.
- **DO** use monochrome accents: One strong color is sufficient. Godly-featured sites like Amie (violet), Vercel (white/black accent), Reflect (blue) demonstrate single-color systems.
- **AVOID** more than 2 chromatic colors in the main palette. Neutrals do not count.
- **AVOID** saturated colors on large surfaces. High saturation for small accents, reduced saturation for backgrounds.
- **AVOID** color combinations with a contrast ratio below 4.5:1 for text (WCAG AA).

#### Current Palette Archetypes (2026)

**Tech Minimal**: #0A0A0A (bg) / #FAFAFA (text) / #3B82F6 (accent) / #27272A (surface)
Reference: Godly sites like Status, Reflect, Height.

**Warm Premium**: #F5F0EB (bg) / #1A1A1A (text) / #C4956A (accent) / #E8E0D5 (surface)
Reference: Land-book ecommerce and fashion categories, CSSDA winners like Springs.

**Bold Creative**: #1A1A2E (bg) / #FFFFFF (text) / #FF6B35 (accent) / #16213E (surface)
Reference: Awwwards portfolios, Godly creative sites like KidSuper World, UNVEIL.

**Clean SaaS**: #FFFFFF (bg) / #111827 (text) / #6366F1 (accent) / #F9FAFB (surface)
Reference: Dribbble SaaS designs, Behance lifeOS, SmileCare.

**Nature/Wellness**: #F7F5F0 (bg) / #2D3436 (text) / #00B894 (accent) / #EBE5DA (surface)
Reference: CSSDA winner Springs (wellness), Land-book lifestyle category.

### Font Pairings

- **DO** use a maximum of 2 font families per project:
  - **Option A**: Geometric grotesk (display) + humanist sans (text). Example: Inter + DM Sans.
  - **Option B**: Modern serif (display) + neutral sans (text). Example: Fraunces + Inter.
  - **Option C**: Monospace (display/code) + sans (text). For developer tools. Example: JetBrains Mono + Inter.
- **DO** create strong size contrast: display at least 3x larger than body text. Dribbble trending shows: 72-120px headlines with 16-18px body.
- **DO** use variable fonts where possible. One font file, many weights. Performance advantage and fluid weight transitions.
- **AVOID** pairing typefaces with similar character. Contrast is required: serif + sans, not sans + sans (unless deliberately minimalist).
- **AVOID** more than 4 weight variants per typeface in use. Regular, Medium, Semibold, Bold suffice.
- **AVOID** font sizes below 16px for body text on screens. 16-18px is the 2026 standard.

#### Current Typography Trends (2026)

1. **Editorial Serif Renaissance**: Display serifs are making a comeback. Playfair Display, Fraunces, Newsreader in hero sections. Behance top projects use these for a premium effect.
2. **Mono as Design Statement**: JetBrains Mono, Geist Mono, Berkeley Mono used not only for code but as a design element in CTAs and labels. Godly: Vercel, Linear.
3. **Ultra-Condensed Headlines**: Tight tracking at large sizes. Examples: Aeonik Condensed, Instrument Sans Condensed. CSS Winner SOTD winners show this trend.
4. **Handwriting Accents**: Occasional handwritten elements as contrast to clean typography. Not entire blocks, but individual words or annotations.

### Layout Composition

- **DO** use asymmetric balance: not everything centered. Distribute visual weight evenly, but not mirror-symmetrically.
- **DO** use generous vertical rhythms: section spacing of 120-200px on desktop. Behance and Dribbble top designs show: more space = more perceived value.
- **DO** use a 12- or 16-column grid as the foundation, then break it deliberately. CSSDA WOTD winners like Champion For Good (8.57) use grid breaks as a stylistic device.
- **DO** use full width for images/visuals, constrained width (max 720px) for text. Readability at 65-75 characters per line.
- **AVOID** uniform columns without any variation. 50/50 splits appear static.
- **AVOID** more than 3 different container widths per page. Maximum: narrow (text), medium (content), wide (full-bleed).

#### Current Layout Archetypes (2026)

**Bento Grid**: Unevenly sized cards in a grid formation. Large card on the left, smaller ones on the right. Vercel Ship, Notion, and Apple use this. A Godly favorite.

**Stacked Sections**: Full width, vertically stacked, each section with its own color scheme. Clear separation through color/spacing. Dominant pattern on Land-book.

**Split Panel**: 50/50 or 60/40 horizontal division. Image + text or two content blocks. CSSDA portfolios like Carles Faus, Artem Shcherban.

**Masonry Flow**: Pinterest-style layout with variable heights. For galleries and portfolio grids. SiteInspire shows this in the portfolio category.

### Visual Language and Imagery

- **DO** maintain consistent image treatment within a project: same filters, same perspective, same style.
- **DO** use 3D elements purposefully: abstract 3D shapes as decoration, not as a substitute for content. Behance shows: glassmorphic elements and 3D orbs remain present but have become more subtle.
- **DO** make illustrations brand-specific. Generic illustration libraries (unDraw, etc.) look dated in 2026.
- **DO** use photography with authentic character. Lifestyle shots with natural light, no overexposed stock photos.
- **AVOID** AI-generated images as primary visuals. They are recognizable and undermine authenticity.
- **AVOID** uncompressed images. WebP/AVIF with lazy loading is the standard.
- **AVOID** images without alt text. Accessibility and SEO require descriptive alternative text.

#### Current Visual Trends (2026)

1. **Gradient Mesh as Background**: Soft, multi-color gradients with a mesh effect. More subtle than flat gradients. Dribbble top designs use this extensively.
2. **Glassmorphism 2.0**: Evolution with subtler effects. backdrop-filter: blur(8-16px) with low opacity. No longer bold, but used as a depth layer.
3. **Grain/Noise Textures**: Fine noise (2-5% opacity) on backgrounds for a tactile quality. CSSDA winners use this in dark-theme designs.
4. **Duotone Photography**: Two-color image treatment for consistent visual language. Strong brand effect.
5. **Abstract Blobs**: Organic, amorphous shapes as background decoration. Softer than geometric shapes.

## Patterns

### Dark Mode First
**When:** Tech products, developer tools, premium brands.
**What:** Design begins with dark mode. Light mode is derived from it. Godly analysis shows: 70%+ of featured sites are dark-mode-first. Build the color system with CSS custom properties, theme switch via class or data attribute.

### Typographic Hero
**When:** Statement landing pages, agency sites, portfolios.
**What:** No image in the hero, only typography. Oversized headline (100px+), contrasting subline. Negative space as a design element. CSSDA WOTD Sirnik (8.13), Artem Shcherban (8.26).

### Visual Rhythm Section
**When:** Long landing pages with multiple sections.
**What:** Alternating background colors: dark > light > dark or surface > background > surface. Each section has its own color temperature but shares the same palette.

### Monochrome + Accent
**When:** Minimalist products, luxury brands.
**What:** Entire design in black-and-white/grayscale with a single accent color for CTAs and highlights. Godly: Reflect (blue accent), Status (green accent).

### Oversized Typography Grid
**When:** Portfolios, creative agencies, editorial.
**What:** Large typography as a grid element. Letters break columns, text becomes a visual pattern. Awwwards and CSSDA portfolio winners.

## Anti-Patterns

1. **Trend collage** -- Glassmorphism + neubrutalism + neumorphism on one page. One visual style per project.
2. **Oversaturated gradients** -- The purple-pink-orange gradient of 2023 looks generic in 2026. Prefer subtle, monochrome gradients.
3. **Stock photo mix** -- Images from different stock sources with different aesthetics. Consistency requires a unified visual language.
4. **Font overload** -- 4+ different font families. Looks chaotic rather than creative.
5. **Icon inconsistency** -- Different icon sets (outlined + filled + duotone) mixed. One style, one set.
6. **Shadow overkill** -- Too many shadow levels and directions. A consistent shadow system with 3-5 levels suffices.
7. **Purely decorative elements** -- Shapes and lines that serve no purpose. Every visual element must support hierarchy, grouping, or mood.
8. **Contrast deficiency** -- Text on images without overlay, light colors on light backgrounds. Deploy automated contrast checking.

## Checklist

- [ ] Color palette has defined roles: primary, neutral (5+ steps), semantic, accent
- [ ] All text-background combinations meet WCAG AA (4.5:1)
- [ ] Maximum 2 font families across the entire project
- [ ] Body text is at least 16px
- [ ] Display text is at least 3x larger than body
- [ ] Section spacing is consistent (e.g., 120px desktop, 64px mobile)
- [ ] Images have consistent treatment (filter, perspective, style)
- [ ] All images are delivered as WebP/AVIF with lazy loading
- [ ] Icon set is stylistically uniform (one style: outlined OR filled)
- [ ] Shadow system has a maximum of 5 defined levels
- [ ] Dark mode is implemented or chosen as the primary theme
- [ ] Whitespace is intentionally designed, not incidental
- [ ] Color system uses CSS custom properties for theme switching
- [ ] Gradient or texture is subtle (< 5% noise opacity)
- [ ] No stock photography in hero or feature sections

## Cross-References

- `16-design-trends.md` -- Overarching trends that shape this visual direction
- `17-ui-patterns.md` -- Patterns designed with this visual direction
- `03-typography.md` -- Typography system and scaling (if available)
- `02-color.md` -- Color system and token structure (if available)

## Sources

- **Dribbble** (dribbble.com) -- Trending shots April 2026: Email Marketing Platform UI (Fahema Yesmin), Restaurant Management Dashboard (Josim), Dashboard for Education Product Filko (HALO LAB), Luxury Furniture E-Commerce. Analysis of color palettes, typography, and layout composition.
- **Behance** (behance.net) -- Top projects by appreciations: lifeOS AI Agents App UX/UI, SmileCare Web Platform (243 appreciations), Lifestyle App Design (177), Charging Stations App (176), Qupid Protocol (276). German localization ("Meiste Anerkennungen").
- **Land-book** (land-book.com) -- Curated gallery with filters: Industry (Ecommerce, Fashion, Finance, Food, Design), Style (Minimal, Colorful, Dark). Desktop and mobile views. Featured studios like Flowfye (Webflow-specialized).
- **Godly** (godly.website) -- Style tag analysis: Clean, Dark, Minimal, Colorful, Brutalist, Black & White. Featured sites: Amie, Reflect, Status, Vercel Ship, Notion, Lusion, Phantom, Metalab. View counts as popularity indicator.
- **CSSDA** (cssdesignawards.com) -- Feature tags of WOTD winners: animated, parallax, colorful, minimal, typographic, scroll, photographic, grid, fullscreen, one page, responsive.
