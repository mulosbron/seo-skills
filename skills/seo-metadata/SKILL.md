---
name: seo-metadata
description: "Audit and fix HTML metadata, canonical tags, robots directives, favicons, Open Graph, and Twitter/X social sharing cards so pages index cleanly and unfurl as rich previews."
---

# SEO & Social Metadata

Fix page-level metadata and social sharing previews in static/server-rendered HTML.

## Priority order

1. **Uniqueness & no duplicates**: define metadata in one place per page (avoid competing `<head>` systems). Never emit duplicate `<title>`, `<meta name="description">`, `canonical`, or `robots` tags.
2. **Title & description**: unique, readable `<title>` (~50–60 chars) and plain-text `<meta name="description">` (~150–160 chars) on every public page.
3. **Canonical & robots**: self-referencing absolute HTTPS `canonical` matching `og:url`; never combine `noindex` with a different canonical. Mark previews/staging `noindex`.
4. **Open Graph & Twitter cards**: every shareable page sets `og:title`, `og:description`, `og:url`, `og:type` (`website` or `article`), `og:image`, and `twitter:card: summary_large_image`.
5. **Locale & icons**: valid `<html lang>`, `og:locale` when localized, `hreflang` only for existing alternates, plus favicon / `apple-touch-icon` / manifest.

## Why social previews break

| Symptom | Root cause | Fix |
|---|---|---|
| No preview card | Missing `og:title`, `og:description`, or `og:image` | Emit all three in static/SSR HTML |
| Broken image | Relative OG image URL | Use absolute `https://` URL (set `metadataBase` in Next.js) |
| Tiny thumbnail on X | `twitter:card` missing or set to `summary` | Set `summary_large_image` |
| Cropped or rejected image | Wrong ratio or >8 MB | Use **1200×630 px** JPEG/PNG, <8 MB, public GET |
| Missing on crawl | Injected only by client JS | Move to `export const metadata` / `generateMetadata` or SSR `<head>` |

## Verification

- Check raw HTML (not DevTools DOM): `curl -s https://example.com/page | grep -i "canonical\|og:\|twitter:"`
- Check OG image reachability: `curl -sI https://example.com/og.jpg | grep -i "content-type\|content-length\|status"`
- Refresh platform caches after deploy: Facebook Sharing Debugger, LinkedIn Post Inspector (`og:` only; ignores `twitter:`), X Card Validator.
- Keep diffs minimal and scoped to metadata; follow the repo's existing metadata API.
