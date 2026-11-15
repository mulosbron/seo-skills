# Valid JSON-LD Templates & Implementation

Always output JSON-LD in server-rendered HTML (`<head>` or `<body>`). Escape `<` as `\u003c` to prevent script-tag injection. Never use deprecated types (`HowTo`, `SpecialAnnouncement`, etc.) or claim Google rich-result eligibility for `FAQPage` on commercial sites.

## Reusable Next.js App Router component

```tsx
export function JsonLd({ data }: { data: Record<string, unknown> }) {
  const json = JSON.stringify(data).replace(/</g, '\\u003c');
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: json }}
    />
  );
}
```

Use `@graph` (or separate `<JsonLd>` tags) when combining `BreadcrumbList`, `WebPage`, and a primary entity (`SoftwareApplication`, `BlogPosting`, `Product`, `Organization`).

## Core templates

### WebSite (homepage)

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Example Site",
  "url": "https://www.example.com",
  "potentialAction": {
    "@type": "SearchAction",
    "target": {
      "@type": "EntryPoint",
      "urlTemplate": "https://www.example.com/search?q={search_term_string}"
    },
    "query-input": "required name=search_term_string"
  }
}
```

### Organization (brand / about / contact)

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Example Co",
  "url": "https://www.example.com",
  "logo": "https://www.example.com/logo.png",
  "sameAs": [
    "https://x.com/example",
    "https://www.linkedin.com/company/example"
  ]
}
```

### BlogPosting / Article

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Improving Core Web Vitals (LCP, INP, CLS)",
  "url": "https://www.example.com/blog/core-web-vitals",
  "datePublished": "2026-01-15",
  "dateModified": "2026-03-20",
  "author": {
    "@type": "Person",
    "name": "Author Name",
    "url": "https://www.example.com/author/author-name"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Example Co",
    "logo": { "@type": "ImageObject", "url": "https://www.example.com/logo.png" }
  },
  "image": "https://www.example.com/images/core-web-vitals.jpg"
}
```

### SoftwareApplication (SaaS / web tool)

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Tool Name",
  "applicationCategory": "WebApplication",
  "operatingSystem": "Web",
  "url": "https://www.example.com/tools/tool-name",
  "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD" }
}
```

### BreadcrumbList (non-homepage pages)

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.example.com" },
    { "@type": "ListItem", "position": 2, "name": "Tools", "item": "https://www.example.com/tools" }
  ]
}
```
