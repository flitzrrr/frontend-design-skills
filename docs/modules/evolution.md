---
type: documentation
entity: module
module: evolution
version: 1
---

# Module: Evolution Pipeline

## Purpose

The evolution module automates the cycle of detecting web design content changes and propagating them through the system. It comprises four scripts: a scraper (`scrape.py`), a content differ (`diff-content.py`), an orchestrator (`evolve.py`), and a configuration file (`config.yaml`). Together they implement the pipeline: scrape sources -> diff against previous state -> map changes to spec domains -> rebuild skill outputs -> log changes.

## Key Symbols

### evolve.py (`scripts/evolve.py`)

- `main()` (line 105) -- CLI entry point with `--dry-run` and `--skip-scrape` flags
- `run_script(script, args, capture, dry_run)` (line 28) -- Runs a Python script as subprocess
- `load_content_map() -> dict` (line 51) -- Loads `spec/content-map.json`
- `find_affected_domains(report, content_map) -> list[str]` (line 60) -- Maps changed URLs to spec domain IDs using exact match and base-domain fallback
- `append_changelog(report, affected_domains)` (line 84) -- Appends dated entry to `data/changelog.md`

### scrape.py (`scripts/scrape.py`)

- `main()` (line 219) -- CLI: `--source`, `--dry-run`, `--backend {http,mcp}`
- `load_config() -> dict` (line 34) -- Loads `scripts/config.yaml`
- `scrape_source(source, manifest, dry_run) -> int` (line 133) -- Scrapes a single source, returns page count
- `fetch_page(url, rate_limit) -> str|None` (line 107) -- HTTP fetch with httpx, rate limiting, User-Agent
- `html_to_markdown(html) -> str` (line 70) -- Strips scripts/styles/nav/footer, extracts text via BeautifulSoup
- `content_hash(text) -> str` (line 66) -- SHA-256 hash (first 16 chars) for change detection
- `url_to_slug(url) -> str` (line 55) -- Converts URL to filesystem-safe slug (max 120 chars)
- `make_frontmatter(url, source_name, hash_val) -> str` (line 94) -- Generates YAML frontmatter block
- `print_mcp_instructions()` (line 194) -- Prints MCP backend usage instructions for JS-heavy sites

### diff-content.py (`scripts/diff-content.py`)

- `main()` (line 96) -- CLI: `--quiet` for summary-only output
- `diff_manifests(current, previous) -> dict` (line 51) -- Compares two manifests by URL keys and content hashes. Returns report with `new`, `updated`, `removed`, `unchanged` lists.
- `find_latest_version() -> Path|None` (line 32) -- Finds most recent `data/versions/manifest-*.json`
- `snapshot_current() -> Path` (line 39) -- Copies current manifest to `data/versions/manifest-{date}.json`

### config.yaml (`scripts/config.yaml`)

- `schedule.cron` -- Cron expression: `0 3 * * 0` (Sundays at 3am)
- `sources[]` -- 12 source definitions, each with: `name`, `url`, `tier` (1-4), `category`, `max_pages`, `rate_limit_seconds`, optional `paths`, `sitemap`, `follow_awarded`

## Structure

```
scripts/
├── evolve.py             # Orchestrator: scrape -> diff -> map -> build -> log
├── scrape.py             # Web scraper with HTTP and MCP backends
├── diff-content.py       # Manifest-based change detection
└── config.yaml           # 12 sources across 4 tiers

spec/
└── content-map.json      # URL -> domain mapping (used by evolve.py)

data/
├── scraped/{source}/     # Raw scraped markdown (gitignored)
├── manifest.json         # Current URL/hash/date index
├── versions/             # Manifest snapshots for rollback
└── changelog.md          # Append-only evolution log
```

## Dependencies

- **Python packages**: httpx, pyyaml, beautifulsoup4 (declared in `pyproject.toml`)
- **Internal**: `scripts/build-skills.py` (called as subprocess by evolve.py)
- **Data**: `spec/content-map.json` for URL-to-domain mapping

## Data Flow

```
config.yaml (12 sources)
    │
    │  scrape.py
    v
data/scraped/{source}/{slug}.md   +   data/manifest.json
    │
    │  diff-content.py
    v
Change Report (JSON: new/updated/removed/unchanged)
    │                        data/versions/manifest-{date}.json (snapshot)
    │
    │  content-map.json lookup
    v
Affected domain list (e.g., ["03-typography", "16-design-trends"])
    │
    │  NOTE: Spec domain updates require manual AI synthesis
    │
    │  build-skills.py
    v
output/{tool}/ (rebuilt)
    │
    v
data/changelog.md (appended)
```

## Source Tiers

| Tier | Category | Sources | Max Pages | Rate Limit |
|---|---|---|---|---|
| 1 | Deep knowledge | webdesign-journal.de, 21st.dev | unlimited | 1s |
| 2 | Awards | Awwwards, CSSDA, CSS Winner | 80-200 | 2s |
| 3 | Galleries | Godly, SiteInspire, Lapa.ninja, Land-book | 50-100 | 2s |
| 4 | Community | Dribbble, Behance, Mobbin | 10-30 | 3s |
