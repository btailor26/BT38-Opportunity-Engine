# BT38 full-cycle integration contract (test branch)

This is additive to the existing Opportunity Engine. `README.md`, `config/policy.json`, `data/prospects.json`, `data/exclusions.json`, the 100,000-query library and existing checkpoints remain authoritative. The stand-alone routed experimental pilot is not the commercial decision engine. Do not present its output as a new qualified prospect.

## Order of operations

1. Read the existing state, exclusions, operator-confirmed research memory and source checkpoints. Use the original query library and checkpoint-aware discovery; no unrelated ad hoc search. Source coverage and failure remain visible. The current pass excludes recruitment, not the separately approved legacy recruitment campaign.
2. Route every result through `engine/intake.py`. It recognizes exact names and aliases on either side, company websites and canonical event URLs; matching history goes to a change-review queue, not a new-lead list. Prior indexed URLs are remembered across runs within the existing checkpoint database. An isolated or missing checkpoint database cannot guarantee cross-run deduplication. A previously found opportunity identified by the operator is recorded separately from prospect/contact state.
3. Read original sources for new signals. Preserve the existing seven-day primary trigger rule, original LinkedIn post links, all four qualification gates, due diligence, relevant UK/Europe commercial scope and a verified business route. Index dates and AI suggestions cannot establish identity or qualification. Work on company/site contact evidence only through permitted access. No inferred personal addresses or invented budgets. Existing official prospect inbox processing uses the same intake; incomplete candidates remain pending, and only fully qualified candidates enter CONTACT_READY.
4. Present only qualified prospects after the existing company profile briefing and a tailored send-ready draft. Approval before outreach stays mandatory. Recheck the full policy before any action. No auto-contact or auto-post in this test.
5. Unverified Shopify/Reddit signals are content research, not prospects. For a content-worthy topic, enforce the existing independent affected-business recurrence and evidence rules; do not call an isolated anonymous report a verified trend. If no actionable prospect and a qualifying topic exists, create an evidence-linked original content brief, reel and actual resource. Do not create random filler or reuse the same giveaway unless justified. Durations 2–3s, 20s, 30s, 60s or longer; validate playback and CTA. If no sufficiently supported topic, disclose the gap rather than invent evidence.
6. Queue approved assets/actions and integrate results back into existing prospect history; record inbound requests, replies, outreach, follow-ups, failures and publication receipts once. No account connections, publishing, email sends or schedules without explicit authorization.

## Component contracts — proposed integrations, not deployed

| Role | Software / existing component | Handoff |
|---|---|---|
| Discovery | Existing query library and connector runner | Existing checkpoint records, with URL, route, query ID, source/date hints and blocked states |
| Page research | [Crawl4AI](https://github.com/unclecode/crawl4ai), Apache-2.0; provider pages and open APIs where permitted | Source-backed company identity, contact evidence, date and actual buyer wording. Does not solve blocked search or prove deliverability. |
| Qualification | Existing engine + intake; optional local model for extraction only | Existing policy, duplicate memory, prospect inbox and four gates; no replacement CRM. |
| Content | Existing ContentSkills; optional [Kokoro](https://github.com/hexgrad/kokoro) and FFmpeg | Verified topic brief, actual asset, resource and QA metadata from the same decision record. Voice/visual quality must be independently reviewed. |
| Publishing | [Postiz](https://github.com/gitroomhq/postiz-app), AGPL-3.0 | Approved post/media via self-hosted API; capture platform post ID/status; external app authorization required. |
| Giveaway | [OpenReply](https://github.com/diwennee/openreply), MIT | Official Meta webhook and keyword-to-DM; preconfigured campaigns; public MCP/API is read-only, so write integration remains to be built. No account connection in test. |
| Conversation | [Chatwoot](https://github.com/chatwoot/chatwoot), community MIT; existing email sender | Authorized inbound webhooks and conversation API; reply through approved routes. Only allowed platforms; no assumed universal LinkedIn/TikTok DM or unsolicited contact capability. |
| Single dashboard / MCP | BT38 existing engine and its state, optional official MCP Python SDK | Read-only ranked view, source evidence, draft/asset queue, and explicit action approvals. No separate prospect list. |

Software license cost is not hosting cost. Self-hosted publishing/inbox/DM require persistent infrastructure and platform permissions; no promise of perpetual free cloud hosting or unrestricted provider access. Do not connect anything for this audit. No production merge.

## Validation

`python -m unittest discover -s tests -v` checks the original library, search checkpoints, old history and new intake behavior. The saved index snapshots can be replayed through the original `evaluate_result` and the shared intake without a fresh search; replay is not a new live source check or verified acquisition result. Verify source completeness, durable state across runs and end-to-end account action delivery later, only in an approved integration environment.
