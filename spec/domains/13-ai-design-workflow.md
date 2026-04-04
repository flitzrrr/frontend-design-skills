# Domain: AI Design Workflow

> Integration of AI tools into the design process, prompting for designers, creative AI usage, and the limits of machine creativity.

## Principles

1. **AI is an assistant, not an autopilot.** You retain control over direction, decisions, and quality. AI accelerates individual steps but replaces neither strategy nor judgment.
2. **The workflow decides, not the tool.** Those who deploy AI without a clear process get random results. Define in advance which phase AI supports and which it does not.
3. **Prompting is briefing.** The same principles that apply to a good client briefing apply to communicating with AI: context, role, task, format, tone.
4. **Combinatorial strength, conceptual weakness.** AI interpolates between known patterns (combinatorial creativity). The deliberate break with conventions (conceptual creativity) comes from humans.
5. **Transparency toward clients.** Communicate openly where and how AI is used in a project. Concealed AI usage erodes trust.
6. **Every AI output is a draft.** No AI output goes into production unchecked. Every result goes through a human review.

## Rules

### DO: Deploy AI purposefully per design phase

| Phase | AI Application | Human Decides |
|---|---|---|
| Briefing | Analyze the briefing for gaps and contradictions, generate questions | Which questions are relevant and should be asked |
| Research | Describe industry patterns, provide competitive overview | Which insights are relevant |
| Personas | Sharpen assumptions, check plausibility | Final persona definition |
| Concept/Ideation | Generate moodboard variants, apply creative techniques (SCAMPER) | Which direction to pursue |
| Visual Design | Suggest color palettes, generate font combinations, draft microcopy | Composition, consistency, final design |
| Review | Obtain critical assessment, check accessibility, proofread copy | Whether feedback is implemented |
| Handoff | Generate documentation templates, draft style guide text | Content accuracy and completeness |

### DO: Structure the prompt like a briefing
An effective prompt contains 5 elements:
1. **Role:** Who should the AI be? ("You are an experienced UX designer...")
2. **Context:** What is the situation? (Project, industry, target audience)
3. **Task:** What exactly should be done? (precise, one task per prompt)
4. **Format:** In what form should the result be delivered? (list, table, prose)
5. **Constraints:** What should NOT happen? (restrictions, style guidelines)

### DO: Prompt iteratively instead of one-shot
- Start with a rough prompt, evaluate the result, refine.
- Use follow-up prompts: "Make it more formal", "Reduce to 3 variants", "Justify your choice".
- A chain of prompts > one perfect prompt.

### DO: Use AI as a sparring partner during review
- Describe a finished design in words and request a critical assessment.
- Ask about: misunderstandings, unclear elements, barriers to access, missing information.
- The act of formulating the description alone often reveals weaknesses.

### DO: Evaluate AI-generated images based on context
- **Suitable:** Abstract backgrounds, generic illustrations, concept visualizations, presentations.
- **Unsuitable:** Authentic company photography, portraits, brand-specific imagery.
- Clearly communicate to the client what is placeholder material and what is final.

### DON'T: Use AI as a last resort when out of ideas
- If all AI-generated variants feel generic, the problem is not the AI but the missing concept.
- Go back to the strategy phase and sharpen the direction before generating further.

### DON'T: Adopt AI output without contextual review
- AI knows no company history, no market context, and no desired customer sentiment.
- Every AI result must be checked against the briefing, brand, and target audience.

### DON'T: Recycle prompts across projects
- Identical prompts in different projects lead to interchangeable results.
- Always adapt prompts to the specific project context.

### DON'T: Use AI as a substitute for user testing
- AI can generate hypotheses but cannot simulate real user reactions.
- Usability tests with real people remain mandatory.

## Patterns

### Pattern: Briefing Analysis Prompt
**When:** At project kickoff, after receiving the client briefing.
**Prompt Structure:** "Here is a project briefing for [project type]. Identify open questions, unclear requirements, and points that need clarification before work begins."
**Result:** Structured list of questions for the next client meeting.

