---
type: documentation
entity: module
module: spec
version: 1
---

# Module: Enterprise Design Specification

## Purpose

The `spec/` directory contains the Enterprise Design Specification -- a comprehensive, English-language design knowledge base synthesized from 12 curated web design sources (809 pages, 8.1 MB). It serves as the single source of truth for AI agents building frontends, reviewing designs, or advising on UX/UI decisions. The specification is structured into 19 domains, each covering a distinct aspect of web design.

## Key Symbols

- `spec/design-spec.md` -- Master index document with domain table, dependency map, and glossary
- `spec/content-map.json` -- URL-to-domain mapping (52 entries), used by the evolution pipeline to determine which domains are affected by content changes
- `spec/domains/*.md` -- 19 individual domain files

## Structure

```
spec/
├── design-spec.md          # Master index (domain table, dependency map, glossary)
├── content-map.json        # URL -> domain ID mapping for evolution
└── domains/
    ├── 01-ui-design.md
    ├── 02-ux-design.md
    ├── 03-typography.md
    ├── 04-color-theory.md
    ├── 05-accessibility.md
    ├── 06-usability.md
    ├── 07-responsive-design.md
    ├── 08-navigation.md
    ├── 09-images-media.md
    ├── 10-branding.md
    ├── 11-customer-journey.md
    ├── 12-design-process.md
    ├── 13-ai-design-workflow.md
    ├── 14-landing-pages.md
    ├── 15-website-audit-relaunch.md
    ├── 16-design-trends.md
    ├── 17-ui-patterns.md
    ├── 18-visual-direction.md
    └── 19-component-architecture.md
```

Total: 3289 lines, 213 KB across all domain files.

## Dependencies

- **Upstream**: Scraped content in `data/scraped/` (raw material for synthesis)
- **Downstream**: `skills-src/` skills reference spec domains; `content-map.json` is consumed by `scripts/evolve.py`

## Data Flow

```
data/scraped/ (raw markdown)
    │
    │  [Manual AI synthesis]
    v
spec/domains/*.md (structured design rules)
    │
    │  Referenced by skill authors
    v
skills-src/*/SKILL.md (canonical skills)
```

## Domain File Structure

Each domain file follows a consistent structure:

1. **Prinzipien** -- Core design principles
2. **Regeln** -- Concrete DO/DON'T rules
3. **Patterns** -- Recommended design patterns
4. **Anti-Patterns** -- What to avoid
5. **Checkliste** -- Verification checklist
6. **Querverweise** -- Cross-references to related domains
7. **Quellen** -- Source references

## Domain Dependency Map

The spec includes a dependency map showing how the 19 domains interrelate. Key clusters:

- **Visual foundations**: UI Design (01), Typography (03), Color Theory (04), Accessibility (05)
- **User experience**: UX Design (02), Usability (06), Navigation (08), Customer Journey (11)
- **Responsive & media**: Responsive Design (07), Images & Media (09)
- **Strategy**: Branding (10), Design Process (12), AI Workflow (13), Landing Pages (14), Website Audit (15)
- **Trends & patterns**: Design Trends (16), UI Patterns (17), Visual Direction (18), Component Architecture (19)
