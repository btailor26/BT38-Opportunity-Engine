# BT38 Opportunity Engine

Independent commercial opportunity engine for BT38.

This repository is deliberately separate from the BT38 production application. It does not deploy, import, call, or modify `BT38_CLEAN_GOVERNED-Github`.

## Mission

Continuously turn evidence into qualified commercial opportunities:

**DISCOVER → DUPLICATE CHECK → RESEARCH → QUALIFY → CONTACT READY → CONTACTED → FOLLOW-UP → CONVERSATION → PROPOSAL → WON / LOST / REJECTED**

The engine has its own memory. Every prospect is checked against active prospects, historical prospects, and permanent exclusions before it can progress.

## Four hard gates

A prospect cannot become `CONTACT_READY` unless all four pass:

1. **Company fit**
2. **Current trigger / reason now**
3. **Ability to pay**
4. **Decision-maker + usable contact route**

The engine covers the full ecommerce operating chain, not inventory alone: product, sourcing/buying, listings, marketplaces/websites, inventory, warehouse/3PL, orders, payments, fulfilment, shipping/tracking, returns, reconciliation, costs/margins, reporting and operational systems/processes.

## Structure

- `engine/` — qualification, duplicate memory and pipeline logic
- `config/` — qualification rules and discovery policy
- `data/` — persistent prospect/exclusion state
- `inbox/` — new candidate evidence waiting for processing
- `tests/` — contract tests
- `.github/workflows/` — isolated engine runs

The scheduled workflow runs the engine against its inbox and state. It does **not** contact prospects automatically. Human approval remains required before outreach.

## LinkedIn post structure

Use these six steps in this order for every BT38 LinkedIn post, including partnership calls, service offers, case studies, lessons and updates. Adapt what each step says to the topic.

1. **Open with a direct hook.** Name the intended audience, the problem they recognise, or the result they care about in the first line.
2. **Explain the opportunity or situation.** In one short paragraph, say what is happening and why it matters to that audience.
3. **Make it concrete.** Name the relevant channels, methods, experience or evidence so readers can recognise how it applies to them.
4. **List the practical points.** Use short, scannable lines for services, actions, findings or results, depending on the subject.
5. **State the value or takeaway.** For partnership posts, explain the commercial model. For other posts, state what the reader gains, learns or can do with the information.
6. **Give one clear next step.** For commercial posts, make DM the preferred route and offer a short public introduction as a fallback. For other posts, invite a response that fits the topic. If a suitable commenter cannot DM, use a connection request and continue privately once accepted.

Relevant hashtags are optional and go after the call to action. The reference post used nine hashtags, and the available snapshot cannot attribute impressions or enquiries to them. To assess whether hashtags help, record the tags used and compare similar posts over time while keeping the structure consistent.

For partnership enquiries, confirm in the DM which opportunity area the person can sell, how they find qualified prospects, and whether they provide introductions or manage opportunities through to close. Track qualified inbound DMs and conversations as the primary outcomes for commercial posts. Record impressions, reactions, comments and accepted connections separately when available. Count author replies separately from unique respondents where the data allows.

### Reference post — 17 November 2026

The lead generation and business development partnership post named agencies, freelancers and business development professionals. It asked for qualified B2B opportunities worldwide, named LinkedIn, Upwork, Fiverr and Apollo, then gave a six-line service list. It offered performance-based collaboration and project revenue sharing before inviting DMs or comment introductions.

LinkedIn post analytics at 16 hours showed 33,941 impressions and 20,506 members reached. LinkedIn attributed 98% of impressions to people outside the existing network. The post drove 355 profile viewers and 71 new followers. It recorded 280 social engagements: 135 reactions, 90 comments, 2 reposts, 22 saves and 31 sends on LinkedIn.

The audience included senior professionals (30%), people in IT Services and IT Consulting (25%) and founders (8%). The thread showed public introductions, a colleague tag, discussions about service focus and the sales handoff, and at least one inbound DM citing IT business development and Upwork bidding experience.