### Pattern: Moodboard Divergence
**When:** Early concept phase, when visual directions are being explored.
**Approach:**
1. Generate 15-20 visual variants using image generators (Midjourney, Firefly) along different moods.
2. Curate down to 2-3 directions.
3. Present as a basis for decision-making, not as a final result.
**Result:** Faster positioning, broader spectrum of options.

### Pattern: SCAMPER Prompt Chain
**When:** When an existing idea needs to be developed further.
**Approach:** Ask the AI to examine an idea through each SCAMPER lens: Substitute, Combine, Adapt, Modify, Put to other use, Eliminate, Reverse.
**Result:** Unexpected variations and new directions of thinking.

### Pattern: Copy Refinement Loop
**When:** For microcopy, button labels, error messages, headlines.
**Approach:**
1. Describe the context, tone, and function of the element.
2. Have 5 variants generated.
3. Select the best one and refine in a follow-up.
**Result:** Consistent, well-crafted copy without significant time investment.

### Pattern: AI Review Session
**When:** After completing the visual design, before handoff.
**Approach:**
1. Describe the design in detail in words (structure, color choices, typography, user flow).
2. Request a critical assessment regarding clarity, accessibility, and consistency.
3. Use the response as a checklist for final adjustments.
**Result:** Fresh perspective on your own design, uncovering blind spots.

### Pattern: Documentation Accelerator
**When:** During the handoff phase.
**Approach:** Describe the design decisions and have a structured documentation template generated (spacing, color system, type hierarchy, component behavior).
**Result:** Documentation framework in minutes instead of hours.

## Anti-Patterns

### Anti-Pattern: The AI Uniformity Trap
**Problem:** All projects look the same because the same AI tools are used with similar prompts.
**Consequence:** Interchangeable designs without differentiation.
**Solution:** Always treat AI output as raw material, never as a final result. Your own design signature must remain recognizable.

### Anti-Pattern: The Prompt Perfectionist
**Problem:** Spending hours crafting the perfect prompt instead of working iteratively.
**Consequence:** Time wasted, frustration, no better outcome.
**Solution:** Start with an 80% prompt and refine in 2-3 iterations.

### Anti-Pattern: AI as an Excuse for Lacking Expertise
**Problem:** "The AI did it that way" as justification for design decisions.
**Consequence:** Loss of professional credibility and client trust.
**Solution:** Every decision must be justifiable by the designer, regardless of whether AI was involved.

### Anti-Pattern: Feature-Hype-Driven Adoption
**Problem:** Immediately integrating every new AI feature into the workflow without evaluating whether it adds value.
**Consequence:** Unnecessary tool switching, distraction, inconsistent processes.
**Solution:** Evaluate new features in a test project before incorporating them into the production workflow.

## Checklist

- [ ] AI usage explicitly planned per design phase (where YES, where NO)
- [ ] Prompts contain role, context, task, format, and constraints
- [ ] AI-generated content is documented as such internally
- [ ] Every AI output has been checked against the briefing and brand values
- [ ] AI-generated images are clearly labeled as concept material or final
- [ ] Client is informed about AI usage
- [ ] AI review session conducted before handoff
- [ ] Usability tests with real users planned (not replaced by AI)
- [ ] Design documentation created with AI support and manually reviewed
- [ ] Own design signature recognizable in the final result

## Cross-References

- `12-design-process.md` -- The AI workflow is an extension, not a replacement for the design process.
- `11-customer-journey.md` -- AI can accelerate persona development and touchpoint analysis.
- `14-landing-pages.md` -- AI-generated text and images must be reviewed against landing page standards.
- `15-website-audit-relaunch.md` -- AI tools can support the analysis of existing websites.

## Sources

- WDJ: KI-Workflow fuer Designer (webdesign-journal.de)
- WDJ: Prompting fuer Kreative (webdesign-journal.de)
- WDJ: Kann KI kreativ sein? (webdesign-journal.de)
- WDJ: KI im Webdesign (webdesign-journal.de)
