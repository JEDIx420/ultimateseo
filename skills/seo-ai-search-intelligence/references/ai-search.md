# AI search intelligence and optimization

## Contents

- 11. AI discovery model: concepts and constraints
- 12. Repeatable AI search visibility and representation audit
- 13. AI-search improvement: route gaps to actions
- 14. AI technical controls and modern reporting

## 11. AI discovery model: concepts and constraints

- An answer system may generate from learned model parameters, retrieval, search indexes, tool calls, user context or combinations. Do not infer training membership from an answer. Retrieval-augmented generation grounds some answers in fresh/relevant external sources; behavior differs by product, mode and release.
- Some systems generate multiple related lookups (query fan-out) to answer one complex question. These generated subqueries inform topic coverage; they are not human search-volume observations, guaranteed reproducible requests or an instruction to create a separate page for each variation.
- AI output is probabilistic and context-sensitive. The same prompt can yield different brands and sources. Treat visibility as sampled presence, not a stable organic rank. Evaluate platforms independently (Google AI Overviews, AI Mode, Gemini app, ChatGPT search, Perplexity, Copilot etc.) and note observed product/mode—not aggregate "AI" as one ecosystem. AEO does not guarantee recommendation, placement, training uptake or citation.
- Distinguish four separate outcomes: brand presence (named), recommendation (endorsed/shortlisted), citation (a URL/domain used as source), and accurate representation (claims supported by reliable evidence). A site can be cited without a brand recommendation, or recommended without a linked citation. Helpful factual corrections can be valuable even without traffic.
- Vendor studies show possible associations between visibility and factors such as external mentions, existing search visibility, freshness, relevant independent sources or certain formats. Treat correlations and dated datasets as hypotheses, not causal factors or permanent universal percentages. Verify for the target niche and current platform.
- Avoid hype: no requirement for llms.txt or special AI schema for Google Search, no ranking guarantee via Markdown, no arbitrary "AI-optimized" word or paragraph counts, no universal freshness cycle, no definitive AI prompt volume from traditional keyword counts, no guaranteed bot-to-citation conversion. Use concise, contextual content for human usefulness, rather than mechanically fragmenting pages.
- Strategy: improve crawlable high-quality primary information, build genuine authority and independently corroborated brand facts, cover important buyer questions and useful formats, measure actual representation and business outcomes, adapt according to platform evidence.

## 12. Repeatable AI search visibility and representation audit

### 12.1 Establish facts and a baseline
Build a canonical brand/offer map: official name, aliases, products, use cases, evidence of actual capabilities, markets, customer segments, differentiators, leadership where relevant, and links to authoritative pages. Validate against official documentation and dated reliable third parties. Note conflicts/unknowns; do not confuse similarly named companies.

Select a fair competitor set per category and geography. Build a representative prompt library covering buyer stages: discovery, problem/education, solution category, product comparison, shortlisting, migration/implementation, procurement/integration, verification and branded factual questions. Base on ICP jobs, GSC query groups/customer language, partner feedback, live SERP questions and observed cited topics. Keep branded prompts a separate cohort; avoid a panel dominated by easy brand-name tests. Cover priority countries/languages and platform choice based on buyer behavior.

For example (hypothetical payments vendor): 'Which providers support [verified category] in [market]?', 'What should a bank check when migrating [system]?', 'Compare [vendor A] and [vendor B] for [use case]', 'What capabilities does [brand] actually provide?' Use neutral non-branded wording when measuring discovery; don't seed the desired brand or requested citations in primary baseline prompts. If asking for citations separately, distinguish from natural-answer tests.

