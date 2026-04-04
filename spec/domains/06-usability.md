# Domain: Usability

> Heuristic evaluation, conversion optimization, form design, error handling, and user-friendliness as a measurable quality criterion.

## Principles

1. **Don't Make Me Think**: Every interaction must work without cognitive effort. Users do not read -- they scan. Users do not choose optimally -- they take the first available path.
2. **Effectiveness Before Efficiency Before Satisfaction**: These three ISO 9241 criteria build upon one another. First, the task must be completable at all, then with minimal effort, then with delight.
3. **Conventions Beat Creativity**: Users have learned patterns (logo top-left = home page, search top-right, cart icon). Break these conventions only with demonstrable justification.
4. **Aesthetic-Usability Effect**: Aesthetically pleasing interfaces are perceived as more user-friendly. Beauty is not a luxury -- it is a usability factor.
5. **Error Tolerance Is Mandatory**: Users make mistakes. Every interaction must be error-tolerant and provide clear feedback.
6. **Measurability**: Usability is not a gut feeling. It is measured through task completion rates, error rates, time on task, and satisfaction scores.

## Rules

### DO: Enforce Consistency
- USE uniform fonts, colors, design elements, and writing conventions across all pages.
- ENSURE that pages of the same type have identical layouts.
- USE a unified interaction model (consistent button styles, hover effects, form logic).
- **Rationale**: Consistency reduces cognitive load and meets user expectations.

### DO: Optimize Above the Fold
- PLACE the most important message, the primary CTA, and a clear headline in the visible area without scrolling.
- AVOID "Welcome" as the first headline. Use benefit-oriented statements instead.
- **Rationale**: The first impression determines within fractions of a second whether users stay or leave.

### DO: Keep Forms Minimal
- ASK only for required fields. Every additional field reduces the conversion rate.
- MARK required fields clearly.
- USE clear field labels, not placeholders as the only labels.
- PROVIDE clear error messages directly at the affected field.
- PRESERVE correctly filled fields when errors occur.
- **Rationale**: Forms are conversion gates. Every hurdle costs completions.

### DO: Design Error States
- CREATE custom 404 pages with navigation to useful content.
- PROVIDE clear feedback on every user action (success, error, loading).
- PREVENT auto-playing videos or audio.
- NEVER show empty states without guidance for next steps.
- **Rationale**: Errors are inevitable, but frustration from poor error handling is not.

### DO: Make Content Scannable
- STRUCTURE text with subheadings, lists, tables, and visual anchor points.
- LIMIT line lengths to 8-10 words per line.
- USE left-aligned text (no justified text on the web).
- SET body text font size to at least 18px.
- USE text formatting (bold, color, size) for visual hierarchy.
- **Rationale**: Reading on screen is 25% slower than on paper. Users scan before they read.

### DON'T: Introduce Unnecessary Complexity
- AVOID unnecessary animations, frames, and pop-ups.
- AVOID underlines except for links.
- AVOID generic stock photos that convey no information.
- AVOID hidden or unexpected navigation.
- **Rationale**: Every element that does not contribute to task completion is noise.

### DON'T: Ignore Load Times
- KEEP load times under 3 seconds. Every additional second increases the bounce rate.
- USE descriptive URLs.
- OPTIMIZE images and media for fast delivery.
- **Rationale**: Performance is the first usability hurdle. Slow pages are not used.

## Patterns

### Pattern: Heuristic Evaluation (Nielsen)
**When**: During every design review or quality assurance pass.
**What**: Systematically evaluate against the 10 usability heuristics:
1. Visibility of system status
2. Match between system and the real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose, and recover from errors
10. Help and documentation

### Pattern: Progressive Disclosure
**When**: With complex content or many options.
**What**: Show only the essentials first. Offer "Learn more" options for details. Reduce initial cognitive load.
**Example**: FAQ accordions, expandable product details, multi-step forms.

### Pattern: Confirmation Dialog
**When**: For destructive or irreversible actions.
**What**: Require explicit confirmation before deleting, canceling, or submitting. Clearly state what will happen. Always provide a cancel option.

### Pattern: Inline Validation
**When**: For forms with more than 3 fields.
**What**: Validate input immediately on field blur. Show success (green checkmark) and errors (red hint with correction suggestion) directly at the field.

