# Domain: Images & Media

> Image selection, visual strategy, optimization, SVG, icons, lazy loading, and the strategic use of images in UI design.

## Principles

1. **Images Are Content, Not Decoration**: Every image must serve a purpose -- conveying information, evoking emotion, providing orientation, or strengthening the brand. Images without purpose are dead weight.
2. **Quality Beats Quantity**: A few high-quality, authentic images have greater impact than many generic stock photos. A poor image damages the perceived quality of the entire page.
3. **Image Strategy Before Image Selection**: First define the visual concept (style, mood, color palette, visual language), then select images. Not the reverse.
4. **Performance Is Non-Negotiable**: Images are the largest performance factor. Every image must be optimized, compressed, and delivered in the correct format.
5. **Interplay of Text and Image**: Text and images complement each other. Together they convey a clear message and support user guidance.
6. **Authenticity Over Perfection**: Real people in real situations are more convincing than staged stock photo scenes. Authentic portraits always resonate.

## Rules

### DO: Develop an Image Strategy
- FORMULATE a clear visual concept before selecting images.
- DEFINE target audience, desired emotion, and brand image as selection criteria.
- SELECT images with a consistent style (color palette, crop, lighting, mood).
- ENSURE continuity: visual language must be consistent across the entire website.
- **Rationale**: A coherent image strategy creates familiarity and recognition.

### DO: Use Images Functionally
- USE images as layout elements (header images, backgrounds, patterns for atmosphere).
- USE images as orientation elements (anchors for new content sections, breaking up walls of text).
- USE images as content elements (visualizing complex topics, product photos).
- USE images as emotional elements (brand building, mood creation, recognition).
- **Rationale**: Every image must fulfill at least one of these four functions.

### DO: Design the Hero Area with Care
- THE hero/header is the most important image area of the website.
- SELECT an image that visually supports the page's core message.
- ENSURE that text on the hero image is legible (overlay, contrast).
- OPTIMIZE the hero image especially, as it loads first.
- **Rationale**: The hero area determines the first impression in fractions of a second.

### DO: Show People
- USE images featuring real people in authentic situations.
- AVOID staged, obviously posed stock photo scenes.
- SHOW diversity in age, gender, and ethnicity where contextually appropriate.
- **Rationale**: People are drawn to other people. Authentic images build trust and personal connection.

### DO: Optimize Images Technically
- COMPRESS images using modern formats: WebP as standard, AVIF as a progressive step.
- DELIVER different sizes via srcset (at least 3 variants: 400px, 800px, 1200px width).
- USE the picture element for art direction (different crops per viewport).
- SET width and height attributes for CLS prevention.
- IMPLEMENT loading="lazy" for all images below the visible area.
- KEEP file size per image under 200KB (hero images maximum 400KB).
- **Rationale**: Images typically account for 50-70% of page weight. Optimization provides the greatest performance leverage.

### DO: Write Meaningful Alt Text
- DESCRIBE the image content precisely for screen readers and SEO.
- AVOID starting alt text with "Image of..."
- SET empty alt text (alt="") only for purely decorative images.
- USE descriptive file names (team-meeting-office.webp instead of IMG_4523.webp).
- **Rationale**: Alt text is an accessibility requirement and an SEO factor.

### DO: Use Icons Consistently
- USE icons for orientation and structure, not as an end in themselves.
- ALWAYS combine icons with text labels, as their meaning must be learned.
- USE a unified icon set across the entire website.
- PREFER SVG icons for sharpness at all resolutions and small file size.
- **Rationale**: Icons provide orientation and facilitate information absorption, but only when consistent and comprehensible.

### DO: Prefer SVGs
- USE SVG for logos, icons, illustrations, and simple graphics.
- INLINE SVGs for interactivity (hover color changes, animation).
- USE SVG sprites for frequently used icons.
- **Rationale**: SVGs are resolution-independent, extremely small, and controllable via CSS.

### DON'T: Use Generic Stock Photos
- AVOID cliche images (smiling business people at laptops, handshakes, light bulbs for innovation).
- AVOID images the user has likely already seen on other websites.
- INVEST in custom photo shoots or high-quality, individual image sources.
- **Rationale**: Generic stock photos appear impersonal, interchangeable, and damage credibility.

### DON'T: Embed Unoptimized Images
- DO NOT deliver images in original resolution (e.g., 5000px wide for a 400px display).
- DO NOT use JPEG/PNG when WebP/AVIF is available.
- DO NOT lazy-load images in the visible area (hero image, logo must load immediately).
- **Rationale**: Unoptimized images are the most common cause of slow websites.

### DON'T: Place Text in Images Without Fallback
- DO NOT embed important text information exclusively in images.
- ENSURE that text on images is always available as HTML text as well.
- **Rationale**: Text in images is not accessible (screen readers), not searchable, and not responsive.

## Patterns

### Pattern: Hero Image with Overlay
**When**: On home pages and landing pages as a visual entry point.
**What**: Large-scale, high-quality image with a semi-transparent overlay for text legibility. Headline, subline, and CTA button above it. Image loads first (no lazy loading).

