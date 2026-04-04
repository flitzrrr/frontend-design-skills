"""Claude Code adapter: copies skills to .claude/skills/<name>/SKILL.md"""
import shutil
from pathlib import Path

from .common import ensure_dir


def generate(skills: list[dict], output_dir: Path):
    """Generate Claude Code skill files."""
    base = output_dir / ".claude" / "skills"
    ensure_dir(base)
    for skill in skills:
        skill_out = base / skill["name"]
        ensure_dir(skill_out)
        src_skill = skill["skill_dir"] / "SKILL.md"
        shutil.copy2(src_skill, skill_out / "SKILL.md")
        src_refs = skill["skill_dir"] / "references"
        dst_refs = skill_out / "references"
        if src_refs.is_dir():
            if dst_refs.exists():
                shutil.rmtree(dst_refs)
            shutil.copytree(src_refs, dst_refs)
