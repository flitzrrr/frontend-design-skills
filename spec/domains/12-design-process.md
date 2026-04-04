# Domain: Design Process

> Briefing, concept development, wireframing, prototyping, visual design, review, and handoff -- the structured path from requirements to finished design.

## Principles

1. **Structure creates space for creativity.** A systematic process is not a creativity killer -- it prevents creative energy from evaporating into disorientation.
2. **The briefing is half the battle.** Projects rarely fail in execution. They fail due to unclear or incomplete briefings.
3. **Diverge, then converge.** Every phase has an exploratory part (opening up options) and an evaluative part (assessing and narrowing down options).
4. **User-centricity is non-negotiable.** Design that only pleases the client but ignores the user has failed.
5. **Differentiation before convention.** The status quo (same layouts, same color palettes) is the easy path. Good design requires the courage to deliberately break conventions where it serves the user.
6. **Iteration over perfection.** Better to show early and gather feedback than to polish in isolation for too long.
7. **Documentation is not an afterthought.** Design decisions that are not documented get lost during implementation.

## Rules

### DO: Capture and validate the briefing systematically
A complete briefing contains:
- **Current State:** What already exists? Why is it no longer sufficient?
- **Goals:** What should the website/design specifically achieve? (stated in measurable terms)
- **Target Audience:** Who are the users? (reference to Customer Journey domain)
- **Constraints:** Budget, timeline, technical requirements, corporate design guidelines.
- **Competition:** What are competitors doing? What should be deliberately different?
- **Success Criteria:** How will success be measured?

Review every briefing for contradictions, gaps, and implicit assumptions before the concept phase begins.

### DO: Follow the 7 steps of the design process
1. **Briefing & Research** -- Clarify requirements, gather data, analyze competition.
2. **Strategy & Concept** -- Establish positioning, information architecture, and content strategy.
3. **Wireframing** -- Structural layouts without visual design. Focus on hierarchy and user flow.
4. **Visual Design** -- Apply colors, typography, imagery, and design grid.
5. **Prototyping** -- Create interactive prototypes that simulate real user flows.
6. **Review & Testing** -- Usability tests, accessibility checks, stakeholder feedback.
7. **Handoff & Documentation** -- Structured handover to development with style guide and specifications.

### DO: Use moodboards as a decision-making tool
- Create at least 2 visually distinct moodboard directions.
- Present them to the client as a basis for decision-making BEFORE proceeding to visual design.
- Moodboards are a discussion tool, not end products.

### DO: Get wireframe approval before visual design
- Wireframes clarify structure, hierarchy, and user flow.
- Approval at the wireframe level prevents costly structural changes during visual design.
- Deliberately keep wireframes free of color and imagery so the focus remains on structure.

### DON'T: Jump from briefing straight to visual design
- Without a concept phase, designs emerge that look attractive but fail strategically.
- The temptation is strong, especially under time pressure. Resist it.

### DON'T: Complete the design in isolation
- Show intermediate results early and regularly.
- The longer you work without feedback, the greater the risk of going in the wrong direction.

### DON'T: Adopt trends blindly
- Dribbble and Behance trends are inspiration, not a blueprint.
- Every design element must be justified by a user need or brand strategy.
- If a trend element provides no measurable added value, leave it out.

### DON'T: Hand off without documentation
- A Figma link alone is not a handoff.
- Document: spacing, interaction behavior, responsive behavior, edge cases, loading states.

## Patterns

### Pattern: Double Diamond
**When:** For every non-trivial design project.
**Structure:**
- **Diamond 1 (Understand the problem):** Discover (research broadly) -> Define (formulate the problem precisely).
- **Diamond 2 (Develop the solution):** Develop (generate ideas) -> Deliver (execute the best solution).
**Result:** Confidence that the right problem is being solved before the solution is elaborated.

### Pattern: Design Sprint (5 Days)
**When:** When a validated solution for a specific problem is needed quickly.
**Structure:** Mon: Understand, Tue: Sketch, Wed: Decide, Thu: Prototype, Fri: Test.
**Result:** Validated prototype in one week.

