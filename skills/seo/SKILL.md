---
name: seo
description: Entry point for every SEO task. Read first for any request about rankings, organic traffic, indexing, on-page, content, schema or AI search visibility. Routes to the specialized skills and holds the shared rules.
---

# SEO

Follow the interview, workspace-scan and boundaries in `AGENTS.md`. Then load the one specialized skill that matches the task; do not load all of them.

## Shared rules

- Facts that changed recently and that training data may get wrong are listed in `references/google-updates.md`. Check it before stating a threshold, a deprecation, or an update date.
- Google ranks pages for people. Word counts, keyword density and readability scores are not ranking factors; use them only as rough coverage or clarity checks.
- Every finding needs evidence from the actual site (URL, header, markup, Search Console data). No finding from intuition alone.
- Priority order for any report: blocks indexing or violates spam policy → significantly affects rankings → optimization opportunity → cosmetic.
- When data is unavailable (no Search Console access, no CrUX data for a low-traffic site), say so and proceed with what is verifiable.

## Deliverable shape

Audit: findings list ordered by impact, each with URL, evidence, why it matters, fix.
Strategy: priority areas with one reason each → phased plan → first three actions. Write to a markdown file only when the user asks for a file.

## Scripts

Static checks over a local project, no network needed:

```bash
python skills/seo/scripts/seo_checker.py <project_path>   # meta, OG, headings, alt text in HTML/JSX/TSX
python skills/seo/scripts/geo_checker.py <project_path>   # AI-citation readiness heuristics
```
