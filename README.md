# SEO & GEO Skills

Twenty-three focused skill files that give an AI coding agent what it does not already know about SEO, generative AI search (GEO), metadata, site architecture, performance, content strategy, and platform optimization (App Store, LinkedIn, YouTube, Next.js, WordPress).

## Install

```bash
cp -r seo-skills/ my-project/.agents/
```

Agents that read `AGENTS.md` (Google Antigravity, Claude Code, OpenAI Codex, Gemini, Cursor, Windsurf and others) load the table and open one skill per task.

## How it works

`AGENTS.md` makes the agent ask before building (site, goal, traffic, stack, horizon), read the workspace (`robots.txt`, `sitemap.xml`, meta, schema, links), and only then propose. Answer those questions in your first prompt to skip the interview. The agent recommends; it does not edit unless asked, never suggests black-hat tactics, and never promises rankings.

## Skills

| Skill | Use it for |
|-------|-----------|
| `skills/seo/` | Entry point. Shared rules, dated-facts reference, checker scripts. |
| `skills/seo-audit/` | Site or page audit with evidence-based findings. |
| `skills/seo-technical/` | Crawling, AI crawler tokens, indexing/GSC triage, JS rendering, sitemaps, CWV. |
| `skills/seo-metadata/` | HTML metadata, canonicals, Open Graph, Twitter cards, social preview debugging. |
| `skills/seo-site-architecture/` | Site hierarchy, URL patterns, breadcrumbs, internal linking, Mermaid sitemaps. |
| `skills/seo-performance/` | Lighthouse/PageSpeed 4-pillar audit, LCP/INP/CLS fixes, security headers. |
| `skills/seo-content/` | Writing, auditing, refreshing, planning, keywords, E-E-A-T, snippets. |
| `skills/seo-content-strategy/` | Topic clusters, editorial roadmaps, keyword extraction, brand voice, headless CMS. |
| `skills/seo-schema/` | JSON-LD templates, with the deprecated and restricted type list. |
| `skills/seo-geo/` | AI Overviews, AI Mode, ChatGPT, Perplexity. Google's guidance and the myths table. |
| `skills/seo-programmatic/` | Pages at scale: feasibility test and quality gates. |
| `skills/seo-hreflang/` | International sites. |
| `skills/seo-images/` | Image SEO and performance. |
| `skills/seo-competitor-pages/` | "X vs Y", alternatives, roundups. |
| `skills/seo-growth-tools/` | Engineering-as-marketing free tools and organic acquisition loops. |
| `skills/seo-forensic-incident-response/` | Sudden traffic drops. |
| `skills/seo-dataforseo/` | Live data when the DataForSEO MCP server is connected. |
| `skills/nextjs-seo-indexing/` | Next.js specifics. |
| `skills/wordpress-seo-migration/` | React/HTML/Next.js to SEO-preserving WordPress theme conversion. |
| `skills/youtube-seo-optimizer/` | Video, podcast and Shorts metadata. |
| `skills/app-store-optimization/` | Apple App Store & Google Play Store ASO toolkit and Python scripts. |
| `skills/linkedin-seo/` | LinkedIn profile SEO audits and post/carousel/newsletter scripts. |
| `skills/local-legal-seo-audit/` | Law firms and legal professionals with a local presence. |
| `skills/seo-blog-writer/` | Transcripts/notes -> ranking SEO blog posts + WordPress/LinkedIn/X/Reddit rewrites (`scripts/format_for_paste.py`, `tools/ai-seo-content-studio.html`). |
| `skills/youtube-title-generator/` | High-CTR YouTube titles from top-10% vs bottom-90% patterns (`scripts/youtube_title_analyzer.py`); pair with `youtube-seo-optimizer`. |

`skills/seo/references/google-updates.md` holds the facts that changed recently (INP replaced FID, HowTo and FAQ rich results, JavaScript SEO clarifications, scaled content abuse, what Google ignores for AI features). Check it when a date or threshold matters.

## Example prompts

> Audit the SEO health of example.com. Check robots.txt, sitemap.xml, meta tags, headings, internal links, schema and page speed. List every issue with URL, evidence and fix, ordered by impact. Do not edit files.

> example.com dropped 40% after the last deployment. Find what broke.

> Optimize the posts in /content/blog for Google AI Overviews. Follow Google's guidance in seo-geo and tell me per post what to improve.

> We have a travel site with 500 destinations. Tell me whether programmatic pages make sense, and if so design the template, URL and quality gates.

> Write a 1,500-word post on "remote team management best practices" with title, meta description, heading structure, internal link suggestions and schema.

## Adding a skill

Ask first: can the model already do this? If yes, do not add it. A skill earns its place with a project preference, a mistake the model keeps making, a hard boundary, or a pointer to live documentation. Keep it under 80 lines, and write a one-sentence `description` that says exactly when to open it; the description is what triggers the skill. Delete lines as often as you add them.

## Credits

Content was condensed from these sources and from Google Search Central documentation:
AgriciDaniel/claude-seo, coreyhaines31/marketingskills, mrprewsh/seo-aeo-engine, and skills by whoisabhishekadhikari (YouTube SEO, Next.js indexing).
