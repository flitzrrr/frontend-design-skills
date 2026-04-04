# Domain: UX Design

> User research, interaction patterns, information architecture, UX methods

## Principles

### 1. The User Determines the Design -- Not the Designer
Every design decision must be guided by real user data. Assumptions without validation are speculation. User research is not an optional phase but the foundation.

### 2. Design Experiences, Not Surfaces
UX design goes beyond visual presentation. It encompasses the entire interaction a user has with a product -- from initial perception to long-term usage.

### 3. Simplicity Beats Completeness
One feature that every user understands is more valuable than ten features no one can find. Reduce complexity to the minimum that fulfills the user's purpose.

### 4. Emotions Are Measurable Success Factors
Positive user experiences generate trust, return visits, and referrals. Negative experiences cause churn and reputational damage. UX is not a soft factor -- it is directly business-critical.

### 5. Iteration Over Perfection
No design is optimal on the first attempt. Rapid prototypes, early testing, and continuous improvement lead to better outcomes than prolonged planning phases.

## Rules

### The 5 Planes of User Experience

- **DO**: Design UX according to the 5-plane model (Garrett): Strategy > Scope > Structure > Skeleton > Surface. Work from bottom to top -- never design the surface before strategy and structure are established.
- **DO**: At Plane 1 (Strategy), clearly define: Who are the users? What are their goals? What are the business goals?
- **DO**: At Plane 2 (Scope), prioritize features and content based on user needs, not stakeholder wishes.
- **DON'T**: Jump directly to visual design (Plane 5) without having defined the underlying planes.

### User Research

- **DO**: Conduct at least 5 user interviews or usability tests before beginning the design.
- **DO**: Create data-driven personas. Each persona requires: name, demographics, goals, pain points, usage context.
- **DO**: Use empathy maps as a quick format: What does the user think, feel, say, and do?
- **DON'T**: Create personas based on team assumptions. Each persona must be supported by at least 3 real data points.
- **DON'T**: Test only with colleagues or friends. Test with the actual target audience.

### Information Architecture (IA)

- **DO**: Structure content according to the user's mental model, not the organizational structure.
- **DO**: Conduct card sorting to validate the content structure.
- **DO**: Keep the navigation depth shallow: maximum 3 clicks to reach target content (3-click rule as a guideline, not a dogma).
- **DO**: Label navigation items in the user's language, not in corporate jargon.
- **DON'T**: Create mega menus with more than 7 main categories. This overwhelms working memory (Miller's Law: 7 plus/minus 2).

### Interaction Design

- **DO**: Provide immediate feedback for every user action (hover states, loading indicators, confirmations). Maximum wait time without feedback: 400ms.
- **DO**: Design error handling to be helpful: Tell the user WHAT went wrong and HOW to fix it.
- **DO**: Offer undo capabilities for destructive actions (delete, send). Minimum 5-second undo window.
- **DO**: Reduce the number of decisions per page. Hick's Law: Decision time increases logarithmically with the number of options.
- **DON'T**: Show error messages only after form submission. Real-time inline validation is the standard.
- **DON'T**: Use confirmation dialogs for trivial actions. Reserve them for irreversible or critical operations.

### Applying UX Laws

- **DO**: Observe Fitts's Law -- interactive elements must be large enough and close enough to the expected position. Minimum size for touch targets: 44x44px.
- **DO**: Observe Jakob's Law -- users spend most of their time on OTHER websites. Adhere to established conventions.
- **DO**: Observe the Doherty Threshold -- system responses under 400ms feel instantaneous. Beyond that, loading indicators are required.
- **DO**: Observe Postel's Law -- be generous in what you accept from the user, and strict in what you output.

### User Flows

- **DO**: Define a primary user flow (happy path) and at least 2 alternative paths (edge cases, error scenarios) for every page.
- **DO**: Document user flows as flowcharts with decision points, actions, and endpoints.
- **DO**: Validate user flows with real users before creating wireframes.
- **DON'T**: Design flows that lead users into dead ends (pages without a next action or way back).

