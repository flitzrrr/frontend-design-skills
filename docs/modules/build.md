---
type: documentation
entity: module
module: build
version: 1
---

# Module: Build Pipeline

## Purpose

`scripts/build-skills.py` is the build orchestrator that transforms canonical skill sources in `skills-src/` into tool-specific outputs in `output/` by invoking the 9 adapter modules. It supports building for all tools at once, a single tool, or clean rebuilds.

## Key Symbols

### build-skills.py (`scripts/build-skills.py`)

- `build(tool_filter=None, clean=False)` (line 34) -- Main build function. Discovers skills, resolves adapters, generates outputs.
- `main()` (line 65) -- CLI entry point with `--tool` and `--clean` arguments
- `ADAPTERS` (line 24) -- Dict mapping tool names to adapter modules: `claude-code`, `gemini`, `cursor`, `windsurf`, `codex`, `aider`
- `SKILLS_SRC` (line 16) -- Path to `skills-src/` directory
- `OUTPUT_DIR` (line 17) -- Path to `output/` directory

## Structure

```
scripts/
├── build-skills.py          # Build orchestrator
└── update-counts.js         # Dynamic README badge management

tools/adapters/              # Imported by build-skills.py
├── common.py                # discover_skills(), parse_skill_md()
├── claude_code.py
├── gemini.py
├── cursor.py
├── windsurf.py
├── codex.py
└── aider.py
```

## Dependencies

- **Imports**: `tools.adapters.common` (discover_skills, parse_skill_md), all 9 adapter modules
- **Input**: `skills-src/` directory containing canonical SKILL.md files
- **Output**: `output/{claude-code,gemini,cursor,windsurf,codex,aider}/`
- **Called by**: `scripts/evolve.py` (Step 4 of evolution pipeline), or directly by user

## Data Flow

```
skills-src/
    │
    │  discover_skills() -> list of skill directory Paths
    v
[parse_skill_md() for each] -> list of skill dicts
    │
    │  For each adapter in ADAPTERS:
    │    1. Remove existing output/{tool}/ if present
    │    2. Create output/{tool}/
    │    3. adapter.generate(skills, output_dir)
    v
output/{tool}/ (tool-specific skill files)
```

## CLI Usage

```bash
python3 scripts/build-skills.py              # Build all 9 tools
python3 scripts/build-skills.py --tool cursor # Build single tool
python3 scripts/build-skills.py --clean       # Remove output/ first, then build
```

## Build Process Detail

1. If `--clean`, removes the entire `output/` directory
2. Calls `discover_skills(SKILLS_SRC)` to find all skill directories (excludes `_template`, requires SKILL.md)
3. Calls `parse_skill_md()` on each to produce a list of skill dicts
4. For each adapter (or single adapter if `--tool` specified):
   - Removes and recreates `output/{tool}/`
   - Calls `adapter.generate(skills, tool_output)`
5. Prints summary with skill count and output paths
