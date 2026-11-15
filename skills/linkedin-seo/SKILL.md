---
name: linkedin-seo
description: "Optimize LinkedIn profiles for searchability and authority (headline, About, Featured, experience, skills) and generate LinkedIn posts, carousels, newsletters, and 30-day calendars using bundled scripts."
---

# LinkedIn SEO & Content Suite

Combines LinkedIn profile search optimization with a local script-driven content workflow.

## Profile SEO & authority audit

1. **Verification gate**: if only a handle/URL is given and browsing is unavailable or the profile is private, ask the user to paste the profile text—never invent profile facts.
2. **Anchor identity**: unify competing roles around one primary niche/goal to remove brand confusion.
3. **Headline & About SEO**: replace generic job titles with `Authority Statement + Value Proposition + Target Keywords`; place primary search keywords in the first 2–3 lines of About and end with a clear CTA.
4. **Featured & Experience**: ensure active Featured links (portfolio, case studies, top posts) and rewrite experience bullets as `[Action Verb] [Task/Metric] to achieve [Result]`.
5. **Skills hygiene**: trim generic filler skills and consolidate fragmented skills into strategic search-aligned clusters.

## Content generation workflow (bundled scripts)

Scripts live in `skills/linkedin-seo/scripts/` (Python 3.8+, local only, state saved in `skills/linkedin-seo/scripts/memory.md`):

| Command | Script |
|---|---|
| Post | `python skills/linkedin-seo/scripts/generate_post.py ...` |
| Carousel | `python skills/linkedin-seo/scripts/generate_carousel.py ...` |
| Newsletter | `python skills/linkedin-seo/scripts/generate_newsletter.py ...` |
| 30-day calendar | `python skills/linkedin-seo/scripts/generate_calendar.py ...` |
| Memory (`read`/`add`/`clear`) | `python skills/linkedin-seo/scripts/memory_manager.py read` |

Always read `skills/linkedin-seo/scripts/memory.md` (or run `memory_manager.py read`) before generating posts so niche SEO keywords, tone, and feedback history are applied.
