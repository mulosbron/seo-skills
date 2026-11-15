---
name: seo-images
description: Image SEO and image performance. Use when auditing alt text, file sizes, formats, lazy loading, responsive images or image-related CLS and LCP.
---

# Image SEO

## Project thresholds

| Image class | Target | Warning | Critical |
|-------------|--------|---------|----------|
| Thumbnail | < 50 KB | > 100 KB | > 200 KB |
| Content image | < 100 KB | > 200 KB | > 500 KB |
| Hero / banner | < 200 KB | > 300 KB | > 700 KB |

Sort the optimization list by estimated savings, largest first.

## Rules that are commonly inverted

- Never `loading="lazy"` on the LCP image. Give it `fetchpriority="high"` instead. Lazy-load below-the-fold images only.
- `decoding="async"` on non-LCP images.
- `width` and `height` (or CSS `aspect-ratio`) on every `<img>`; missing dimensions are the usual CLS source.
- Decorative images: empty `alt=""`, not a keyword. Alt text describes the image for someone who cannot see it; 10–125 characters; keywords only where they describe the content.
- Serve AVIF, then WebP, then JPEG/PNG via `<picture>`. SVG for icons and logos. JPEG XL is not shippable yet.

## Discovery

Images loaded only through CSS `background-image` or JavaScript are invisible to the static audit; say so instead of reporting "no images". Descriptive file names (`blue-running-shoes.webp`) and an image sitemap or `ImageObject` help image search, not web rankings.

## Open Graph

`og:image` 1200×630, absolute URL, with `og:image:width`, `og:image:height` and `og:image:alt`. Check it exists on every page meant to be shared, not only the homepage.
