---
type: planning
entity: phase
plan: "webdesign-skills-platform"
phase: 4
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Phase 4: Skill Creation (All Design Domains)

> Part of [webdesign-skills-platform](../plan.md)

## Objective

Author all design domain skills by transforming the Enterprise Design Specification into concrete, actionable AI skills that agents can use when building, reviewing, or advising on web design.

## Scope

### Includes

**15 Domain Skills (one per design domain):**

1. `ui-design` -- Layout, components, visual hierarchy, grid systems, spacing
2. `ux-design` -- User research, interaction patterns, information architecture, user flows
3. `web-typography` -- Font selection/pairing, sizing scales, line height, responsive type
4. `color-theory` -- Palettes, contrast ratios, color psychology, dark/light themes
5. `accessibility` -- WCAG compliance, BFSG, semantic HTML, ARIA, keyboard nav, testing
6. `usability` -- Heuristic evaluation, conversion optimization, form design, error handling
7. `responsive-design` -- Breakpoints, fluid layouts, mobile-first, container queries
8. `navigation-design` -- Menu patterns, breadcrumbs, search, IA, user flow optimization
9. `images-media` -- Image selection, optimization, SVG, icons, lazy loading, art direction
10. `branding-identity` -- Brand strategy, visual identity, positioning, voice/tone
11. `customer-journey` -- Persona creation, touchpoint mapping, onboarding/offboarding
12. `design-process` -- Briefing, concept, wireframing, prototyping, stakeholder handoff
13. `ai-design-workflow` -- KI integration, prompting for designers, creative AI use
14. `landing-pages` -- Conversion structure, CTA design, above-the-fold, A/B testing
15. `website-audit` -- Analysis, relaunch planning, performance, SEO basics

**From 21st.dev (component/agent layer):**
16. `component-patterns` -- Modern UI component selection, composition, theming
17. `agent-ui-design` -- Chat interfaces, agent UX, streaming UI, tool visualization

**From global design sources (trends/patterns):**
18. `design-trends` -- Current award-winning patterns, emerging techniques (Awwwards/CSSDA/Godly)
19. `ui-patterns` -- Proven real-world interaction patterns from shipped products (Mobbin)
20. `visual-direction` -- Color/typography/layout trend intelligence (Dribbble/Behance)

**Plus 1 meta-skill:**
21. `webdesign-review` -- Comprehensive design review skill that orchestrates all domain skills

### Excludes (deferred to later phases)

- Scheduled updates (Phase 5)
- Gallery-specific skills (out of scope)

## Prerequisites

- [ ] Phase 2 complete: Enterprise Design Spec available
- [ ] Phase 3 complete: skill architecture and templates ready
- [ ] Content map linking spec sections to source articles

## Deliverables

- [ ] 21 skills in `skills-src/`, each containing:
  - `SKILL.md` (< 500 lines) with frontmatter + actionable instructions
  - `references/` directory with detailed domain knowledge
  - Checklists, patterns, anti-patterns per domain
- [ ] All skills built to all target tools via `scripts/build-skills.py`
- [ ] Validation report: all skills pass Agent Skills spec validation

## Acceptance Criteria

- [ ] Each skill has clear trigger description (when to activate)
- [ ] Each SKILL.md contains: purpose, step-by-step workflow, checklists, examples
- [ ] References contain detailed knowledge without bloating SKILL.md
- [ ] Skills are in German (matching source content)
- [ ] Meta-skill `webdesign-review` correctly references and orchestrates domain skills
- [ ] All 21 skills validate against Agent Skills spec
- [ ] Build produces valid output for all 6 target tools

## Dependencies on Other Phases

| Phase | Relationship | Notes |
|-------|-------------|-------|
| 2 | blocked-by | Spec is the source for skill content |
| 3 | blocked-by | Architecture defines skill format and structure |
| 5 | parallel | Evolution pipeline will update these skills |

## Notes

Skill authoring priority (highest value first):
1. `webdesign-review` (meta-skill, immediate practical value)
2. `ui-design`, `ux-design` (core design skills)
3. `web-typography`, `color-theory`, `accessibility` (high-impact detail skills)
4. `responsive-design`, `navigation-design`, `usability` (implementation skills)
5. Remaining domains

Each skill should be opinionated and prescriptive -- not "consider X" but "do X because Y".