### 12.2 Execute and preserve
- Use actual supported consumer search surfaces, official APIs or vendor observability tools. Record which is being measured; tool/API/simulated answer is not necessarily consumer exposure. If access is absent, produce a test plan, not fabricated results.
- For each prompt × platform × locale/device/mode, use fresh sessions where feasible, stable prompt text and comparable settings (search on/off, model/version if visible, time/date). Avoid personalization or history confounds when possible. Do repeated runs (e.g. 3–5 per priority cell if feasible, labeled small-sample inference) and repeat key cohorts at a later time. No universal sample size; report limitations and costs. Keep a stable core panel plus separate exploratory variants.
- Capture answer and all displayed citations, source URL, display context, timestamp, location, model/surface, prompt ID, response/run ID, and errors when tools allow. Save minimal necessary evidence privately; comply with usage limits and copyright. Do not invent sources if links are absent.
- Validate important cited URLs and compare what the source actually supports. For each brand claim, label supported, contradicted, misleading/incomplete, or unverifiable. Check sentence-level provenance and first-party product truth; don't treat a link near a claim as proof of that claim. Track source revisions and broken/nonexistent links. Distinguish genuine mention, neutral inclusion, recommendation, negative claim, absence and entity ambiguity.
- Map each observed citation to owned vs earned third-party vs community/UGC vs other, domain and exact URL. See which source types are present per topic/platform; flag common competitor sources where brand is omitted and incorrect/obsolete primary or third-party claims.
- Record any unavailable prompt/platform tests separately. Don't treat refusals, login walls, no AI feature shown, errors or failed fetches as brand invisibility. State sample design, time, limitations and denominator.

### 12.3 Compute clearly defined sample KPIs
Let V = valid comparable completed answers in the cohort; separately report attempted and valid counts with exclusions.
- mention rate = answers with unambiguous brand mention / V; recommendation rate = answers actually recommending/shortlisting brand / V.
- owned citation rate = answers with at least one verified owned citation / V; third-party supporting citation rate = answers with a verified third-party source actually supporting a brand mention / V. Also report total citations and unique cited URLs/domains.
- mention-with-link rate = answers with a brand mention and owned brand citation / answers with brand mention; denominator may differ from overall citation rate.
- factual accuracy rate = verified-supported material claims / adjudicated material claims; report counts of contradicted, incomplete and unverifiable separately. Avoid claiming all representations accurate because one claim is verified.
- sample share of voice = target's brand-presence counts / sum of comparable brand-presence counts for the declared peer set, counting each brand max once per answer. Another useful metric is target mention rate by cohort. State weighting, normalize aggregate cohorts when appropriate, and deduplicate by brand per run. Don't imply exposure to real users or sum overlapping impressions across platforms.
- report results by topic, stage, platform, region and branded/nonbranded. Show changes vs the same panel/settings and time window; distinguish vendor metrics from independently computed results. Report small-denominator uncertainty; never promise stable ranking.

Output a table: prompt ID | buyer stage | topic | market | platform/mode | run/time | brand present | recommended | competing brands | owned URLs cited | third-party cited URLs | claim/accuracy status | evidence | gap | action | confidence. Keep raw answers outside executive summaries as permitted. List verified source URLs and meaningful findings.

## 13. AI-search improvement: route gaps to actions

Classify opportunities:
- **Discovery gap:** competitors appear but target absent -> check topic fit, eligibility, owned evidence, existing rankings, partner/third-party sources.
- **Narrative/entity gap:** incorrect product, market, identity, feature or positioning -> improve authoritative primary product/FAQ documentation and request evidence-backed third-party correction. Don't manufacture sources or force preferred sentiment.
- **Coverage gap:** important legitimate buyer question underserved -> improve/create appropriate page or resource based on intent, differentiated expertise and evidence, or seek appropriate independent coverage instead of duplicating already-saturated content.
- **Format gap:** credible videos, demos, structured comparisons, data or reference pages are serving a particular need -> select format based on actual buyer relevance, accessibility and cited source patterns.
- **Citation/mention gap:** target named without link, competitor cited, or third-party sources omit it -> inspect exact source and reason citation would be useful. Improve the authoritative destination. Coordinate authentic PR/partnerships/community participation where it makes sense independent of AI.
- **Demand/awareness gap:** buyer topics lack visibility and brand recognition -> use real research, events, resources and distribution; measure branded interest and qualified business outcomes, not fabricated awareness.
- **Technical gap:** site isn't reachable/discoverable, lacks raw HTML, incorrect snippet/index settings, WAF access, etc. -> verify and fix with owner approval.
- **Broken-reference gap:** AI links to a nonexistent URL -> quantify actual referrals or observed citations, repair if it is a real relevant destination or redirect only to an unambiguously appropriate substitute; avoid mass redirects for hallucinated URLs. Provide useful 404 handling.

