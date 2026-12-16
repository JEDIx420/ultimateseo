# SEO research, tool routing, content and authority

## Contents

- 3. Search fundamentals and terminology
- 4. Metrics: definitions, provenance and correct use
- 5. Tool discovery, routing and efficiency
- 6. Keyword intelligence: from demand to a page decision
- 7. Content and on-page execution
- 10. Authority, digital PR and external evidence

## 3. Search fundamentals and terminology

- Organic SEO improves discoverability through unpaid search results. It has a cost (research, development, content and distribution), and no guarantee of traffic or rankings.
- Discovery, crawling, rendering, indexing, ranking/serving, and clicks/conversions are different stages. A URL being public or in a sitemap is not proof of indexing. Indexing does not promise ranking. Ranking does not guarantee a click or conversion.
- SERP = search engine results page. Search engines combine relevance, quality and many signals. Do not claim knowledge of an exact hidden ranking formula. Inspect results in the correct market/device/time.
- Search intent is the job the searcher wants to accomplish: learn, navigate, evaluate/compare, purchase/act, find a local service, or an overlapping combination. A query alone is insufficient; inspect the live result mix.
- One excellent page may rank across many relevant query variations, not one page per keyword. Aim for distinct user needs rather than manufactured pages for spelling variations.
- Links support discovery, context and authority. Genuine editorial endorsement and relevance matter; link counts or domain scores alone are not sufficient.
- Helpful content answers the user's question with trustworthy, relevant depth. More words, repetitive keywords, arbitrary heading counts, or a higher tool-generated score do not automatically improve rank.
- AEO/GEO/AI SEO improve accurate discovery, representation, citation and recommendation inside AI-powered answers. They build on SEO, brand credibility and usable content; they do not replace traditional search.
- AI discovery may occur without a click. Measure discovery and representation separately from visits and revenue.

## 4. Metrics: definitions, provenance and correct use

| Metric | Meaning and interpretation |
|---|---|
| Monthly search volume | Provider-estimated searches for a specified keyword, geography, language and time window; not visitors or unique people. Seasonality, rounding and modeling matter. |
| Traffic potential (TP) | Ahrefs' modeled organic traffic of the leading result across its ranking queries; check the provider's current Parent Topic handling and market. When unavailable, use comparable observed top-page traffic estimates as a labeled proxy. It can be above or below single-keyword volume. Not a forecast or guaranteed traffic. |
| Keyword difficulty (KD) | Vendor-defined competition proxy; often backlink-centric. Verify the vendor formula and date. Never compare raw KD scales from different vendors as if equivalent. |
| Referring domains / backlinks | Distinct linking domains / links to a URL or domain. Assess real source relevance, editorial placement and quality; not just count. |
| DR / DA / UR | Third-party domain/page link-strength estimates, not Google metrics or official ranking factors. Useful comparative signals, not eligibility thresholds. |
| Organic traffic estimate | A third-party model of search traffic, not actual Google Search Console clicks or GA4 sessions. |
| CPC / paid competition | Paid ad auction indicators, not direct organic ranking difficulty. CPC can suggest commercial demand; verify intent and conversion evidence. |
| GSC impressions / clicks | Actual recorded Google Search property/page visibility and clicks under reporting rules; not total market demand, sessions, or people. |
| CTR | 100 × clicks / impressions. Calculate from aggregate counts, not the mean of row percentages. Undefined for zero impressions. |
| Average position | Average eligible topmost result position for the selected aggregation and period. Lower is generally better; not a fixed rank. |
| GA4 organic sessions / conversions | Instrumented on-site sessions and events; scope and attribution settings matter. Do not equate them to GSC clicks. |
| AI mentions / citations | Mentions name or identify the brand; citations reference a specific source/domain/URL. Either can occur without the other. Define counting units and denominator. |
| AI share of voice | A defined share of mentions/citations across a specified competitor set and test panel, or a vendor-specific metric. Never compare unlike sets or call sample share true market share. |
| Tool's AI impressions | Estimates unless directly provided by the relevant platform. Disclose methodology, coverage and weighting. |
| Qualified leads / pipeline / revenue | CRM-verified outcomes at agreed stages; report attribution model, maturity and sample size. Distinguish influence from proven causality. |

