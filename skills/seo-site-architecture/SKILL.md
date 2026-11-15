---
name: seo-site-architecture
description: "Plan or restructure website hierarchy, URL patterns, navigation, breadcrumbs, and hub-and-spoke internal linking. Use when mapping site sections or fixing crawl depth and orphan pages, not for XML sitemaps."
---

# Site Architecture & Internal Linking

Design intuitive, crawlable site hierarchies that keep important pages within 3 clicks of the homepage.

## Hierarchy & URL design

- **3-click rule**: important revenue, feature, and hub pages should sit within 3 clicks of `/`.
- **Flat vs deep**: 2 levels for small sites; 3 levels for most SaaS/content sites; 3–4 levels for e-commerce/docs.
- **URL rules**: lowercase, hyphens (`-`, not `_`), human-readable slugs (`/features/analytics`, not `/f/a123` or `?id=123`), consistent trailing-slash policy, no dates in evergreen blog URLs (`/blog/post-title`). Always 301 redirect old URLs when restructuring.
- **Breadcrumbs**: mirror the URL hierarchy (`Home > Features > Analytics`) and pair with `BreadcrumbList` schema.

## Navigation & internal linking

- **Header nav**: 4–7 primary items max; CTA rightmost; order by business priority.
- **No orphan pages**: every indexable page needs at least one descriptive inbound internal link (avoid `"click here"` / `"read more"`).
- **Hub-and-spoke clusters**: pillar hub (`/topic` or `/guides/topic`) links to all spokes; every spoke links back to the hub and to 2–3 relevant siblings.

## Deliverables

1. **Page hierarchy** (ASCII tree with URLs).
2. **Visual sitemap** (Mermaid `graph TD` with nav zones if helpful).
3. **URL map table** (`Page | URL | Parent | Nav Location | Priority`).
4. **Internal linking plan** (hubs, spokes, orphan-page fixes, breadcrumb alignment).

## References

- Site-type hierarchy templates: `references/site-type-templates.md`
- Navigation and mega-menu patterns: `references/navigation-patterns.md`
- Mermaid visual sitemap templates: `references/mermaid-templates.md`
