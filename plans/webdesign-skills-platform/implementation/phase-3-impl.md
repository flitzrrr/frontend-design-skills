---
type: planning
entity: implementation-plan
plan: "webdesign-skills-platform"
phase: 3
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Implementation Plan: Phase 3 - Unified Skill Architecture & Cross-Tool Adapters

> Implements [Phase 3](../phases/phase-3.md) of [webdesign-skills-platform](../plan.md)

## Approach

Build a single-source skill architecture where canonical skills live in `skills-src/` (Agent Skills spec format) and a build script generates tool-specific outputs for 6 target AI tools. The canonical format is SKILL.md + references/ per the agentskills.io spec. Adapters transform this into each tool's native config format.

## Affected Modules

| Module | Change Type | Description |
|--------|-------------|-------------|
| `skills-src/` | create | Canonical skill source directory with template |
| `skills-src/_template/` | create | Starter template for new skills |
| `tools/adapters/` | create | 6 Python adapter scripts |
| `tools/templates/` | create | Output templates per tool |
| `scripts/build-skills.py` | create | Orchestrator: source → all targets |
| `output/` | create | Generated outputs (gitignored) |

## Required Context

| File | Why |
|------|-----|
| `plans/webdesign-skills-platform/phases/phase-3.md` | Phase scope, 6 target tools, acceptance criteria |
| `spec/design-spec.md` | Understand domain structure for skill organization |
| agentskills.io/specification (scraped) | Canonical SKILL.md format rules |
| `/Users/Martin/git/anthropic-skills/template/SKILL.md` | Reference template |
| `/Users/Martin/git/anthropic-skills/skills/frontend-design/SKILL.md` | Example skill structure |
| `/Users/Martin/git/skills/plugins/sentry-skills/` | Example multi-skill plugin structure |
| `plans/webdesign-skills-platform/implementation/phase-2-impl.md` | Domain file structure to reference in skills |

## Implementation Steps

### Step 1: Create canonical skill template

- **What**: Create `skills-src/_template/` with SKILL.md template + references/ directory. The template follows Agent Skills spec: name, description in frontmatter, markdown body < 500 lines, references/ for detailed content.
- **Where**: `skills-src/_template/SKILL.md`, `skills-src/_template/references/`
- **Why**: All 21 skills will be created from this template in Phase 4
- **Considerations**: Template must include German-language placeholders and the consistent domain structure (Principles, Rules, Patterns, Anti-Patterns, Checklists)

### Step 2: Research and document tool-specific formats

- **What**: Document the exact config format for each target tool:
  - **Claude Code**: `.claude/skills/<name>/SKILL.md` (native, no transformation needed)
  - **Gemini CLI**: `GEMINI.md` with skill references + `skills/<name>/SKILL.md` activation
  - **Cursor**: `.cursor/rules/<name>.mdc` with frontmatter (description, globs, alwaysApply)
  - **Windsurf**: `.windsurfrules` single markdown file with all rules concatenated
  - **Codex CLI**: `AGENTS.md` with instructions section per skill
  - **Aider**: `.aider/conventions.md` with concatenated conventions
- **Where**: `tools/FORMAT-SPECS.md` (reference doc)
- **Why**: Adapters need exact format knowledge to generate valid output
- **Considerations**: Cursor uses MDC format with YAML-like frontmatter. Windsurf is a single flat file. Gemini and Codex use markdown conventions.

### Step 3: Build adapter scripts

- **What**: Create one Python adapter per tool. Each reads a canonical skill (SKILL.md + references/) and produces the tool-specific output.
- **Where**: `tools/adapters/{claude-code,gemini,cursor,windsurf,codex,aider}.py`
- **Why**: Isolates tool-specific logic; each adapter is independently testable
- **Considerations**:
  - Claude Code adapter: essentially a copy (native format)
  - Cursor adapter: must generate .mdc with proper frontmatter
  - Windsurf adapter: must concatenate all skills into one file with section headers
  - Codex/Gemini/Aider: markdown aggregation with tool-specific conventions

### Step 4: Build orchestrator script

- **What**: Create `scripts/build-skills.py` that iterates all skills in `skills-src/`, runs all adapters, writes output to `output/{tool-name}/`
- **Where**: `scripts/build-skills.py`
- **Why**: Single command to rebuild all tool outputs from source
- **Considerations**: Must be idempotent. Add `output/` to `.gitignore`. Support `--tool` flag to build for a single tool.

### Step 5: Validate with a test skill

- **What**: Create a minimal test skill in `skills-src/test-skill/` and verify it builds correctly for all 6 tools
- **Where**: `skills-src/test-skill/SKILL.md`
- **Why**: Proves the pipeline works end-to-end before Phase 4 creates 21 real skills
- **Considerations**: Remove test-skill after validation, or keep as regression test

## Testing Plan

| Test Type | What to Test | Expected Outcome |
|-----------|-------------|-----------------|
| Validation | Test skill passes `skills-ref validate` | Exit code 0 |
| Build | `python3 scripts/build-skills.py` produces output for all 6 tools | 6 dirs in `output/` |
| Idempotency | Running build twice produces identical output | `diff -r` shows no changes |
| Format | Cursor output has valid .mdc frontmatter | Grep for `---` delimiters |
| Format | Windsurf output is single file | `ls output/windsurf/.windsurfrules` exists |
| Completeness | Claude Code output mirrors source skill | `diff` shows only path changes |

**Verify command**: `python3 scripts/build-skills.py && python3 -c "import os; tools=['claude-code','gemini','cursor','windsurf','codex','aider']; missing=[t for t in tools if not os.path.isdir(f'output/{t}')]; assert not missing, f'Missing: {missing}'; print(f'OK: all {len(tools)} tool outputs generated')"`

### Test Integrity Constraints

No existing tests affected (greenfield project).

## Rollback Strategy

Delete `skills-src/`, `tools/`, `scripts/build-skills.py`, and `output/`.

## Open Decisions

| Decision | Options | Chosen | Rationale |
|----------|---------|--------|-----------|
| Canonical format | Agent Skills spec / custom | Agent Skills spec | Industry standard, validated by skills-ref, native for Claude Code |
| Windsurf: single file vs multiple | Single .windsurfrules / multiple files | Single file | Windsurf only reads one rules file |
| Cursor: .cursorrules vs .cursor/rules/ | Legacy single file / modern rules dir | .cursor/rules/*.mdc | Modern format, supports per-skill activation via globs |
| Build tool | Python / Shell / Node | Python | Available on system, matches Phase 5 scripts |

## Reality Check

### Code Anchors Used

| File | Symbol/Area | Why it matters |
|------|-------------|----------------|
| `/Users/Martin/git/anthropic-skills/template/SKILL.md` | Canonical template | Confirms Agent Skills spec format |
| `/Users/Martin/git/anthropic-skills/skills/frontend-design/SKILL.md` | references/ pattern | Shows how to split large skills |
| `/Users/Martin/git/skills/plugins/sentry-skills/` | Multi-skill plugin | Shows registration patterns |
| agentskills.io/specification | name/description rules | Max 64 chars name, max 1024 desc |

### Mismatches / Notes

- Windsurf's `.windsurfrules` format may have evolved -- verify current spec before building adapter
- Gemini CLI skill activation may differ from Claude Code -- need to check `GEMINI.md` conventions
- Codex CLI (`AGENTS.md`) convention is newer and less documented -- may need experimentation
- The Sentry skills repo uses `settings.json` registration -- our adapter handles this differently (file-based output)
