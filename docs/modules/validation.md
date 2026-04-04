---
type: documentation
entity: module
module: validation
version: 1
---

# Module: Skill Validation

## Purpose

`scripts/validate-skills.py` validates all canonical skills in `skills-src/` against the Agent Skills specification constraints. It checks frontmatter fields, naming conventions, description length, body line count, and directory naming consistency. The validator reports pass/fail per skill and exits with code 1 if any errors are found.

## Key Symbols

### validate-skills.py (`scripts/validate-skills.py`)

- `main()` (line 77) -- CLI entry point. Discovers skills, validates each, prints results.
- `validate_skill(skill_dir) -> list[str]` (line 37) -- Validates a single skill directory. Returns list of error strings (empty = pass).
- `parse_frontmatter(text) -> tuple[dict, str]` (line 25) -- Extracts YAML frontmatter dict and body text from raw markdown.
- `NAME_PATTERN` (line 22) -- Regex: `^[a-z0-9]+(-[a-z0-9]+)*$` -- lowercase alphanumeric with hyphens
- `MAX_NAME_LEN` (line 19) -- 64 characters
- `MAX_DESC_LEN` (line 20) -- 1024 characters
- `MAX_BODY_LINES` (line 21) -- 500 lines

## Structure

```
scripts/
└── validate-skills.py    # Standalone validation script

skills-src/               # Input: skills to validate
├── _template/            # Excluded (starts with _)
└── {skill-name}/
    └── SKILL.md          # Validated file
```

## Dependencies

- **Input**: `skills-src/` directory
- **No external packages** -- uses only Python stdlib (re, sys, pathlib)

## Validation Rules

| Check | Rule | Constraint |
|---|---|---|
| SKILL.md exists | Each skill dir must contain SKILL.md | Required |
| `name` field | Present in YAML frontmatter | Required |
| Name format | Lowercase alphanumeric + hyphens | Regex: `^[a-z0-9]+(-[a-z0-9]+)*$` |
| Name length | Max 64 characters | ASCII only |
| Name consistency | `name` field must match directory name | Exact match |
| `description` field | Present and non-empty | Required |
| Description length | Max 1024 characters | Soft limit from Agent Skills spec |
| Body length | Markdown body (after frontmatter) | Max 500 lines |

## Data Flow

```
skills-src/
    │
    │  Iterate sorted directories (exclude _template)
    │  Filter: must contain SKILL.md
    v
For each skill:
    │  Read SKILL.md
    │  Parse frontmatter
    │  Check all validation rules
    v
Print: OK or FAIL with error details
    │
    v
Exit code: 0 (all pass) or 1 (any errors)
```

## Output Format

```
  OK  accessibility
  OK  agent-ui-design
FAIL  broken-skill
      - name 'Broken' must be lowercase alphanumeric with hyphens
      - body has 512 lines (max 500)
  OK  ui-design
...
21 skills validated, 0 error(s)
```
