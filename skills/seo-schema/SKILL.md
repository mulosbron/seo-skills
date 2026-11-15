---
name: seo-schema
description: Structured data. Use when detecting, validating or generating Schema.org JSON-LD, or when the user asks about rich results. Holds the deprecated and restricted type list.
---

# Schema Markup

JSON-LD in the server-rendered HTML. Only truthful, verifiable data; mark placeholders clearly for the user to fill. Schema makes a page eligible for rich results; it does not guarantee them and does not raise rankings by itself.

## Never recommend

| Type | Status |
|------|--------|
| HowTo | Rich results removed September 2023 |
| SpecialAnnouncement | Deprecated 31 July 2025 |
| CourseInfo, EstimatedSalary, LearningVideo | Retired June 2025 |
| ClaimReview, VehicleListing | Retired from rich results June 2025 |
| Practice Problem, Dataset | Retired from rich results late 2025 |

## Restricted

FAQPage rich results only for government and healthcare authority sites since August 2023. Existing FAQPage on a commercial site: note at Info level, no removal needed. New FAQPage: no Google benefit; acceptable only if the user explicitly wants it for other AI engines.

## Recommend freely

Organization, LocalBusiness, Person, ProfilePage, WebSite (with SearchAction), WebPage, BreadcrumbList, Article / BlogPosting / NewsArticle, Product (Certification supported since April 2025), ProductGroup, Offer, Review, AggregateRating, Service, SoftwareApplication, WebApplication, VideoObject, ImageObject, Event, JobPosting, Course, DiscussionForumPosting, ContactPage.

## Validation checks that catch real errors

Missing `@context`; wrong `@type` casing; relative URLs (must be absolute); dates not ISO 8601; placeholder text left in; `aggregateRating` without real reviews on the page; markup describing content that is not visible to users (spam policy violation); JSON-LD injected by JavaScript for Product or Offer (move to server HTML).

## For AI engines

Google's AI features do not require structured data and have no special schema. Keep using schema for rich results and entity clarity (Organization, Person with `sameAs`). Do not sell schema as an "AI ranking" lever.

## Templates

Reusable Next.js `<JsonLd>` helper, `@graph` multi-entity composition, and valid JSON-LD templates: `references/jsonld-templates.md`.
