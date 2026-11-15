---
name: seo-hreflang
description: Multi-language and multi-region SEO. Use when validating or generating hreflang in HTML, HTTP headers or sitemaps, or when international targeting is wrong.
---

# Hreflang

## Rules that invalidate the whole set when broken

- Every page lists itself. Missing self-reference → Google ignores the set.
- Every link is reciprocal. A→B without B→A → both pages lose the signal. Full mesh across all variants.
- Hreflang only on canonical URLs, with URLs that match the canonical exactly (scheme, host, trailing slash). A page whose canonical points elsewhere contributes nothing.
- One `x-default` per set, also reciprocated.
- Same protocol throughout. After an HTTPS migration, stale `http://` entries are the most common breakage.

## Code mistakes seen in the wild

| Wrong | Right | Why |
|-------|-------|-----|
| `eng` | `en` | ISO 639-1 two-letter only |
| `jp` | `ja` | `jp` is a country, not a language |
| `en-uk` | `en-GB` | UK is not an ISO 3166-1 code |
| `es-LA` | `es-MX`, `es-AR`, … | Latin America is not a country |
| `zh` | `zh-Hans`, `zh-Hant` | Script must be specified |
| `US-en` | `en-US` | language first, lowercase; region uppercase |

## Implementation choice

HTML `<link rel="alternate">` for small sites (under roughly 50 variants per page). HTTP `Link` header for non-HTML files. XML sitemap with `xhtml:link` for large sites and cross-domain setups: every `<url>` entry carries the full alternate set including itself, and the `xmlns:xhtml` namespace is declared. Pick one method; duplicating across methods invites drift.

Cross-domain hreflang works, but both domains need return links and both must be verified in Search Console.

## Output

A table per URL: language, self-reference, return links, x-default, status. Then the corrected tag set, ready to paste, in the method the site already uses.
