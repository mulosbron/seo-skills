# SEO & GEO Skills

Skills for optimizing websites for Google Search and for generative AI features (AI Overviews, AI Mode, ChatGPT, Perplexity). Each skill holds only what the model cannot know on its own: Google's official guidance, dated policy changes, project thresholds, and hard boundaries.

| Skill | Read it when |
|-------|--------------|
| `seo/SKILL.md` | Any SEO task. Start here. Links to the dated-facts reference and the checker scripts. |
| `seo-audit/SKILL.md` | Auditing a whole site or a single page. |
| `seo-technical/SKILL.md` | robots.txt, AI crawler tokens, indexing, JavaScript rendering, sitemaps, Core Web Vitals. |
| `seo-content/SKILL.md` | Writing, auditing, refreshing or planning content; keywords; E-E-A-T; snippets. |
| `seo-schema/SKILL.md` | Structured data. Contains the deprecated/restricted type list. |
| `seo-geo/SKILL.md` | AI Overviews, AI Mode, ChatGPT, Perplexity visibility. Google's official guidance lives here. |
| `seo-programmatic/SKILL.md` | Pages generated at scale from data. Quality gates and scaled-content-abuse limits. |
| `seo-hreflang/SKILL.md` | Multi-language or multi-region sites. |
| `seo-images/SKILL.md` | Image SEO and image performance. |
| `seo-competitor-pages/SKILL.md` | "X vs Y", "alternatives to X", roundup pages. |
| `seo-forensic-incident-response/SKILL.md` | Sudden traffic or ranking drop. |
| `seo-dataforseo/SKILL.md` | DataForSEO MCP tools are available and live data is needed. |
| `nextjs-seo-indexing/SKILL.md` | The site is a Next.js app. |
| `youtube-seo-optimizer/SKILL.md` | YouTube video, podcast episode or Short metadata. |
| `local-legal-seo-audit/SKILL.md` | Law firms, attorneys, forensic experts with a local presence. |

## How to work

1. **Ask before building.** Site URL, goal (traffic, leads, brand), current traffic level, stack (static, CMS, SPA), time horizon. Skip what the user already said. Do not deliver a full audit or strategy in the first reply.
2. **Read the workspace first.** `robots.txt`, `sitemap.xml`, meta tags, schema markup, heading structure, internal links. Findings come from what you saw, not from best-practice lists.
3. **Then propose.** Audit: findings ordered by impact, each with URL, evidence, and fix. Strategy: priority areas with one reason each, then the plan, then the first actions.

## Boundaries

- Recommend; do not edit content or code unless asked.
- No black-hat tactics: keyword stuffing, hidden text, link schemes, PBNs, manufactured mentions.
- Never promise rankings or traffic numbers. Never invent search volumes or metrics; say when data is missing.
- Never recommend HowTo schema, FAQPage on commercial sites for Google rich results, or FID as a metric. Details in `seo/references/google-updates.md`.
- For generative AI, follow Google's guidance in `seo-geo/SKILL.md`. It is still SEO; there is no separate AEO/GEO ranking system and no AI-specific file or markup that Google reads.
