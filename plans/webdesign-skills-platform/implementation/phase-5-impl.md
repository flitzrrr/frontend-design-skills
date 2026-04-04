---
type: planning
entity: implementation-plan
plan: "webdesign-skills-platform"
phase: 5
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Implementation Plan: Phase 5 - Evolution Pipeline & Scheduled Scraping

> Implements [Phase 5](../phases/phase-5.md) of [webdesign-skills-platform](../plan.md)

## Approach

Build the automation layer that was deferred from Phase 1: a Python-based scraping + diffing + evolution pipeline that runs on a schedule, detects content changes, updates the design spec, and rebuilds affected skills.

This phase also formalizes the scraping infrastructure (config, manifest, structured storage) and persists the raw session data from Phase 1 into the permanent `data/scraped/` structure.

## Affected Modules

| Module | Change Type | Description |
|--------|-------------|-------------|
| `scripts/scrape.py` | create | Full-site scraper with tiered source config |
| `scripts/diff-content.py` | create | Content change detection (hash-based) |
| `scripts/evolve.py` | create | Orchestrator: scrape → diff → update spec → rebuild |
| `scripts/config.yaml` | create | Source configuration (URLs, tiers, rate limits) |
| `data/scraped/` | create | Persistent structured storage |
| `data/manifest.json` | create | URL/hash/date index |
| `data/versions/` | create | Versioned manifest snapshots |
| `data/changelog.md` | create | Append-only change log |
| `pyproject.toml` | create | Project dependencies |

## Required Context

| File | Why |
|------|-----|
| `plans/webdesign-skills-platform/phases/phase-5.md` | Phase scope, evolution flow, acceptance criteria |
| `plans/webdesign-skills-platform/phases/phase-1.md` | Scraping tier definitions, source list |
| `spec/content-map.json` | Maps URLs → spec domains (for targeted updates) |
| `scripts/build-skills.py` | Existing build pipeline to invoke after spec updates |
| `plans/webdesign-skills-platform/implementation/phase-2-impl.md` | Domain file structure (for spec update logic) |
| `plans/webdesign-skills-platform/implementation/phase-3-impl.md` | Build pipeline interface |

## Implementation Steps

### Step 1: Initialize project and persist session data

- **What**: Create `pyproject.toml` with dependencies (httpx, pyyaml, playwright). Persist the 31 scrape batches from session into `data/scraped/` organized by source/category. Generate initial `data/manifest.json`.
- **Where**: Project root + `data/scraped/`
- **Why**: Formalizes the project and saves Phase 1 data permanently
- **Considerations**: Use `uv` for dependency management. Parse session JSON files to extract individual pages into markdown files with YAML frontmatter.

### Step 2: Create scraping config

- **What**: YAML config defining all 12 sources with URLs, tiers, rate limits, category mappings, pagination rules, and two-level scraping config for award sites.
- **Where**: `scripts/config.yaml`
- **Why**: Centralizes source definitions; scraper reads this to know what to crawl
- **Considerations**: Include tier-specific depth limits. Award sites need `follow_external: true` for two-level scraping.

### Step 3: Implement scraper

- **What**: Python script that reads config.yaml, crawls all sources via searxNcrawl MCP (with Playwright fallback for JS-heavy sites), stores results as markdown + YAML frontmatter, updates manifest.json with content hashes.
- **Where**: `scripts/scrape.py`
- **Why**: Automated, repeatable scraping replacing manual session-based crawling
- **Considerations**: Must handle pagination (Awwwards pages 1-800+), rate limiting, retries, robots.txt. Support `--source` flag for single-source runs. Use content hash (SHA-256 of markdown body) for change detection.

### Step 4: Implement content differ

- **What**: Script that compares current manifest against previous version, classifies changes as new/updated/removed.
- **Where**: `scripts/diff-content.py`
- **Why**: Enables targeted updates instead of full rebuilds
- **Considerations**: Output structured JSON with change list. Snapshot previous manifest to `data/versions/` before overwriting.

### Step 5: Implement evolution orchestrator

- **What**: Script that chains: scrape → diff → update affected spec domains → rebuild affected skills → tag version → append changelog.
- **Where**: `scripts/evolve.py`
- **Why**: Single command for the full evolution cycle
- **Considerations**: Uses `spec/content-map.json` to determine which domains are affected by URL changes. Only rebuilds skills whose spec domains changed. Appends to `data/changelog.md` with date, change summary, affected domains.

### Step 6: Configure scheduled execution

- **What**: Set up a Claude Code scheduled task or cron job for weekly execution of `scripts/evolve.py`.
- **Where**: Scheduled task config or `crontab`
- **Why**: Skills should evolve without manual intervention
- **Considerations**: Weekly on Sundays off-peak. Include notification on significant changes (>3 domains affected). Use Claude Code `scheduled-tasks` MCP if available.

## Testing Plan

| Test Type | What to Test | Expected Outcome |
|-----------|-------------|-----------------|
| Scrape | `uv run scripts/scrape.py --source webdesign-journal` | Pages stored in data/scraped/, manifest updated |
| Idempotency | Run scraper twice, check no duplicate writes | Second run reports 0 changes |
| Diff | Modify one scraped file, run diff-content.py | Detects 1 updated entry |
| Evolution | Full evolve.py run with simulated change | Affected spec domain updated, skill rebuilt |
| Manifest | manifest.json has valid JSON with URL/hash/date per entry | JSON schema validation |
| Changelog | After evolution cycle, changelog has new entry | Grep for today's date in changelog |

**Verify command**: `uv run scripts/evolve.py --dry-run && echo 'OK: evolution pipeline validates'`

### Test Integrity Constraints

- Existing spec domains must not be corrupted by evolution updates
- Existing skills must remain valid after rebuild
- `skills-ref validate` must pass after any evolution cycle

## Rollback Strategy

`data/versions/` contains previous manifest snapshots. To rollback:
1. Restore manifest from `data/versions/manifest-{date}.json`
2. Re-run `scripts/evolve.py --rebuild-from-manifest`
3. This regenerates spec and skills from the previous content state

## Open Decisions

| Decision | Options | Chosen | Rationale |
|----------|---------|--------|-----------|
| Scraping backend | searxNcrawl MCP / Playwright / httpx | searxNcrawl MCP with Playwright fallback | MCP available in Claude Code sessions; Playwright for standalone/CI |
| Schedule frequency | Daily / Weekly / Monthly | Weekly (Sundays) | Balances freshness vs load; design content doesn't change daily |
| Spec update method | Full regeneration / Targeted patch | Targeted patch | Only update affected domains; faster, preserves manual edits |
| Version format | Date-based / Semver | Date-based (YYYY-MM-DD) | Content-driven, not release-driven |

## Reality Check

### Code Anchors Used

| File | Symbol/Area | Why it matters |
|------|-------------|----------------|
| Session tool-results/ (31 files) | Raw scrape data format | Defines what persistent storage must handle |
| `spec/content-map.json` | URL → domain mapping | Evolution pipeline's routing table |
| `scripts/build-skills.py` | Build interface | evolve.py must invoke this correctly |
| `scripts/config.yaml` | Source definitions | Scraper's configuration contract |

### Mismatches / Notes

- Phase 1 was completed with session-based scraping, not a persistent script -- Step 1 bridges this gap
- Award-site two-level scraping (listing → actual site) adds complexity; may need special handling in config
- Some sources (Dribbble, Behance, Mobbin) may require API access or authentication for deeper content in future iterations -- document as known limitation
- Evolution pipeline's spec update logic depends on content-map.json being complete and accurate (Phase 2 deliverable)