### Pattern: Styleguide-First
**When:** For large-scale projects with multiple pages or components.
**Structure:** Define the design system first (colors, typography, spacing, components), then assemble pages from it.
**Result:** Consistency, scalability, faster page construction.

### Pattern: Content-First Design
**When:** Always. No design without real or realistic content.
**Structure:** Create text and image concepts BEFORE the layout. Design responds to content, not the other way around.
**Result:** Layouts that actually work with real content, rather than with Lorem Ipsum.

### Pattern: Stakeholder Alignment Workshop
**When:** At project kickoff, when multiple decision-makers are involved.
**Structure:** 90-minute workshop covering goals, target audiences, expectations, and no-gos. Document the outcome in writing.
**Result:** All decision-makers share the same understanding. Later conflicts are minimized.

## Anti-Patterns

### Anti-Pattern: Frankenstein Design
**Problem:** Elements from various trends, references, and stakeholder requests are thrown together.
**Consequence:** A design without clear identity or consistency.
**Solution:** Define one visual direction and maintain it consistently.

### Anti-Pattern: Design by Committee
**Problem:** Every stakeholder has equal say in shaping the design.
**Consequence:** Compromise-driven design that serves no one.
**Solution:** Define a clear decision-making structure. Collect feedback, but one person decides.

### Anti-Pattern: Pixel-Perfect Waterfall
**Problem:** Every page is designed to pixel-perfection before the next one begins.
**Consequence:** No room for iteration; late insights cannot be incorporated.
**Solution:** Build the system first (components, grid, rules), then assemble pages.

### Anti-Pattern: The Neglected Mobile Experience
**Problem:** Desktop design is created first; mobile is an afterthought, scaled down.
**Consequence:** The mobile user experience suffers. Content does not fit, interactions do not work.
**Solution:** Mobile-first or at least simultaneous responsive design.

### Anti-Pattern: Lorem-Ipsum Design
**Problem:** Layouts are designed with placeholder text.
**Consequence:** The design works only with idealized text lengths. Real content breaks layouts.
**Solution:** Content-first: use real or realistic text. When content is not yet available, use representative substitute text with realistic lengths.

### Anti-Pattern: Feature Creep
**Problem:** New requirements are continuously added during the design process.
**Consequence:** Timeline explodes, focus is lost, quality drops.
**Solution:** Lock the scope in phase 1 (briefing). New requirements go into the backlog for version 2.

## Checklist

- [ ] Briefing complete and reviewed for contradictions
- [ ] Target audiences/personas defined (reference to Domain 11)
- [ ] Competitive analysis conducted
- [ ] Information architecture and page structure established
- [ ] At least 2 moodboard directions presented
- [ ] Wireframes created and approved
- [ ] Design system defined (colors, typography, spacing, components)
- [ ] Visual design created based on the system
- [ ] Responsive behavior defined for all breakpoints
- [ ] Interactive prototype created for core user flows
- [ ] Usability test conducted with at least 3 users
- [ ] Accessibility check passed (see Domain Accessibility)
- [ ] Handoff documentation created (spacing, behavior, edge cases)
- [ ] Style guide/design system documentation up to date

## Cross-References

- `11-customer-journey.md` -- The journey defines which user flows the design must support.
- `13-ai-design-workflow.md` -- AI tools support multiple phases of the process.
- `14-landing-pages.md` -- Landing pages follow the same process with a focus on conversion.
- `15-website-audit-relaunch.md` -- Audit and relaunch initiate the design process with analysis.

## Sources

- WDJ: Der Designprozess neu gedacht (webdesign-journal.de)
- WDJ: Briefing richtig erstellen (webdesign-journal.de)
- WDJ: Website-Konzept -- 8 Schritte (webdesign-journal.de)
- WDJ: Usability- & UX-Methoden (webdesign-journal.de)
