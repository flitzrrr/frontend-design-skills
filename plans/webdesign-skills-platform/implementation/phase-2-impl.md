---
type: planning
entity: implementation-plan
plan: "webdesign-skills-platform"
phase: 2
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Implementation Plan: Phase 2 - Enterprise Design Specification

> Implements [Phase 2](../phases/phase-2.md) of [webdesign-skills-platform](../plan.md)

## Approach

Synthesize 809 pages of scraped content (8.1 MB across 12 sources) into a structured Enterprise Design Specification. The spec is organized as a master index (`spec/design-spec.md`) plus 19 domain files (`spec/domains/*.md`). Each domain file distills scraped content into actionable, opinionated rules -- not summaries but prescriptive guidelines an AI agent can follow.

The spec is the single intermediate artifact between raw scrape data and skills. It must be machine-parseable (consistent headings) and human-readable.

## Affected Modules

| Module | Change Type | Description |
|--------|-------------|-------------|
| `spec/` | create | New directory with master spec + 19 domain files |
| `spec/domains/` | create | One file per design domain |
| `spec/content-map.json` | create | Maps scraped articles → spec sections |

## Required Context

| File | Why |
|------|-----|
| `plans/webdesign-skills-platform/phases/phase-2.md` | Phase scope, 19 domain list, acceptance criteria |
| Session tool-results/*.txt (31 files, 8.1 MB) | Raw scraped content to synthesize |
| `plans/webdesign-skills-platform/plan.md` | Global requirements (German language, machine-parseable) |

## Implementation Steps

### Step 1: Create directory structure

- **What**: Create `spec/` and `spec/domains/` directories
- **Where**: `/Users/Martin/git/design/spec/`
- **Why**: Establish output structure before writing content
- **Considerations**: None

### Step 2: Write master spec (design-spec.md)

- **What**: Create the master Enterprise Design Specification with: purpose statement, how-to-use guide for agents, domain index table (19 domains with links), cross-domain dependency map, glossary of key terms
- **Where**: `spec/design-spec.md`
- **Why**: Entry point for agents and humans navigating the spec
- **Considerations**: Keep under 200 lines -- this is an index, not content. Each domain gets its own file.

### Step 3: Write domain files (19 domains, batched)

Process domains in 4 batches, reading relevant scraped content for each batch:

**Batch A -- Core Design (domains 1-5):**
Read webdesign-journal.de UI/UX/Typo/Color/A11y articles, then write:
- `01-ui-design.md` -- from WDJ UI Design guide + award-winning site patterns
- `02-ux-design.md` -- from WDJ UX Design guide + Mobbin patterns
- `03-typography.md` -- from WDJ Typografie guide + font trend data
- `04-color-theory.md` -- from WDJ Farbenlehre guide + Dribbble/Behance trends
- `05-accessibility.md` -- from WDJ Barrierefreiheit + WCAG/BFSG guides

**Batch B -- Implementation Design (domains 6-10):**
Read WDJ usability/responsive/nav/images/branding articles, then write:
- `06-usability.md` -- from WDJ Usability guide + UX methods article
- `07-responsive-design.md` -- from WDJ Responsive guide + award site patterns
- `08-navigation.md` -- from WDJ Navigation guide
- `09-images-media.md` -- from WDJ Bilder guide
- `10-branding.md` -- from WDJ Branding guide + portfolio/positioning articles

**Batch C -- Strategy & Process (domains 11-15):**
Read WDJ customer journey/designprozess/KI/landing/relaunch, then write:
- `11-customer-journey.md` -- from WDJ CJ guide + onboarding article
- `12-design-process.md` -- from WDJ Designprozess + Briefing articles
- `13-ai-design-workflow.md` -- from WDJ KI-Workflow + Prompting + KI-Kreativität
- `14-landing-pages.md` -- from WDJ Landingpage guide + Lapa.ninja patterns
- `15-website-audit-relaunch.md` -- from WDJ Relaunch + Analyse articles

**Batch D -- Trends & Modern Patterns (domains 16-19):**
Read award sites + 21st.dev + community data, then write:
- `16-design-trends.md` -- from Awwwards/CSSDA/CSSWinner/Godly award data
- `17-ui-patterns.md` -- from Mobbin + SiteInspire + real award-winning sites
- `18-visual-direction.md` -- from Dribbble/Behance trending + Land-book
- `19-component-architecture.md` -- from 21st.dev SDK docs + component patterns

**Each domain file follows a consistent structure:**
```markdown
# Domain: {Name}

## Principles
(3-7 core principles, opinionated)

## Rules
(Prescriptive DO/DON'T rules with rationale)

## Patterns
(Named patterns with when-to-use and implementation notes)

## Anti-Patterns
(Common mistakes to avoid)

## Checklists
(Actionable verification checklist for this domain)

## Cross-References
(Links to related domains)

## Sources
(Which scraped articles informed this section)
```

### Step 4: Create content-map.json

- **What**: JSON mapping from scraped article URLs to spec domain sections they inform
- **Where**: `spec/content-map.json`
- **Why**: Enables Phase 5 evolution pipeline to know which domains to update when source content changes
- **Considerations**: Structure as `{ "url": ["domain-01", "domain-03"], ... }`

## Testing Plan

| Test Type | What to Test | Expected Outcome |
|-----------|-------------|-----------------|
| Structure | All 19 domain files exist with consistent headings | `ls spec/domains/*.md | wc -l` returns 19 |
| Completeness | Each domain has Principles, Rules, Patterns, Anti-Patterns, Checklists | Grep for headings in each file |
| Content-map | Every scraped URL appears in content-map.json | JSON validation script |
| Cross-refs | Domain cross-references point to existing domain files | Link checker |

**Verify command**: `python3 -c "import json,glob; domains=glob.glob('spec/domains/*.md'); cm=json.load(open('spec/content-map.json')); assert len(domains)==19, f'Expected 19 domains, got {len(domains)}'; print(f'OK: {len(domains)} domains, {len(cm)} mapped URLs')"`

### Test Integrity Constraints

No existing tests affected (greenfield project).

## Rollback Strategy

Delete `spec/` directory entirely. All content is derived from scraped data which remains in session.

## Open Decisions

| Decision | Options | Chosen | Rationale |
|----------|---------|--------|-----------|
| Language | German / English / Mixed | German | Source material is German, skills target German-speaking users |
| Domain file naming | Numbered vs slug-only | Numbered (01-19) | Preserves reading order, matches phase-2.md domain list |
| Spec depth per domain | Summary vs comprehensive | Comprehensive with references | Skills will extract from these; more detail = better skills |

## Reality Check

### Code Anchors Used

| File | Symbol/Area | Why it matters |
|------|-------------|----------------|
| Session tool-results/ (31 files) | Raw scraped content | Source material for synthesis |
| Agent Skills spec (agentskills.io) | SKILL.md < 500 lines constraint | Spec domains must be structured so skills can extract from them |
| `anthropic-skills/skills/frontend-design/SKILL.md` | Existing skill format reference | Shows how skills consume design guidelines |

### Mismatches / Notes

- Some scraped award sites are JS-heavy SPAs with minimal text content (e.g., psychas.xyz, duhaihang.com returned empty markdown) -- these still provide metadata (title, description, og:tags) useful for trend analysis
- Mobbin data is shallow (6 pages, public only) -- domain 17 (UI Patterns) will rely more on Awwwards/SiteInspire actual site scrapes
- Phase 2 prerequisite says "Manifest with content metadata available" -- this is waived; raw session data is sufficient