For each quantitative row store: source/tool, requested parameter set, retrieval date/time, region/language/device, date window, unit, exact keyword or URL, value, estimate/observed/sample status, and any exclusions or errors. Preserve raw exports where allowed. Normalize URLs for analysis but retain originals; avoid merging genuinely distinct URLs. Do not treat missing volume as a real zero, nor zero reported volume as proof of no demand. Do not add estimates for overlapping keyword clusters or across equivalent geographies.

**Illustrative only:** A keyword is searched an estimated 1,100 times/month. Its leading page is estimated to draw 5,300 visits/month across many queries. The second figure is page-level topic potential, not 5,300 visits from the single keyword. If the result is dominated by instant answers, TP may instead be lower than volume. Compare comparable page formats, market and date; examine the top 3–5 relevant pages, not only one anomalous result.

## 5. Tool discovery, routing and efficiency

Map the required data to whichever available tools can actually supply it. Before invoking a paid API, estimate and cap spend, sample a small batch, avoid redundant calls, cache by request parameters and timestamp, then expand only when the result justifies it. Never claim an API was called when it wasn't.

| Need | Preferred sources | Alternative / limitations |
|---|---|---|
| Actual Google clicks, impressions, query/page trends, coverage | GSC property, API, exports, URL Inspection | Public search cannot recover private property metrics. Request export when unavailable. |
| On-site behavior, conversion, revenue | GA4, CRM, forms, first-party logs | Third-party traffic estimates cannot prove conversions. |
| Actual AI clicks/impressions from Google's Search surfaces | GSC Generative AI performance report/Insights when present | Inspect supported dimensions, permissions, report eligibility, lag. Do not assume API access; do not include Gemini app. |
| Microsoft AI citations | Bing Webmaster Tools AI Performance | Covers supported Microsoft/partner experiences; not all of AI search. |
| Keyword ideas, demand, KD | Ahrefs, Semrush, DataForSEO, OpenSEO or other documented provider | Google Keyword Planner, Trends, autocomplete/PAA, customer language; last three are directional, not volumes. |
| Live SERP and features | Licensed regional SERP API (DataForSEO etc.), browser/search | Preserve region, language, device, date and actual result type. Generic web search is not a reliable localized rank tracker. |
| Competitor keywords and pages | Provider ranked keywords, top pages, gaps/intersections | Sample manual SERPs and inspect relevant URLs; label incomplete coverage. |
| Backlinks / external mentions | Backlink database, cited-domain reports, public pages/news | Verify live source and context. GSC links are incomplete; no universal link index. |
| Indexability, crawling, content | Site crawler, server headers, rendered/raw HTML, sitemaps, GSC | Fetch permitted public pages; cap crawl; honor site policy and rate limits. |
| Performance and UX | CrUX / PageSpeed Insights, GSC CWV, Lighthouse, browser | Separate field data from simulated lab results; don't treat lab scores as ranking proof. |
| AI answers, prompts and cited sources | Platform reports, official AI answer APIs/live surfaces, AEO tools | Manual fixed-prompt panel if tools lack coverage. API output is not necessarily consumer product UI. No invented citations. |
| Bot activity | Authorized CDN/origin access logs, bot analytics | User-agent strings alone are spoofable; validate published IPs where practical. Fetch does not prove citation. |

Example DataForSEO-style routing: use keyword/suggestion endpoints for broad seeds, Labs ranked-keyword/relevant-page/domain or page intersection results for rival gaps, SERP organic results for observed intent and feature presence, backlink/on-page endpoints only as needed. Verify exact endpoint, parameters, service coverage, API version, per-task status, limits and cost from current docs. Preserve raw and normalized results, separately flag vendor traffic estimates and SERP-derived observations. For OpenSEO or custom internal tools, inspect tool descriptions and schema; never invent fields from a similarly named vendor.

Data treatment: distinguish success with no data from an API error. Retry transient failures only with backoff and cost awareness. Mark failed/unsupported combinations, never silently substitute unrelated country data. Expose sample size and coverage at delivery. If budgets are small, shortlist by business value and first-party opportunity before fetching paid SERPs.

## 6. Keyword intelligence: from demand to a page decision

### 6.1 Build a candidate universe