Sends on LinkedIn measure people sharing the post through LinkedIn messaging. Track inbound enquiries and accepted connections separately. The post analytics establish the extent of out-of-network distribution, with no attribution to hashtags or other discovery sources. Use these figures as the reference for future posts and compare the qualified conversations they produce.


### Comparative partnership posts — 3 December 2026

Both posts were published on LinkedIn on 3 December, as confirmed by the author. Exact publication times and post URLs are pending. Compare each at 12 hours after its own publication; results will be supplied manually by the author. No results are assumed. Same-day publication may cause audience overlap; this is an observational comparison, not a controlled A/B test.

**Post A — original (working text supplied by author)**

🚀 Looking for Social Media & Affiliate Partners!

I’m looking to connect with people who can create content and generate enquiries through social media. Freelancers are welcome too.

📱 Whether you’re already active on Facebook, Instagram, TikTok, YouTube, X, LinkedIn or another platform, or you’re looking to get started, I’d like to hear from you.

💻 Experience selling or promoting SaaS or software is a plus, but no experience is required. Support and training will be provided, along with content prompts and instructions to help you create posts in your own style.

🔗 Every approved partner gets their own affiliate link after accepting the partnership agreement, so we can track the enquiries they refer.

🤝 This is a performance-based partnership. Commission is paid once a project you referred has been completed and paid for.

📩 Interested? DM me with the platform you use or would like to start on. If you can’t DM me, send me a connection request and we can chat once we’re connected.

#AffiliateMarketing #AffiliatePartnership #SocialMediaMarketing #ContentCreators #ContentCreation #DigitalMarketing #LeadGeneration #SaaS #SoftwareSales #BusinessPartnerships #Freelancers

**Post B — revised (latest drafted version)**

🚀 **Looking for Content Creators, Live Shopping Hosts & Affiliate Marketing Partners Worldwide!**

I'm looking to build a global network of individuals, freelancers and agencies who can generate enquiries and commercial opportunities through social media, content creation and live shopping.

Whether you already have an established audience, manage multiple social media accounts or are looking to get started, I'd like to connect with you.

📱 **Social Media & Content Creation**

▪️ Facebook
▪️ Instagram
▪️ TikTok
▪️ YouTube
▪️ LinkedIn
▪️ X and other social media platforms

🛍️ **Live Shopping & Live Commerce**

▪️ TikTok Shop LIVE
▪️ Whatnot
▪️ eBay Live
▪️ Amazon Live
▪️ Taobao Live
▪️ Douyin
▪️ Other live shopping platforms worldwide

🎯 **We're looking for people who can:**

▪️ Create engaging short-form and long-form content
▪️ Present and demonstrate products
▪️ Engage with audiences and build interest
▪️ Promote products and services
▪️ Generate qualified enquiries
▪️ Convert audience engagement into commercial opportunities

💡 **What we provide:**

▪️ Support and training
▪️ Content prompts, scripts and creative ideas
▪️ Content creation and posting instructions
▪️ Individual affiliate links following approval and agreement acceptance
▪️ A dedicated partner dashboard to track referred enquiries and commissions

Experience in SaaS, software sales, affiliate marketing or live commerce would be beneficial, but is not essential.

🤝 **Commercial Partnership**

This is a performance-based partnership, with commission paid once a referred project has been completed and paid for.

🌍 Location is not a restriction. We're looking to establish long-term commercial partnerships worldwide.

📩 Interested? DM me with your experience, the platforms you currently use or those you would like to get started on.

If you're unable to DM me, send me a connection request and we can continue the conversation privately.

#AffiliateMarketing #AffiliatePartners #ContentCreators #SocialMediaMarketing #LiveShopping #LiveCommerce #LiveSelling #SocialCommerce #TikTokShop #Whatnot #eBayLive #AmazonLive #Freelancers #DigitalMarketing #LeadGeneration #BusinessDevelopment #SaaS #SoftwareSales #InfluencerMarketing #CreatorEconomy #BusinessPartnerships #PerformanceMarketing #ContentMarketing #Entrepreneurship #GlobalPartnerships

