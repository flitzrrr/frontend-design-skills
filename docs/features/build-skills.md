---
type: documentation
entity: feature
feature: build-skills
version: 1
---

# Feature: Building Skills for All AI Tools

## Description

The build-skills feature generates tool-specific skill outputs for 9 AI coding tools (Claude Code, Cursor, Windsurf, Lovable, Codex, Copilot, Antigravity, OpenCode, Aider) from a single set of 21 canonical skill sources. Each tool gets output in its native format -- directory-based skills, concatenated single files, or per-skill rule files -- while the content remains identical across all tools.

## User Flow

### Build all tools

```bash
python3 scripts/build-skills.py
```

Output: `output/{claude-code,gemini,cursor,windsurf,codex,aider}/`

### Build a single tool

```bash
python3 scripts/build-skills.py --tool cursor
```

Output: `output/cursor/` only.

### Clean rebuild

```bash
python3 scripts/build-skills.py --clean
```

Removes `output/` entirely before rebuilding.

### Use the generated skills

```bash
# Claude Code: symlink the skills directory
ln -s "$(pwd)/output/claude-code" ~/.claude/skills

# Cursor: copy rules to project
cp -r output/cursor/.cursor/rules /path/to/project/.cursor/rules

# Gemini: copy GEMINI.md to project root
cp output/gemini/GEMINI.md /path/to/project/GEMINI.md
```

## Technical Flow

1. **Discovery** -- `common.discover_skills(skills-src/)` iterates `skills-src/`, filters directories containing `SKILL.md`, excludes `_template`. Returns sorted list of Paths.

2. **Parsing** -- For each skill directory, `common.parse_skill_md()` reads SKILL.md, extracts YAML frontmatter (`name`, `description`), separates the markdown body, and reads all files from `references/` into a dict. Returns a unified skill dict.

3. **Adapter selection** -- The `ADAPTERS` dict maps tool names to their module. If `--tool` is specified, only that adapter runs.

4. **Output generation** -- For each adapter:
   - The existing `output/{tool}/` directory is removed and recreated
   - `adapter.generate(skills, output_dir)` is called
   - The adapter transforms each skill dict into the tool's native format

5. **Summary** -- Prints the number of skills processed and the output paths.

## Implementation

| Symbol | File | Line | Purpose |
|---|---|---|---|
| `build()` | `scripts/build-skills.py` | 34 | Main build function |
| `main()` | `scripts/build-skills.py` | 65 | CLI argument parsing |
| `ADAPTERS` | `scripts/build-skills.py` | 24 | Tool-to-module mapping |
| `discover_skills()` | `tools/adapters/common.py` | 59 | Skill directory discovery |
| `parse_skill_md()` | `tools/adapters/common.py` | 8 | SKILL.md parser |
| `inline_references()` | `tools/adapters/common.py` | 47 | Reference inlining for single-file formats |
| `generate()` | `tools/adapters/claude_code.py` | 8 | Claude Code output |
| `generate()` | `tools/adapters/cursor.py` | 7 | Cursor .mdc output |
| `generate()` | `tools/adapters/gemini.py` | 7 | Gemini GEMINI.md output |

## Edge Cases / Limitations

- **No skills found**: If `skills-src/` is empty or contains no valid skill directories, the script exits with an error message and code 1.
- **Unknown tool name**: If `--tool` specifies an unrecognized tool, the script exits with an error listing available tool names.
- **References directory**: Only Claude Code preserves the `references/` directory structure. All other adapters inline reference content into the main file via `inline_references()`.
- **Overwrites without warning**: The build always removes and recreates `output/{tool}/`. There is no incremental build -- every run is a full rebuild.
- **No validation**: The build script does not validate skills. Run `scripts/validate-skills.py` separately to check conformance.
