# Enterprise Design Specification

> Version 1.0 | Date: 2026-04-04

## Purpose

This specification codifies web design knowledge from 12 curated sources (809 pages, 8.1 MB) into binding, machine-readable design rules. It serves as the **Single Source of Truth** for AI agents building frontends, evaluating designs, or making UX/UI decisions.

## Usage Guide for AI Agents

1. **Entry point**: Read this document as an index. Each domain has its own file under `domains/`.
2. **Determine task type**: Identify which domains are relevant to your task (see dependency map).
3. **Read domain files**: Each domain file follows a uniform structure: principles, rules, patterns, anti-patterns, checklist, cross-references, sources.
4. **Apply rules**: Rules are formulated as DO/DON'T. They are binding, not optional.
5. **Use checklists**: Review the relevant checklists before completing a task.
6. **Follow cross-references**: Design decisions almost always affect multiple domains simultaneously.

## Domain Index

| No. | Domain | File | Focus |
|-----|--------|------|-------|
| 01 | UI Design | [domains/01-ui-design.md](domains/01-ui-design.md) | Layouts, components, visual hierarchy, grids |
| 02 | UX Design | [domains/02-ux-design.md](domains/02-ux-design.md) | User research, interaction patterns, information architecture |
| 03 | Typography | [domains/03-typography.md](domains/03-typography.md) | Font selection, pairing, sizing, web typography rules |
| 04 | Color Theory | [domains/04-color-theory.md](domains/04-color-theory.md) | Color models, palettes, contrast, accessibility |
| 05 | Accessibility | [domains/05-accessibility.md](domains/05-accessibility.md) | WCAG, BFSG, inclusive design, testing |
| 06 | Usability | domains/06-usability.md | Heuristics, test methods, conversion optimization |
| 07 | Responsive Design | domains/07-responsive-design.md | Breakpoints, fluid layouts, mobile-first |
| 08 | Navigation | domains/08-navigation.md | Patterns, IA, menu types, user flows |
| 09 | Images & Media | domains/09-images-media.md | Selection, optimization, SVG, icons |
| 10 | Branding | domains/10-branding.md | Identity, positioning, voice, consistency |
| 11 | Customer Journey | domains/11-customer-journey.md | Touchpoints, personas, onboarding |
| 12 | Design Process | domains/12-design-process.md | Briefing, concept, wireframing, prototyping, handoff |
| 13 | AI in Design | domains/13-ai-design-workflow.md | Workflow integration, prompting, creative AI |
| 14 | Landing Pages | domains/14-landing-pages.md | Conversion, structure, CTA, above-the-fold |
| 15 | Website Analysis & Relaunch | domains/15-website-audit-relaunch.md | Audit, migration, performance |
| 16 | Design Trends | domains/16-design-trends.md | Award-winning patterns, emerging techniques |
| 17 | UI Patterns | domains/17-ui-patterns.md | Proven interaction patterns from real products |
| 18 | Visual Direction | domains/18-visual-direction.md | Color, typography, and layout trends from the community |
| 19 | Component Architecture | domains/19-component-architecture.md | Modern UI components, theming, composition |

## Dependency Map (Domains)

```
01-UI-Design ──────> 03-Typography, 04-Color-Theory, 05-Accessibility,
                     06-Usability, 07-Responsive, 16-Trends, 19-Components
02-UX-Design ──────> 01-UI-Design, 05-Accessibility, 06-Usability,
                     08-Navigation, 11-Customer-Journey, 12-Design-Process
03-Typography ─────> 01-UI-Design, 04-Color-Theory, 05-Accessibility,
                     07-Responsive, 10-Branding
04-Color-Theory ───> 01-UI-Design, 03-Typography, 05-Accessibility,
                     10-Branding, 18-Visual-Direction
05-Accessibility ──> 01-UI-Design, 03-Typography, 04-Color-Theory,
                     06-Usability, 07-Responsive, 08-Navigation
06-Usability ──────> 02-UX-Design, 03-Typography, 05-Accessibility,
                     07-Responsive, 08-Navigation
07-Responsive ─────> 03-Typography, 05-Accessibility, 06-Usability,
                     08-Navigation, 09-Images-Media
08-Navigation ─────> 05-Accessibility, 06-Usability, 07-Responsive
09-Images-Media ───> 01-UI-Design, 04-Color-Theory, 05-Accessibility,
                     07-Responsive, 10-Branding
10-Branding ───────> 01-UI-Design, 03-Typography, 04-Color-Theory,
                     06-Usability, 09-Images-Media
11-Customer-Journey > 12-Design-Process, 14-Landing-Pages,
                     15-Audit-Relaunch
12-Design-Process ─> 11-Customer-Journey, 13-AI-Workflow,
                     14-Landing-Pages, 15-Audit-Relaunch
13-AI-Workflow ────> 12-Design-Process, 11-Customer-Journey,
                     14-Landing-Pages, 15-Audit-Relaunch
14-Landing-Pages ──> 11-Customer-Journey, 12-Design-Process,
                     13-AI-Workflow, 15-Audit-Relaunch
15-Audit-Relaunch ─> 11-Customer-Journey, 12-Design-Process,
                     13-AI-Workflow, 14-Landing-Pages
16-Trends ─────────> 03-Typography, 05-Accessibility,
                     17-UI-Patterns, 18-Visual-Direction
17-UI-Patterns ────> 16-Trends, 18-Visual-Direction,
                     19-Components
18-Visual-Direction > 03-Typography, 16-Trends, 17-UI-Patterns
19-Components ─────> 05-Accessibility, 16-Trends,
                     17-UI-Patterns, 18-Visual-Direction
```

## Glossary

| Term | Definition |
|------|------------|
| Above-the-Fold | Visible area of a page without scrolling |
| ARIA | Accessible Rich Internet Applications -- attributes for screen readers |
| BFSG | Barrierefreiheitsstaerkungsgesetz (German Accessibility Reinforcement Act, effective 2025-06-28) |
| Breakpoint | CSS threshold triggering a responsive layout change |
| CTA | Call-to-Action -- prompt for user action |
| Customer Journey | Complete path of a user from first contact to conversion |
| Design Token | Named values (colors, sizes, spacing) for consistent design |
| Fluid Typography | Font size that scales seamlessly between breakpoints |
| Hero Section | Large, visually dominant area at the top of a page |
| IA | Information Architecture -- structuring content and navigation |
| Mobile-First | Design approach starting from the smallest viewport |
| POUR | Perceivable, Operable, Understandable, Robust (WCAG principles) |
| Persona | Fictional user profiles based on target audience research |
| Touchpoint | Point of contact between user and brand/product |
| UI Pattern | Proven interaction pattern (e.g., bento grid, split screen) |
| Viewport | Visible display area of the browser |
| Visual Hierarchy | Visual weighting of elements by importance |
| WCAG | Web Content Accessibility Guidelines (current 2.1/2.2) |
| Whitespace | Intentional empty space between design elements |

## Data Foundation

This specification is based on:

- **webdesign-journal.de**: 30+ expert guides across all design domains (primary knowledge source)
- **Awwwards, CSSDA, CSS Winner, Godly**: Award-winning websites and current patterns
- **Dribbble, Behance**: Visual trends and community directions
- **SiteInspire, Lapa.ninja, Land-book**: Curated website galleries
- **Mobbin**: Real UI patterns from shipped products
- **21st.dev**: Modern component architecture and agent UI patterns

---

*Generated on 2026-04-04. Next update scheduled after Phase 5 evolution pipeline.*
