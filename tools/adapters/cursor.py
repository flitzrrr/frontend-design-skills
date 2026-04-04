"""Cursor adapter: generates .cursor/rules/<name>.mdc files."""
from pathlib import Path

from .common import inline_references, ensure_dir


def generate(skills: list[dict], output_dir: Path):
    """Generate Cursor .mdc rule files."""
    rules_dir = output_dir / ".cursor" / "rules"
    ensure_dir(rules_dir)
    for skill in skills:
        content = inline_references(skill["body"], skill["references"])
        mdc = f"---\ndescription: {skill['description']}\nglobs: \nalwaysApply: true\n---\n\n{content.strip()}\n"
        (rules_dir / f"{skill['name']}.mdc").write_text(mdc, encoding="utf-8")
