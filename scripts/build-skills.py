#!/usr/bin/env python3
"""Build all tool-specific skill outputs from canonical skills-src/.

Usage:
    python3 scripts/build-skills.py              # build all tools
    python3 scripts/build-skills.py --tool cursor # build single tool
    python3 scripts/build-skills.py --clean       # remove output/ first
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILLS_SRC = PROJECT_ROOT / "skills-src"
OUTPUT_DIR = PROJECT_ROOT / "output"

sys.path.insert(0, str(PROJECT_ROOT))

from tools.adapters.common import discover_skills, parse_skill_md  # noqa: E402
from tools.adapters import claude_code, gemini, cursor, windsurf, codex, aider  # noqa: E402

ADAPTERS = {
    "claude-code": claude_code,
    "gemini": gemini,
    "cursor": cursor,
    "windsurf": windsurf,
    "codex": codex,
    "aider": aider,
}


def build(tool_filter: str | None = None, clean: bool = False):
    if clean and OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
        print(f"Cleaned {OUTPUT_DIR}")

    skill_dirs = discover_skills(SKILLS_SRC)
    if not skill_dirs:
        print(f"ERROR: No skills found in {SKILLS_SRC}", file=sys.stderr)
        sys.exit(1)

    skills = [parse_skill_md(d) for d in skill_dirs]
    print(f"Found {len(skills)} skill(s): {', '.join(s['name'] for s in skills)}")

    adapters_to_run = ADAPTERS
    if tool_filter:
        if tool_filter not in ADAPTERS:
            print(f"ERROR: Unknown tool '{tool_filter}'. Available: {', '.join(ADAPTERS)}", file=sys.stderr)
            sys.exit(1)
        adapters_to_run = {tool_filter: ADAPTERS[tool_filter]}

    for tool_name, adapter_module in adapters_to_run.items():
        tool_output = OUTPUT_DIR / tool_name
        if tool_output.exists():
            shutil.rmtree(tool_output)
        tool_output.mkdir(parents=True)
        adapter_module.generate(skills, tool_output)
        print(f"  [{tool_name}] Generated in {tool_output}")

    print(f"\nBuild complete. Output in {OUTPUT_DIR}")


def main():
    parser = argparse.ArgumentParser(description="Build skill outputs for AI tools")
    parser.add_argument("--tool", choices=list(ADAPTERS.keys()),
                        help="Build for a single tool only")
    parser.add_argument("--clean", action="store_true",
                        help="Remove output/ before building")
    args = parser.parse_args()
    build(tool_filter=args.tool, clean=args.clean)


if __name__ == "__main__":
    main()
