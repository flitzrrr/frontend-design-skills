---
type: documentation
entity: project-overview
project: webdesign-skills-platform
version: 1
---

# Project Overview: Webdesign Skills Platform

## Purpose

The Webdesign Skills Platform is a knowledge pipeline that distills web design expertise from 12 curated sources (809 pages, 8.1 MB) into structured, AI-tool-compatible skill files. Content is scraped from sources spanning 4 tiers -- from deep knowledge bases like webdesign-journal.de and 21st.dev, through award sites and galleries, to community platforms -- synthesized into a 19-domain Enterprise Design Specification (in English), and built into tool-specific outputs for 9 AI coding tools.

The platform treats design knowledge as living artifacts: a scheduled evolution pipeline periodically re-scrapes sources, detects content changes via hash-based diffing, maps changes to affected spec domains, and triggers skill rebuilds. This ensures the skills stay current as web design practices evolve.

## Architecture

```
  Sources (12 sites, 4 tiers)          Configuration
  ────────────────────────────          ─────────────
  webdesign-journal.de (T1)             scripts/config.yaml
  21st.dev (T1)                           - source definitions
  Awwwards, CSSDA, CSS Winner (T2)        - schedule: cron "0 3 * * 0"
  Godly, SiteInspire, Lapa, Land-book (T3)
  Dribbble, Behance, Mobbin (T4)
           │
           │  scripts/scrape.py (httpx + BeautifulSoup)
           v
  ┌──────────────────────────────────────────────┐
  │  data/scraped/{source}/{slug}.md             │
  │  data/manifest.json  (URL/hash/date index)   │
  └──────────────┬───────────────────────────────┘
                 │  scripts/diff-content.py
                 v
  ┌──────────────────────────────────────────────┐
  │  Change Report (new / updated / removed)     │
  │  data/versions/manifest-{date}.json          │
  └──────────────┬───────────────────────────────┘
                 │  spec/content-map.json (URL -> domain mapping)
                 v
  ┌──────────────────────────────────────────────┐
  │  spec/domains/*.md  (19 domain files)        │
  │  [Manual AI synthesis step]                  │
  └──────────────┬───────────────────────────────┘
                 │
                 v
  ┌──────────────────────────────────────────────┐
  │  skills-src/{skill-name}/SKILL.md            │
  │  21 canonical skills + references/           │
  └──────────────┬───────────────────────────────┘
                 │  scripts/build-skills.py
                 │  tools/adapters/{claude_code,gemini,cursor,...}.py
                 v
  ┌──────────────────────────────────────────────┐
  │  output/claude-code/.claude/skills/          │
  │  output/gemini/GEMINI.md                     │
  │  output/cursor/.cursor/rules/*.mdc           │
  │  output/windsurf/.windsurfrules              │
  │  output/codex/AGENTS.md                      │
  │  output/aider/.aider/conventions.md          │
  └──────────────────────────────────────────────┘
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | All scripts and adapters |
| httpx | HTTP client for scraping |
| BeautifulSoup4 | HTML-to-markdown conversion |
| PyYAML | Config file parsing (config.yaml) |
| Markdown + YAML frontmatter | Skill file format (Agent Skills spec) |
| JSON | Manifest, content-map, change reports |
| Cron | Scheduled weekly re-scraping |

## Directory Structure

```
.
├── spec/                      # Enterprise Design Specification (source of truth)
│   ├── design-spec.md         # Master index document (English)
│   ├── domains/               # 19 domain files (01-ui-design.md ... 19-component-architecture.md)
│   └── content-map.json       # URL -> domain mapping (52 entries)
├── skills-src/                # 21 canonical skill sources
│   ├── _template/             # Skill authoring template
│   └── {skill-name}/         # SKILL.md + optional references/
├── scripts/                   # Build and automation
│   ├── build-skills.py        # Build orchestrator (skills-src -> output)
│   ├── scrape.py              # Web scraper (httpx + BS4)
│   ├── diff-content.py        # Manifest-based change detection
│   ├── evolve.py              # Evolution pipeline orchestrator
│   ├── validate-skills.py     # Skill validation against Agent Skills spec
│   ├── update-counts.js       # Dynamic README badge management
│   └── config.yaml            # 12 source definitions, 4 tiers
├── tools/                     # Tool adapter system
│   ├── adapters/              # 9 adapters + common.py
│   └── FORMAT-SPECS.md        # Output format documentation
├── data/                      # Persistent scraping data
│   ├── scraped/               # Raw markdown per source (gitignored)
│   ├── versions/              # Manifest snapshots for rollback
│   ├── manifest.json          # Current URL/hash/date index
│   └── changelog.md           # Append-only evolution log
├── output/                    # Generated tool outputs (gitignored)
├── plans/                     # Planning documents and phase details
└── pyproject.toml             # Project metadata and dependencies
```

## Modules

| Module | Path | Description | Doc |
|---|---|---|---|
| Spec | `spec/` | Enterprise Design Specification: 19 domains, master index, content map | [modules/spec.md](modules/spec.md) |
| Skills Source | `skills-src/` | 21 canonical skill files following Agent Skills spec | [modules/skills-src.md](modules/skills-src.md) |
| Adapters | `tools/adapters/` | 9 tool-specific output generators + shared utilities | [modules/adapters.md](modules/adapters.md) |
| Build | `scripts/build-skills.py` | Build pipeline: discovers skills, runs adapters, writes output | [modules/build.md](modules/build.md) |
| Evolution | `scripts/evolve.py` + supporting scripts | Scrape-diff-map-rebuild pipeline | [modules/evolution.md](modules/evolution.md) |
| Validation | `scripts/validate-skills.py` | Skill validation against Agent Skills spec constraints | [modules/validation.md](modules/validation.md) |

## Features

| Feature | Description | Doc |
|---|---|---|
| Build Skills | Generate tool-specific outputs for all 9 AI tools from canonical sources | [features/build-skills.md](features/build-skills.md) |
| Evolution Pipeline | Automated scrape-diff-map-rebuild cycle with changelog tracking | [features/evolution-pipeline.md](features/evolution-pipeline.md) |
| Cross-Tool Adapters | Single canonical skill becomes 9 different tool-specific formats | [features/cross-tool-adapters.md](features/cross-tool-adapters.md) |

## Key Interfaces

### content-map.json

Maps source URLs to affected spec domain IDs. Used by the evolution pipeline to determine which domains need review when content changes. Contains 52 URL entries mapping to the 19 domains.

```json
{
  "https://www.webdesign-journal.de/typografie/": ["03-typography"],
  "https://www.awwwards.com": ["16-design-trends", "17-ui-patterns"]
}
```

### config.yaml

Defines all 12 scraping sources with tier, category, rate limits, and page caps. Also contains the cron schedule (`0 3 * * 0` -- Sundays at 3am).

### SKILL.md Format

Each skill follows the Agent Skills spec (agentskills.io):
- YAML frontmatter with `name` (lowercase-hyphenated, max 64 chars) and `description` (max 1024 chars)
- Markdown body under 500 lines
- Optional `references/` directory for supplementary material
- Content in English matching the source material

### Adapter Interface

Every adapter module in `tools/adapters/` exports a single function:

```python
def generate(skills: list[dict], output_dir: Path) -> None
```

Where each skill dict contains: `name`, `description`, `body`, `references`, `skill_dir` -- as produced by `common.parse_skill_md()`.