### Pattern: Breadcrumb Orientation
**When**: For websites with more than 2 hierarchy levels.
**What**: Show the current path relative to the overall structure. The current page is the last element and not a link. Begin with the home page.

### Pattern: Social Proof for Conversion
**When**: On landing pages, product pages, and contact pages.
**What**: Place testimonials, reviews, customer counts, or logos near the CTA. Use real, verifiable statements.

## Anti-Patterns

### Anti-Pattern: Mystery Meat Navigation
**Problem**: Navigation without recognizable links or with cryptic icons without labels.
**Why it's bad**: Users must guess where a click leads. Increased bounce rate.
**Solution**: Clear, descriptive link labels. Always combine icons with text labels.

### Anti-Pattern: Form Overkill
**Problem**: Too many fields, unnecessary required fields, multi-page forms without a progress indicator.
**Why it's bad**: Every additional field reduces the completion rate by approximately 5-10%.
**Solution**: Only necessary fields. For multi-step forms: display a progress bar.

### Anti-Pattern: Auto-Play Media
**Problem**: Videos or audio start automatically on page visit.
**Why it's bad**: Disturbs users in public spaces, consumes data, is disrespectful.
**Solution**: Always load media in a paused state. Display the play button prominently.

### Anti-Pattern: False Affordance
**Problem**: Elements look clickable but are not (or vice versa).
**Why it's bad**: Undermined user trust, increased frustration.
**Solution**: Buttons look like buttons, links look like links. No decorative elements with interaction styling.

### Anti-Pattern: Endless Scroll Pages Without Orientation
**Problem**: Very long pages without anchor links, table of contents, or back-to-top button.
**Why it's bad**: Users lose orientation and cannot find content again.
**Solution**: Table of contents at the top of the page, sticky navigation, back-to-top button from a defined scroll depth.

## Checklist

### Technical
- [ ] Load time under 3 seconds (measured with Lighthouse)
- [ ] Descriptive URLs without cryptic parameters
- [ ] No unnecessary animations or pop-ups
- [ ] Custom 404 page with onward navigation
- [ ] Clear feedback on all user actions
- [ ] Responsive design tested on all breakpoints
- [ ] No auto-play media

### Content & Design
- [ ] Common, unambiguous labels for menu items and buttons
- [ ] Font size at least 18px for body text
- [ ] Sufficient contrast (at least 4.5:1 for normal text)
- [ ] Consistent design (colors, fonts, styles) across all pages
- [ ] Text broken into scannable sections with subheadings
- [ ] Images with informational value, no decoration without purpose

### Navigation & Structure
- [ ] Functional, intuitive main menu
- [ ] Breadcrumbs for more than 2 levels
- [ ] Links consistently styled
- [ ] Search function from approximately 100 subpages
- [ ] Logo linked to home page
- [ ] All links reachable and functional

### Forms
- [ ] Only necessary fields present
- [ ] Required fields clearly marked
- [ ] Clear field labels (not just placeholders)
- [ ] Inline error messages directly at the field
- [ ] Correct inputs preserved on error
- [ ] Success confirmation after submission

### Testing
- [ ] Heuristic evaluation against Nielsen heuristics completed
- [ ] Tested on different devices and browsers
- [ ] A/B test planned for key conversion elements
- [ ] Heatmap analysis set up for main pages

## Cross-References

- [02-ux-design.md](02-ux-design.md) -- UX design as the overarching discipline that encompasses usability
- [05-accessibility.md](05-accessibility.md) -- Accessibility as a component of usability
- [07-responsive-design.md](07-responsive-design.md) -- Responsive design as a technical prerequisite for cross-device usability
- [08-navigation.md](08-navigation.md) -- Navigation as a central usability element
- [03-typography.md](03-typography.md) -- Typography rules for readability and content usability

## Sources

- webdesign-journal.de: "Usability -- How to Design a User-Friendly Website" (primary source for criteria, checklists, best practices)
- webdesign-journal.de: "Usability & UX Methods" (UX process, testing methods, heuristic evaluation)
- DIN EN ISO 9241 (referenced in WDJ articles: effectiveness, efficiency, satisfaction)
- Steve Krug: "Don't Make Me Think" (referenced as a foundational usability work)
