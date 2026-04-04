# Domain: Color Theory

> Color models, palettes, contrast, color psychology, color harmonies, accessibility

## Principles

### 1. Colors Are Communication -- Not Decoration
Every color conveys a message: trust (blue), energy (red), nature (green), premium (black/gold). Color selection is a strategic decision, not an aesthetic preference.

### 2. Fewer Colors -- Stronger Impact
A functional color scheme requires 2-4 colors, not 12. Primary color + accent color + neutral tones suffice for 95% of all projects.

### 3. Contrast Is King
Without sufficient contrast, colors are ineffective. Contrast determines readability, hierarchy, and accessibility. It is not optional but mandatory.

### 4. Consistency Across All Channels
Colors must appear identical across all channels (web, app, print, social media). This requires a defined color system with named tokens.

### 5. Color for Function, Not Just Mood
Beyond emotional impact, colors serve functional purposes: indicating status (red = error, green = success), signaling interactivity (CTAs), marking relatedness.

## Rules

### Building a Color Scheme

- **DO**: Define a minimal color scheme: 1 primary color + 1 accent color + 3-5 neutral tones (white to dark gray/black).
- **DO**: Create gradations of each color in 9-11 steps (50-950 or 100-900). Tools: HSL adjustment (vary lightness, slightly adjust saturation).
- **DO**: Define semantic colors: `success` (green), `warning` (orange/yellow), `error` (red), `info` (blue). These must remain consistent regardless of the primary color scheme.
- **DO**: Use color harmonies as a starting point: complementary (opposite on the color wheel), analogous (adjacent), triadic (evenly distributed).
- **DON'T**: Use randomly chosen colors. Every color requires a rationale (brand, function, emotion).
- **DON'T**: Use more than 5 chromatic colors (excluding neutral tones). More creates visual noise.

### Color Models & Formats

- **DO**: Work internally with HSL (Hue-Saturation-Lightness) -- it is more intuitive than HEX or RGB for systematic color gradations.
- **DO**: Use `oklch()` in modern CSS for perceptually uniform color gradations (better gamut coverage than HSL).
- **DO**: Convert to HEX or RGB only for output formats and communication with developers.
- **DON'T**: Use CMYK values on the web. CMYK is for print -- the web uses RGB/HSL/OKLCH.

### Contrast & Readability

- **DO**: Test ALL text-background combinations against WCAG contrast requirements:
  - Normal text (< 24px): Minimum **4.5:1** (AA)
  - Large text (>= 24px or >= 18.66px bold): Minimum **3:1** (AA)
  - For AAA conformance: 7:1 (normal) or 4.5:1 (large)
- **DO**: Test contrast for UI components (icons, borders, focus indicators): Minimum **3:1** against the background.
- **DO**: Test colors with simulation tools for color vision deficiency (protanopia, deuteranopia, tritanopia).
- **DON'T**: Use color as the SOLE differentiator (e.g., red/green for error/success). Always add a second signal (icon, text, shape).
- **DON'T**: Use light pastel tones on a white background for text or interactive elements.

### Color Psychology & Perception

- **DO**: Choose the primary color to match the industry and target audience:
  - **Blue**: Trust, professionalism (finance, tech, healthcare)
  - **Green**: Nature, growth, health (organic, sustainability, wellness)
  - **Red**: Energy, urgency, passion (food, sales, entertainment)
  - **Black**: Premium, elegance, authority (luxury, fashion, automotive)
  - **Orange/Yellow**: Optimism, creativity, youthfulness (startups, education)
  - **Purple**: Creativity, imagination, spirituality (creative industries, wellness)
- **DO**: Consider cultural differences for international projects. White = purity (Western) vs. mourning (East Asian).
- **DON'T**: Choose colors that contradict established industry expectations without a deliberate differentiation strategy.

### Dark Mode

