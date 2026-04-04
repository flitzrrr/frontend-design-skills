# Domain: Customer Journey

> Personas, touchpoint mapping, phase model, onboarding, and customer retention.

## Principles

1. **Customer perspective before business perspective.** Every design decision starts with the user's needs, motivations, and questions -- not with the company's internal organizational structure.
2. **Touchpoints are experience moments.** Every point of contact generates emotions and influences purchase decisions. No touchpoint may be left to chance.
3. **The journey is not linear.** Users jump between phases, skip steps, and return to earlier stages. Designs must account for this non-linearity.
4. **Data before assumptions.** Personas and journey maps are based on research (analytics, interviews, surveys) -- not on gut feeling.
5. **The journey does not end at purchase.** Customer retention, referrals, and win-back are integral parts of every journey consideration.
6. **One goal per touchpoint.** Each point of contact pursues exactly one primary call to action. Multiple competing goals confuse the user.

## Rules

### DO: Create data-driven personas
- Combine web analytics, CRM data, support inquiries, and direct user interviews.
- Define per persona: demographic key data, goals, pain points, preferred channels, decision criteria.
- Regularly validate personas against real user data and update them at least annually.

### DO: Explicitly map the 5+1 phases
Every journey must address these phases:
1. **Awareness** -- The user recognizes a need or problem.
2. **Interest** -- They actively search for information and solutions.
3. **Evaluation** -- They compare options, read reviews, consult their network.
4. **Purchase Decision** -- They select an offer and complete the transaction.
5. **Customer Experience** -- They use the product and form an opinion.
6. **Retention** -- The company builds a long-term relationship.

### DO: Categorize touchpoints using EPOMS
- **Earned:** Reviews, recommendations, press coverage.
- **Paid:** Ads, sponsored posts, banner advertising.
- **Owned:** Website, blog, newsletter, physical store.
- **Managed:** Social media channels, app store presence.
- **Shared:** Forum posts, shared social media content.

### DO: Apply emotional journey mapping
- Capture the user's emotional state at each touchpoint (frustration, curiosity, trust, uncertainty).
- Flag critical points where negative emotions may lead to abandonment.
- Define specific measures to transform negative emotions into positive ones.

### DON'T: Invent personas from assumptions
- NEVER create personas without a data foundation. Fictional personas lead to design decisions that miss reality entirely.

### DON'T: View touchpoints in isolation
- A single touchpoint is always part of the overall journey. Never optimize one contact point without examining the impact on upstream and downstream points.

### DON'T: Treat B2B and B2C as equivalent
- B2B journeys have longer decision cycles, more decision-makers (buying center), and more strongly rational evaluation criteria. Use separate journey maps for B2B.

### DON'T: Create the journey once and then forget about it
- Markets, user behavior, and channels evolve. A journey map is a living document.
- Validate the map at least biannually against current analytics data and customer feedback.

### DO: Fully leverage internal data sources
Use all available internal sources for journey analysis:
- Web analytics (user flow, bounce rates, conversion paths)
- Social media monitoring (sentiment, questions, complaints)
- Email marketing analytics (open rates, click-through rates per segment)
- Support inquiries and complaints (recurring problems)
- Sales statistics (which products, which channels)
- Feedback from marketing, sales, and service teams (qualitative insights)

## Patterns

### Pattern: Customer Journey Map (Visualization)
**When:** At project kickoff and before every relaunch.
**Structure:** Horizontal axis = phases, vertical axis = touchpoints, emotions, channels, pain points, opportunities.
**Result:** A visual artifact that aligns all stakeholders on a shared understanding of the customer journey.

### Pattern: Onboarding Sequence
**When:** After the purchase decision or registration.
**Structure:**
1. Welcome message with a clear next step.
2. Step-by-step introduction to core features (max. 3 steps).
3. Enable a first success experience within 60 seconds.
4. Follow-up after 24 hours and 7 days.
**Result:** Reduced drop-off rate, higher engagement.

