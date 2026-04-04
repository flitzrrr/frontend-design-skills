---
type: documentation
entity: feature
feature: evolution-pipeline
version: 1
---

# Feature: Evolution Pipeline

## Description

The evolution pipeline is the automated workflow that keeps design skills current as web content changes. It runs 5 steps: scrape all configured sources, diff against the previous manifest to detect changes, map changed URLs to affected spec domains, rebuild all skill outputs, and append changes to the changelog. The pipeline is designed to run weekly via cron (`0 3 * * 0` -- Sundays at 3am).

One important limitation: spec domain updates (the actual design rule synthesis) require manual AI-assisted review. The pipeline identifies which domains need attention but does not automatically rewrite them.

## User Flow

### Full pipeline

```bash
python3 scripts/evolve.py
```

Runs all 5 steps: scrape -> diff -> map -> build -> changelog.

### Dry run (preview)

```bash
python3 scripts/evolve.py --dry-run
```

Shows what would happen without executing scraping or building. Still reads the current manifest to show state.

### Skip scraping

```bash
python3 scripts/evolve.py --skip-scrape
```

Skips step 1, uses existing scraped data. Useful after manual scraping or MCP-based scraping.

### Scrape individually

```bash
python3 scripts/scrape.py                    # all sources
python3 scripts/scrape.py --source godly     # single source
python3 scripts/scrape.py --dry-run          # preview
python3 scripts/scrape.py --backend mcp      # MCP instructions for JS-heavy sites
```

### Check diff only

```bash
python3 scripts/diff-content.py              # JSON change report to stdout
python3 scripts/diff-content.py --quiet      # summary line only
```

## Technical Flow

### Step 1: Scrape

`evolve.py` calls `scrape.py` as a subprocess.

1. Loads `scripts/config.yaml` with 12 source definitions across 4 tiers
2. For each source: fetches pages via httpx, respects `rate_limit_seconds`, converts HTML to markdown via BeautifulSoup (strips scripts, styles, nav, footer, header, aside)
3. Writes `data/scraped/{source}/{slug}.md` with YAML frontmatter (url, source, date, hash)
4. Updates `data/manifest.json` with URL, hash, date, file path per entry

### Step 2: Diff

`evolve.py` calls `diff-content.py` as a subprocess (capturing stdout).

1. Loads current `data/manifest.json`
2. Finds latest snapshot in `data/versions/manifest-*.json` (sorted by name, descending)
3. Snapshots current manifest to `data/versions/manifest-{date}.json`
4. Compares URL sets and content hashes:
   - **New**: URL in current but not previous
   - **Updated**: Same URL, different hash
   - **Removed**: URL in previous but not current
   - **Unchanged**: Same URL, same hash
5. Outputs JSON report to stdout

### Step 3: Map to domains

`evolve.py` loads `spec/content-map.json` and maps each changed URL to affected domain IDs.

1. Tries exact URL match first
2. Falls back to base domain match (scheme + netloc) for gallery/award sites mapped by base URL
3. Prints affected domains and a note that spec updates require manual AI synthesis

### Step 4: Rebuild

`evolve.py` calls `build-skills.py` as a subprocess. This regenerates all tool outputs from `skills-src/`.

### Step 5: Changelog

If changes were detected (and not dry-run), appends a dated entry to `data/changelog.md`:

```markdown
## 2026-04-04
- New: 3, Updated: 7, Removed: 1
- Affected domains: 03-typography, 16-design-trends
```

## Implementation

| Symbol | File | Line | Purpose |
|---|---|---|---|
| `main()` | `scripts/evolve.py` | 105 | Pipeline orchestrator |
| `run_script()` | `scripts/evolve.py` | 28 | Subprocess runner |
| `find_affected_domains()` | `scripts/evolve.py` | 60 | URL-to-domain mapping |
| `append_changelog()` | `scripts/evolve.py` | 84 | Changelog writer |
| `scrape_source()` | `scripts/scrape.py` | 133 | Per-source scraping |
| `fetch_page()` | `scripts/scrape.py` | 107 | HTTP fetching with rate limiting |
| `html_to_markdown()` | `scripts/scrape.py` | 70 | HTML cleanup + text extraction |
| `diff_manifests()` | `scripts/diff-content.py` | 51 | Hash-based change detection |
| `snapshot_current()` | `scripts/diff-content.py` | 39 | Manifest versioning |

## Edge Cases / Limitations

- **Spec updates are manual**: The pipeline identifies affected domains but cannot automatically synthesize updated design rules. A human or AI-assisted step is needed between "domain affected" and "skills updated."
- **Scraper is HTTP-only by default**: JS-heavy sites (common among award/gallery sites) may not render correctly. The `--backend mcp` flag provides instructions for using the MCP crawl tool as an alternative.
- **Manifest must exist for diffing**: On first run with no previous manifest, all entries are reported as "new."
- **Single-page scraping**: The scraper fetches seed URLs from config but does not crawl/follow links. For deeper scraping, URLs must be listed explicitly or sitemaps configured.
- **Rate limiting is per-request**: The delay is applied after each fetch, not globally. Concurrent scraping of multiple sources is not implemented.
- **No rollback**: While manifest snapshots are preserved in `data/versions/`, there is no automated rollback mechanism. Snapshots serve as reference for manual recovery.