- **DO**: Design dark mode as an independent color scheme, not a simple inversion.
- **DO**: Use muted versions of primary colors in dark mode (lower saturation, medium lightness).
- **DO**: Set the background to dark gray (#121212 to #1E1E1E), not pure black (#000000). Pure black creates uncomfortable contrast.
- **DO**: Reduce the brightness of white surfaces (text: #E0E0E0 instead of #FFFFFF).
- **DON'T**: Use saturated bright colors on dark backgrounds -- they "glow" and cause eye fatigue.

### Design Tokens

- **DO**: Define colors as tokens in two tiers:
  - **Primitive tokens**: `--blue-500: #3B82F6`, `--gray-100: #F3F4F6`
  - **Semantic tokens**: `--color-primary: var(--blue-500)`, `--color-error: var(--red-500)`, `--color-bg-surface: var(--gray-100)`
- **DO**: Use exclusively semantic tokens in components. Never reference primitive values directly.
- **DON'T**: Use HEX values directly in component CSS. Always reference through tokens.

## Patterns

### 60-30-10 Rule
**When**: Applying any color scheme.
**Implementation**: 60% dominant color (background, large surfaces) + 30% secondary color (cards, sections, navigation) + 10% accent color (CTAs, highlights, interactive elements).
**Benefit**: Creates visual balance and clear hierarchy.

### Monochromatic Scheme
**When**: Minimalist designs, corporate websites, content-focused pages.
**Implementation**: One color in 5-7 gradations (light to dark). Accent through a single contrasting color for CTAs.

### Complementary Contrast
**When**: Energetic, eye-catching designs. E-commerce, promotional pages.
**Implementation**: Two opposing colors on the color wheel. Caution: never apply equally -- one dominates (60-30-10).

### Semantic Color Coding
**When**: Dashboards, forms, systems with status indicators.
**Implementation**: Green = success/positive, red = error/negative, orange = warning, blue = information. These associations are established cross-culturally and must NOT be reinterpreted.

## Anti-Patterns

### Rainbow Design
Too many colors without a system. Every section in a different color. **Solution**: 60-30-10 rule. Maximum 5 chromatic colors.

### Color as the Only Signal
Red = error without icon or text. Color-coded navigation without labels. **Solution**: Always provide a redundant signal (text, icon, shape) alongside color.

### Blindly Adopting Trend Colors
Choosing the color of the year as the primary color without checking fit. **Solution**: Use trends as inspiration, brand values as the decision basis.

### Ignoring Contrast Violations
"It looks fine" instead of objective contrast testing. **Solution**: Test every text-background combination with a tool (WebAIM Contrast Checker, Chrome DevTools).

### Dark Mode as Inversion
Simply swapping black and white. **Solution**: An independent dark scheme with adjusted saturation, lightness, and contrast ratios.

## Checklist

- [ ] Color scheme defined: primary + accent + neutral + semantic colors?
- [ ] Maximum 5 chromatic colors in the scheme?
- [ ] 60-30-10 rule applied?
- [ ] All text-background combinations WCAG AA compliant (4.5:1 normal, 3:1 large)?
- [ ] UI component contrast at least 3:1?
- [ ] Color vision deficiency tested (protanopia, deuteranopia)?
- [ ] Color never used as the sole differentiator?
- [ ] Design tokens defined (primitive + semantic)?
- [ ] No HEX values directly in component CSS?
- [ ] Dark mode as an independent scheme (no simple inversion)?
- [ ] Dark mode background #121212-#1E1E1E (not pure black)?
- [ ] Color psychology appropriate for industry/target audience?
- [ ] Cultural color associations verified for international projects?

## Cross-References

- [01-UI Design](01-ui-design.md) -- Color as a hierarchy tool in layout
- [03-Typography](03-typography.md) -- Text color and contrast ratios
- [05-Accessibility](05-accessibility.md) -- WCAG contrast requirements in detail
- [10-Branding](10-branding.md) -- Color as brand identity
- [18-Visual Direction](18-visual-direction.md) -- Current color trends

## Sources

- webdesign-journal.de: "Color Theory 2026 -- Everything About Color and Its Application" (primary source: color theory, color wheels, color models, color components, harmonies, schemes, psychology)
- webdesign-journal.de: Referenced articles on complementary colors, design contrasts, color gradients, color combinations, color trends, color harmonies, color palettes
- Dribbble: Trending color palettes (muted tones, monochrome trends, gradient usage in SaaS/landing pages)
- Behance: Current color worlds from UI/UX projects (corporate palettes, e-commerce colors, healthcare/wellness schemes)
- Awwwards: Color usage in award-winning websites (dark mode trends, monochromatic approaches, neon accents)
