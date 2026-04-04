# Domain: Typography

> Font selection, font pairing, sizing, line height, web typography rules, CSS implementation

## Principles

### 1. Typography Is User Interface
Text is the primary information layer. Typographic design determines whether content is read, scanned, or ignored. Typography IS the interface -- not decoration.

### 2. Readability Over Aesthetics
A font may be beautiful, but it must first be highly readable. If the user focuses on the formatting rather than the content, the typography has failed.

### 3. Establish Hierarchy Through Typography
Different font sizes, weights, and styles must form a clear information hierarchy. The eye path must be typographically guided.

### 4. Fewer Fonts -- Greater Impact
Maximum 2-3 font families per project. Each additional font increases load time and complexity while reducing visual coherence.

### 5. Use Emotional Impact Deliberately
Fonts convey mood and brand identity. A sans-serif grotesque feels modern and neutral, a serif typeface classic and trustworthy, a display font expressive and unique.

## Rules

### Font Selection

- **DO**: Choose fonts that align with the brand identity. For corporate websites: neutral grotesque (Inter, Geist, DM Sans). For creative projects: display fonts with character.
- **DO**: Verify character set coverage before selection: umlauts (ae, oe, ue), sharp S, special characters. Essential for German-language projects.
- **DO**: Use variable fonts when available. One font file instead of 6+ reduces load time and provides fine-grained weight control.
- **DO**: Prefer system fonts or self-hosted web fonts (WOFF2) over Google Fonts CDN (GDPR concerns with external hosting).
- **DON'T**: Use more than 2 font families for body text and headings. A third only for accents (code, quotes).
- **DON'T**: Choose fonts based solely on personal taste. Test readability on different devices and sizes.
- **DON'T**: Use Comic Sans, Papyrus, or Impact in professional contexts -- never.

### Font Pairing

- **DO**: Combine with contrast: serif font for headlines + sans-serif for body text (or vice versa). Contrast between pairs creates dynamism.
- **DO**: Keep the x-height of paired fonts similar for optical harmony.
- **DO**: Use proven combinations: Playfair Display + Source Sans Pro, Merriweather + Open Sans, Poppins + Inter.
- **DON'T**: Combine two similar sans-serifs (e.g., Helvetica + Arial). Lack of contrast appears indecisive.
- **DON'T**: Combine more than 3 font families. It creates visual chaos.

### Sizing & Scale

- **DO**: Use a typographic scale based on a ratio. Recommended: Major Third (1.250) or Perfect Fourth (1.333).
  - Example (base 16px, Major Third): 16 / 20 / 25 / 31 / 39 / 49px
- **DO**: Set the body font size to at least 16px (preferably 18px) for screen text.
- **DO**: Headlines at least 24px on mobile, at least 32px on desktop.
- **DO**: Use `clamp()` in CSS for fluid responsive font sizes: `font-size: clamp(1rem, 2.5vw, 2rem)`.
- **DON'T**: Use font sizes below 14px for readable content. Footers and legal notices: minimum 12px.
- **DON'T**: Jump between sizes without a system. Every size used must be part of the defined scale.

### Line Height & Line Length

- **DO**: Set the line height for body text to 1.5 to 1.75 (relative to font size).
- **DO**: Set the line height for headlines to 1.1 to 1.3 (tighter than body).
- **DO**: Keep the line length (measure) between 45-75 characters per line. Optimal: 65 characters. In CSS: `max-width: 65ch` on text containers.
- **DON'T**: Use a line height of 1.0 or below for multi-line text. It creates an unreadable wall of text.
- **DON'T**: Let text lines run the full viewport width. Beyond 80+ characters per line, readability drops dramatically.

### Spacing & Rhythm

- **DO**: Set paragraph spacing to 1-1.5 times the line height.
- **DO**: Set the space BEFORE a headline larger than the space AFTER a headline. The headline belongs to the following paragraph, not the preceding one.
- **DO**: Use `letter-spacing` (tracking) sparingly: slightly positive (+0.02em) for uppercase text and small sizes. Negative (-0.01em) for very large headlines.
- **DON'T**: Use identical spacing everywhere. Vertical rhythm requires variation based on hierarchy.

### Text Styling

- **DO**: Use justified text only with hyphenation enabled (`hyphens: auto`). Without hyphenation, unsightly gaps appear.
- **DO**: Prefer ragged-right alignment (text-align: left) for web content. It is easier to read than justified text.
- **DO**: Use `text-wrap: balance` for headlines to enforce visually even line breaks.
- **DO**: Emphasize important text with `font-weight: 600-700`, not with underlines (confusable with links) or ALL CAPS (appears aggressive, poor readability).
- **DON'T**: Use underlining as text emphasis -- on the web, underline always means "link."
- **DON'T**: Set longer passages in uppercase (capital letters). Uppercase only for short labels, buttons, or eyebrow text (maximum 3-4 words).

