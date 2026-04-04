"""Aider adapter: generates .aider/conventions.md."""
from pathlib import Path

from .common import inline_references, ensure_dir


def generate(skills: list[dict], output_dir: Path):
    """Generate Aider conventions.md."""
    aider_dir = output_dir / ".aider"
    ensure_dir(aider_dir)
    sections = []
    sections.append("# Design Skills\n")
    sections.append("> Auto-generiert aus skills-src/. Nicht manuell bearbeiten.\n")
    for skill in skills:
        sections.append(f"## {skill['name']}\n")
        sections.append(f"> {skill['description']}\n")
        content = inline_references(skill["body"], skill["references"])
        sections.append(content.strip())
        sections.append("")
    (aider_dir / "conventions.md").write_text("\n".join(sections) + "\n", encoding="utf-8")
