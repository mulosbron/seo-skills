---
name: seo-forensic-incident-response
description: Sudden drop in organic traffic or rankings. Use for suspected penalties, core update impact, post-deployment crashes or migration failures. Not for routine audits.
---

# SEO Incident Response

Hypothesis-driven, not a checklist. The goal is the most likely cause and a prioritized recovery plan.

## Triage questions (ask only what is unknown)

1. When did the drop start, and was it a step (1–3 days) or a slide (weeks)?
2. Which metrics: clicks, impressions, average position, conversions? Site-wide or specific sections, countries, devices?
3. Access: Search Console, analytics, server or CDN logs, deployment or CMS change log?
4. Changes in the 30–60 days before: redesign, URL or CMS migration, plugin updates, hosting/CDN/WAF changes, robots.txt, canonicals, redirects, bulk content edits or pruning?
5. Any past manual action or aggressive link building? Seasonal niche or external demand shock?

## Reading the shape of the drop

- Step-like → deployment, technical regression, manual action. Check the change log first.
- Gradual → quality reassessment, competitor gains, algorithmic re-evaluation.
- Only mobile → mobile rendering, CWV, interstitials. Only one country → hreflang, geo-targeting, local factors.
- Non-branded hit much harder than branded → usually algorithmic or quality. Branded also gone → technical or manual action.
- Impressions stable, clicks gone → SERP feature change or title rewrite, not a ranking loss.
- Compare the start date with published core update dates before blaming the algorithm; coincidence with a deployment is the more common cause.

## Technical regressions to rule out first

robots.txt diff, meta robots or X-Robots-Tag noindex on templates, canonical changes, redirect chains or loops, HTTPS/www inconsistency after migration, 5xx or 4xx spikes in logs, WAF or rate limiting hitting Googlebot, sitemap now listing dead URLs, Search Console "Excluded" spike.

## Each hypothesis has

Hypothesis → evidence (GSC segment, log lines, diff, screenshot) → scope of impact → one check that confirms or refutes it → fix. Rank by severity, ease of validation, reversibility.

## Recovery plan

0–3 days: restore crawl, index and availability; revert harmful deployments. 3–14 days: redirects, canonicals, internal links, critical templates. 2–8 weeks: content quality and E-E-A-T work. Then a monitoring plan with the metric that signals recovery and the criteria for closing the incident. State a confidence level on the root cause; do not promise recovery timing.
