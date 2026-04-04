---
type: planning
entity: implementation-plan
plan: "webdesign-skills-platform"
phase: 4
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Implementation Plan: Phase 4 - Skill Creation (All Design Domains)

> Implements [Phase 4](../phases/phase-4.md) of [webdesign-skills-platform](../plan.md)

## Approach

Transform the Enterprise Design Specification (19 domain files) into 21 production-ready AI skills. Each skill lives in `skills-src/<name>/` with a SKILL.md (< 500 lines) and a `references/` directory for detailed content. Skills are written in German, are opinionated and prescriptive, and follow the template from Phase 3.

Skills are authored in priority order: meta-skill first, then core design, then detail skills, then trend/pattern skills.

## Affected Modules

| Module | Change Type | Description |
|--------|-------------|-------------|
| `skills-src/` | create (21 dirs) | One skill directory per design domain + meta-skill |
| `output/` | rebuild | All tool outputs regenerated via build-skills.py |

## Required Context

| File | Why |
|------|-----|
| `spec/design-spec.md` | Master index + cross-references |
| `spec/domains/*.md` (19 files) | Source content for each skill |
| `skills-src/_template/SKILL.md` | Canonical skill template from Phase 3 |
| `scripts/build-skills.py` | Build pipeline from Phase 3 |
| `plans/webdesign-skills-platform/implementation/phase-3-impl.md` | Architecture decisions (format, naming) |
| agentskills.io/specification | Validation rules for SKILL.md |

## Implementation Steps

### Step 1: Author meta-skill `webdesign-review`

- **What**: Create the orchestrator skill that references all domain skills. Provides a comprehensive design review workflow: which skills to invoke for which aspects, review checklist, severity ratings.
- **Where**: `skills-src/webdesign-review/SKILL.md` + `references/review-checklist.md`
- **Why**: Highest-value skill; immediately usable for design reviews. Also serves as integration test for the architecture.
- **Considerations**: Must reference all 20 domain skills by name. SKILL.md stays under 500 lines; detailed checklists go to references/.

### Step 2: Author core design skills (Batch 1: priority 2)

- **What**: Create `ui-design` and `ux-design` skills from spec domains 01 + 02
- **Where**: `skills-src/ui-design/`, `skills-src/ux-design/`
- **Why**: Most frequently needed skills when building frontends
- **Considerations**: These two skills will be cross-referenced most often. Ensure consistent terminology.

### Step 3: Author high-impact detail skills (Batch 2: priority 3)

- **What**: Create `web-typography`, `color-theory`, `accessibility` from spec domains 03 + 04 + 05
- **Where**: `skills-src/web-typography/`, `skills-src/color-theory/`, `skills-src/accessibility/`
- **Why**: Critical for design quality; frequently needed alongside core skills
- **Considerations**: Accessibility skill must include WCAG + BFSG specifics (German law)

### Step 4: Author implementation skills (Batch 3: priority 4)

- **What**: Create `responsive-design`, `navigation-design`, `usability`, `images-media`, `branding-identity` from spec domains 06-10
- **Where**: `skills-src/{responsive-design,navigation-design,usability,images-media,branding-identity}/`
- **Why**: Implementation-level guidance for specific design aspects
- **Considerations**: Keep these focused -- agents should use these for specific sub-tasks, not general guidance

### Step 5: Author strategy/process skills (Batch 4)

- **What**: Create `customer-journey`, `design-process`, `ai-design-workflow`, `landing-pages`, `website-audit` from spec domains 11-15
- **Where**: `skills-src/{customer-journey,design-process,ai-design-workflow,landing-pages,website-audit}/`
- **Why**: Process and strategy guidance for higher-level design work
- **Considerations**: `ai-design-workflow` is meta (about using AI for design); ensure it doesn't overlap with the skills themselves

### Step 6: Author trend/pattern skills (Batch 5)

- **What**: Create `design-trends`, `ui-patterns`, `visual-direction`, `component-patterns`, `agent-ui-design` from spec domains 16-19 + 21st.dev data
- **Where**: `skills-src/{design-trends,ui-patterns,visual-direction,component-patterns,agent-ui-design}/`
- **Why**: These evolve most frequently; establish baseline for Phase 5 evolution
- **Considerations**: `design-trends` and `visual-direction` will be the primary targets for periodic updates. `component-patterns` and `agent-ui-design` draw from 21st.dev, not webdesign-journal.de.

### Step 7: Build all outputs and validate

- **What**: Run `scripts/build-skills.py` to generate all 6 tool outputs, then validate each skill with `skills-ref validate`
- **Where**: `output/` directory
- **Why**: Verify all 21 skills produce valid output for all tools
- **Considerations**: Fix any validation errors before marking phase complete

## Testing Plan

| Test Type | What to Test | Expected Outcome |
|-----------|-------------|-----------------|
| Count | 21 skill directories in skills-src/ | `ls skills-src/ | grep -v _template | wc -l` = 21 |
| Validation | Each SKILL.md passes skills-ref validate | All exit code 0 |
| Size | No SKILL.md exceeds 500 lines | `wc -l skills-src/*/SKILL.md` all < 500 |
| Frontmatter | Each SKILL.md has valid name + description | Grep for required fields |
| Build | All 6 tool outputs generated | 21 skills x 6 tools = outputs present |
| Language | Skills are in German | Spot-check 3 random skills |
| Meta-skill | webdesign-review references all 20 domain skills | Grep for skill names in meta-skill |

**Verify command**: `python3 scripts/build-skills.py && python3 -c "import glob; skills=glob.glob('skills-src/*/SKILL.md'); assert len(skills)==21, f'Expected 21 skills, got {len(skills)}'; [open(s).read() for s in skills]; print(f'OK: {len(skills)} skills built')"`

### Test Integrity Constraints

No existing tests affected (greenfield project).

## Rollback Strategy

Delete all skill directories in `skills-src/` except `_template/`. Regenerate outputs.

## Open Decisions

| Decision | Options | Chosen | Rationale |
|----------|---------|--------|-----------|
| Skill language | German / English / Both | German (SKILL.md) + English (frontmatter name/desc) | Frontmatter name must be ASCII per spec; content in German to match sources |
| Authoring parallelism | Sequential / Parallel batches | Sequential batches | Ensures consistency; earlier skills inform later ones |
| References depth | Minimal / Comprehensive | Comprehensive | Skills need rich references for detailed agent guidance |

## Reality Check

### Code Anchors Used

| File | Symbol/Area | Why it matters |
|------|-------------|----------------|
| `spec/domains/*.md` | 19 domain files | Direct source for skill content |
| `skills-src/_template/SKILL.md` | Template structure | Defines skill format |
| `scripts/build-skills.py` | Build pipeline | Must handle 21 skills |
| agentskills.io/specification | name field rules | Lowercase, hyphens, max 64 chars |

### Mismatches / Notes

- Phase scope says 16 skills in deliverables but describes 21 in the body text -- treating 21 as correct
- Spec domain 17 (UI Patterns) has limited Mobbin data -- will supplement with award-winning site analysis
- `component-patterns` and `agent-ui-design` draw from 21st.dev which is English-language; these skills may be bilingual
