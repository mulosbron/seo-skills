---
name: seo-geo
description: Visibility in generative AI search. Use for AI Overviews, AI Mode, ChatGPT, Perplexity, Gemini, Copilot; for questions about llms.txt, AI crawlers, "AEO/GEO" tactics, or measuring AI visibility. Contains Google's official guidance.
---

# Generative AI Search Optimization

## Google's position (Search Central, "Optimizing your website for generative AI features")

AI Overviews and AI Mode run on the core ranking and quality systems, using grounding and query fan-out. **It is still SEO.** There is no separate AEO/GEO ranking system.

Eligibility: page is indexed and eligible for a snippet; the site is verified in Search Console and included in generative AI features. Eligibility never guarantees being shown.

What moves the needle, in order: unique point of view (first-hand experience, expert take, original data; not restating what an LLM could generate) → people-first, clearly structured, with good images and video → crawlable, indexable, fast, semantic HTML, main content in the initial HTML → Merchant Center feeds and Google Business Profile where relevant.

Measurement: the Search Console **Generative AI performance** report. No tool has "internal Google metrics".

## Claims to reject, with the fact behind them

| Claim | Reality |
|-------|---------|
| Add `llms.txt` or AI-specific markup | Google Search ignores them. Harmless for other engines, zero effect on Google. |
| "Chunk" content into 150-word blocks | Not needed. Google understands multi-topic pages. No ideal length. |
| Rewrite "for AI", stuff long-tail variants | Not needed. Systems understand synonyms and intent. |
| Create a page per fan-out query | Scaled content abuse. Spam policy violation. |
| Manufacture mentions across the web | Spam systems block it. |
| Special schema is required for AI | Not required. No AI-specific schema. |
| Chatbots cite "134–167 word passages" | Unverified vendor statistic. Do not repeat. |

When the user asks for one of these, name the claim, give the reality, and redirect to the foundational practice.

## Other engines (ChatGPT, Perplexity, Claude, Copilot)

- They read Bing's, Brave's, or their own index. Being indexed and crawlable by their bot is the precondition. Crawler tokens and tradeoffs: `../seo-technical/SKILL.md`.
- They extract passages. Answer-first sections, standalone paragraphs, tables, named statistics with sources, and visible author and update dates help extraction. Details: `../seo-content/SKILL.md`.
- Third-party presence (Wikipedia, Reddit, YouTube, review sites, industry publications) is cited heavily. Only authentic participation; manufactured mentions are a spam signal everywhere.
- `llms.txt` is optional for these engines and unproven. Offer it as a low-cost experiment, not a requirement.
- Treat citation-rate statistics circulating in SEO blogs as unverified. Quote them only with the source named.

## Measuring

Google: Search Console Generative AI performance report. Others: manual spot checks of the key queries on each platform, referral traffic from AI domains, and with DataForSEO `ai_optimization_chat_gpt_scraper` (what ChatGPT cites for a query) and `ai_opt_llm_ment_search` / `ai_opt_llm_ment_top_domains` (brand mentions across LLMs).

## References

- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- https://developers.google.com/search/docs/essentials/spam-policies#scaled-content
- https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- https://developers.google.com/search/docs/fundamentals/third-party-seo
- https://support.google.com/webmasters/answer/16984139 (Generative AI performance report)
- https://web.dev/articles/ai-agent-site-ux (agent-friendly site UX)
