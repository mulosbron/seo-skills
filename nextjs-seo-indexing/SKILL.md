---
name: nextjs-seo-indexing
description: SEO indexing for Next.js apps. Use when a Next.js site has Search Console coverage problems, canonical or noindex mistakes, sitemap or robots route issues, or pages that render only on the client.
---

# Next.js Indexing

Framework-specific traps. General indexing rules are in `seo-technical`.

## App Router specifics

- `robots` in `app/layout.js` metadata applies to every page. A single `index: false` there noindexes the whole site. Set robots per page unless sitewide control is intended.
- `alternates.canonical` must be absolute (`https://www.example.com/blog/post`), with one trailing-slash convention sitewide. Relative canonicals are the most common Next.js mistake.
- `generateMetadata` runs on the server; metadata set in client components does not reach the HTML.
- `app/sitemap.js` and `app/robots.js` are the idiomatic routes. Multiple sitemaps: one `sitemap.js` per folder (`app/sitemap-blog/sitemap.js`), each returning its own URL list. `changeFrequency` and `priority` are accepted but ignored by Google.
- Dynamic routes need `generateStaticParams` to be prerendered. In `next build` output, `●` or `○` is prerendered, `λ`/`ƒ` is rendered on request. SEO-critical pages should be prerendered or server-rendered with metadata in the HTML, never client-only.
- `redirects()` in `next.config.js` with `permanent: true` emits 308. Keep destinations final; a destination that itself redirects creates a chain.

## Quick checks

```bash
rg -n 'noindex|index:\s*false' app pages --glob '*.{js,jsx,ts,tsx}'
curl -sI https://www.example.com/sitemap.xml | grep -i 'content-type\|HTTP/'
curl -sI https://www.example.com/old-url | grep -i location
npm run build 2>&1 | grep -E '○|●|λ|ƒ'
```

## Search Console states → likely Next.js cause

| State | Usual cause |
|-------|-------------|
| Duplicate without user-selected canonical | Relative or missing `alternates.canonical`, or trailing-slash mismatch |
| Excluded by noindex | Root layout robots, or a preview/staging flag leaking into production metadata |
| Discovered, currently not indexed | No internal links to the route; only reachable via sitemap |
| Crawled, currently not indexed | Thin or client-rendered content; HTML body nearly empty |
| Page with redirect | Chain through an old slug or a locale redirect |
