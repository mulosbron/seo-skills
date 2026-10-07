---
name: seo-content
description: Content for search. Use when writing, auditing, refreshing or planning content, doing keyword research, building topic clusters, checking E-E-A-T, fixing keyword cannibalization, or formatting for featured snippets and AI answers.
---

# SEO Content

## What Google says that most SEO advice ignores

- Word count is not a ranking factor. Page-type minimums below are coverage floors for an audit, never targets for a writer.
- Readability scores (Flesch) are not ranking factors. Use them as a clarity hint only.
- Keyword density is not a factor. One primary topic per page, natural language, synonyms understood by the engine.
- AI-assisted writing is fine when it meets Search Essentials. What gets penalized is content with no added value, repeated structure across pages, and no accountable author.
- Since the December 2025 core update, author attribution and demonstrated experience matter on most competitive queries, not only YMYL. Anonymous or generic bylines are a finding.

## Coverage floors for audits

| Page type | Floor | Unique content |
|-----------|-------|----------------|
| Homepage | 500 | 100% |
| Service / feature | 800 | 100% |
| Blog post | 1,500 | 100% |
| Product | 400 | 80%+ |
| Category | 400 (unique intro) | 100% |
| Location, primary / secondary | 600 / 500 | 60%+ / 40%+ |

A shorter page that fully answers the query beats a longer one that does not. Flag below-floor pages for review, not for padding.

## E-E-A-T evidence to look for

Experience: original photos, data, before/after, specifics that could not be invented. Expertise: named author, credentials relevant to the topic, accurate sourced claims. Authoritativeness: cited by others, consistent topical focus. Trustworthiness: contact details, policies, dates, visible corrections, HTTPS. Trust is the one that matters most and is inferred from the other three.

## Writing for extraction (snippets, AI Overviews, chatbots)

- Lead each section with the answer in roughly 40–60 words, then expand.
- "What is X" sections open with one clean definition sentence.
- Tables for comparisons, numbered lists for processes, question-phrased H2/H3 where the query is a question.
- FAQ answers stand alone: under 50 words, no "as mentioned above".
- Specific statistics with named sources and dates. Original data is the strongest citation magnet.
- Do not write FAQPage or HowTo schema for Google benefit (see `seo-schema`).

## Keyword and cluster planning

- One primary intent per URL. Two pages targeting the same intent is cannibalization: consolidate, differentiate the intent, or canonicalize the weaker one.
- Cluster: pillar page for the head term, supporting pages for sub-intents, every supporting page linking to the pillar and to two or three siblings with descriptive anchors.
- Never state search volume or difficulty you did not measure. Use DataForSEO (`kw_data_google_ads_search_volume`, `dataforseo_labs_bulk_keyword_difficulty`, `dataforseo_labs_search_intent`) when available; otherwise say the numbers are unknown.

## Refreshing old content

Priorities: pages losing rankings, statistics older than two years, dates in titles, dead external links, missing recent developments. Change the visible "updated" date and `dateModified` only when the content materially changed.

## Metadata

Title around 50–60 characters, primary keyword early, unique per page. Meta description around 150–160 characters; it affects clicks, not rankings. Google rewrites both when they do not match the page.
