"""Codex CLI adapter: generates AGENTS.md."""
from pathlib import Path

from .common import inline_references, ensure_dir


def generate(skills: list[dict], output_dir: Path):
    """Generate Codex AGENTS.md."""
    ensure_dir(output_dir)
    sections = []
    sections.append("# Design Skills\n")
    sections.append("> Auto-generiert aus skills-src/. Nicht manuell bearbeiten.\n")
    for skill in skills:
        sections.append(f"## {skill['name']}\n")
        sections.append(f"> {skill['description']}\n")
        content = inline_references(skill["body"], skill["references"])
        sections.append(content.strip())
        sections.append("")
    (output_dir / "AGENTS.md").write_text("\n".join(sections) + "\n", encoding="utf-8")