## Patterns

### Progressive Disclosure
**When**: Complex content, long forms, extensive settings.
**Implementation**: Show only the essentials on the first level. Offer "Learn more" options for details. Multi-step forms instead of one long form.
**Benefit**: Reduces cognitive overload and lowers the entry barrier.

### Onboarding Flow
**When**: New users, complex applications, SaaS products.
**Implementation**: Maximum 3-5 steps. Progress indicator visible. Each step has a clear action. Offer a skip option. After completion: direct access to the core value of the product.

### Search-Centered Design
**When**: Content-heavy websites, e-commerce, knowledge bases.
**Implementation**: Prominent search bar (not a hidden magnifying glass icon). Autocomplete with instant results. Filter options by category. Zero-results page with alternative suggestions.

### Feedback Loop
**When**: Every user interaction.
**Implementation**: Visual feedback (hover, active state), system feedback (loading indicator), result feedback (success message). Haptic feedback on mobile (vibration for critical actions).

### Empty States
**When**: Empty lists, new accounts, no search results.
**Implementation**: Never show empty areas. Always provide: explanation + call to action. "You don't have any projects yet. Create your first project." Accompanied by a relevant illustration/icon.

## Anti-Patterns

### Feature Creep
Continuously adding features without validating existing ones. Result: a bloated, cluttered product. **Solution**: Every feature must address a validated user need. If fewer than 20% of users use a feature, remove or hide it.

### Assumption-Driven Design
Design decisions based on "I think the user wants..." **Solution**: At least 3 data points (analytics, interviews, tests) for every significant decision.

### The Happy Path Only
Designing only the ideal scenario while ignoring error cases. **Solution**: For every flow, define and design at least 3 error cases (empty data, network error, invalid input).

### Cognitive Overload
Too many options, too much text, too many interaction possibilities per page. **Solution**: Observe Miller's Law (7 plus/minus 2 chunks). One page = one primary goal.

### Ignoring Context
Same UX for all devices and contexts. **Solution**: Mobile users are often on the go, distracted, operating with one hand. Desktop users have more attention and screen space. Design context-dependently.

## Checklist

- [ ] Strategy plane defined: user goals and business goals documented?
- [ ] At least 3 data-driven personas created?
- [ ] User flows documented as flowcharts (happy path + edge cases)?
- [ ] Information architecture validated (card sorting or tree testing)?
- [ ] Navigation items labeled in user language (no internal jargon)?
- [ ] Navigation depth maximum 3 levels?
- [ ] Immediate feedback on every user action (under 400ms)?
- [ ] Error handling designed to be helpful (WHAT + HOW to fix)?
- [ ] Undo capability for destructive actions?
- [ ] Inline validation on forms?
- [ ] Empty states with explanation and call to action?
- [ ] Touch targets at least 44x44px?
- [ ] Maximum 7 main navigation items?
- [ ] Progressive disclosure applied for complex content?
- [ ] No feature without validated user need?

## Cross-References

- [01-UI Design](01-ui-design.md) -- Visual implementation of UX concepts
- [05-Accessibility](05-accessibility.md) -- Inclusive design as a UX cornerstone
- [06-Usability](06-usability.md) -- Testing methods and heuristics
- [08-Navigation](08-navigation.md) -- IA implementation in navigation structures
- [11-Customer Journey](11-customer-journey.md) -- UX in the overall context of the user journey
- [12-Design Process](12-design-process.md) -- UX methods in the project workflow

## Sources

- webdesign-journal.de: "User Experience Design -- Designing User Experiences" (primary source: 5-plane model, UX methods, success factors)
- webdesign-journal.de: "Usability -- How to Design a User-Friendly Website" (UX laws, interaction design)
- webdesign-journal.de: Referenced UX laws (Fitts, Miller, Doherty, Postel, Jakob's Law)
- Awwwards: Award-winning UX concepts (interaction patterns, progressive disclosure, onboarding flows)
- Dribbble: Trending SaaS/dashboard designs (empty states, onboarding, search patterns)