### Pattern: Micro-Conversion Chain
**When:** When the main conversion is too far removed from the initial contact.
**Structure:** Define 3-5 smaller intermediate goals (e.g., newsletter signup, whitepaper download, webinar registration) that progressively guide the user closer to the main conversion.
**Result:** Measurable progress and opportunity for nurturing communication.

### Pattern: Re-Engagement Loop
**When:** When existing customers become inactive.
**Structure:** Trigger-based communication (e.g., 30 days of inactivity), personalized offer, easy re-entry, feedback request.
**Result:** Reactivated customers, insights into churn reasons.

### Pattern: Persona Validation Loop
**When:** When personas are based on assumptions or have not been updated in more than 6 months.
**Structure:**
1. Translate existing persona hypotheses into an interview guide.
2. Conduct 5-8 qualitative interviews with real customers.
3. Cross-reference results against analytics data (devices, session duration, landing pages).
4. Update or discard the persona.
**Result:** Data-backed personas instead of wishful thinking.

### Pattern: Touchpoint Audit
**When:** Before every relaunch or when conversion rates are declining.
**Structure:**
1. Capture all active touchpoints in a matrix (channel, phase, owner, KPI).
2. Walk through each touchpoint from the user's perspective and rate it (1-5 stars).
3. Identify gaps: Which phases have too few or too weak touchpoints?
4. Prioritize the top 3 optimizations.
**Result:** Clear picture of the touchpoint landscape with concrete action items.

### Pattern: Journey-Based Content Mapping
**When:** During content strategy development for a website or blog.
**Structure:**
- Assign each existing and planned piece of content to a journey phase.
- Identify phases without content (content gaps).
- Prioritize new content by phase and business impact.
**Result:** A content plan that covers the entire journey rather than just the awareness phase.

## Anti-Patterns

### Anti-Pattern: The Org-Chart Website
**Problem:** The website structure mirrors the department structure rather than the customer journey.
**Consequence:** Users must understand the company's internal logic to find information.
**Solution:** Structure the website along user needs and journey phases.

### Anti-Pattern: Touchpoint Overkill
**Problem:** Too many contact points served simultaneously without setting priorities.
**Consequence:** Inconsistent brand experience, diluted resources, generic content.
**Solution:** Prioritize touchpoints by impact and feasibility. Better 5 excellent ones than 20 mediocre ones.

### Anti-Pattern: The Forgotten Post-Purchase Phase
**Problem:** All energy flows into acquisition; the customer experience after purchase is neglected.
**Consequence:** High churn, no referrals, poor reviews.
**Solution:** Dedicate at least 30% of journey design effort to phases 5 and 6.

### Anti-Pattern: Copy-Paste Personas
**Problem:** Generic personas adopted from templates without project-specific data.
**Consequence:** Design decisions based on cliches rather than real user needs.
**Solution:** Every persona must contain at least 3 project-specific data points.

## Checklist

- [ ] At least 2 data-driven personas defined
- [ ] All 5+1 journey phases documented
- [ ] Touchpoints categorized using EPOMS
- [ ] Emotional states captured per phase
- [ ] Pain points and opportunities identified per touchpoint
- [ ] Clear call to action defined per touchpoint
- [ ] Onboarding sequence designed for new customers
- [ ] Customer retention measures planned for the post-purchase phase
- [ ] Journey map created as a visual artifact
- [ ] B2B-specific journey considered separately (if applicable)
- [ ] KPIs defined per phase (Awareness: Reach, Interest: CTR, etc.)
- [ ] Journey validated against real analytics data

## Cross-References

- `12-design-process.md` -- The customer journey informs the briefing and concept phase.
- `14-landing-pages.md` -- Landing pages are central touchpoints in the journey.
- `15-website-audit-relaunch.md` -- Journey analysis is a core component of every relaunch audit.

## Sources

- WDJ: Customer Journey erstellen (webdesign-journal.de/customer-journey/)
- WDJ: Landingpages erstellen -- Section on Customer Journey and Touchpoints
- WDJ: Website-Konzept -- Section on Target Audience Analysis
- WDJ: Website-Relaunch -- Sections on Company Analysis and Target Audience Analysis
