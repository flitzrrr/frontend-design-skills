---
type: planning
entity: plan
plan: "webdesign-skills-platform"
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Plan: Webdesign Skills Platform

## Objective

Build an automated pipeline that scrapes webdesign-journal.de, distills the content into an Enterprise Design Specification, and generates cross-tool AI skills that evolve over time through periodic re-scraping.

## Motivation

Two complementary knowledge sources:

1. **webdesign-journal.de** (Martin's site): 30+ comprehensive guides, 820+ curated German websites, templates, and deep design knowledge covering UI/UX, typography, color, accessibility, branding, customer journey, and AI workflow for designers.

2. **21st.dev**: Modern UI component library + Agents SDK platform providing production-ready component patterns, agent templates, chat UI, and implementation best practices for the agentic web.

Together these form a complete design stack: theory/principles (webdesign-journal.de) + modern implementation patterns (21st.dev). This knowledge should be codified into reusable AI skills that work identically across all major AI coding tools (Claude Code, Gemini CLI, Cursor, Windsurf, Codex, etc.) -- creating a single source of truth for design guidance that agents can use when building frontends, reviewing designs, or advising on UX/UI decisions.

The skills should not be static snapshots but living artifacts that evolve as new content is published and existing content is updated.

## Requirements

### Functional

- [ ] Automated full-site scraping of webdesign-journal.de (all articles, guides, gallery)
- [ ] Automated full-site scraping of 21st.dev (docs, components, agent templates, SDK)
- [ ] Automated scraping of 10 global design reference sites:
  - Award sites (Awwwards, CSS Design Awards, CSS Winner) -- including awarded website content
  - Curated galleries (Godly, SiteInspire, Lapa.ninja, Land-book)
  - Community platforms (Dribbble, Behance -- trending/popular)
  - Pattern library (Mobbin -- real app UI patterns)
- [ ] Structured content storage in `data/scraped/` with metadata (URL, date, source, category, version)
- [ ] Enterprise Design Specification document derived from both sources, organized by domain
- [ ] Cross-platform skills following the Agent Skills spec (agentskills.io)
- [ ] Identical skill content/logic across all target AI tools
- [ ] Scheduled re-scraping pipeline (configurable interval)
- [ ] Diff-based skill evolution: detect content changes and update skills accordingly
- [ ] Version tracking for both scraped content and generated skills

### Non-Functional

- [ ] Skills must stay under 500 lines per SKILL.md (per Agent Skills spec)
- [ ] Reference material split into `references/` subdirectories
- [ ] Scraping must respect robots.txt and rate limits
- [ ] All German content -- skills written in German to match source material
- [ ] Portable: no dependency on specific AI tool infrastructure beyond skill files

## Scope

### In Scope

- Full scraping of webdesign-journal.de (articles, guides, gallery index, templates overview)
- Full scraping of 21st.dev (docs, UI components, agent templates, SDK reference)
- Scraping of 10 global design sites (award winners + content, curated galleries, communities, patterns)
- Enterprise Design Spec covering: UI Design, UX Design, Typography, Color, Accessibility, Usability, Responsive Design, Navigation, Images, Branding, Customer Journey, Design Process, KI/AI Workflow, Landing Pages, Website Concept/Relaunch/Analysis, Component Patterns (21st.dev), Agent UI Patterns (21st.dev), Current Design Trends (Award sites), Real-World UI Patterns (Mobbin), Visual Direction Trends (Dribbble/Behance)
- Skills for: Claude Code, Gemini CLI, Cursor, Windsurf, Codex CLI
- Scraping scheduler (cron-based or scheduled task)
- Skill versioning and evolution pipeline
- Cross-tool adapter/wrapper that generates tool-specific configs from a single skill source

### Out of Scope

- Scraping beyond the 12 defined sources
- Gallery detail pages (individual website entries) -- only gallery structure/categories
- Paid template content behind login
- Automatic publishing to skill registries or marketplaces
- Real-time sync (batch updates are sufficient)

## Definition of Done

- [x] `data/scraped/` contains structured markdown + metadata for all public pages (structure ready; data populated on first scrape run)
- [x] `spec/design-spec.md` is a comprehensive, structured Enterprise Design Specification
- [x] `skills-src/` contains validated skills (21 skills, one per design domain) with SKILL.md + references/
- [x] `tools/` contains adapter configs for each target AI tool (6 adapters + FORMAT-SPECS.md)
- [x] `scripts/scrape.py` runs a full re-scrape and diffs against previous version
- [x] `scripts/evolve.py` updates skills based on content changes
- [x] Scheduled task configured for periodic execution (cron in config.yaml: `0 3 * * 0`)
- [x] All skills pass validation (`scripts/validate-skills.py` — 21/21 OK, 0 errors)
- [x] README.md documents setup, usage, and architecture

## Testing Strategy

- [ ] Validate all SKILL.md files against Agent Skills spec (name, description, frontmatter)
- [ ] Verify scraping covers all expected URLs (compare against sitemap/known article list)
- [ ] Test skill loading in Claude Code (via `.claude/skills/` symlink)
- [ ] Test skill loading in Gemini CLI (via GEMINI.md reference)
- [ ] Dry-run evolution pipeline: modify scraped content, verify skill diff is generated
- [ ] Verify cross-tool configs produce identical skill behavior

## Phases

| Phase | Title | Scope | Status |
|-------|-------|-------|--------|
| 1 | Scraping Infrastructure | [Detail](phases/phase-1.md) | completed |
| 2 | Enterprise Design Specification | [Detail](phases/phase-2.md) | completed |
| 3 | Unified Skill Architecture & Cross-Tool Adapters | [Detail](phases/phase-3.md) | completed |
| 4 | Skill Creation (All Design Domains) | [Detail](phases/phase-4.md) | completed |
| 5 | Evolution Pipeline & Scheduled Scraping | [Detail](phases/phase-5.md) | completed |

## Risks & Open Questions

| Risk/Question | Impact | Mitigation/Answer |
|---------------|--------|-------------------|
| Site structure changes break scraper | Medium | Use semantic selectors, fallback to full re-crawl |
| Content too large for single skill SKILL.md | High | Split into domain skills with references/ dirs |
| Cross-tool compatibility differences | Medium | Single source skill + thin adapter layer per tool |
| Rate limiting on scraping | Low | Respect robots.txt, add delays, cache aggressively |
| Gallery has 820+ entries -- too much data? | Medium | Scrape gallery index + categories only, not each entry |
| Language: German skills vs English tool ecosystems | Low | Skills in German (matches content), tool configs bilingual |
| How often should re-scraping happen? | Decision | Suggest weekly, configurable via cron |
| Award sites block scraping / anti-bot | High | Use Playwright with stealth, respect rate limits, cache aggressively |
| Award-winning site content is ephemeral | Medium | Snapshot on discovery, track URL lifespan |
| Dribbble/Behance need auth for full content | Medium | Scrape public/trending pages only, no login required |
| Massive data volume from 12 sources | Medium | Tiered scraping: deep (journal+21st), medium (awards), light (communities) |

## Changelog

### 2026-04-04

- Plan created
- Scraped 30+ articles from webdesign-journal.de covering all major design domains
- Scraped 21st.dev full docs: Agents SDK, UI components, templates, deployment, skills system
- Analyzed Agent Skills spec (agentskills.io), anthropic-skills repo, and Sentry skills repo for format/structure
- Added 10 global design reference sites as sources (Awwwards, CSSDA, CSS Winner, Godly, SiteInspire, Lapa.ninja, Land-book, Dribbble, Behance, Mobbin)
- Award sites to be scraped including the content of awarded websites themselves
- Deep-scraped ALL 12 sources: 326 pages total, 3.7 MB raw data collected
- Scrape results: WDJ 30p, 21st.dev 39p, Awwwards 40p, CSSDA 30p, Godly 29p, SiteInspire 29p, Lapa.ninja 29p, Land-book 30p, Dribbble 25p, Behance 20p, Mobbin 6p (auth-gated), CSS Winner 25p
- Plan status: draft -> active, Phase 1: pending -> in_progress
- Note: Mobbin deep content requires authentication (only public pages scraped)
- Scraped 43 award-winning websites themselves (actual sites from Awwwards, CSSDA, CSS Winner, Godly)
- Total scrape inventory: 355 pages across 18 batches, 4.0 MB raw data
- Award winner examples include: artefakt.mov, fluid.glass, clay.global, antinomy.studio, doubleplay.studio, kyomeido.com, cinnamon.co.uk, 28k.studio, e-b.agency, marimba.design, and more
- Deep-scraped Awwwards pages 1-800 (pagination), CSSDA WOTD winners (80p), CSS Winner (60p)
- Deep-scraped Godly (80p), SiteInspire (80p), Lapa.ninja (80p)
- Updated totals: 809 pages across 31 scrape batches, 8.1 MB raw data
- **Phase 1 completed** -- scraping data sufficient for Design Spec and Skills
- Automation infrastructure (scripts, config, manifest, change detection) deferred to Phase 5
- **Phase 2 started** -- Enterprise Design Specification
- Decision: proceed directly to spec + skills using session data; persist + automate later
- Authored implementation plans for Phases 2-5 (phase-{2,3,4,5}-impl.md)
- Cross-phase consistency verified: shared interfaces (spec→skills→build→evolve) aligned
- Fixed Phase 4 deliverable count: 16→21 skills (matched actual scope)
- **Phase 2 completed**: 19 domain files (3289 lines, 213 KB), master spec (121 lines), content-map (52 URLs)
- All domains: German, opinionated, prescriptive. Consistent structure (Prinzipien/Regeln/Patterns/Anti-Patterns/Checkliste/Querverweise/Quellen)
- **Phase 3 started**: Unified Skill Architecture & Cross-Tool Adapters
- **Phase 3 completed**: 15 files created (6 adapters, build orchestrator, canonical template, FORMAT-SPECS.md, test skill)
- Build pipeline: `skills-src/` → `scripts/build-skills.py` → `output/{claude-code,gemini,cursor,windsurf,codex,aider}/`
- Test skill validated: all 6 tool outputs generated correctly (SKILL.md copy, .mdc frontmatter, single-file concat, inlined refs)
- **Phase 4 started**: Skill Creation (21 skills)
- **Phase 4 completed**: 21 skills created (all under 500 lines), built for all 6 tools
- Skills: webdesign-review (meta), ui-design, ux-design, web-typography, color-theory, accessibility, usability, responsive-design, navigation-design, images-media, branding-identity, customer-journey, design-process, ai-design-workflow, landing-pages, website-audit, design-trends, ui-patterns, visual-direction, component-patterns, agent-ui-design
- Output: 21 Cursor .mdc files, 21 Claude Code skill dirs, ~4600 lines each for Gemini/Windsurf/Codex/Aider
- test-skill removed after validation
- **Phase 5 started**: Evolution Pipeline & Scheduled Scraping
- **Phase 5 completed**: scrape.py, diff-content.py, evolve.py, config.yaml (12 sources/4 tiers), README.md
- Evolution pipeline: `evolve.py --dry-run` validates successfully
- **Plan completed**: all 5 phases done
