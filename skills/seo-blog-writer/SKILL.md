---
name: seo-blog-writer
description: Converts YouTube video transcripts or raw notes into Google-ranking SEO blog posts and multi-platform rewrites (WordPress, LinkedIn Articles, X, Reddit) with front-loaded keywords, simple conversational prose, and one-sentence-per-line formatting.
---

# SEO Blog Writer & Multi-Platform Rewriter Skill

## Purpose
Transform a raw video transcript or topic into publication-ready, high-readability SEO articles and unique platform-specific variations that funnel traffic to a target offer.

## Required Inputs
- `keyword`: Primary SEO target keyword.
- `transcript` (or source notes): Raw YouTube transcript or core material.
- `source_context` (optional): Brand/author bio and CTA destination URL.
- `variations` (optional, default `1`): Set to `5` or `10` for multi-platform distribution (WordPress, LinkedIn Article, X, Reddit).

## Strict Writing & SEO Rules
1. **Headline Options First**: Generate **5 short, attention-grabbing SEO headline options** that include `keyword`.
2. **Front-Load the Keyword**: Place the exact `keyword` naturally inside the **very first sentence** of the article.
3. **Simple, Conversational Language**:
   - Write at an accessible, jargon-free reading level.
   - Keep tone direct, helpful, and human—never stiff or academic.
4. **One Sentence Per Line Formatting**:
   - Put **every sentence on its own line** (blank line between sentences/short paragraphs) for effortless skimmability on mobile and desktop.
5. **Structure & Hierarchy**:
   - Use clear `H2` and `H3` subheadings containing natural keyword variations.
   - Include concise bullet lists for steps, tools, or checklists.
   - Answer the core searcher intent thoroughly (quality and usefulness drive rankings).
6. **Strategic CTAs**:
   - Weave 2–3 natural CTAs (early, mid, and closing) linking to the user's `source_context` funnel/offer URL.
7. **Multi-Platform Rewriting (When Requested)**:
   - Rewrite the core piece uniquely for each target channel (e.g., LinkedIn Article with clean headers, Reddit value-first breakdown without hard selling, X summary thread) so no duplicate copy is published.

## Output Format
1. `5 Headline Options`
2. `Meta Description` (<= 155 characters, includes `keyword`)
3. `Full SEO Article` (Markdown, ready to paste into WordPress or LinkedIn "Write Article")
4. `Optional Platform Rewrites` (if requested)
