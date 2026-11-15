---
name: wordpress-seo-migration
description: "Convert React, Vite, Next.js, or static HTML codebases into pixel-perfect, SEO-preserving WordPress themes with dynamic ACF fields, wp_head/wp_footer hooks, and preserved metadata/schema."
---

# WordPress SEO-Preserving Migration

Convert static or React/Next.js frontends into dynamic WordPress themes without breaking visual fidelity or technical SEO.

## Mandatory 4-phase workflow

1. **Forensic UI & SEO comparison**: audit source components vs WordPress templates side by side (no edits during discovery). Record title/meta, canonical, heading hierarchy (`H1`→`H2`→`H3`), alt attributes, and JSON-LD schema.
2. **Full audit**: check UI parity, SEO preservation, CMS editability (ACF / custom fields), dynamic navigation, and Core Web Vitals (LCP, INP, CLS).
3. **Classified action plan**: mark tasks `SAFE`, `RISKY`, or `BLOCKED`.
4. **Iterative fixes**: apply one `SAFE` fix at a time and verify zero unintended DOM/CSS/layout drift.

## Non-negotiable technical & SEO rules

- **Absolute UI lock**: preserve Tailwind/CSS class names, layout, spacing, typography, and DOM nesting.
- **Core WP hooks**: include `wp_head()` before `</head>` in `header.php`, `wp_footer()` before `</body>` in `footer.php`, and `get_header()` / `get_footer()` in page templates so SEO plugins and metadata render cleanly.
- **Navigation without wrapper bloat**: use `'container' => false` and a custom `Walker_Nav_Menu` when preserving exact Tailwind/CSS header markup.
- **Dynamic paths & fields**: replace static asset paths with `get_template_directory_uri()` and static copy with `the_title()`, `the_content()`, or `get_field()`.
- **No deprecated schema/metrics**: preserve valid JSON-LD and avoid introducing `HowTo`, commercial `FAQPage` rich-result claims, or `FID` (`../seo/references/google-updates.md`).