1. Establish the offerings, ICP/personas, buyer pain, use cases, delivery geography, terminology customers actually use, known objections, competitors, and existing landing pages. For B2B, include roles, migration triggers, compliance dates, integrations, industry terms and procurement language where factually relevant.
2. Generate broad seed terms (products, categories, problems, alternatives, standards); expand via matching terms, related queries, questions, autosuggest/PAA, GSC query export, customer FAQs, sales conversations, CRM and competitor top pages. Include synonyms/acronyms, buyer language and regional variants.
3. Use modifiers intelligently: what/how/why/guide, software/platform/provider/service, best/top/comparison/vs/alternatives, requirements/integration/migration, pricing/cost, template/calculator/checker, location and industry. Treat them as clues, not proof of intent.
4. Separate direct business competitors from search competitors (the pages/domains competing for the same SERP); media, standards bodies, docs and marketplaces may be search competitors.
5. Compare competitor top pages and their ranking queries, identify gaps that don't share original seeds; feed new vocabulary back into discovery. Consider specific low-volume terms when buyer relevance is high. Deduplicate and cluster by meaning and actual SERP overlap, not just lexical similarity.

### 6.2 Validate each cluster with five checks

- **Demand:** Is there demonstrated current or emerging interest? Use first-party impressions, estimated volumes, trends, related queries and sales evidence. Account for seasonality and event-driven spikes.
- **Topic traffic opportunity:** Compare modeled organic traffic of relevant ranking URLs and SERP click constraints. If no estimate exists, label unknown; don't substitute exact query volume as TP. Look at feature clutter, instant answers, ads, videos, shopping and AI features.
- **Business relevance:** Score 0–3: 0 unrelated; 1 adjacent education, weak conversion path; 2 commercially relevant topic with a natural internal path; 3 direct buyer need that the business can genuinely solve. This is an analyst rubric, not a search-engine score.
- **Intent match:** Can the company realistically fulfill the actual searcher need? Record dominant content TYPE (product/service/category/landing page, article/video, interactive tool), FORMAT (guide, definition, list, calculator, comparison, reference), ANGLE (buyer segment, freshness, location, cost, specific scenario). Inspect mixed SERPs rather than forcing one format. If no viable intent fit, defer.
- **Ranking feasibility:** Review the top relevant results' topical expertise, quality and depth, weak/misaligned/outdated results, brand strength, page-level linking domains, authority proxies, customer evidence, and required investment. Mark low/medium/high competition with reasons; KD alone is insufficient.

### 6.3 Page mapping and prioritization

Map one primary URL to each distinct target intent/cluster. Existing page decisions: KEEP (performing and relevant), UPDATE (same intent, evidence/content/technical gap), CREATE (unserved distinct intent), CONSOLIDATE (overlapping same intent with benefit and redirect plan), DEFER (weak relevance/feasibility), or INVESTIGATE (insufficient/conflicting evidence). Never change a valuable URL merely to prepend keywords. Protect ranking URLs, link equity, and existing conversions. Verify overlap across query, page, ranking dates and actual intent; two URLs appearing for the same query are not automatically harmful cannibalization.

For a transparent ranking of opportunities, use the following optional analyst heuristic, not a probability model:
- Rate demand/opportunity, business value, feasibility, and alignment/coverage gap from 0–3; record confidence and estimated effort separately.
- Score = 25 × demand/3 + 35 × business value/3 + 20 × feasibility/3 + 20 × gap/3. Apply an intent gate: no credible solution -> DEFER regardless of score.
- Use qualitative priorities when any required input is missing; never replace unknown with zero. Label chosen weights and adjust to the user's business priorities. Break ties by urgency, effort, existing traction and evidence confidence.
- Prioritize security/indexing blockers that affect valuable pages separately from the content opportunity score.

Keyword deliverable fields: raw query | cluster | region/language | observed or estimated search demand + provenance | TP or proxy | difficulty + reason | SERP features | dominant type/format/angle | business score + rationale | current URL | proposed destination | action | priority | confidence | evidence.

**B2B example (hypothetical):** If a payments software vendor sells Swift connectivity and provides migration assistance, 'Swift service bureau provider' may map to a commercial product page while 'Alliance Lite2 migration requirements' may need a migration guide or dedicated solution page, depending on the observed SERP and verified offering. 'Trade settlement' and 'post-trade processing' may represent different buyer language or intent. Do not assert current search volumes, sunset deadlines, certifications, geographic availability, or product capabilities without verification. Retain productive individual landing pages when adding a navigation hub if intents differ.

## 7. Content and on-page execution

