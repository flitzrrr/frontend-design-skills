---
type: documentation
entity: module
module: adapters
version: 1
---

# Module: Cross-Tool Adapter System

## Purpose

The `tools/adapters/` module provides 9 output generators that transform canonical skill sources into tool-specific formats. Each adapter implements a single `generate()` function conforming to a shared interface. A `common.py` module provides shared utilities for skill discovery, parsing, and reference inlining.

## Key Symbols

### common.py (`tools/adapters/common.py`)

- `discover_skills(skills_src_dir) -> list[Path]` (line 59) -- Finds all valid skill directories (containing SKILL.md, excluding `_template`)
- `parse_skill_md(skill_dir) -> dict` (line 8) -- Parses SKILL.md frontmatter and body, reads references. Returns dict with keys: `name`, `description`, `body`, `references`, `skill_dir`
- `inline_references(body, references) -> str` (line 47) -- Appends reference files as subsections under a "Referenzen" heading
- `ensure_dir(path)` (line 71) -- Creates directory and parents if needed

### Adapter Modules

Each adapter exports: `generate(skills: list[dict], output_dir: Path) -> None`

- `claude_code.py` -- Copies SKILL.md and references/ as-is to `.claude/skills/{name}/`
- `gemini.py` -- Concatenates all skills into a single `GEMINI.md` with `---` separators
- `cursor.py` -- Generates `.cursor/rules/{name}.mdc` with MDC YAML frontmatter (`description`, `globs`, `alwaysApply: true`)
- `windsurf.py` -- Concatenates all skills into a single `.windsurfrules` file
- `codex.py` -- Concatenates all skills into a single `AGENTS.md` file
- `aider.py` -- Concatenates all skills into `.aider/conventions.md`

## Structure

```
tools/
├── FORMAT-SPECS.md           # Output format documentation for all 9 tools
└── adapters/
    ├── __init__.py
    ├── common.py             # Shared: discover_skills, parse_skill_md, inline_references
    ├── claude_code.py        # .claude/skills/{name}/SKILL.md (direct copy)
    ├── gemini.py             # GEMINI.md (concatenated, refs inlined)
    ├── cursor.py             # .cursor/rules/{name}.mdc (MDC frontmatter)
    ├── windsurf.py           # .windsurfrules (concatenated, refs inlined)
    ├── codex.py              # AGENTS.md (concatenated, refs inlined)
    └── aider.py              # .aider/conventions.md (concatenated, refs inlined)
```

## Dependencies

- **Upstream**: `skills-src/` -- canonical skill files read by `common.parse_skill_md()`
- **Downstream**: `output/` -- generated tool-specific files
- **Called by**: `scripts/build-skills.py` imports and invokes all adapter modules

## Data Flow

```
skills-src/{name}/SKILL.md + references/
    │
    │  common.discover_skills()
    │  common.parse_skill_md()
    v
List[dict] with keys: name, description, body, references, skill_dir
    │
    ├── claude_code.generate()  -> output/claude-code/.claude/skills/
    ├── gemini.generate()       -> output/gemini/GEMINI.md
    ├── cursor.generate()       -> output/cursor/.cursor/rules/*.mdc
    ├── windsurf.generate()     -> output/windsurf/.windsurfrules
    ├── codex.generate()        -> output/codex/AGENTS.md
    └── aider.generate()        -> output/aider/.aider/conventions.md
```

## Adapter Strategies

The adapters use two distinct strategies:

1. **Directory-based** (Claude Code): Each skill gets its own directory with SKILL.md and references/ copied verbatim. This is the native Agent Skills format.

2. **Concatenated single-file** (Gemini, Windsurf, Codex, Aider): All skills merged into one file with `---` separators and `## {name}` headings. References are inlined via `common.inline_references()`.

3. **Per-skill single-file** (Cursor): Each skill becomes a separate `.mdc` file with MDC-specific YAML frontmatter. References are inlined.