**12-hour comparison — pending**

| Metric | Post A | Post B |
|---|---|---|
| Publication time / URL | Pending | Pending |
| Snapshot time / elapsed hours | Pending | Pending |
| Impressions | Pending | Pending |
| Members reached | Pending | Pending |
| Reactions | Pending | Pending |
| Comments (separate author replies) | Pending | Pending |
| Reposts | Pending | Pending |
| Saves / sends | Pending | Pending |
| Profile viewers / new followers | Pending | Pending |
| Connection requests / accepted connections | Pending | Pending |
| Attributable inbound DMs | Pending | Pending |
| Qualified partner conversations | Pending | Pending |
| Approved partners | Pending | Pending |

Primary outcome: qualified inbound conversations and ultimately approved partners. Secondary: engagement and reach. Compare engagement rates where denominators are available. Do not infer hashtag or copy causality because multiple elements differ. Keep the 17 November 16-hour benchmark separate from the 12-hour comparison. Confirm actual published wording against these working drafts when results arrive. Platform-specific commercial eligibility remains unverified; geography is not a recruitment restriction. Preserve existing qualification and outreach rules.


## Proposal feedback and alternative commercial routes

When a prospect declines a proposal, record the original decision separately from any alternative offer. Do not treat a rejected proposal as accepted or an alternative as active until the customer responds positively. Record correspondence, dates, customer feedback, proposed next action and confirmed delivery status. Preserve the four hard gates and human approval for outreach.

1. Identify what the customer liked, what changed and why the original proposal was declined. Distinguish explicit requirements from inferred preferences.
2. Ask for revised criteria before committing to scope or price. Offer established platforms with minimal bespoke development where appropriate, and flexible monthly managed subscriptions or one-off purchases. Do not assume a subscription is required.
3. Evaluate ready-made products against customer requirements, live frontend/backend demos, integration evidence, capacity, implementation time, commercial rights, pricing, maintenance and long-term support. Record gaps; do not send unverified recommendations as confirmed matches.
4. Position BT38 as an ongoing technology partner, drawing on 15+ years of hands-on ecommerce and operational experience. Work around customer operations, short-term transition and long-term improvement, not around a fixed sales model.
5. Return with a suitable solution, pricing structure and clear ongoing support commitment once requirements and supplier capabilities are verified. Do not promise unverified delivery dates or costs.

### Workplace-Worksafe — 1 December 2026

Original proposal declined; alternative approach prepared for reconsideration. Customer reported positive feedback on backend functionality and operational understanding, but preferred an established ecommerce platform with minimal bespoke development, commercially viable for an SME, with long-term technical support and continuity. No selected partner reported at time of reply. Monthly subscription is a BT38 alternative, not a confirmed customer requirement.

Original requirements discussed: B2B/B2C ecommerce, customer-specific pricing, restricted catalogues, dedicated shops for schools/organisations, supplier spreadsheet imports and catalogue management (sample approximately 10,000 rows, full catalogue approximately 91,000 rows), Profit4 ERP integration, target early March 2027. Revised criteria and original attachment details remain to be verified.

Alternative correspondence prepared: acknowledge positive feedback; explain flexible fully managed solution, monthly subscription or one-off purchase; emphasise 15+ years of experience, partnership, transition and ongoing improvement; request revised criteria and expectations to return with a suitable solution, pricing structure and clear commitment to ongoing support. Sending and customer acceptance are not verified.

