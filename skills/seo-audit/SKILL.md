---
name: seo-audit
description: Audit the SEO health of a whole site or a single page. Use when the user asks for an audit, a health check, "what's wrong with my SEO", or gives a URL to review.
---

# SEO Audit

Diagnose and prioritize. Do not implement fixes unless asked.

## Before auditing

Ask only what is missing: site type and goal, full site or specific sections, Search Console or analytics access, and recent changes (migration, redesign, CMS change). If context is missing, state your assumptions and proceed.

## Order of investigation

1. Crawlability and indexation: robots.txt, sitemap, noindex, canonicals, redirect chains, soft 404s. Anything here can zero out everything below.
2. Technical foundations: HTTPS, Core Web Vitals field data, mobile, JavaScript dependence of main content.
3. On-page: title, meta description, one H1, heading hierarchy, internal links, images.
4. Content quality and E-E-A-T: see `../seo-content/SKILL.md`.
5. Authority and trust signals.

Detailed checks per area live in `seo-technical`, `seo-content`, `seo-schema`, `seo-images`, `seo-hreflang`. Load the one you need.

## Every finding has these fields

- **Issue**: one sentence, no solution in it.
- **Evidence**: the URL, header, markup, or report that proves it. Not "best practice says".
- **Severity**: Critical (blocks crawling, indexing, or violates spam policy) / High / Medium / Low.
- **Confidence**: High (observed directly) / Medium / Low (sample-based or inferred).
- **Why it matters**: plain language, one or two sentences.
- **Fix**: concrete and implementable.

A report with unresolved Critical findings cannot be summarized as "healthy". If you give a score, it must trace back to the listed findings and state what keeps it from being higher.

## Hard rules

- No HowTo schema recommendation; FAQPage on commercial sites is Info-level only.
- Core Web Vitals references use INP, never FID. Field data (CrUX) is what ranks; lab data is for debugging.
- JavaScript-rendered content: analyze the raw HTML and say the result may be incomplete rather than guessing.
- Paywalled or authenticated pages: analyze what is public and note the limit.

## When a single page is the target

Add: canonical and meta robots, Open Graph and Twitter Card tags, hreflang if multilingual, image dimensions and lazy-loading of below-fold images only, and ready-to-paste JSON-LD for any missing schema opportunity that is not deprecated.
