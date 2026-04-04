---
type: documentation
entity: feature
feature: cross-tool-adapters
version: 1
---

# Feature: Cross-Tool Adapters

## Description

The cross-tool adapter system enables a single canonical skill definition to produce 9 different tool-specific outputs. Each AI coding tool has its own file format, directory structure, and conventions. The adapters handle these differences while keeping the design knowledge identical across all tools. This "write once, deploy everywhere" approach ensures that design guidance is consistent whether an agent runs in Claude Code, Cursor, Gemini, or any other supported tool.

## User Flow

Adapters are not invoked directly. They are called by `scripts/build-skills.py`:

```bash
# Build all 9 tool outputs
python3 scripts/build-skills.py

# Build only Cursor output
python3 scripts/build-skills.py --tool cursor
```

After building, copy or symlink the appropriate output directory into your project:

| Tool | Output Path | Target Location |
|---|---|---|
| Claude Code | `output/claude-code/.claude/skills/` | `~/.claude/skills` or project `.claude/skills/` |
| Gemini CLI | `output/gemini/GEMINI.md` | Project root `GEMINI.md` |
| Cursor | `output/cursor/.cursor/rules/*.mdc` | Project `.cursor/rules/` |
| Windsurf | `output/windsurf/.windsurfrules` | Project root `.windsurfrules` |
| Codex CLI | `output/codex/AGENTS.md` | Project root `AGENTS.md` |
| Aider | `output/aider/.aider/conventions.md` | Project `.aider/conventions.md` |

## Technical Flow

### 1. Shared parsing (common.py)

All adapters share the same input: a list of skill dicts produced by `common.parse_skill_md()`. Each dict contains:

```python
{
    "name": "ui-design",
    "description": "Layouts, Komponenten, visuelle Hierarchie...",
    "body": "# UI Design\n\n> Professionelle Web-Interfaces...",
    "references": {"checkliste.md": "## Checkliste\n..."},
    "skill_dir": Path("skills-src/ui-design")
}
```

### 2. Adapter strategies

**Claude Code** (`tools/adapters/claude_code.py`):
- Copies SKILL.md verbatim to `.claude/skills/{name}/SKILL.md`
- Copies `references/` directory as-is
- This is the native Agent Skills format -- no transformation needed

**Cursor** (`tools/adapters/cursor.py`):
- Creates `.cursor/rules/{name}.mdc` per skill
- Adds MDC-specific YAML frontmatter: `description`, `globs: ` (empty), `alwaysApply: true`
- Inlines references into the body via `common.inline_references()`

**Gemini CLI** (`tools/adapters/gemini.py`):
- Concatenates all skills into a single `GEMINI.md`
- Adds header: `# Design Skills` with auto-generation notice
- Each skill separated by `---`, headed by `## {name}` and description
- References inlined

**Windsurf** (`tools/adapters/windsurf.py`):
- Concatenates all skills into `.windsurfrules`
- Same separator/heading pattern as Gemini
- References inlined

**Codex CLI** (`tools/adapters/codex.py`):
- Concatenates all skills into `AGENTS.md`
- Each skill as `## {name}` section
- References inlined

**Aider** (`tools/adapters/aider.py`):
- Concatenates all skills into `.aider/conventions.md`
- Same pattern as Codex
- References inlined

### 3. Reference inlining

For tools that use single-file or per-skill formats (all except Claude Code), `common.inline_references()` appends reference files as subsections:

```markdown
---

## Referenzen

### Checkliste

(content of references/checkliste.md)

### Patterns

(content of references/patterns.md)
```

## Implementation

| Symbol | File | Purpose |
|---|---|---|
| `parse_skill_md()` | `tools/adapters/common.py:8` | Unified skill parser |
| `inline_references()` | `tools/adapters/common.py:47` | Appends refs as subsections |
| `discover_skills()` | `tools/adapters/common.py:59` | Finds valid skill dirs |
| `generate()` | `tools/adapters/claude_code.py:8` | Directory copy |
| `generate()` | `tools/adapters/cursor.py:7` | MDC file generation |
| `generate()` | `tools/adapters/gemini.py:7` | Single-file concatenation |
| `generate()` | `tools/adapters/windsurf.py` | Single-file concatenation |
| `generate()` | `tools/adapters/codex.py` | Single-file concatenation |
| `generate()` | `tools/adapters/aider.py` | Single-file concatenation |

## Edge Cases / Limitations

- **Content is identical, format differs**: The adapters do not modify skill content. The same English-language design rules appear in all tool outputs. Only the container format changes.
- **Reference handling diverges**: Claude Code preserves the `references/` directory structure. All other tools inline reference content, losing the file-level separation.
- **No partial builds**: Each adapter always processes all 21 skills. There is no mechanism to build a subset of skills.
- **Cursor `globs` is empty**: The generated `.mdc` files have `globs: ` (empty), meaning `alwaysApply: true` is the primary activation mechanism. Users may want to customize globs for project-specific filtering.
- **Single-file tools scale linearly**: For Gemini, Windsurf, Codex, and Aider, all 21 skills are concatenated into one file. With current skill sizes this produces files of approximately 4600 lines each.
- **Adding a new tool**: Create a new adapter module in `tools/adapters/` implementing `generate(skills, output_dir)`, then register it in the `ADAPTERS` dict in `scripts/build-skills.py`.