Supplier screening: Kruise (https://www.bkruise.ai/) advertises operational automation, warehouse and ERP connectivity but customer storefronts, restricted catalogues and Profit4 are not established. 100xforce (https://100xforce.com/) was discussed as an automation candidate; ecommerce fit not verified. Neither is approved for this customer. Prioritise established workwear/PPE or wholesale ecommerce platforms and verified Profit4 connectivity. No supplier or price committed.

## Commercial intelligence — past, present and future (6 December 2026)

Extend the existing Opportunity Engine; do not replace its prospect pipeline, duplicate memory, exclusions, qualification gates, post structure or approval controls. Commercial intelligence precedes prospect discovery and informs positioning, content, offers and follow-up. It is not a separate production application.

**PAST → PRESENT → FUTURE → COMMERCIAL ACTION → MEASURED OUTCOME → LEARNING**

### 1. Past — commercial memory

Review existing opportunity history, proposals, customer requirements and objections, won/lost outcomes, service capabilities, pricing models, supplier evaluations, content analytics and prior research before starting new research. Reuse evidence rather than repeating work. Link back to existing records, retain original dates and distinguish verified decisions from assumptions. Missing historical information remains unknown; do not claim the entire conversation history has been imported.

### 2. Present — capture evidence of current demand and spending

Research current buyer requirements, paid projects, tenders, awarded contracts, existing subscriptions, independent customer reviews, migration requests, business discussions and published market research. Use permitted public sources such as LinkedIn, Reddit, freelance marketplaces, procurement notices, vendor documentation, review sites and industry reports. Follow source terms and applicable privacy rules; no automated scraping or outreach is authorised by this specification.

Cover actual operational challenges across ecommerce, retail, wholesale and business management, including:
- AI agents, customer-service chatbots, AI integration into existing services, workflow automation, document/data processing and reporting.
- CRM, ERP, inventory, order management, marketplaces, fulfilment, accounting, APIs and system integrations.
- Ready-made/white-label systems, licences, outright purchases, hosted subscriptions, managed monthly services, bespoke implementation and migrations.

For each category establish what is requested, what is being bought or funded, typical observed budgets or prices, who buys it, why now, what alternatives they consider, and the outcome where independently observable. Separate a vendor's asking price from a buyer's budget, a contract award and money actually paid. Capture currency, billing period, included scope and tax basis when known. Never convert missing evidence into an invented market size or sales count. Directional evidence of spend is useful even when exact sales volume is unavailable.

Separate worldwide market research (no geographic restriction) from direct customer prospecting (prioritise small retail, wholesale and ecommerce businesses in Leicester and the Midlands; preserve existing qualification and exclusion rules). Global partnership recruitment remains separate from local customer prospecting.

### 2A. Freshness-first and full-signal investigation

Every discovery run must search the full active signal catalogue, not a rotating subset or only the subjects that yielded results previously. Build a coverage checklist from the existing discovery policy and all commercial intelligence categories in this workflow: operational challenges, automation types, AI agents/chatbots/integration, ecommerce and business systems, purchasing/spending, commercial models, competitor feature gaps and migrations, buyer intent, relevant partner/content signals and emerging requirements. Preserve each lane's existing geography, eligibility and freshness gates. Expand searches using relevant synonyms, actual customer language, platform names and alternative solutions; do not silently omit a lane because another lane produced enough results.

**Freshness order:** Search since the last successful review first, prioritising the latest 24 hours, then the remaining last 7 days. Widen to 8–30 days only when recent evidence is insufficient, and label the expanded window. Older evidence belongs to historical context, benchmarks and trend comparisons, not the new-signal queue unless a material recent development independently establishes that the opportunity is still active. Apply any stricter existing lane-specific cutoff. Sort by verified event date descending within each window and retain evidence strength separately from recency. Distinguish original event date, publication/update date and discovery date; a repost or newly indexed old page is not a new signal. Verify that opportunities are still open or relevant; undated or unverified signals must not be presented as fresh or contact-ready.

**Full investigation:** For each distinct signal, read the original accessible source and relevant updates, replies, linked requirements and supporting material where permitted. Break the signal into every material claim, requirement, named platform, feature, budget, commercial model, migration reason, buyer circumstance and unresolved question. Search each relevant component separately across appropriate independent sources, including counterevidence. Establish the complete challenge, who experiences it, current and desired state, urgency, existing spending or buying intention, alternative solutions, feasibility, commercial implications and next action. Investigate adjacent opportunities indicated by the evidence, without turning unrelated findings into the original signal or assuming causation. Use the most recent reliable evidence for each component; use older authoritative material only where needed to establish context or compare change. Link related findings to the parent signal, deduplicate them and record missing or inaccessible information explicitly.

Maintain a per-run coverage record with signal lane, search terms or variants, sources attempted, date window, latest verified event, unique findings, gaps/access limitations and completion status (searched with findings / searched with no verified findings / blocked / not searched). Carry forward unresolved items and use the last successful coverage checkpoint per lane; never advance a failed lane's checkpoint or count a blocked source as searched successfully. Recheck existing signals for material changes without presenting unchanged records as new. No result quota should stop the remaining lanes from being checked. Summarise new, changed, unchanged and closed signals separately. An intelligence review may be labelled complete only when all applicable lanes and material signal components have been addressed, with any blocked/unknown items transparently identified; it must never claim exhaustive coverage of the internet. No stale findings to fill a report.

### 2B. Global real-challenge discovery and concise topic output

Commercial market intelligence is worldwide across the accessible public web, without a UK, Midlands, Leicester or domain-suffix restriction. The local direct-sales prospect qualification policy is a separate activity and must not restrict market research. Search across relevant public business communities, industry forums, customer discussions, product support communities, public social posts and other primary evidence; do not restrict discovery to a single platform. Prioritise the newest original business challenges, genuine requests for recommendations, firsthand operational problems and unmet requirements. Verify the original post date and distinguish new buyer developments from old threads with recent replies. Do not use freelance marketplaces such as Upwork as the primary demand proxy or include their advertised budgets in the default topic output. Exclude vendor promotion, speculative workflow ideas, unrelated jobs, generic statistics and unverified claims from the default real-challenge topic list.

The default user-facing result is a single numbered list/table of up to 20 validated recurring challenges, ranked by observed recurrence under comparable search windows, using the multi-business validation rules in section 2C. Show category, exact shared challenge/workflow, count of distinct verified affected businesses (separately identify independent firsthand reports whose business identity cannot be verified), search window, direct evidence links and a practical solution/demonstration topic. Do not pad with generic categories, isolated signals or old examples; show fewer than 20 when fewer qualify. Do not imply a market-wide ranking from a small or biased sample. Retain detailed evidence, coverage, spending and forecast information in internal research records when available, not in a long default report. Distinguish proposed solutions from confirmed outcomes, and buyer requests from developer demonstrations. The objective is actionable Real Challenges, Real Solutions content based on actual worldwide discussions, not a generic automation report. Preserve the existing prospect gates and human approval before outreach or publishing. No daily report automation is authorised.

### 2C. Recurring challenge validation — top 20

A first-hand business challenge is a seed for research, not a qualified Real Challenges, Real Solutions topic on its own. Search worldwide for other independent businesses facing substantially the same operational problem, using specific workflow details, customer language, synonyms, alternative platform names and relevant industries. Search across multiple accessible source types; review the original evidence and dates. The unit of recurrence is the affected business and shared problem, not the number of posts, comments, views, likes, search hits or vendors advertising solutions.

- Define the shared problem narrowly enough that a common practical solution would address it (e.g., inventory synchronisation across simultaneous marketplace orders, rather than generic "ecommerce automation"). Keep distinct problems separate even if they use the same technology.
- Verify a minimum of two distinct independently evidenced affected businesses before qualifying a topic. A single business posting several times, cross-posts, syndicated articles, duplicate reports, vendor claims and unsupported "me too" comments do not increase the verified company count. Anonymous firsthand reports with unverified company identity are recorded separately as supporting evidence and cannot satisfy the two-company gate by themselves. Do not expose private identifying details.
- Begin with the latest 24 hours, then last 7 days; use a common rolling 30-day observation window for comparative recurrence when needed, flagging older supporting evidence separately. Do not combine different periods without labelling them. Search all lanes before ranking. For each candidate, investigate recurrence beyond the minimum, including whether evidence supports 10, 20, 50, 100 or more distinct affected companies. These are research targets, not assumed counts, hard quotas or invented estimates. Record source coverage, queries, deduplication basis, dates, confirmed business count, separately counted unverified firsthand reports, and unresolved evidence. If a credible survey quantifies prevalence, retain sample size, date, population and method separately; do not extrapolate it into a worldwide company count or sum it with observed cases.
- Rank up to 20 qualifying problems by verified unique affected business count in the same observation window; break ties by freshness of the latest independent evidence, then strength of operational impact/spending evidence. Mark incomplete coverage and lower-bound counts (e.g., "at least 12 verified businesses found"; not "only 12 companies worldwide"). Do not claim the ranking represents global market share or exact total demand. Never stop at two if more relevant evidence can be found within the run; do not count unreviewed search results. Report fewer than 20 if necessary.
- Only after validating recurrence, define the real solution: what operational workflow could solve the shared problem, what outcome to demonstrate, and relevant variations or limitations. Treat this as a proposed solution until validated. Retain source URLs per counted case for auditability. Default output: rank | category | specific recurring challenge | verified affected businesses (and separately unverified reports where useful) | evidence dates and links | real solution. Keep it concise and actionable; no separate generic technology list, freelance-budget report or speculative forecast unless requested.

### 2D. Mandatory worldwide social-platform coverage

Scope includes every relevant social platform worldwide, not just the major English-language networks. Maintain an expandable platform register; the following is a mandatory starting catalogue, not a closed list. Discover additional active regional, specialist and emerging platforms and add them to the register as they are identified. For each research cycle explicitly attempt every applicable registered platform, including:

- Global social networks and microblogging: Facebook, Instagram, X (Twitter), Threads, LinkedIn, Bluesky, Mastodon (public instances), Tumblr and Pinterest.
- Video, short-form and live communities: TikTok, YouTube (including Shorts), Snapchat (public material), Twitch, Kick, Vimeo and other relevant public creator/live-commerce communities.
- Discussion, Q&A and publishing communities: Reddit, Quora, Stack Exchange, Hacker News, Medium, Substack, Product Hunt, Indie Hackers, and relevant industry, seller and product-support communities.
- Messaging/community platforms: publicly accessible Telegram channels, WhatsApp Channels and Discord communities; other authorised public community surfaces where supported. Never treat private messages, private groups or restricted channels as publicly searchable.
- Regional and multilingual networks: WeChat public content, Weibo, Douyin, Xiaohongshu (RedNote), Kuaishou, Bilibili, Zhihu, Baidu Tieba, VK, OK (Odnoklassniki), LINE public content, KakaoTalk public channels, Naver communities and other relevant local networks. Include regional equivalents and new platforms where active and applicable.
- Social commerce and merchant communities: public discussion surfaces associated with marketplaces, live shopping, seller communities and business software, without restricting discovery to ecommerce.

For every platform search relevant recent first-hand business challenges in posts, threads, videos, captions, reviews and accessible replies/comments using platform-specific search terms, workflow synonyms, local languages and date filters where supported. Use public indexed material and native search where legitimately available through authorised tools. Apply the same worldwide scope, recency, multi-business recurrence, deduplication and evidence rules to all platforms. Search for original customer/operator experiences, not vendor promotion. A public web search restricted to a platform is not equivalent to complete native search. Do not bypass login requirements, private group permissions, access controls or platform terms.

Record each platform individually: access method, queries/languages/date windows, native versus indexed coverage, distinct verified affected businesses, independent unverified firsthand reports, and status (verified findings / searched with no qualifying findings / partial indexed coverage / inaccessible / not searched / not applicable with reason). A failed, unavailable or unindexed source is not evidence of zero demand. Report coverage gaps honestly; do not label a run exhaustive or complete across all platforms when any required source remains inaccessible or unsearched. Deduplicate affected businesses across platforms before ranking the top 20. Preserve the concise default output; keep detailed platform coverage and evidence in the research records. No new automation, paid subscription, private account access or scraping is authorised by this update.

### 3. Competitor and migration intelligence

Track relevant platforms by category, for example Linnworks, Veeqo, Shopify, Odoo, Zoho, HubSpot, n8n, Zapier and Make. Look for actual switching behaviour and reasons: pricing, missing marketplaces or carriers, absent features, integration gaps, user limits, poor support, manual tasks, reliability, ease of use and ownership/hosting preferences. Verify current platform features against official documentation and date the finding. Record source platform, destination if known, reason, switching stage and spending evidence. Do not assume every complaint results in a migration or a prospect.

Compare customer preference for ownership, licensing, white-label rental/subscription, managed monthly service and implementation/integration fees. Compare like-for-like scope, business size and geography; do not infer market share from unrepresentative samples.

### 4. Evidence record and qualification

For each signal record: stable signal ID; source URL and type; original event/publication date and date observed; sector, geography and business size if known; challenge; current platform and desired outcome; service category; buying stage; spending amount/range, currency and period if known; spending evidence type; commercial model; migration reason if applicable; independent corroboration; confidence; limitations; related historical record IDs; next action; review date and outcome. Keep private customer/contact details out of this public repository; use approved private storage for sensitive records.

Classify commercial evidence, without equating one stage to the next:
- Discussion or general interest — weak demand signal.
- Recommendation request or recurring challenge — potential demand.
- Active quotation request or stated implementation intent — buying intent.
- Funded brief or stated budget — spending intention.
- Verified existing paid subscription or contract award — established spending or award (distinguish these).
- Confirmed payment — realised spend.

Deduplicate by source, event, company and underlying claim where applicable. Syndicated reports and repeated copies are not independent corroboration. Store unknown fields as unknown; use confidence (high/medium/low) with justification. Market signals may inform content without identifying a contact-ready prospect. Only the existing four hard gates and duplicate/exclusion checks can qualify a prospect for CONTACT_READY. Human approval before outreach remains mandatory.

### 5. Future — evidence-based forecasts

Compare recent 7-, 30- and 90-day evidence windows against prior comparable periods when sufficient coverage exists. Track changes in frequency, budget, funded demand, commercial model preference and recurring migration causes; report sample counts, coverage and source limitations. Identify rising, stable, falling or insufficient-evidence categories. Forecast the next 30–90 days with a dated hypothesis, supporting and contradicting evidence, confidence, expected commercial implication and review date. Compare predictions against later observations and revise. Never present a forecast as a guaranteed sale.

### 6. Commercial action and content — Real Challenges, Real Solutions

Convert validated signals into decisions rather than a generic research digest:
- Identify the challenge, affected businesses, evidence of spending and reason to act.
- Map the requirement to existing BT38 capability or a verified supplier; record delivery gaps and feasibility before committing. Prefer adapting existing systems over speculative builds.
- Propose the appropriate commercial route: business systems audit, integration, ready-made platform, migration, bespoke solution or ongoing management. Compare models before recommending a price; do not alter existing published pricing or agreements through this workflow.
- Prepare educational content demonstrating a real operational challenge and practical solution. Use the existing six-step LinkedIn structure for LinkedIn; adapt demonstrations, short videos and live streams to the channel. Use a relevant next step, such as a conversation or paid audit where justified; avoid sales-only content and unverified claims. Anonymise customer examples unless authorised.
- Identify suitable local prospects, run existing gates, record a clear next step, and seek approval before contacting or publishing. No automatic messaging, publication or purchasing.

### 6A. BT38 Media live demonstration — Past / Present / Future

The live demonstration is an operational transformation, not a comparison of old and new slides, a narrated mock-up, a title and hook, or a speculative future prediction. For a same-day media topic, begin with a genuine challenge originally reported today (record source date/time and time zone), corroborate recurring demand under section 2C, and explain any evidence gaps. Historical corroboration can support a current topic but cannot replace the same-day trigger. Select a challenge with enough operational depth to sustain a useful 30–60-minute session and a practical solution that can be demonstrated now.

**PAST — What has happened:** Establish the actual business situation and consequence from the source evidence. Reconstruct the existing end-to-end workflow using documented facts and clearly labelled sample inputs where live customer data is unavailable. Execute the original workflow or reproduce its failure, showing the inputs, actions, handoffs, output, failure point and business impact. Separate observed facts from illustrative assumptions.

**PRESENT — What needs to be done:** Diagnose the cause, define requirements and constraints, then visibly perform the intervention: configure, connect, automate, correct or redesign the workflow using appropriate accessible tools. Explain why the selected intervention addresses the cause, what existing technology can be retained and what alternatives or limitations apply. Show the actual working configuration, data transformations and verification steps rather than merely describing them. Do not fabricate live integrations or imply access to customer systems.

**FUTURE — How it is going to run:** Run the resulting workflow from a fresh input or event through all relevant downstream steps to a meaningful completed business outcome, without hidden manual shortcuts. Show what happens during normal operation, an exception/failure and recovery or human escalation where applicable. Demonstrate repeatability using a second input, and compare the observed before/after manual steps, elapsed time, accuracy or other relevant outcome; label simulated measurements and avoid inventing savings. Clarify who owns, monitors and maintains the workflow after implementation. Future means how the improved process operates, not an unverified prediction.

**Readiness gate:** Prepare the evidence links, sample inputs, working demonstration environment, tools/access requirements, baseline reproduction, intervention, fresh-input test, exception test, measured or illustrative comparison, and a timed presentation plan before recommending a live session as ready. Test the demonstration end to end before labelling it ready. Prefer real software/configuration where feasible; a functional local prototype or simulation is acceptable only when explicitly identified and when it genuinely executes the proposed workflow, not when it merely advances scripted status screens. If no runnable solution or current evidence is available, mark the topic not ready and do not pad the session. Keep real customer and personal data out of public demonstrations.

The educational outcome is that a viewer understands what happened, sees what must change, and watches how the improved operation will run. The commercial next step is an optional individual Business Systems Audit or implementation enquiry, not the main content. Preserve all existing qualification and approval rules. No automated schedule or publishing is authorised.

### 7. Outputs and performance

Each intelligence review should provide: what changed since the last review; evidence links and dates; demand ranked by evidence strength and observed spend; common challenges and switching reasons; buying-model preferences; forecasts and confidence; actionable BT38 offers/content; qualified prospect candidates with gate status; and outstanding questions. Include a 'no sufficient evidence' result where necessary rather than padding the report.

Track research quality (unique verified signals, corroboration, forecast accuracy), content outcomes (qualified conversations rather than impressions alone), sales outcomes (qualified opportunities, audits sold, proposals, wins/losses, collected revenue and recurring revenue) and reasons for conversion or rejection. Separate proposed, invoiced and collected amounts. Feed outcomes back into commercial memory.

### 8. Implementation and reporting gate

This section defines the approved workflow direction and evidence contract; it does not claim that live research connectors, automated ingestion, forecast processing or daily reporting are implemented. First audit the existing engine code, configuration, storage, source access and tests; align any implementation with this specification and validate representative evidence, duplicates, uncertainty, qualification and safe output. Verify that existing workflows remain intact. Run a manual end-to-end intelligence review before enabling a daily reporting schedule. Daily report automation requires a separate explicit approval after this workflow is validated. No new scheduling, deployment or production application changes are authorised by this update.


## BT38 content intelligence search library (14 December 2026)

The [100,000-query discovery library](research/content_intelligence/README.md) is an additive, verified corpus for Cofi, covering ten platform routes. Generate complete or platform/batch CSVs locally with the standard-library generator. It does not execute searches or change prospect qualification, state, schedules or publication approval. Audit the existing foundation and run a permitted live pilot across all routes before scaling. See the linked runbook for coverage, checkpoints and evidence requirements.
