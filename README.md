# Frontend Design Skills

[![Skills](https://img.shields.io/badge/skills-21-blue?style=flat-square)](skills-src/)
[![Domains](https://img.shields.io/badge/domains-19-green?style=flat-square)](spec/domains/)
[![Tools](https://img.shields.io/badge/tools-6-orange?style=flat-square)](tools/adapters/)
[![Sources](https://img.shields.io/badge/sources-12-purple?style=flat-square)](scripts/config.yaml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

**21 opinionated web design skills** distilled from **12 curated sources** (809 pages). One build, every major AI coding tool.

---

## Quick Start

Copy the pre-built skills for your AI tool:

```bash
# Claude Code
cp -r output/claude-code/.claude /path/to/your/project/

# Cursor
cp -r output/cursor/.cursor /path/to/your/project/

# Windsurf
cp output/windsurf/.windsurfrules /path/to/your/project/

# Gemini CLI
cp output/gemini/GEMINI.md /path/to/your/project/

# Codex CLI
cp output/codex/AGENTS.md /path/to/your/project/

# Aider
cp -r output/aider/.aider /path/to/your/project/
```

Or rebuild from source:

```bash
python3 scripts/build-skills.py          # all tools
python3 scripts/build-skills.py --tool cursor  # single tool
```

---

## Platform Support

| Platform | Output Format | Install Method |
| --- | --- | --- |
| Claude Code | `.claude/skills/<name>/SKILL.md` | Copy directory |
| Cursor | `.cursor/rules/<name>.mdc` | Copy rules |
| Windsurf | `.windsurfrules` (single file) | Copy file |
| Gemini CLI | `GEMINI.md` (single file) | Copy file |
| Codex CLI | `AGENTS.md` (single file) | Copy file |
| Aider | `.aider/conventions.md` | Copy file |

---

## Skills

| Category | Skills | Source Domains |
| --- | --- | --- |
| **Meta** | `webdesign-review` | Orchestrates all 20 domain skills |
| **Core Design** | `ui-design`, `ux-design` | Layout, hierarchy, grids, IA, interaction |
| **Detail** | `web-typography`, `color-theory`, `accessibility` | Fonts, color, WCAG, BFSG |
| **Implementation** | `responsive-design`, `navigation-design`, `usability`, `images-media`, `branding-identity` | Mobile-first, menus, forms, SVG, brand |
| **Strategy** | `customer-journey`, `design-process`, `ai-design-workflow`, `landing-pages`, `website-audit` | Personas, briefing, KI, conversion, relaunch |
| **Trends** | `design-trends`, `ui-patterns`, `visual-direction`, `component-patterns`, `agent-ui-design` | Awards, Mobbin, Dribbble, 21st.dev |

All skills are written in **German** (matching source material). Frontmatter names and descriptions are in English (per Agent Skills spec).

<details>
<summary>Skill format (Agent Skills spec)</summary>

Each skill in `skills-src/<name>/` follows the [Agent Skills](https://agentskills.io) specification:

```
skills-src/<name>/
  SKILL.md          # < 500 lines, YAML frontmatter (name, description)
  references/       # Detailed patterns, code examples, checklists
```

The build pipeline transforms this canonical format into tool-specific outputs via 6 adapters.

</details>

---

## Sources

Content is scraped from 12 web design sources across 4 tiers:

| Tier | Source | Pages | Focus |
| --- | --- | ---: | --- |
| 1 (deep) | [webdesign-journal.de](https://www.webdesign-journal.de/) | 30 | UI/UX, typography, color, accessibility, branding, KI |
| 1 (deep) | [21st.dev](https://21st.dev/) | 39 | Component patterns, Agents SDK, chat UI |
| 2 (awards) | [Awwwards](https://www.awwwards.com/) | ~200 | Award-winning sites + their content |
| 2 (awards) | [CSS Design Awards](https://www.cssdesignawards.com/) | 80 | WOTD winners |
| 2 (awards) | [CSS Winner](https://www.csswinner.com/) | 60 | Award winners |
| 3 (galleries) | [Godly](https://godly.website/) | 80 | Curated design gallery |
| 3 (galleries) | [SiteInspire](https://www.siteinspire.com/) | 80 | Design inspiration |
| 3 (galleries) | [Lapa.ninja](https://www.lapa.ninja/) | 80 | Landing page gallery |
| 3 (galleries) | [Land-book](https://land-book.com/) | 30 | Design gallery |
| 4 (community) | [Dribbble](https://dribbble.com/) | 25 | Trending/popular shots |
| 4 (community) | [Behance](https://www.behance.net/) | 20 | Trending projects |
| 4 (community) | [Mobbin](https://mobbin.com/) | 6 | Real app UI patterns (public) |

Total: **809 pages**, 8.1 MB raw data, synthesized into a 19-domain Enterprise Design Specification.

---

## Architecture

```
  12 Web Design Sources (4 tiers)
  scripts/config.yaml
          │
          │ scrape.py
          ▼
  data/scraped/  +  data/manifest.json
          │
          │ diff-content.py
          ▼
  Change Report  →  content-map.json  →  spec/domains/*.md
                                              │
                                              │ (AI synthesis)
                                              ▼
                                         skills-src/
                                         21 canonical skills
                                              │
                                              │ build-skills.py
                                              ▼
                                  ┌──────────────────────────┐
                                  │  output/                  │
                                  │  ├── claude-code/         │
                                  │  ├── cursor/              │
                                  │  ├── windsurf/            │
                                  │  ├── gemini/              │
                                  │  ├── codex/               │
                                  │  └── aider/               │
                                  └──────────────────────────┘
```

---

## Directory Structure

```
frontend-design-skills/
  spec/                     Enterprise Design Specification
    design-spec.md          Master index (19 domains)
    domains/                Per-domain spec files (01–19)
    content-map.json        URL → domain mapping
  skills-src/               Canonical skill sources (21 skills)
    _template/              Skill authoring template
    webdesign-review/       Meta-skill (orchestrates all domains)
    ui-design/              ...through to...
    agent-ui-design/        ...all 21 skills
  tools/                    Cross-tool adapter system
    adapters/               6 Python adapters + common.py
    FORMAT-SPECS.md         Output format documentation
  scripts/                  Build and automation
    build-skills.py         Canonical → tool-specific outputs
    validate-skills.py      Agent Skills spec validation
    scrape.py               Source scraper
    diff-content.py         Content change detection
    evolve.py               Evolution pipeline orchestrator
    config.yaml             Source configuration (12 sources)
  data/                     Persistent scraping data
    manifest.json           URL/hash/date index
    changelog.md            Evolution log
    scraped/                Raw markdown (gitignored)
    versions/               Manifest snapshots
  output/                   Generated tool outputs (gitignored)
  docs/                     Project documentation
```

---

## Evolution Pipeline

Skills evolve over time as source content changes:

```bash
python3 scripts/evolve.py              # full pipeline
python3 scripts/evolve.py --dry-run    # preview
python3 scripts/evolve.py --skip-scrape  # diff + rebuild only
```

The pipeline: **scrape** → **diff** → **map affected domains** → **rebuild skills** → **log changes**.

Spec domain updates require AI synthesis and are flagged for manual review. Schedule: weekly (Sundays 3am, configurable in `config.yaml`).

---

## Validation

```bash
python3 scripts/validate-skills.py
```

Checks all 21 skills against the Agent Skills spec: frontmatter (name, description), naming conventions, line limits.

---

## License

MIT
