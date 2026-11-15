---
name: seo-content-strategy
description: "Plan content strategy, topic clusters, editorial roadmaps, keyword extraction, brand voice, and headless CMS workflows for organic traffic, authority, and leads."
---

# SEO Content Strategy & Creation

Plan searchable and shareable content programs, extract target search phrases, and align writing with brand voice. For on-page rules, E-E-A-T, and snippet formatting, pair with `../seo-content/SKILL.md`.

## Strategy rules

- **Searchable first, shareable second**: searchable content captures existing demand (use-case pages, hub-and-spoke clusters, template libraries); shareable content creates demand (original data, contrarian takes, stories).
- **One primary search intent per URL**: avoid keyword cannibalization across cluster pages.
- **No fabricated metrics**: never invent search volumes or keyword difficulty; measure with DataForSEO (`../seo-dataforseo/SKILL.md`) or state that metrics are unknown.
- **Coverage over padding**: word count and keyword density are not Google ranking factors (`../seo-content/SKILL.md`); use length/coverage checks as completeness hints only.

## Keyword extraction mode

When asked to extract SEO keywords or tags from text, return **one lowercase comma-separated line** of up to **50** searchable noun phrases (1–4 words each, ordered by relevance, no duplicates/near-duplicates, no bullets or trailing period).

## Bundled references, templates & scripts

- Headless CMS selection & modeling: `references/headless-cms.md`
- Brand voice & archetypes: `references/brand_guidelines.md`
- Content & blog templates: `references/content_frameworks.md`
- Social adaptation guidelines: `references/social_media_optimization.md`
- Editorial calendar template: `assets/content_calendar_template.md`
- Local analysis scripts (optional heuristics, no network):
  - `python skills/seo-content-strategy/scripts/brand_voice_analyzer.py <file> [json|text]`
  - `python skills/seo-content-strategy/scripts/seo_optimizer.py <file> [primary_keyword] [secondary_keywords]`
