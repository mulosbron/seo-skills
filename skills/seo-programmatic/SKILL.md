---
name: seo-programmatic
description: Pages generated at scale from structured data (locations, integrations, glossaries, directories, comparisons). Use when planning, building or auditing programmatic SEO. Holds the feasibility test and quality gates.
---

# Programmatic SEO

First decide whether it should be done at all. Then design for quality at scale. Do not generate pages unless asked.

## Feasibility, before any design

Score 0–100 across: repeatable search pattern with consistent intent (20), meaningfully different information per page beyond swapped variables (25, the decisive factor), data that exists, is accurate and maintainable (20), full intent satisfaction per page (15), beatable competition (10), sustainable upkeep (10).

| Score | Verdict |
|-------|---------|
| 80–100 | Proceed |
| 65–79 | Proceed with scope limits |
| 50–64 | Only with strong controls |
| < 50 | Do not proceed; recommend alternatives |

Data defensibility ranks: proprietary > product-derived > user-generated > exclusively licensed > public. Weaker data needs stronger editorial value.

## Quality gates (project thresholds)

| Condition | Action |
|-----------|--------|
| 30+ location pages | Warning. Require 60%+ unique content per page. |
| 50+ location pages | Hard stop. Require the user's justification and local business presence per location. |
| 100+ pages without content review | Warning. Require a sample review (5–10%) before publishing. |
| 500+ pages at once | Hard stop. Publish in batches of 50–100, monitor indexing 2–4 weeks before expanding. |
| < 40% unique content vs. the rest of the set | Thin content risk. Flag. |
| < 30% unique content | Hard stop. Scaled content abuse risk. |

Unique content % = words unique to this page ÷ total words, measured against the other pages in the set. Navigation, header and footer excluded; template boilerplate included.

The test every page must pass: "Would this page be worth publishing if no similar page existed?"

## Safe at scale vs. penalty risk

Safe: integration pages with real setup docs, tool or template pages with downloadable assets, glossary entries with 200+ unique words and examples, product pages with unique specs and reviews, data pages with per-record analysis.

Risky: location pages with only the city swapped, "best X for [industry]" without industry-specific content, "[competitor] alternative" without real comparison data, AI-generated pages with no review, pages where more than 60% is shared template text.

Publishing programmatic content on a domain you do not own to borrow its authority is site reputation abuse (enforced since November 2024).

## Mechanics that matter

- Every page self-canonical; sort, filter and pagination variants canonical to the base URL; if a manual page covers the same topic, the manual page is canonical.
- Hub pages per category, 3–5 related links per page based on data attributes, breadcrumbs with BreadcrumbList.
- Sitemap entries only for indexable pages; `lastmod` from the data's real update time; split at 50,000 URLs.
- Kill switch: high impressions with near-zero engagement across the set, index bloat without traffic, or Search Console spam signals → noindex or roll back the batch.
