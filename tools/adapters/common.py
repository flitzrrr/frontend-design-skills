"""Common utilities for skill adapters."""
from __future__ import annotations
import re
import shutil
from pathlib import Path


def parse_skill_md(skill_dir: str | Path) -> dict:
    """Parse a SKILL.md file. Returns dict with keys:
    - 'name': str (from frontmatter)
    - 'description': str (from frontmatter)
    - 'body': str (markdown body after frontmatter)
    - 'references': dict[str, str] mapping filename -> content
    - 'skill_dir': Path
    """
    skill_dir = Path(skill_dir)
    skill_path = skill_dir / "SKILL.md"
    raw = skill_path.read_text(encoding="utf-8")

    # Parse YAML frontmatter (between --- delimiters)
    frontmatter = {}
    body = raw
    match = re.match(r"^---\n(.*?)\n---\n(.*)", raw, re.DOTALL)
    if match:
        for line in match.group(1).strip().splitlines():
            key, _, value = line.partition(":")
            frontmatter[key.strip()] = value.strip()
        body = match.group(2)

    # Read references
    references = {}
    refs_dir = skill_dir / "references"
    if refs_dir.is_dir():
        for ref_file in sorted(refs_dir.iterdir()):
            if ref_file.is_file() and ref_file.name != ".gitkeep":
                references[ref_file.name] = ref_file.read_text(encoding="utf-8")

    return {
        "name": frontmatter.get("name", skill_dir.name),
        "description": frontmatter.get("description", ""),
        "body": body,
        "references": references,
        "skill_dir": skill_dir,
    }


def inline_references(body: str, references: dict[str, str]) -> str:
    """Append reference file contents to body as subsections."""
    if not references:
        return body
    parts = [body.rstrip()]
    parts.append("\n\n---\n\n## Referenzen\n")
    for filename, content in references.items():
        label = Path(filename).stem.replace("-", " ").replace("_", " ").title()
        parts.append(f"### {label}\n\n{content.strip()}\n")
    return "\n".join(parts)


def discover_skills(skills_src_dir: str | Path) -> list[Path]:
    """Find all skill directories in skills-src/ (exclude _template).
    A valid skill dir contains a SKILL.md file."""
    skills_src = Path(skills_src_dir)
    skills = []
    for item in sorted(skills_src.iterdir()):
        if item.is_dir() and not item.name.startswith("_"):
            if (item / "SKILL.md").is_file():
                skills.append(item)
    return skills


def ensure_dir(path: str | Path):
    """Create directory (and parents) if it doesn't exist."""
    Path(path).mkdir(parents=True, exist_ok=True)
