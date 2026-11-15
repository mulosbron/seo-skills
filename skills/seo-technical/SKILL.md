---
name: seo-technical
description: Technical SEO. Use for robots.txt and AI crawler access, indexing and canonicals, JavaScript rendering, redirects, XML sitemaps, security headers, mobile, Core Web Vitals, IndexNow.
---

# Technical SEO

Checklist depth is up to you. These are the parts that are easy to get wrong.

## AI crawler tokens in robots.txt

| Token | Owner | What blocking it does |
|-------|-------|-----------------------|
| `Googlebot` | Google | Removes the site from Search, AI Overviews and AI Mode. Never block. |
| `Google-Extended` | Google | Stops Gemini training use only. No effect on Search or AI Overviews. |
| `GPTBot` | OpenAI | Stops training use. ChatGPT can still cite via browsing. |
| `OAI-SearchBot` | OpenAI | Removes the site from ChatGPT search results. |
| `ChatGPT-User` | OpenAI | Blocks live browsing on user request. |
| `ClaudeBot`, `anthropic-ai` | Anthropic | Stops Claude indexing / training. |
| `PerplexityBot` | Perplexity | Removes the site from Perplexity answers. |
| `Bingbot` | Microsoft | Also removes the site from Copilot. |
| `CCBot` | Common Crawl | Open dataset used for training. Commonly blocked. |
| `Bytespider` | ByteDance | Training. Commonly blocked. |

Blocking a crawler is a business decision (training protection vs. citation visibility). Present the tradeoff; do not pick for the user.

## JavaScript rendering

- Serve title, meta robots, canonical, structured data and main content in the initial HTML. See `../seo/references/google-updates.md` for the December 2025 clarifications on canonical and noindex conflicts and non-200 pages.
- Flag SPA frameworks; CWV field data for soft navigations is not measured yet.

## Indexing and canonicals

- Canonical must be absolute, self-referencing, consistent in scheme, host and trailing slash, and not combined with noindex.
- Redirect chains: one hop. After HTTPS or domain migrations, check for leftover HTTP targets in canonicals, hreflang and sitemaps.
- Index bloat: parameter URLs, faceted navigation and pagination beyond page 1 usually belong noindexed or canonicalized to the base URL.
- GSC indexing triage: separate "Discovered - currently not indexed" (crawl budget / thin / weak internal links) from "Crawled - currently not indexed" (content quality / duplicate intent) and Soft 404s (thin or error-like 200 responses). Keep key pages within 3 clicks and eliminate orphan pages (`../seo-site-architecture/SKILL.md`).

## Sitemaps

- Only canonical, indexable, 200-status URLs. No noindexed or redirected URLs.
- `<lastmod>` reflects real content changes; identical dates on every URL get the field ignored. `<priority>` and `<changefreq>` are ignored by Google.
- 50,000 URLs or 50 MB per file; sitemap index above that. Reference the sitemap in robots.txt.
- Location pages: the `seo-programmatic` quality gates apply (warning at 30+, hard stop at 50+ without justification).

## Core Web Vitals

INP, not FID. Thresholds and measurement rules are in `../seo/references/google-updates.md`. Report CrUX field data when it exists; if the site is too small for CrUX, say so and use Lighthouse as a proxy.

## IndexNow

Used by Bing, Yandex, Naver, Seznam. Not used by Google. Recommend only when those engines matter to the user.

## With DataForSEO

If the MCP tools exist: `on_page_instant_pages` for status codes, meta and broken links, `on_page_lighthouse` for lab scores, `domain_analytics_technologies_domain_technologies` for stack detection.
