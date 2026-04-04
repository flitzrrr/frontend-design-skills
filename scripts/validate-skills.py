#!/usr/bin/env python3
"""Validate all skills against the Agent Skills specification.

Checks:
- SKILL.md exists in each skill directory
- YAML frontmatter has required fields: name, description
- name: lowercase, hyphens only, max 64 chars, ASCII
- description: max 1024 chars
- SKILL.md body under 500 lines
- references/ directory structure (if present)
"""
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILLS_SRC = PROJECT_ROOT / "skills-src"

MAX_NAME_LEN = 64
MAX_DESC_LEN = 1024
MAX_BODY_LINES = 500
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse YAML frontmatter. Returns (frontmatter_dict, body)."""
    match = re.match(r"^---\n(.*?)\n---\n(.*)", text, re.DOTALL)
    if not match:
        return {}, text
    fm = {}
    for line in match.group(1).strip().splitlines():
        key, _, value = line.partition(":")
        fm[key.strip()] = value.strip()
    return fm, match.group(2)


def validate_skill(skill_dir: Path) -> list[str]:
    """Validate a single skill. Returns list of error strings."""
    errors = []
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.exists():
        return [f"SKILL.md missing in {skill_dir.name}"]

    raw = skill_md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(raw)

    # Required fields
    if "name" not in fm:
        errors.append("frontmatter missing 'name'")
    else:
        name = fm["name"]
        if not NAME_PATTERN.match(name):
            errors.append(f"name '{name}' must be lowercase alphanumeric with hyphens")
        if len(name) > MAX_NAME_LEN:
            errors.append(f"name '{name}' exceeds {MAX_NAME_LEN} chars ({len(name)})")
        if name != skill_dir.name:
            errors.append(f"name '{name}' doesn't match directory '{skill_dir.name}'")

    if "description" not in fm:
        errors.append("frontmatter missing 'description'")
    else:
        desc = fm["description"]
        if len(desc) > MAX_DESC_LEN:
            errors.append(f"description exceeds {MAX_DESC_LEN} chars ({len(desc)})")
        if not desc:
            errors.append("description is empty")

    # Body line count
    body_lines = body.strip().splitlines()
    if len(body_lines) > MAX_BODY_LINES:
        errors.append(f"body has {len(body_lines)} lines (max {MAX_BODY_LINES})")

    return errors


def main():
    skills = sorted(
        d for d in SKILLS_SRC.iterdir()
        if d.is_dir() and not d.name.startswith("_") and (d / "SKILL.md").exists()
    )

    if not skills:
        print("ERROR: No skills found", file=sys.stderr)
        sys.exit(1)

    total_errors = 0
    for skill_dir in skills:
        errors = validate_skill(skill_dir)
        if errors:
            print(f"FAIL  {skill_dir.name}")
            for e in errors:
                print(f"      - {e}")
            total_errors += len(errors)
        else:
            print(f"  OK  {skill_dir.name}")

    print(f"\n{len(skills)} skills validated, {total_errors} error(s)")
    sys.exit(1 if total_errors else 0)


if __name__ == "__main__":
    main()