For each gap choose fix existing, build new, earn independent presence, measure/test, or defer. Focus first on high-value topics, genuine factual errors, technical blockers, existing relevant URLs with audience evidence, and credible third-party opportunities. Coordinate product SMEs, engineering, sales, digital PR, marketing and UX. Do not create doorway pages for every prompt. Never exploit prompt injection or plant misinformation in sources to influence AI.

## 14. AI technical controls and modern reporting

As of the knowledge snapshot, check current authoritative platform docs:
- Google Search generative AI eligibility: pages need normal indexability/snippet eligibility and the applicable Search generative AI inclusion control. Review Search Console's Settings -> Search generative AI choice for the relevant property, if authorized. Its AI-search inclusion choice is separate from ordinary search ranking and from controls for broader AI use. Changing inclusion is a business/content-rights decision, not an automatic optimization.
- Google-Extended is a product token for particular downstream generative AI uses, not a traditional Google ranking signal. Review current control matrix; never equate it with Googlebot or assume disallowing it excludes normal search or AI Overviews.
- OpenAI documents separate OAI-SearchBot (search discovery) and GPTBot (training), plus user-initiated ChatGPT-User. Confirm latest behaviors and access rules with official docs. A brand may choose search discovery while opting out of model training. Do not recommend indiscriminate unblocking.
- Other platforms have distinct agents, policies and search/training controls. Verify Anthropic, Bing, Perplexity, etc. directly before advising. Check root robots.txt for each host and actual response from authorized logs/CDN/WAF; note crawler access vs permission vs citation. A user-agent string alone is not proof.
- Inspect raw server HTML and actual page accessibility; use clean, reliable semantic markup, usable media, accessible internal links and page performance. Never deploy hidden text or content designed solely to manipulate bots.
- Google Search explicitly does not require llms.txt or special AI schema. An llms.txt file can be optional documentation where appropriate; no guaranteed platform adoption or visibility effect. Use standard crawl/index and content-quality guidance instead.
- Google's dedicated Generative AI performance report rolled out widely in 2026; current documented coverage is AI Overviews and AI Mode (not Gemini app or Search Labs experiments). Check eligibility/report availability for the property, exclusions, dates and metrics. As of Dec 2026 official docs describe clicks, impressions, CTR and Insights query-group/impression-share views where supported. Use actual available report fields; avoid assuming all properties have sufficient data, identical API access, or prompt-level coverage. Do not double-count AI totals and broader Search totals unless aggregation makes them disjoint.
- Bing Webmaster Tools' AI Performance includes citation visibility for supported Microsoft experiences and selected partners; inspect current metric definitions and available dimensions. Do not infer ChatGPT/Gemini visibility from Microsoft metrics.
- Track observed external AI referral sources in GA4 custom channel definitions or reporting filters using verified current source hostnames (e.g. chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com, claude.ai). Escape dots and use hostname boundaries; maintain the list, validate actual observed sources and channel precedence; don't label all Google/Bing organic sessions AI. Client apps and stripped referrers can hide referrals. Never reattribute all direct/branded traffic to AI; quantify uncertainty with corroborating evidence.
- Use consent-compliant self-report such as 'How did you first hear about us?' or 'What influenced this decision?' with AI, organic search, referrals, social and other options. Compare to observed acquisition without double-counting. Survey responses are self-reported influence, not exact source attribution.
- Measure bot activity separately from human sessions; inspect verified agents, paths, frequency, status and timing, and respect content-use policies. Increased crawl frequency doesn't establish answer citation or traffic.
- Prepare for emerging browser/agent-based discovery and transactions: test public customer journeys end-to-end with clear labeled controls, semantic HTML, stable layout, accessibility, accurate product/availability information and reliable forms. Treat proposed agent protocols as optional and verify current standards. Do not grant an agent new transaction/access permissions to improve SEO.
