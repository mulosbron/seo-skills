---
name: seo-dataforseo
description: Live SEO data through the DataForSEO MCP server. Use only when its tools are present in the session and the user needs real SERPs, volumes, backlinks, on-page checks or AI visibility data instead of guidance.
---

# DataForSEO

Check that a tool such as `serp_organic_live_advanced` exists before promising live data. If it does not, say the MCP server is not connected and proceed without numbers.

## Cost

Every call is billed. Prefer bulk endpoints, default to `location_code=2840` (US) and `language_code=en` unless told otherwise, reuse results within the session, and warn before full backlink crawls or large keyword lists. Label results "DataForSEO (live)" in reports.

## Tool map

| Need | Tools |
|------|-------|
| Google / Bing / Yahoo SERP | `serp_organic_live_advanced` (`se` parameter), depth 100 |
| YouTube SERP and video detail | `serp_youtube_organic_live_advanced`, `serp_youtube_video_info_live_advanced`, `_comments_`, `_subtitles_` |
| Keyword ideas | `dataforseo_labs_google_keyword_ideas`, `_keyword_suggestions`, `_related_keywords` |
| Volume / difficulty / intent | `kw_data_google_ads_search_volume`, `dataforseo_labs_bulk_keyword_difficulty`, `dataforseo_labs_search_intent` |
| Trends | `kw_data_google_trends_explore` |
| Backlinks | `backlinks_summary`, `backlinks_backlinks`, `backlinks_anchors`, `backlinks_referring_domains`, `backlinks_bulk_spam_score`, `backlinks_timeseries_summary` |
| Competitors and traffic | `dataforseo_labs_google_competitors_domain`, `_domain_rank_overview`, `_bulk_traffic_estimation`, `_ranked_keywords`, `_relevant_pages`, `_domain_intersection`, `_subdomains`, `_top_searches` |
| On-page and Lighthouse | `on_page_instant_pages`, `on_page_content_parsing`, `on_page_lighthouse` |
| Tech stack / WHOIS | `domain_analytics_technologies_domain_technologies`, `domain_analytics_whois_overview` |
| Content analysis | `content_analysis_search`, `content_analysis_summary`, `content_analysis_phrase_trends` |
| Local listings | `business_data_business_listings_search` |
| What ChatGPT cites for a query | `ai_optimization_chat_gpt_scraper` (locations: `ai_optimization_chat_gpt_scraper_locations`) |
| Brand mentions across LLMs | `ai_opt_llm_ment_search` → `_top_domains` → `_top_pages` → `_agg_metrics`; cross-model: `ai_opt_llm_ment_cross_agg_metrics` |
| Location / language lookups | `serp_locations`, `kw_data_google_ads_locations`, `ai_opt_llm_ment_loc_and_lang`, `ai_optimization_llm_models` |

Historical variants exist for SERP, rank overview and keyword data (`dataforseo_labs_google_historical_*`). Filter options come from the `*_available_filters` tools.

## When results are empty

Report "no data" and suggest a broader query or a different location/language code. Never fill the gap with estimates.
