#!/usr/bin/env python3
"""Detect content changes between current and previous manifest snapshots.

Usage:
    python3 scripts/diff-content.py          # output JSON change report to stdout
    python3 scripts/diff-content.py --quiet  # summary only
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = PROJECT_ROOT / "data" / "manifest.json"
VERSIONS_DIR = PROJECT_ROOT / "data" / "versions"


def load_json(path: Path) -> dict:
    """Load a JSON file, return empty dict if missing or empty."""
    if not path.exists():
        return {}
    text = path.read_text().strip()
    if not text or text == "{}":
        return {}
    return json.loads(text)


def find_latest_version() -> Path | None:
    """Find the most recent manifest snapshot in data/versions/."""
    VERSIONS_DIR.mkdir(parents=True, exist_ok=True)
    snapshots = sorted(VERSIONS_DIR.glob("manifest-*.json"), reverse=True)
    return snapshots[0] if snapshots else None


def snapshot_current() -> Path:
    """Copy current manifest to versions/ with today's date."""
    VERSIONS_DIR.mkdir(parents=True, exist_ok=True)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    dest = VERSIONS_DIR / f"manifest-{today}.json"
    if MANIFEST_PATH.exists():
        shutil.copy2(MANIFEST_PATH, dest)
    else:
        dest.write_text("{}")
    return dest


def diff_manifests(current: dict, previous: dict) -> dict:
    """Compare two manifests and return structured change report."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    new_urls = []
    updated_urls = []
    removed_urls = []
    unchanged = 0

    current_keys = set(current.keys())
    previous_keys = set(previous.keys())

    # New entries
    for url in sorted(current_keys - previous_keys):
        entry = current[url]
        new_urls.append({"url": url, "source": entry.get("source", "unknown")})

    # Removed entries
    for url in sorted(previous_keys - current_keys):
        entry = previous[url]
        removed_urls.append({"url": url, "source": entry.get("source", "unknown")})

    # Check for updates (same URL, different hash)
    for url in sorted(current_keys & previous_keys):
        cur_hash = current[url].get("hash", "")
        prev_hash = previous[url].get("hash", "")
        if cur_hash != prev_hash:
            updated_urls.append({
                "url": url,
                "source": current[url].get("source", "unknown"),
                "old_hash": prev_hash,
                "new_hash": cur_hash,
            })
        else:
            unchanged += 1

    return {
        "date": today,
        "new": new_urls,
        "updated": updated_urls,
        "removed": removed_urls,
        "unchanged": unchanged,
    }


def main():
    parser = argparse.ArgumentParser(description="Diff content manifests")
    parser.add_argument("--quiet", action="store_true", help="Print summary only")
    args = parser.parse_args()

    current = load_json(MANIFEST_PATH)

    # Find previous version
    latest = find_latest_version()
    if latest is None:
        previous = {}
        print("No previous manifest found. Treating all entries as new.", file=sys.stderr)
    else:
        previous = load_json(latest)
        print(f"Comparing against: {latest.name}", file=sys.stderr)

    # Snapshot current before reporting
    snap = snapshot_current()
    print(f"Snapshot saved: {snap.name}", file=sys.stderr)

    # Compute diff
    report = diff_manifests(current, previous)

    if args.quiet:
        total_changes = len(report["new"]) + len(report["updated"]) + len(report["removed"])
        print(f"Changes: {total_changes} (new={len(report['new'])}, "
              f"updated={len(report['updated'])}, removed={len(report['removed'])}, "
              f"unchanged={report['unchanged']})")
    else:
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
