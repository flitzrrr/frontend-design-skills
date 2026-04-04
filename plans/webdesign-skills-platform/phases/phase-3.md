---
type: planning
entity: phase
plan: "webdesign-skills-platform"
phase: 3
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Phase 3: Unified Skill Architecture & Cross-Tool Adapters

> Part of [webdesign-skills-platform](../plan.md)

## Objective

Design the unified skill architecture that produces identical skill behavior across all target AI tools from a single source of truth. Create adapter layers that transform the canonical skill format into tool-specific configurations.

## Scope

### Includes

- Canonical skill source format in `skills-src/` (one per design domain)
- Cross-tool adapter system supporting:
  - **Claude Code**: `.claude/skills/<name>/SKILL.md` (native Agent Skills format)
  - **Gemini CLI**: `GEMINI.md` references + skill activation
  - **Cursor**: `.cursor/rules/` or `.cursorrules` integration
  - **Windsurf**: `.windsurfrules` integration
  - **Codex CLI**: `AGENTS.md` integration
  - **Aider**: `.aider/conventions.md` integration
- Build script (`scripts/build-skills.py`) that generates all tool-specific outputs from canonical source
- Tool-specific config templates in `tools/templates/`
- Validation against Agent Skills spec

### Excludes (deferred to later phases)

- Actual skill content authoring (Phase 4)
- Evolution/update pipeline (Phase 5)

## Prerequisites

- [ ] Agent Skills spec understood (agentskills.io/specification)
- [ ] Target tool configuration formats researched
- [ ] Phase 2 complete (design spec available for reference)

## Deliverables

- [ ] `skills-src/` -- canonical skill source directory structure
- [ ] `skills-src/_template/` -- template for new skills (SKILL.md + references/)
- [ ] `tools/templates/` -- adapter templates per AI tool
- [ ] `tools/adapters/claude-code.py` -- generates `.claude/skills/` output
- [ ] `tools/adapters/gemini.py` -- generates Gemini CLI integration
- [ ] `tools/adapters/cursor.py` -- generates Cursor rules
- [ ] `tools/adapters/windsurf.py` -- generates Windsurf rules
- [ ] `tools/adapters/codex.py` -- generates Codex/AGENTS.md integration
- [ ] `tools/adapters/aider.py` -- generates Aider conventions
- [ ] `scripts/build-skills.py` -- orchestrates build from source to all targets
- [ ] `output/` -- generated tool-specific skill files (gitignored, rebuilt on demand)

## Acceptance Criteria

- [ ] Single canonical skill in `skills-src/` produces valid output for all 6 target tools
- [ ] Claude Code output passes `skills-ref validate`
- [ ] Each adapter preserves the full skill content (no information loss)
- [ ] Build script is idempotent (same input = same output)
- [ ] Template skill can be used as starting point for new domains

## Dependencies on Other Phases

| Phase | Relationship | Notes |
|-------|-------------|-------|
| 2 | blocked-by | Needs spec for skill content structure decisions |
| 4 | blocks | Phase 4 fills skills-src/ using this architecture |
| 5 | parallel | Evolution pipeline feeds into this build system |

## Notes

**Key architectural decision**: single source in `skills-src/` using the Agent Skills spec (SKILL.md + references/) as the canonical format. Other tools get generated adapters. This avoids maintaining N copies of each skill.

**Tool format research needed:**
- Cursor: `.cursorrules` or `.cursor/rules/*.mdc` with glob patterns
- Windsurf: `.windsurfrules` markdown file
- Gemini CLI: `GEMINI.md` + `activate_skill` tool
- Codex: `AGENTS.md` convention
- Aider: `.aider/conventions.md`
