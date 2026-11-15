---
name: seo-performance
description: "Audit and fix Core Web Vitals (LCP, INP, CLS), Lighthouse/PageSpeed Insights scores, render-blocking assets, font loading, bundle splitting, and security headers."
---

# SEO Performance & Core Web Vitals

Batch-wise audit and fix workflow for PageSpeed Insights / Lighthouse. Uses **LCP**, **INP**, and **CLS** (never deprecated FID; see `../seo/references/google-updates.md`).

## Thresholds (75th percentile field data)

| Metric | Good | Needs work | Poor |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | ≤ 2.5 s | 2.5–4.0 s | > 4.0 s |
| **INP** (Interaction to Next Paint) | ≤ 200 ms | 200–500 ms | > 500 ms |
| **CLS** (Cumulative Layout Shift) | ≤ 0.1 | 0.1–0.25 | > 0.25 |

CWV is a tiebreaker ranking signal; CrUX field data ranks, Lighthouse lab data diagnoses.

## Audit & fix sequence (Low risk → High risk)

1. **Parse scores & critical bottleneck**: identify which metric (LCP, INP, CLS, FCP, TBT) dominates the drop.
2. **Batch 1 — Quick wins (config/markup)**:
   - Remove `loading="lazy"` from the above-fold LCP image; use `loading="eager"` and `fetchpriority="high"`.
   - Set explicit `width` and `height` (or CSS `aspect-ratio`) on images/embeds to stop CLS.
   - Replace CSS `@import url(...)` (2× render-blocking) with `<link>` tags; self-host `woff2` fonts with `font-display: swap`.
   - Convert heavy images to WebP/AVIF; resize icons/favicons (<50 KB).
   - Add security headers (`CSP`, `COOP`, `X-Frame-Options`, `X-Content-Type-Options: nosniff`, `HSTS`, `Referrer-Policy`) in `vercel.json` / `netlify.toml`.
3. **Batch 2 — Build & runtime**:
   - Code-split large JS bundles (`manualChunks` / dynamic imports); keep main JS chunks lean.
   - Break up long main-thread tasks (>50 ms) and avoid forced layout reflows inside scroll/animation handlers to improve INP/TBT.
   - Virtualize >1,500-node DOM lists.
4. **Batch 3 — Architecture**: move blocking third-party API calls out of the critical rendering path to build time (SSG) or edge-cached server routes.

## Verification

- Verify `npm run build` exits 0 and inspect bundle output.
- Re-test mobile + desktop in PageSpeed Insights / Lighthouse and confirm `robots.txt`, `canonical`, and meta tags remain intact in raw HTML source.
