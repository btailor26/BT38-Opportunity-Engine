# BT38 content intelligence — 100,000-search library

This is an additive discovery library for Cofi. It does not replace the Opportunity Engine's commercial prospect pipeline or its existing intelligence rules. The library itself is not a live connector, scraper, scheduler or publishing engine. An optional additive local search runner is described in [Local intelligence pilot](INTELLIGENCE.md); it does not change the existing qualification or publication rules.

## Materialise the search library

Requires only Python 3 standard library. From the repository root:

```bash
python research/content_intelligence/generate_searches.py --verify
python research/content_intelligence/generate_searches.py --output /tmp/BT38_Cofi_100000_Search_Queries.csv
python research/content_intelligence/generate_searches.py --platform YouTube --batch 1 --output /tmp/bt38-youtube-batch-001.csv
```

All 100,000 unique query expressions, their original platform assignments, six categories and 20 intents are represented by search_library.json. The generator verifies an order-independent SHA-256 fingerprint derived from the original spreadsheet. The CSV row order, batch placement and IDs are deliberately regenerated with CI IDs, so do not equate them with the original Q IDs. There are 10,000 queries and 100 batches of 100 per platform. This is a discovery queue, not a claim that the terms match actual audience language or that queries have been executed.

## Cofi: audit, then run real searches

1. Audit README.md, config/policy.json, engine, tests, workflows, existing research foundation, historic results, platform access and research allowances. Run the existing contract tests in an isolated environment; do not run the state-mutating prospect inbox processor just to audit. Confirm the library fingerprint and platform counts. Do not alter existing state, production, website, or the six categories.
2. Check existing 40 expressions and historical intelligence first. Preserve them and deduplicate overlapping work. Separate the content-discovery route (rolling 24 hours) from commercial prospect discovery (existing seven-day rules and four gates) and historical trend/creative references. Do not qualify a prospect merely because a post matches a query.
3. Run a manual live pilot across all ten routes, attempting at least one relevant query per accessible route before allocating additional capacity. Use native search or legitimate public search/official API access under platform terms. Track indexed vs native coverage. Include global, regional and specialist platforms in the broader README section 2D register; the web/community route is not proof of full coverage of every network. Prefer relevant natural phrases, stories, consequences, transformations, real business challenges, and original short/long video, Reels, posts, discussions and carousels. Use current approved access and renewable free limits, no paid credits, no scraping or access bypass. If a platform is unavailable record blocked rather than zero findings.
4. Allocate batches by real quota and relevance. Do not send 100,000 requests at once, bypass quotas, or silently drop lanes. Persist per-query checkpoints in authorised research storage (not public personal data). Record library version, CI ID, executed expression, platform, method, UTC timestamp, date bounds, result count, relevant unique count, evidence URLs, status and retry reason. Resume incomplete work without repeating successful queries unnecessarily. Keep generated variants distinguishable from validated language.
5. Deduplicate by canonical source/creator/content identity. Verify original timestamp within rolling 24 hours and available engagement metrics. Capture observed timestamp, content age, metrics, matched-age creator baseline with evidence and applicable retention rules. Mark missing or unverified baseline as unqualified; do not infer first-day performance from lifetime totals. Separate older creative-format references and high-engagement leads from qualifying references. Preserve existing recurrence and publishing approval rules for applicable routes. Never fabricate results.
6. Report actual queries executed, completed/blocked/not-run counts per route, unique publications, relevant publications, qualified references, observed cost, remaining permitted quota, strongest 5–10 references only if supported, and next batch/checkpoint. Do not claim full coverage from the pilot. No new products, paid subscriptions, vidIQ credits, automatic outreach, publishing, new automation or production changes. No publication unless approved and supported by the existing production gate.

The target is sustainable cross-platform discovery and eventually scalable content production, with zero additional recurring subscription cost. All source limitations must be explicit. Do not invent missing engagement, timestamps, benchmarks or costs.
