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
