---
type: planning
entity: phase
plan: "webdesign-skills-platform"
phase: 5
status: completed
created: "2026-04-04"
updated: "2026-04-04"
---

# Phase 5: Evolution Pipeline & Scheduled Scraping

> Part of [webdesign-skills-platform](../plan.md)

## Objective

Close the loop: automate periodic re-scraping of webdesign-journal.de, detect content changes, and evolve skills accordingly. Skills should improve over time as new articles are published and existing ones are updated.

## Scope

### Includes

- Scheduled scraping task (cron or Claude Code scheduled task)
- Content diff engine: compare new scrape against previous version
- Change classification: new article, updated article, removed article
- Spec update pipeline: propagate content changes into design spec sections
- Skill evolution pipeline: update affected skills when spec changes
- Changelog generation: document what changed and why
- Version tagging for both spec and skills
- Notification on significant changes (optional)

### Excludes (deferred)

- Automatic PR creation for skill updates
- Multi-source scraping (other design sites)
- Semantic diffing (beyond text-level changes)

## Prerequisites

- [ ] Phase 1 complete: scraping infrastructure with manifest
- [ ] Phase 2 complete: design spec with content map
- [ ] Phase 3 complete: build pipeline for skills
- [ ] Phase 4 complete: initial skills authored

## Deliverables

- [ ] `scripts/evolve.py` -- orchestrates: scrape -> diff -> update spec -> rebuild skills
- [ ] `scripts/diff-content.py` -- detects changes between scrape versions
- [ ] `data/changelog.md` -- append-only log of detected changes
- [ ] Scheduled task configuration (weekly re-scrape)
- [ ] `data/versions/` -- versioned snapshots of manifest for rollback
- [ ] Documentation in README.md for the evolution workflow

## Acceptance Criteria

- [ ] `scripts/evolve.py` runs end-to-end: scrape, diff, update, rebuild
- [ ] New articles are detected and classified correctly
- [ ] Updated articles trigger spec section updates
- [ ] Skill rebuild only touches affected domains (not full rebuild)
- [ ] Changelog documents each evolution cycle with dates and changes
- [ ] Scheduled task runs without manual intervention
- [ ] Version snapshots allow rollback to previous state

## Dependencies on Other Phases

| Phase | Relationship | Notes |
|-------|-------------|-------|
| 1 | blocked-by | Scraping infrastructure |
| 2 | blocked-by | Spec update logic |
| 3 | blocked-by | Build pipeline |
| 4 | blocked-by | Initial skills must exist to evolve |

## Notes

**Evolution flow:**
```
Scheduled trigger
  -> scrape.py (full re-crawl)
  -> diff-content.py (compare with previous manifest)
  -> If changes detected:
    -> Update affected spec/domains/*.md sections
    -> Rebuild affected skills via build-skills.py
    -> Tag new version
    -> Append to changelog
```

**Suggested schedule:** Weekly (Sundays, off-peak). Configurable via cron expression.

**Change types:**
- `new_article`: New URL not in previous manifest -> add to spec, potentially new skill section
- `updated_article`: Same URL, different content hash -> update affected spec sections
- `removed_article`: URL in manifest returns 404 -> flag for review, don't auto-remove
