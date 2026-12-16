# Technical SEO and analytics diagnosis

## Contents

- 8. Technical SEO: evidence-first audit checklist
- 9. Analytics and diagnosis

## 8. Technical SEO: evidence-first audit checklist

Start with key commercial URLs, representative templates and known anomalies. Crawl larger authorized sites when necessary; prioritize affected pages by business value and scope. For each issue store URL, affected count, observed evidence, timestamp, expected behavior, owner, proposed fix, risk and retest.

### Eligibility and discovery
- Check HTTP status and redirect chain for final canonical pages, broken internal links, soft 404s, 5xx, timeouts, excessive redirects, TLS, DNS and public accessibility. Use actual request and page evidence, not a crawler label alone. Distinguish intentionally retired pages from faults.
- Inspect each relevant host/protocol's robots.txt rules and actual crawler access (including CDN/WAF and authentication). Robots disallow limits crawling; it does not reliably remove a previously indexed URL. Do not block crawling of a page while relying on its unseen noindex directive. Password protection is appropriate for confidential material; robots isn't security.
- Inspect initial HTML and HTTP headers for meta robots/X-Robots-Tag, noindex, canonical, hreflang (where relevant), and changed directives after rendering. Validate actual index decisions in Search Console when authorized. Avoid accidentally migrating development noindex or staging robots rules to production.
- Compare XML sitemap URLs to canonical/indexable 200 destinations; exclude redirects, error URLs, duplicates and intentional noindex; validate discovery and accurate lastmod where appropriate. Sitemap inclusion is a hint, not indexing.
- Investigate GSC Page Indexing/URL Inspection results: user-declared vs Google-selected canonical, coverage state, last crawl, page fetch, live and indexed tests where available. A public site: search is approximate, not a definitive index audit.

### Architecture, duplication and migration
- Logical navigation and descriptive crawlable HTML links; identify orphan URLs by comparing crawl with sitemap, GSC and analytics. Review click depth, pagination, filters/faceted navigation, duplicate URL parameters and similar templates.
- Implement consistent HTTPS/host/trailing-slash policy where appropriate. Use canonical hints for true duplicate/equivalent pages and permanent redirects for genuine permanent moves; redirect to truly equivalent destinations, avoid chains/loops and blanket homepage redirects. Canonicals are hints, not guarantees. Preserve intent-specific pages.
- For international sites: verify correct country/language landing pages, reciprocal hreflang including self-reference, supported codes, canonical relationships, accessibility and actual regional SERP; do not rely only on IP redirects.
- Before migrations inventory existing URLs, performance, links and target routes; create tested one-to-one redirects where justified, update internal links and sitemap, check staging restrictions, record baseline and monitor after release.

### JavaScript, speed and UX
- Compare server response HTML to rendered DOM for title, canonical, H1, primary copy, links and structured data. Test client-only routes, lazy-loaded content, hydration and error paths. Google can render JS but rendering can fail or be delayed; other crawlers differ and may not execute JS. Use static generation/SSR or robust server-delivered main content where needed; never serve deceptive bot-only copy.
- Review current guidance before relying on JS to modify indexing directives. Keep initial and rendered canonicals consistent; don't put noindex in initial HTML if indexing is desired.
- Check mobile behavior, navigation and accessible interactions. Use field Core Web Vitals where available (75th percentile): target LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1; label missing field data and test lab diagnostics separately. Optimize images, caching, fonts, render-blocking scripts, layout stability and server response where evidence warrants. Do not treat a perfect Lighthouse score as a business KPI.
- Verify schema matches visible content and is eligible for intended search features. No special schema/markup is required solely for Google AI Search. Do not add misleading review/FAQ markup.
- Monitor logs and crawl reports regularly; investigate new regressions rather than chasing aggregate site-health scores. For sufficiently large or frequently changing sites, analyze crawl waste, high-value URL discovery, status codes, duplicate paths and sitemap accuracy.

Priorities: P0 urgent widespread business-critical eligibility outage (e.g. unintended sitewide block/noindex); P1 high-value pages blocked, incorrect redirects/canonicals or material form/UX failure; P2 meaningful template/content/performance issues; P3 hygiene and optional improvement. Assess impact and risk first. After a fix, retest representative URLs and verify actual search reports over appropriate time.

## 9. Analytics and diagnosis

- Establish comparable date windows and data freshness. Prefer prior equal period and year-over-year when seasonality matters; annotate migrations, site launches, campaigns, news, algorithm updates and tracking changes. GSC query data may be anonymized/truncated; total and query/page sums need not match. Check property types, aggregation, report dimensions, search type, filters and completeness.
- Report clicks, impressions, weighted CTR, average position, relevant landing pages, organic sessions, events, qualified leads, pipeline and revenue when accessible. Separate non-brand vs brand via reviewed brand aliases/regex (privacy-filtered queries remain unknown); segment country, device, intent, page group, surface and product.
- Compare absolute and relative changes. Percent change = (current - prior)/prior × 100 only if prior != 0; use absolute delta otherwise. Report CTR movement in percentage points and optionally relative %. Include counts and confidence for small samples. Don't average per-row ratios.
- Investigate when clicks fall: demand/impression change? position or visibility deterioration? CTR change at comparable rank, device and query mix? SERP features/AI summaries/ads/shopping? user journey shift? indexing/technical errors? competitor changes? tracking break? Don't attribute all losses to AI or an algorithm update by coincidence.
- Diagnostic identity: clicks = impressions × fractional CTR. Use base-period and current metrics to quantify how much change follows impression and CTR movement; this is descriptive decomposition, not causal inference. For position stratify comparable query/page pairs, not aggregate position mix only.
- For flat traffic but better conversions, examine qualified intent shifts and conversion path. For growing impressions without clicks, examine category relevance, ranking distribution, SERP features, snippet alignment and zero-click patterns. For lost leads without lost visits, inspect landing page changes, forms, conversion events, sales process, CRM lag and source mix.
- Use first-party Search Console data for actual Google visibility and GA4 for site engagement. Reconcile GSC clicks vs GA4 sessions with known measurement/consent/attribution differences instead of forcing equality. Use CRM lead qualification and pipeline status. Avoid reporting traffic value as actual revenue.
- Validate adverse performance by investigating sample URLs/queries, live SERPs, site logs/change history and official updates. Label strong evidence, plausible alternative explanations and unknowns; propose the smallest useful next measurement.
