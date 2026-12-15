# 07 · Creative drafts, seven-day calendar, experiment cards and budget limits

> **Every item in this file is a PRIVATE DRAFT.** Nothing has been posted, nothing has been spent and no ad account was touched. **The current authorized experiment spend is $0** because no budget has been approved.

<!-- PRODUCT-SPECIFIC SECTIONS ARE INSERTED BELOW AFTER THE SHORTLIST DECISION -->
{{PRODUCT_SECTIONS}}

## E. Budget limits: owner review table

| Limit | Approved value | Proposed draft value (NOT approved) | Why that draft value | Status |
|---|---|---|---|---|
| Setup (plan, domain, apps) | **UNSET** | ≤ $60 for the first month: Basic $39/mo, or $1/mo on trial if eligible, plus a domain (UNKNOWN cost) | Shopify pricing OBSERVED | UNRESOLVED |
| Samples | **UNSET** | ≤ $120: three suppliers × one unit each, plus shipping | file 05 | UNRESOLVED |
| Fixed commitments | **UNSET** | $0 beyond month-to-month plan. No annual billing until the test passes | avoid prepaying | UNRESOLVED |
| Daily advertising | **UNSET** | $0 during Phase 0. If Phase 2 is approved: ≤ $20/day | — | UNRESOLVED |
| Cumulative advertising | **UNSET** | $0 during Phase 0. If Phase 2 is approved: ≤ $300 | — | UNRESOLVED |
| Working capital | **UNSET** | covered by the largest cash shortfall in file 04 | file 04 | UNRESOLVED |
| Maximum acceptable loss | **UNSET** | ≤ $500 all-in | — | UNRESOLVED |

Rule: if reported spend, outstanding commitments or projected losses **reach** any approved limit, the routine raises **STOP FOR OWNER REVIEW** (P0). With no approved limit, any reported ad spend raises STOP FOR OWNER REVIEW (tested in T09). This workspace **cannot** pause a live campaign and never claims to have done so.

## F. Research options compared

| Option | Cost | What it can show | What it can't show | Speed | Fit for a first check |
|---|---|---|---|---|---|
| Desk research (done) | $0 | price floors, complaint themes, IP and safety flags | real conversion or CAC | fast | done |
| Organic short video (owner's account) | $0 cash. Needs a real sample for footage | attention (hook rate, saves, comments asking "where to buy") | purchase intent at a price | 1–2 weeks | good, **after** a sample exists |
| Creator seeding (gifted sample) | product cost + shipping | creator demonstration, audience reaction | buyer conversion. A gifted post is an ad and needs disclosure | 2–4 weeks | moderate |
| Search (Google Ads, keyword planner) | $0 to view | keyword volumes and CPC as reported by Google | our conversion | fast | good zero-spend proxy |
| Paid social (Meta) | ad spend | CTR, CPC, landing page conversion, CAC | long-run retention | 3–7 days per test | only after Phases 0–1 pass and limits are approved |

## G. Measurement plan (private, draft)

**Naming:** `campaign = <yyyymm>_<product-code>_<objective>_<angle>`, `ad = <angle>_<hook>_<format>_<v#>`.
**UTM fields:** `utm_source` (meta / tiktok / google / creator-handle), `utm_medium` (paid_social / organic_social / cpc / creator), `utm_campaign` (as above), `utm_content` (ad name), `utm_term` (keyword, search only).
**Consent:** pixels and CAPI only after the owner decides on a consent banner for the store's jurisdiction (**UNKNOWN**: needs legal review). No tracking in the prototype.

| Event | Definition | Source of truth | Duplicate risk | Attribution note |
|---|---|---|---|---|
| product_view | product page rendered | store analytics | pixel plus CAPI double-fires if no event_id dedup | — |
| add_to_cart | item added | store analytics | repeated clicks | — |
| checkout_started | checkout page reached | Shopify | multiple sessions per buyer | — |
| purchase | order created, payment authorized | **Shopify orders** | pixel plus CAPI duplicates. Platform-modelled conversions | Meta and Google each claim their own. **Never sum them** |
| refund | refund issued | Shopify | partial refunds | reported against the order's cohort, not the refund date |

Platform-reported ROAS is not store ROAS. Store-level blended CAC = ad spend ÷ new customers from Shopify (file 10 definitions).

## H. Experiment card template

| Field | Content |
|---|---|
| Hypothesis | If [AUDIENCE] sees [ANGLE], at least [X]% will [ACTION] at [PRICE] |
| Audience | — |
| Control | — |
| One principal variable | — |
| Evidence required | — |
| Observation window | — |
| Minimum useful sample | — and why it is informative |
| Primary metric | — |
| Guardrail | spend limit, complaint rate, refund rate |
| Stopping condition | — |
| Decision after each outcome | pass → … / fail → … / INCONCLUSIVE → … |
