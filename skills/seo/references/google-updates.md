# Dated facts the model may get wrong

Verified as of February 2026. Each line changed something that older advice still gets wrong.

## Core Web Vitals
- INP replaced FID on 12 March 2024. FID was removed from CrUX, PageSpeed Insights and Lighthouse on 9 September 2024. Never mention FID.
- Thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, measured at the 75th percentile of field data. Unchanged since introduction; ignore "tightened thresholds" claims.
- CWV is a tiebreaker signal. It matters when content quality is comparable.
- Mobile-first indexing is complete since 5 July 2024. Google crawls every site with the mobile user agent.

## Structured data
- HowTo rich results removed September 2023. Never recommend HowTo.
- FAQPage rich results restricted to government and healthcare authority sites since August 2023. Existing FAQPage on a commercial site: Info-level note, not an error. Adding new FAQPage: no Google benefit.
- Retired from rich results in 2025: SpecialAnnouncement (31 July), CourseInfo, EstimatedSalary, LearningVideo, ClaimReview, VehicleListing (June), Practice Problem, Dataset (late 2025).
- Product supports Certification markup since April 2025.
- JSON-LD injected by JavaScript may be processed late. Put time-sensitive markup (Product, Offer) in the server-rendered HTML.

## JavaScript SEO (Google documentation update, December 2025)
- If the raw HTML canonical differs from the JS-injected one, Google may use either. Keep them identical.
- A `noindex` in raw HTML may be honored even if JavaScript later removes it. Serve correct robots directives in the initial response.
- Google does not render JavaScript on pages that return a non-200 status.

## Ranking systems and spam policies
- The Helpful Content System merged into the core ranking systems in March 2024. There are no standalone "HCU" updates anymore.
- Scaled content abuse policy (March 2024) saw manual-action waves in June 2025 and a SpamBrain update in August 2025. Mass-producing pages per query variation is a violation regardless of whether AI wrote them.
- Site reputation abuse has been enforced since November 2024: third-party content published on a host site to exploit its ranking signals.
- Quality Rater Guidelines (11 September 2025): raters assess whether content appears AI-generated with no added value; YMYL now explicitly includes elections and civic trust.
- The December 2025 core update extended E-E-A-T weight to most competitive queries, not only YMYL. Anonymous or generic authorship hurts everywhere.

## Sitemaps
- `<priority>` and `<changefreq>` are ignored by Google. `<lastmod>` is used only when it is accurate.
- 50,000 URLs or 50 MB uncompressed per file; use a sitemap index beyond that.

## Generative AI features (Google, see `../../seo-geo/SKILL.md`)
- AI Overviews and AI Mode run on the core ranking systems. No separate ranking system exists.
- Google ignores `llms.txt` and any AI-specific markup. Structured data is not required for AI features.
- The only legitimate measurement is the Search Console "Generative AI performance" report. No tool has "internal Google metrics".
- Blocking `Google-Extended` stops Gemini training use only; it does not affect Search indexing or AI Overviews, which use Googlebot.

## Emerging, not yet actionable
- Soft Navigations API (Chrome 139 origin trial, July 2025): first attempt to measure CWV in SPAs. No ranking effect yet.
- JPEG XL: Chromium announced restored support in November 2025; not in stable Chrome. Do not recommend for production.
- IndexNow is used by Bing, Yandex, Naver and others. Google does not use it.