1. Inspect several relevant top results. Compare audience, subtopics, structure, current data, proof, media, answer gaps and practical utility; exclude obvious unrelated result types from content comparisons.
2. Run page-level content-gap analysis using common competitor ranking queries (e.g. intersect two or more relevant pages), then manually validate useful subtopics and terminology. Do not copy the competitors' text or merely combine their content.
3. Brief the page: audience/intent, primary topic and relevant variants, proposed URL/action, title, H1, meta description, important headings, unique evidence, relevant internal links, external primary sources, conversion path, questions to answer, and what should be excluded. Include the known competing pages and reasons the proposed page will be more useful.
4. Give the main answer early; use descriptive sections, plain prose, clear entity names, accurate claims and source citations near facts. Include concise definitions, tables, examples, workflows, original research, documented case studies and visuals where these answer genuine needs. Make each section understandable with local context, without needless repetition. Explain methods, assumptions, dates and caveats. Add real SME input, experience and appropriately permitted proof; never invent testimonials, certifications or results.
5. Natural descriptive title and H1 aligned with task, not repetitive exact-match stuffing. Make the snippet description useful and truthful; search engines may rewrite it; it isn't a guaranteed ranking boost. Keep URL meaningful and stable; do not change working slugs without a compelling case and redirect mapping. No meta-keywords strategy, keyword density quota, arbitrary word count, or false freshness.
6. Link from relevant authoritative site pages to the destination with descriptive, contextual anchor text; link back to appropriate product/service pages and complementary information. Design a sensible hierarchy; verify actual HTML links and no orphan pages. Avoid sitewide forced anchors and spammy keyword variations.
7. Use semantic HTML, accessibility, sensible headings, readable paragraphs, descriptive image alt when informative, compressed/responsive images, and media useful to the audience. Decorative images should be handled appropriately for accessibility. Add eligible structured data for visible truthful content; validate it, but don't promise rich results or AI citations.
8. Provide a relevant CTA (request a demo, contact, download, tool, next step) without obstructing the answer. For high-intent pages include benefits, limitations, eligibility, integration/implementation requirements, differentiation and independently verifiable trust signals.
9. Refresh existing useful pages when declining relevance, outdated facts, search intent changes, declining performance or source citations justify it. Diagnose lost backlinks, indexing, competition, demand and SERP features before assuming decay. Update actual information and preserve valid URLs; don't only change the timestamp.
10. For videos, find topics where pertinent videos appear in search or AI evidence; create genuinely useful demonstrations/tutorials, accurate descriptive titles and descriptions, helpful chapters, corrected captions, relevant visuals and page links. Optimize for sustained buyer demand, not vanity views; don't assume transcripts enter every model's training data.

Content QA: verify claims against published primary sources; verify all quoted metrics and dates; match the page to its query cluster; check mobile and raw/rendered HTML; validate titles/headers/canonical; test internal links, form and CTA; check accessibility, schema eligibility and speed where applicable. Use existing brand/editorial processes. No automatic publication.

## 10. Authority, digital PR and external evidence

- Seek relevant editorial references built on genuine expertise, real independent recommendations, documented customer outcomes (permission), useful tools, software documentation, research and public contributions. Value quality over quantity. Do not claim owning a backlink is necessary for every ranking.
- Inspect referring page relevance, real audience, source credibility, contextual placement, destination, anchor, link attributes (e.g. sponsored, UGC, nofollow) and link freshness. Don't infer penalties from a third-party traffic decline alone. Domain metrics are only screening aids.
- Prospect relevant industry media, standards and partner directories, associations, vendor comparisons, credible industry newsletters, conference speakers/podcasts, buyer communities, comparison sites and editorial content already cited for your topic. Compare competitor link/mention gaps; verify each live destination and reason a reference would help readers.
- Vet source authenticity, editorial policy, audience match and regulations; distinguish earned independent mentions, paid/sponsored placements, community and owned channels. Avoid fake reviews, paid link schemes, link farms, mass guest-post/exchange schemes, spam, synthetic PR, sockpuppets, hidden links, forced keyword-rich anchors, unauthorized posting, or false consensus. Paid collaborations must be appropriately disclosed; links should use suitable attributes.
- Draft personalized outreach around authentic value: relevant reason, qualified expertise, source/evidence, concrete contribution or correction, concise low-pressure ask. Don't send without authorization. Use actual journalists' current official channels; legacy outreach-tool examples may no longer apply.
- Track links, citations, published mentions, source trust, accuracy, referral leads and change over time. A lost link or mention merits investigation, not automatic manipulation. Use ethical corrections for outdated/incorrect statements, with source proof.
