#!/usr/bin/env python3
"""Evolution orchestrator: scrape -> diff -> map affected domains -> rebuild skills.

Usage:
    python3 scripts/evolve.py                # full pipeline
    python3 scripts/evolve.py --dry-run      # show what would happen
    python3 scripts/evolve.py --skip-scrape  # skip scraping, diff + rebuild only
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONTENT_MAP_PATH = PROJECT_ROOT / "spec" / "content-map.json"
CHANGELOG_PATH = PROJECT_ROOT / "data" / "changelog.md"
MANIFEST_PATH = PROJECT_ROOT / "data" / "manifest.json"

SCRAPE_SCRIPT = PROJECT_ROOT / "scripts" / "scrape.py"
DIFF_SCRIPT = PROJECT_ROOT / "scripts" / "diff-content.py"
BUILD_SCRIPT = PROJECT_ROOT / "scripts" / "build-skills.py"


def run_script(script: Path, args: list[str] | None = None,
               capture: bool = False, dry_run: bool = False) -> subprocess.CompletedProcess | None:
    """Run a Python script as a subprocess."""
    cmd = [sys.executable, str(script)] + (args or [])

    if dry_run:
        print(f"  [dry-run] Would run: {' '.join(cmd)}")
        return None

    print(f"  Running: {' '.join(cmd)}")
    result = subprocess.run(
        cmd,
        capture_output=capture,
        text=True,
        cwd=str(PROJECT_ROOT),
    )
    if result.returncode != 0:
        stderr = result.stderr if capture else ""
        print(f"  WARN: Script exited with code {result.returncode}. {stderr}",
              file=sys.stderr)
    return result


def load_content_map() -> dict:
    """Load the URL -> domains mapping."""
    if not CONTENT_MAP_PATH.exists():
        print(f"  WARN: Content map not found at {CONTENT_MAP_PATH}", file=sys.stderr)
        return {}
    with open(CONTENT_MAP_PATH) as f:
        return json.load(f)


def find_affected_domains(report: dict, content_map: dict) -> list[str]:
    """Map changed URLs to affected spec domains using content-map.json."""
    affected = set()
    changed_urls = (
        [e["url"] for e in report.get("new", [])]
        + [e["url"] for e in report.get("updated", [])]
        + [e["url"] for e in report.get("removed", [])]
    )

    for url in changed_urls:
        # Exact match
        if url in content_map:
            affected.update(content_map[url])
            continue
        # Try matching by base domain (for gallery/award sites mapped by base URL)
        from urllib.parse import urlparse
        parsed = urlparse(url)
        base = f"{parsed.scheme}://{parsed.netloc}"
        if base in content_map:
            affected.update(content_map[base])

    return sorted(affected)


def append_changelog(report: dict, affected_domains: list[str]) -> None:
    """Append an entry to the changelog."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    n_new = len(report.get("new", []))
    n_updated = len(report.get("updated", []))
    n_removed = len(report.get("removed", []))

    entry_lines = [
        f"\n## {today}\n",
        f"- New: {n_new}, Updated: {n_updated}, Removed: {n_removed}",
    ]
    if affected_domains:
        entry_lines.append(f"- Affected domains: {', '.join(affected_domains)}")

    CHANGELOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CHANGELOG_PATH, "a") as f:
        f.write("\n".join(entry_lines) + "\n")

    print(f"  Changelog updated: {CHANGELOG_PATH}")


def main():
    parser = argparse.ArgumentParser(description="Evolution pipeline orchestrator")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would happen without executing")
    parser.add_argument("--skip-scrape", action="store_true",
                        help="Skip scraping, use existing data")
    args = parser.parse_args()

    print("=== Evolution Pipeline ===\n")

    # Step 1: Scrape
    if args.skip_scrape:
        print("Step 1: SKIPPED (--skip-scrape)")
    else:
        print("Step 1: Scraping sources")
        scrape_args = ["--dry-run"] if args.dry_run else []
        run_script(SCRAPE_SCRIPT, scrape_args, dry_run=False)

    # Step 2: Diff
    print("\nStep 2: Detecting content changes")
    if args.dry_run:
        # In dry-run, still run diff to show current state
        manifest = {}
        if MANIFEST_PATH.exists():
            text = MANIFEST_PATH.read_text().strip()
            if text and text != "{}":
                manifest = json.loads(text)
        n = len(manifest)
        print(f"  [dry-run] Current manifest has {n} entries")
        print(f"  [dry-run] Would run diff-content.py to detect changes")
        report = {"new": [], "updated": [], "removed": [], "unchanged": n, "date": "dry-run"}
    else:
        result = run_script(DIFF_SCRIPT, capture=True)
        if result and result.stdout.strip():
            try:
                report = json.loads(result.stdout)
            except json.JSONDecodeError:
                print(f"  WARN: Could not parse diff output: {result.stdout[:200]}",
                      file=sys.stderr)
                report = {"new": [], "updated": [], "removed": [], "unchanged": 0}
        else:
            report = {"new": [], "updated": [], "removed": [], "unchanged": 0}

    total_changes = len(report.get("new", [])) + len(report.get("updated", [])) + len(report.get("removed", []))
    print(f"  Changes detected: {total_changes}")

    # Step 3: Map to affected domains
    print("\nStep 3: Mapping changes to spec domains")
    content_map = load_content_map()
    affected = find_affected_domains(report, content_map)

    if affected:
        print(f"  Affected domains ({len(affected)}):")
        for domain in affected:
            print(f"    - {domain}")
        print("\n  NOTE: Spec domain updates require AI synthesis. "
              "Review affected domains and update manually or with AI assistance.")
    else:
        print("  No domains affected (or no changes detected)")

    # Step 4: Rebuild skills
    print("\nStep 4: Rebuilding skill outputs")
    run_script(BUILD_SCRIPT, dry_run=args.dry_run)

    # Step 5: Update changelog
    if total_changes > 0 and not args.dry_run:
        print("\nStep 5: Updating changelog")
        append_changelog(report, affected)
    else:
        print("\nStep 5: Changelog update " +
              ("skipped (dry-run)" if args.dry_run else "skipped (no changes)"))

    print("\n=== Evolution complete ===")


if __name__ == "__main__":
    main()