### Pattern: Image Gallery / Project Showcase
**When**: For portfolio pages, product overviews, team pages.
**What**: Uniform grid with consistent aspect ratios (e.g., 16:9 or 4:3). Hover effect shows additional info (title, category). Lightbox for detail view. Lazy loading for images below the fold.

### Pattern: Image Cards
**When**: For blog teasers, product cards, team introductions.
**What**: Card with image (upper half), title, short text, and CTA (lower half). Uniform aspect ratio. Image always uses object-fit: cover for consistent rendering.

### Pattern: Background Video/Animation
**When**: Sparingly, for striking brand presentations or product showcases.
**What**: Short, muted loop video (max. 15 seconds). Reduced motion when prefers-reduced-motion is active. Fallback image for slow connections. Never autoplay with sound.

### Pattern: Responsive Image with Art Direction
**When**: When an image needs a different crop on mobile than on desktop.
**What**: picture element with different source elements. On mobile: tight portrait crop. On desktop: full landscape crop. Different image sizes per breakpoint.

```html
<picture>
  <source media="(min-width: 1024px)" srcset="hero-wide.webp">
  <source media="(min-width: 640px)" srcset="hero-medium.webp">
  <img src="hero-mobile.webp" alt="Description" width="400" height="300" loading="eager">
</picture>
```

### Pattern: Icon System
**When**: From 10+ icons on a website.
**What**: Unified icon set (line style or filled, not mixed). SVG sprite for performance. Uniform size (e.g., 24px baseline). Icons always with text label or aria-label.

## Anti-Patterns

### Anti-Pattern: Stock Photo Monotony
**Problem**: All images come from the same stock photo platform and appear generic and interchangeable.
**Why it's bad**: Users recognize stock photos immediately. Trust and authenticity decline.
**Solution**: Custom photos, individual illustrations, or curated premium stock photos with consistent editing.

### Anti-Pattern: Huge Unoptimized Images
**Problem**: Original camera photos (3-10MB) embedded directly.
**Why it's bad**: Massive performance penalties, especially on mobile with weak connections.
**Solution**: Build pipeline with automatic compression, resizing, and format conversion.

### Anti-Pattern: Decorative Image Overload
**Problem**: Too many images without informational value, used only to "beautify."
**Why it's bad**: Longer load times, visual overload, no substantive value.
**Solution**: Every image must pass the "What for?" test. Whitespace is often more effective than yet another image.

### Anti-Pattern: Missing Alt Text
**Problem**: Images without an alt attribute or with "image1.jpg" as alt text.
**Why it's bad**: Accessibility violation, SEO disadvantage, poor experience when images fail to load.
**Solution**: Descriptive alt text for all content images, alt="" only for purely decorative ones.

### Anti-Pattern: Inconsistent Visual Language
**Problem**: Photos with different styles, color palettes, and quality levels mixed together.
**Why it's bad**: Appears unprofessional and destroys the visual identity.
**Solution**: Image strategy with defined color grading, image style, and quality standard.

## Checklist

### Strategy
- [ ] Image strategy with style, mood, and color palette defined
- [ ] Visual language consistent across all pages
- [ ] Every image fulfills at least one function (layout, orientation, content, emotion)
- [ ] Generic stock photos avoided or individually post-processed

### Quality & Selection
- [ ] High-resolution, sharp images used
- [ ] Authentic representations preferred
- [ ] Appropriate image crop selected
- [ ] People shown in authentic situations (where appropriate)
- [ ] Unified icon set used

### Technical Optimization
- [ ] WebP or AVIF as primary format
- [ ] srcset with at least 3 sizes
- [ ] loading="lazy" for images below the fold
- [ ] Hero image without lazy loading (loading="eager")
- [ ] width and height attributes set
- [ ] Files under 200KB (hero max. 400KB)
- [ ] SVG for logos, icons, illustrations

### Accessibility
- [ ] Alt text for all content images
- [ ] alt="" for purely decorative images
- [ ] No important text exclusively in images
- [ ] Descriptive file names
- [ ] Sufficient contrast for text on images

### Legal
- [ ] Usage rights and licenses verified
- [ ] Copyright provisions observed
- [ ] Image credits correctly provided (if required)

## Cross-References

- [07-responsive-design.md](07-responsive-design.md) -- Responsive images, srcset, picture element
- [01-ui-design.md](01-ui-design.md) -- Visual hierarchy and image placement in layout
- [10-branding.md](10-branding.md) -- Visual language as part of brand identity
- [05-accessibility.md](05-accessibility.md) -- Alt text, contrast, text in images
- [04-color-theory.md](04-color-theory.md) -- Image color palette in the context of the color concept

## Sources

- webdesign-journal.de: "Images in UI Design: The Best Strategies and Tips" (primary source for image strategy, use cases, tips, image sources)
- webdesign-journal.de: "Usability -- How to Design a User-Friendly Website" (images as a usability element, icons, whitespace)
- webdesign-journal.de: "Responsive Web Design" (responsive images, flexible media)
