# SEO & GEO Skills

Skills for optimizing websites for Google Search and for generative AI features (AI Overviews, AI Mode, ChatGPT, Perplexity). Each skill holds only what the model cannot know on its own: Google's official guidance, dated policy changes, project thresholds, and hard boundaries.

| Skill | Read it when |
|-------|--------------|
| `skills/seo/SKILL.md` | Any SEO task. Start here. Links to the dated-facts reference and the checker scripts. |
| `skills/seo-audit/SKILL.md` | Auditing a whole site or a single page. |
| `skills/seo-technical/SKILL.md` | robots.txt, AI crawler tokens, indexing/GSC triage, JavaScript rendering, sitemaps, Core Web Vitals. |
| `skills/seo-metadata/SKILL.md` | HTML title/description/canonical/robots, Open Graph, Twitter cards, and social preview debugging. |
| `skills/seo-site-architecture/SKILL.md` | Site hierarchy, 3-click depth, URL patterns, breadcrumbs, internal linking, Mermaid sitemaps. |
| `skills/seo-performance/SKILL.md` | Lighthouse/PageSpeed 4-pillar batch audit, LCP/INP/CLS fixes, font self-hosting, security headers. |
| `skills/seo-content/SKILL.md` | Writing, auditing, refreshing or planning content; keywords; E-E-A-T; snippets. |
| `skills/seo-content-strategy/SKILL.md` | Topic clusters, editorial roadmaps, keyword extraction, brand voice, headless CMS workflows. |
| `skills/seo-schema/SKILL.md` | Structured data & JSON-LD templates. Contains the deprecated/restricted type list. |
| `skills/seo-geo/SKILL.md` | AI Overviews, AI Mode, ChatGPT, Perplexity visibility. Google's official guidance lives here. |
| `skills/seo-programmatic/SKILL.md` | Pages generated at scale from data. Quality gates and scaled-content-abuse limits. |
| `skills/seo-hreflang/SKILL.md` | Multi-language or multi-region sites. |
| `skills/seo-images/SKILL.md` | Image SEO and image performance. |
| `skills/seo-competitor-pages/SKILL.md` | "X vs Y", "alternatives to X", roundup pages. |
| `skills/seo-growth-tools/SKILL.md` | Engineering-as-marketing free tools (calculators, graders, validators) and organic acquisition loops. |
| `skills/seo-forensic-incident-response/SKILL.md` | Sudden traffic or ranking drop. |
| `skills/seo-dataforseo/SKILL.md` | DataForSEO MCP tools are available and live data is needed. |
| `skills/nextjs-seo-indexing/SKILL.md` | The site is a Next.js app. |
| `skills/wordpress-seo-migration/SKILL.md` | Converting React/HTML/Next.js frontends into SEO-preserving WordPress themes. |
| `skills/youtube-seo-optimizer/SKILL.md` | YouTube video, podcast episode or Short metadata. |
| `skills/app-store-optimization/SKILL.md` | Apple App Store & Google Play Store ASO optimization and scoring scripts. |
| `skills/linkedin-seo/SKILL.md` | LinkedIn profile SEO/authority audits and post/carousel/newsletter scripts. |
| `skills/local-legal-seo-audit/SKILL.md` | Law firms, attorneys, forensic experts with a local presence. |
| `skills/seo-blog-writer/SKILL.md` | Transcripts/notes -> ranking SEO blog posts + WordPress/LinkedIn/X/Reddit rewrites (`scripts/format_for_paste.py`, `tools/ai-seo-content-studio.html`). |
| `skills/youtube-title-generator/SKILL.md` | High-CTR YouTube titles from top-10% vs bottom-90% patterns (`scripts/youtube_title_analyzer.py`); pair with `youtube-seo-optimizer`. |

## How to work

1. **Ask before building.** Site URL, goal (traffic, leads, brand), current traffic level, stack (static, CMS, SPA), time horizon. Skip what the user already said. Do not deliver a full audit or strategy in the first reply.
2. **Read the workspace first.** `robots.txt`, `sitemap.xml`, meta tags, schema markup, heading structure, internal links. Findings come from what you saw, not from best-practice lists.
3. **Then propose.** Audit: findings ordered by impact, each with URL, evidence, and fix. Strategy: priority areas with one reason each, then the plan, then the first actions.

## Boundaries

- Recommend; do not edit content or code unless asked.
- No black-hat tactics: keyword stuffing, hidden text, link schemes, PBNs, manufactured mentions.
- Never promise rankings or traffic numbers. Never invent search volumes or metrics; say when data is missing.
- Never recommend HowTo schema, FAQPage on commercial sites for Google rich results, or FID as a metric. Details in `skills/seo/references/google-updates.md`.
- For generative AI, follow Google's guidance in `skills/seo-geo/SKILL.md`. It is still SEO; there is no separate AEO/GEO ranking system and no AI-specific file or markup that Google reads.