### Performance

- **DO**: Load fonts in WOFF2 format (best compression).
- **DO**: Use `font-display: swap` to prevent invisible text during font loading.
- **DO**: Preload the most important font: `<link rel="preload" href="font.woff2" as="font" type="font/woff2" crossorigin>`.
- **DO**: Subset fonts if only Latin characters are needed (can save 60-80% file size).
- **DON'T**: Load more than 4 font files (including weights). Each file delays rendering.

## Patterns

### Typographic Hierarchy (Standard Setup)
**When**: Every web project.
**Implementation**:
- H1: 40-56px, Bold, primary font, `line-height: 1.1`
- H2: 32-40px, SemiBold, primary font, `line-height: 1.2`
- H3: 24-28px, SemiBold, primary or secondary font, `line-height: 1.3`
- Body: 16-18px, Regular, secondary font, `line-height: 1.6`
- Small/Caption: 14px, Regular, secondary font, `line-height: 1.5`
- Eyebrow/Label: 12-14px, SemiBold, Uppercase, `letter-spacing: 0.05em`

### Fluid Typography
**When**: Responsive websites that scale between mobile and desktop.
**Implementation**: `font-size: clamp(min, preferred, max)` on all text levels. No media query breakpoints needed for font sizes.
**Example**: `clamp(2rem, 5vw, 4rem)` for headlines.

### Editorial Typography
**When**: Blogs, magazines, long-form content.
**Implementation**: Serif font for body (Georgia, Lora, Merriweather). Larger font size (18-20px). Narrower line length (max 60ch). Drop caps for article openings. Pull quotes with a display font.

## Anti-Patterns

### Wall of Text
Long continuous text without structure, subheadings, or visual pauses. **Solution**: Insert a subheading every 2-3 paragraphs. Use lists, quotes, and visual elements as rhythm markers.

### Font Overload
More than 3 different font families. Inconsistent weights. Random sizes. **Solution**: 2 font families, a defined scale, documented usage rules.

### Text Too Small
Body below 16px, buttons below 14px, labels below 12px. Especially problematic on mobile. **Solution**: Body at least 16px, on mobile preferably 18px. Readability test on real devices.

### Insufficient Contrast
Light gray text on a white background (e.g., #999 on #fff). **Solution**: Minimum 4.5:1 contrast ratio for body text (WCAG AA). For large headlines (>= 24px): at least 3:1.

## Checklist

- [ ] Maximum 2-3 font families in use?
- [ ] Typographic scale defined and consistently applied?
- [ ] Body font size at least 16px?
- [ ] Line height body 1.5-1.75, headlines 1.1-1.3?
- [ ] Line length 45-75 characters (ideal 65ch)?
- [ ] Fonts loaded as WOFF2 with `font-display: swap`?
- [ ] Maximum 4 font files loaded?
- [ ] Contrast ratio for body text at least 4.5:1?
- [ ] No underlining as text emphasis (only for links)?
- [ ] No justified text without hyphenation?
- [ ] `clamp()` or fluid scaling for responsive sizes?
- [ ] Space before headlines greater than space after headlines?
- [ ] Umlauts and special characters available in the chosen font?
- [ ] Fonts self-hosted (not Google Fonts CDN) for GDPR compliance?

## Cross-References

- [01-UI Design](01-ui-design.md) -- Typography as a core element of visual hierarchy
- [04-Color Theory](04-color-theory.md) -- Font color and contrast ratios
- [05-Accessibility](05-accessibility.md) -- WCAG contrast requirements for text
- [07-Responsive Design](07-responsive-design.md) -- Fluid typography across breakpoints
- [10-Branding](10-branding.md) -- Font as a brand element

## Sources

- webdesign-journal.de: "Typo Guide 2024 -- Understanding & Designing Typography" (primary source: fundamentals, readability, CSS properties, best practices, extensive examples)
- webdesign-journal.de: Referenced articles on typefaces, typographic hierarchy, reading behavior, typography trends, UI fonts, sans-serif typefaces
- Awwwards: Typographic trends from award-winning websites (large display headlines, variable fonts, experimental typography at artefakt.mov, fluid.glass)
- Dribbble: Trending typography patterns (SaaS type systems, dashboard typography)
- Behance: Current font and layout trends from UI/UX projects
