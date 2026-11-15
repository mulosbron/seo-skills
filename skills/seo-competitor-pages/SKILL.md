---
name: seo-competitor-pages
description: Comparison and alternatives pages. Use when creating or reviewing "X vs Y", "alternatives to X", "best [category] tools" or feature-matrix pages.
---

# Competitor Comparison Pages

## Non-negotiable

- Every competitor claim must be verifiable from a public source, linked where possible. Unknown data is written as "not publicly available", never guessed.
- Pricing carries an "as of [date]" note and a review cadence (quarterly, or when a competitor ships a major change).
- Disclose which product is yours and how the comparison was made. Acknowledge competitor strengths. No false or misleading statements about competitors.
- No aggressive CTAs inside the sections that describe competitors.

## Schema

Product with AggregateRating only when real reviews are on the page. SoftwareApplication for software. ItemList for roundups with `itemListOrder`. No FAQPage or HowTo for Google benefit.

## Keyword patterns worth a page

`[A] vs [B]`, `[A] alternatives`, `best [category] tools`, `[A] vs [B] for [use case]`, `[A] vs [B] pricing`, `is [A] better than [B]`. One page per intent; "A vs B" and "B vs A" are the same page.

## Page formats & URL patterns

| Format | Intent | URL pattern |
|---|---|---|
| **Singular alternative** (`[A] alternative`) | Ready to switch from A | `/alternatives/[competitor]` |
| **Plural alternatives** (`[A] alternatives`) | Early option research | `/alternatives/[competitor]-alternatives` |
| **Head-to-head** (`You vs [A]`) | Final evaluation | `/vs/[competitor]` or `/compare/[competitor]` |
| **Roundup** (`best [category] tools`) | Category comparison | `/best-[category]` |

Keep a single centralized data source per competitor so pricing and feature changes propagate across all comparison pages.

## Structure

Verdict summary above the fold, feature matrix, per-criterion sections, pricing comparison including hidden costs (setup, per-seat, overage), migration stories with named sources, final recommendation. Cross-link related comparisons ("A vs B" ↔ "A vs C") and link feature claims to the feature pages. Visible "last updated" date and a named author with relevant expertise.
