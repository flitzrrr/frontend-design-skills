#!/usr/bin/env python3
"""Scrape web design sources and store as markdown with YAML frontmatter.

Usage:
    python3 scripts/scrape.py                  # scrape all sources
    python3 scripts/scrape.py --source godly   # scrape single source
    python3 scripts/scrape.py --dry-run        # show what would be scraped
    python3 scripts/scrape.py --backend mcp    # show MCP instructions
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "scripts" / "config.yaml"
SCRAPED_DIR = PROJECT_ROOT / "data" / "scraped"
MANIFEST_PATH = PROJECT_ROOT / "data" / "manifest.json"

try:
    import yaml
except ImportError:
    print("ERROR: pyyaml is required. Install with: pip install pyyaml", file=sys.stderr)
    sys.exit(1)


def load_config() -> dict:
    """Load scraping configuration from YAML."""
    with open(CONFIG_PATH) as f:
        return yaml.safe_load(f)


def load_manifest() -> dict:
    """Load the current manifest, or return empty dict."""
    if MANIFEST_PATH.exists():
        with open(MANIFEST_PATH) as f:
            return json.load(f)
    return {}


def save_manifest(manifest: dict) -> None:
    """Write manifest to disk."""
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)


def url_to_slug(url: str) -> str:
    """Convert a URL to a filesystem-safe slug."""
    parsed = urlparse(url)
    path = parsed.path.strip("/")
    if not path:
        path = "index"
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", path).strip("-").lower()
    return slug[:120] or "index"


def content_hash(text: str) -> str:
    """SHA-256 hash of content for change detection."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def html_to_markdown(html: str) -> str:
    """Extract readable text from HTML using BeautifulSoup."""
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("ERROR: beautifulsoup4 is required. Install with: pip install beautifulsoup4",
              file=sys.stderr)
        sys.exit(1)

    soup = BeautifulSoup(html, "html.parser")

    # Remove scripts, styles, nav, footer
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    # Extract text
    text = soup.get_text(separator="\n", strip=True)

    # Clean up excessive whitespace
    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line]
    return "\n\n".join(lines)


def make_frontmatter(url: str, source_name: str, hash_val: str) -> str:
    """Generate YAML frontmatter for a scraped page."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return (
        f"---\n"
        f"url: {url}\n"
        f"source: {source_name}\n"
        f"date: {now}\n"
        f"hash: {hash_val}\n"
        f"---\n\n"
    )


def fetch_page(url: str, rate_limit: float) -> str | None:
    """Fetch a single page using httpx. Returns HTML or None on error."""
    try:
        import httpx
    except ImportError:
        print("ERROR: httpx is required. Install with: pip install httpx", file=sys.stderr)
        sys.exit(1)

    try:
        with httpx.Client(
            timeout=30.0,
            follow_redirects=True,
            headers={"User-Agent": "webdesign-skills-bot/0.1 (+https://github.com)"},
        ) as client:
            resp = client.get(url)
            resp.raise_for_status()
            time.sleep(rate_limit)
            return resp.text
    except httpx.HTTPStatusError as e:
        print(f"  WARN: HTTP {e.response.status_code} for {url}", file=sys.stderr)
        return None
    except httpx.RequestError as e:
        print(f"  WARN: Request error for {url}: {e}", file=sys.stderr)
        return None


def scrape_source(source: dict, manifest: dict, dry_run: bool = False) -> int:
    """Scrape a single source. Returns number of pages stored."""
    name = source["name"]
    base_url = source["url"]
    rate_limit = source.get("rate_limit_seconds", 2)
    max_pages = source.get("max_pages")

    # Build list of URLs to scrape
    urls = []
    paths = source.get("paths")
    if paths:
        urls = [base_url.rstrip("/") + p for p in paths]
    else:
        urls = [base_url]

    if dry_run:
        limit_str = str(max_pages) if max_pages else "unlimited"
        print(f"  [{name}] Would scrape {len(urls)} seed URL(s), max pages: {limit_str}")
        return 0

    source_dir = SCRAPED_DIR / name
    source_dir.mkdir(parents=True, exist_ok=True)

    stored = 0
    for url in urls:
        if max_pages is not None and stored >= max_pages:
            break

        html = fetch_page(url, rate_limit)
        if html is None:
            continue

        md_body = html_to_markdown(html)
        if not md_body.strip():
            print(f"  SKIP: empty content for {url}", file=sys.stderr)
            continue

        slug = url_to_slug(url)
        h = content_hash(md_body)
        frontmatter = make_frontmatter(url, name, h)
        full_content = frontmatter + md_body

        file_path = source_dir / f"{slug}.md"
        file_path.write_text(full_content, encoding="utf-8")

        # Update manifest
        rel_path = str(file_path.relative_to(PROJECT_ROOT))
        manifest[url] = {
            "url": url,
            "source": name,
            "hash": h,
            "date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            "file_path": rel_path,
        }

        stored += 1
        print(f"  [{name}] {url} -> {rel_path}")

    return stored


def print_mcp_instructions():
    """Print instructions for using the MCP backend."""
    print("""
MCP Backend Instructions
========================

To scrape using the searxNcrawl MCP tool (available in Claude Code sessions):

1. Use the 'crawl_site' MCP tool for full-site crawls:
   - Provide the base URL from config.yaml
   - Set max_pages from config
   - Output format: markdown

2. Use the 'crawl' MCP tool for specific pages:
   - Provide individual URLs from the paths list in config.yaml

3. After MCP scraping, save results to data/scraped/{source}/{slug}.md
   with YAML frontmatter (url, date, source, hash).

4. Run 'python3 scripts/diff-content.py' to detect changes.

This backend is recommended for JS-heavy sites that require browser rendering.
""")


def main():
    parser = argparse.ArgumentParser(description="Scrape web design sources")
    parser.add_argument("--source", help="Scrape a single source by name")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would be scraped without fetching")
    parser.add_argument("--backend", choices=["http", "mcp"], default="http",
                        help="Scraping backend (default: http)")
    args = parser.parse_args()

    if args.backend == "mcp":
        print_mcp_instructions()
        return

    config = load_config()
    sources = config.get("sources", [])

    if args.source:
        sources = [s for s in sources if s["name"] == args.source]
        if not sources:
            available = [s["name"] for s in config["sources"]]
            print(f"ERROR: Unknown source '{args.source}'. Available: {', '.join(available)}",
                  file=sys.stderr)
            sys.exit(1)

    manifest = load_manifest()

    if args.dry_run:
        print(f"DRY RUN: Would scrape {len(sources)} source(s):")
        for source in sources:
            scrape_source(source, manifest, dry_run=True)
        print(f"\nSchedule: {config.get('schedule', {}).get('cron', 'not set')}")
        return

    total = 0
    for source in sources:
        print(f"\nScraping: {source['name']} (tier {source['tier']})")
        count = scrape_source(source, manifest)
        total += count
        print(f"  Stored {count} page(s)")

    save_manifest(manifest)
    print(f"\nDone. {total} page(s) scraped. Manifest updated at {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
