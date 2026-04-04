---
type: planning
entity: phase
plan: "webdesign-skills-platform"
phase: 1
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Phase 1: Scraping Infrastructure

> Part of [webdesign-skills-platform](../plan.md)

## Objective

Build a robust, repeatable scraping pipeline that crawls webdesign-journal.de and stores all public content in a structured, versioned format suitable for downstream processing.

## Scope

### Includes

- Python scraping script using searxNcrawl MCP + Playwright (for JS-heavy award sites)
- **12 Sources with tiered scraping depth:**

  **Tier 1 -- Deep (full content extraction):**
  - webdesign-journal.de: sitemap + all articles/guides/gallery
  - 21st.dev: docs, UI components, agent templates, SDK

  **Tier 2 -- Medium (award winners + their actual websites):**
  - Awwwards: Site of the Day/Month/Year + scrape awarded site content
  - CSS Design Awards: WOTD winners + scrape awarded site content
  - CSS Winner: Star-rated winners + scrape awarded site content

  **Tier 3 -- Curated galleries (listings + metadata):**
  - Godly: curated sites with animation/motion focus
  - SiteInspire: filtered by style/type/subject
  - Lapa.ninja: landing pages by industry
  - Land-book: landing pages by color/type/industry

  **Tier 4 -- Community trends (trending/popular only):**
  - Dribbble: trending shots in web design category
  - Behance: featured/popular web design projects
  - Mobbin: real app UI patterns and flows

- Content extraction to structured Markdown with YAML frontmatter (title, URL, source, category, date, version hash, tier)
- Storage in `data/scraped/` organized by source and category subdirectories
- For award sites: two-level scraping (award page -> awarded website content)
- Content deduplication and change detection (hash-based diffing)
- Manifest file (`data/manifest.json`) tracking all scraped URLs, dates, and content hashes
- Rate limiting and robots.txt compliance

### Excludes (deferred to later phases)

- Design Spec generation (Phase 2)
- Skill creation (Phase 4)
- Scheduled execution (Phase 5)

## Prerequisites

- [ ] Project directory initialized (`/Users/Martin/git/design/`)
- [ ] Python 3.11+ available
- [ ] searxNcrawl MCP accessible (or Playwright as fallback)

## Deliverables

- [ ] `scripts/scrape.py` -- full-site scraper with configurable targets
- [ ] `scripts/config.yaml` -- scraping configuration (URLs, categories, rate limits)
- [ ] `data/scraped/` -- structured content organized by category
- [ ] `data/manifest.json` -- index of all scraped content with metadata
- [ ] `data/scraped/webdesign-journal/articles/` -- blog articles (28+ known)
- [ ] `data/scraped/webdesign-journal/guides/` -- comprehensive guides (16+ known)
- [ ] `data/scraped/webdesign-journal/gallery/` -- gallery index and categories
- [ ] `data/scraped/webdesign-journal/resources/` -- templates, tools, library overview
- [ ] `data/scraped/21st-dev/docs/` -- SDK docs, agent config, deployment
- [ ] `data/scraped/21st-dev/components/` -- UI component patterns
- [ ] `data/scraped/21st-dev/templates/` -- agent templates and use cases
- [ ] `data/scraped/awards/awwwards/` -- winners + awarded site content
- [ ] `data/scraped/awards/cssda/` -- winners + awarded site content
- [ ] `data/scraped/awards/csswinner/` -- winners + awarded site content
- [ ] `data/scraped/galleries/godly/` -- curated sites
- [ ] `data/scraped/galleries/siteinspire/` -- curated sites by style/type
- [ ] `data/scraped/galleries/lapa-ninja/` -- landing pages by industry
- [ ] `data/scraped/galleries/land-book/` -- landing pages by type/color
- [ ] `data/scraped/community/dribbble/` -- trending web design shots
- [ ] `data/scraped/community/behance/` -- featured web design projects
- [ ] `data/scraped/community/mobbin/` -- real app UI patterns

## Acceptance Criteria

- [ ] Scraper discovers and crawls all sources (minimum 200 pages across all 12 sources)
- [ ] Each scraped page stored as individual `.md` file with valid YAML frontmatter
- [ ] Manifest tracks URL, title, category, scrape date, content hash
- [ ] Re-running scraper detects unchanged content (no duplicate writes)
- [ ] Re-running scraper detects changed content (updates file + manifest)
- [ ] Script runs cleanly with `uv run scripts/scrape.py`

## Dependencies on Other Phases

| Phase | Relationship | Notes |
|-------|-------------|-------|
| 2 | blocks | Phase 2 needs scraped content as input |
| 5 | parallel | Phase 5 wraps this scraper in a scheduler |

## Notes

Known content categories from scraping:
- **webdesign-journal.de**: 28+ articles, 16+ guides, 820+ gallery entries, templates/kits
- **21st.dev**: SDK docs (agents, deploy, skills, themes), UI components, 12+ agent templates
- **Award sites**: Recent winners (SOTD/SOTM/SOTY) + the actual awarded websites
- **Galleries**: Curated sites filtered by style, industry, type
- **Community**: Trending/popular shots and projects in web design
- **Mobbin**: Categorized real-app UI patterns and user flows

Award site scraping is two-level: first scrape the award listing (title, URL, description, scores), then follow the link to scrape the actual awarded website's content/structure.
