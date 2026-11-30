# Research protocol

## Evidence and sources

Default country US, language English. Use one locale consistently; separate worldwide volumes or geographic shares. Capture retrieval date (UTC), metric period, provider, exact keyword/URL, and evidence link or provider task ID. For user-supplied data, cite the export or screenshot and label date/locale unknown if absent. Preserve contradictory metrics; prefer one comparable provider for each metric and explain disagreement. Search estimates are not first-party analytics.

| Task | Preferred sources | Fallback |
|---|---|---|
| Discover keywords | DataForSEO keyword ideas/suggestions, Ahrefs or Semrush, competitor ranking reports | Parallel/web search and autocomplete as unmeasured leads |
| Volume and monthly history | Google Ads Keyword Planner / DataForSEO search-volume | Supplied SEO export, Google Trends for relative interest only |
| KD | DataForSEO, Ahrefs, Semrush | Unknown; do not infer from paid competition |
| Google ranks and AI features | Live Google SERP provider (DataForSEO advanced organic, etc.), authorized browser | Search results for discovery only, not proof of exact rank or AIO absence |
| Competitor organic traffic | Ahrefs, Semrush, DataForSEO ranked-keyword/page reports | Public dated domain estimates, explicitly domain-only |
| UX/functionality | Actual ranking page screenshots and task tests, browser, Firecrawl, Parallel | Text inspection, explicitly partial |
| Speed | Google PageSpeed Insights / Lighthouse on exact URL | Unknown; visual age is not a speed measurement |
| Ads and policies | Official Google AdSense policies; page ads/ads.txt if visible | CPC as a commercial signal only, not ad RPM |

Batch keyword queries and reuse source results. Use cheap intent and demand checks before detailed audits. No invented URLs, volumes, ranks, traffic, authority or difficulty. Missing provider report is not proof of zero traffic. Do not assume a web-search result is a Google US rank. When SERP redirects hide domains, use resolved destinations or breadcrumbs with uncertainty; do not call Google the competitor.

## 1 — DO intent

Inspect representative live Google results for the main keyword and important variants. Identify expected action and whether results are functional tools, static answers, shopping, videos, apps, directories or editorial pages. PASS only when a relevant interactive output is the primary intent. Mixed intent → PARTIAL unless tool intent dominates or the chosen long-tail query has clear tool intent.

## 2 — Steady demand

Use country-specific monthly searches for each core query, 12 months of history, and a cluster estimate that does not double-count close variants. Default demand screen: at least 5,000 average monthly searches across distinct primary intents, or a single core keyword of 5,000+; a low-volume B2B workflow is only an exception if user explicitly changes monetization goals. Prefer at least 10 of 12 months with meaningful demand (default at least 50% of the 12-month average). Inspect unusual spikes and recurring seasonality. Do not infer an entire year's stability from two months or relative Trends values alone. KD is a screening signal, not a gate by itself; prefer 0–15 on the chosen provider and investigate higher KD when competitors are demonstrably weak.

## 3 — Weak Google top 10

For each shortlisted primary keyword capture up to 10 organic results from a live country/language/device-specific SERP; distinguish organic rank from absolute SERP position and from SERP features. Record exact URL, title, result type, domain authority (provider + date), referring domains/backlinks if available, mobile and desktop usability, performance and feature completeness. Audit all returned organic slots; if fewer than ten are available, report actual number and mark PARTIAL unless missing slots are irrelevant and the basis is explicit. Inspect each meaningful direct competitor, especially the top three. Prefer a minimum of three beatable top-10 results, including at least one direct tool with measurable weaknesses and attainable link profile. A result is beatable if it has evidence of weak authority/backlinks, poor intent match, or concrete UX/functionality problems; a cosmetic opinion alone is insufficient. Verify speed with exact-page mobile Lighthouse performance/LCP, note test date and lab vs field. Capture screenshots and test the task where tools permit; distinguish actual observation from automated assessment. Do not infer rankability from design or KD alone. If top results are mature, fast, free, and comprehensive, do not pass merely because a newer website exists.

## 4 — AI Overview / zero-click resistance

Retrieve the actual Google SERP snapshot with AI Overview, featured snippets, direct answers, built-in calculators and other features. Inspect AI Overview text, not only presence. Can the answer complete the searcher's task with no visit? A formula, numeric result, chart or built-in tool may satisfy the query. A recommendation list or general explanation without personalized editable result, upload/export, layout, or optimization may still require a click. Test a representative user workflow. Record exact query, date, device, locale, feature presence and a short paraphrase of what is answered. Mark low/medium/high replacement risk and justify. No AI Overview in one snapshot is not proof of permanent absence. If the live feature data is inaccessible, UNVERIFIED. PASS only if material interaction is still needed; simple calculators or static charts are often PARTIAL or FAIL.

## 5 — Proven competitor traffic

Find at least two comparable independent competitors with current, positive organic traffic in the target market; default target at least 5,000 monthly estimated visits per domain, preferably the actual tool pages. Verify tool-page traffic for both or equivalent ranking-keyword evidence that quantifies traffic to the exact page. If domain is broad or includes content/e-commerce, never attribute whole-domain traffic to the tool. Record organic estimates separately from total visits and geography separately from organic share. Page estimates may be smaller than domain values; report both. If only domain evidence is available, PARTIAL. If all comparable tools show zero measured traffic after reasonable checks, FAIL (unavailable metrics alone remain UNVERIFIED). Never claim competitors earn revenue unless independently documented.

## 6 — AdSense potential

Check policy eligibility, audience geography, ad presence or relevant advertiser demand, and potential for multiple useful pageviews. Default target English-speaking markets such as US, UK, Canada, Australia; cite observed country distribution and whether it refers to total or organic traffic. Check official policies for sensitive/regulated content. Use low/base/high RPM scenarios with clearly labeled assumptions, not inferred competitor revenue or guaranteed approval. Revenue = monthly pageviews × assumed page RPM / 1000. CPC is not RPM. PASS for plausible ad-supported economics with evidence, not guaranteed income.

## 7 — Low operating costs

Specify implementation (client-only when possible), inputs/outputs, dependencies, hosting, storage, paid API calls, expected usage, monthly costs and maintenance. Prefer no required login, no persistent database, no paid inference. For industrial/safety-critical, financial or medical calculations, identify standards, domain review, testing and liability requirements. Do not treat a tool as low-cost if accuracy requires expensive validation or external data. State assumptions and break-even sensitivity.

## 8 — Expansion potential

Find at least 10–20 genuinely relevant measured keyword opportunities across a cohesive audience (default). Group variants into pages, avoiding cannibalization. Identify 3–8 distinct related tools and internal links. Distinguish new tasks from synonyms. Show how repeat visits could happen, or state why not. PASS when measured demand and useful expansion are both supported, not merely when a list is long.

## 9 — Competitive advantage

Compare actual existing features and UX. Map every proposed improvement to a verified gap: e.g. mobile controls, visual diagram, file export, no signup, offline privacy, batch inputs, unit support, or better accessibility. Specify testable acceptance criteria. Do not propose as differentiation something competitors already offer. PASS only when the improvements create a meaningful reason to switch and are achievable within the cost assumptions.
