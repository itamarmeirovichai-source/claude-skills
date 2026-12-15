# 02 · Source and video register, with coverage gaps

All sources were accessed on **2026-12-15**. Page text was treated as untrusted data. No logins and no forms were used. Full working notes, with short quotes, are kept outside the repository in the session scratchpad. Each quote went through a fetch-extraction step, so **re-check any quote on the live page before publishing it**.

## A. Video sources (V01–V08)

**Coverage gap, applies to all 8:** `/learn-video` is installed and was run. Every caption fetch failed with YouTube's "Sign in to confirm you're not a bot" from this cloud IP. The watch pages redirect to a Google bot check. Bypass methods (alternative caption endpoints, mirrors, cookies) were **not used**: the safety layer blocked that attempt and it was abandoned. **No video, audio or transcript was read.** Titles and channels were confirmed through YouTube's public oEmbed endpoint (OBSERVED). The only content coverage is **Shopify companion articles that embed the video**. These are *not* verified identical to the video and are labeled accordingly. Lessons below come from those articles, not the videos.

Publisher for all 8 is Shopify (channels "Learn With Shopify" and "Shopify Masters"). **Commercial interest: high.** Shopify earns from plans, payments and apps, so its content promotes starting a store.

| ID | Actual title (oEmbed) | Channel | Video date | Coverage label | Companion URL (date) | Match strength |
|---|---|---|---|---|---|---|
| V01 | Shopify Dropshipping for Beginners: A Simple Guide (Beginner Friendly Tutorial) | Learn With Shopify | UNKNOWN | COMPANION ARTICLE, not the video | shopify.com/blog/how-to-start-dropshipping-with-no-money (2026-11-20) | weak–moderate (video embedded on 23 pages) |
| V02 | How to Start a Dropshipping Business on Shopify (+ TOP 10 Trending Items To Dropship) | Learn With Shopify | UNKNOWN | COMPANION ARTICLE | shopify.com/blog/how-to-start-dropshipping (2026-11-18) | moderate. **No top-10 list in the article; product list not covered** |
| V03 | The OFFICIAL Shopify Tutorial For Beginners | Learn With Shopify | UNKNOWN | COMPANION ARTICLE | shopify.com/blog/shopify-tutorial (2025-06-12) | strong |
| V04 | The Official Shopify Tutorial: Set Up Your Store the Right Way | Learn With Shopify | UNKNOWN (third-party listings suggest 2021) | COMPANION ARTICLE, effectively no text record | shopify.com/blog/ecommerce-business-examples (2026-12-01) | weak |
| V05 | How to Run META Ads for Shopify (FULL Setup & Tutorial) | Learn With Shopify | UNKNOWN | **METADATA ONLY** | none found | — |
| V06 | The COMPLETE Meta Tutorial (Meta Ads, Meta Business Suite, Meta AI, Facebook Ads & More!) | Learn With Shopify | UNKNOWN | COMPANION ARTICLE | shopify.com/blog/72787269-… "Meta Pixel: Setup Guide" (2026-12-09); /blog/ppc-marketing | weak–moderate |
| V07 | How I Went From $1,000 in My Bank Account to $1.8M in 6 Months | Shopify Masters | UNKNOWN | COMPANION ARTICLE (edited interview excerpts, not a transcript) | shopify.com/blog/supreme-ecom-top-tips-for-dropshipping-success (2026-04-14) | strong |
| V08 | The Secrets for Business Success From a Marketing Expert | Shopify Masters (guest Nik Sharma) | UNKNOWN (likely Oct 2023) | COMPANION ARTICLE (short recap) | shopify.com/blog/nik-sharma-marketing (shows 2026-12-02) | strong |

### What the companion articles support (lessons in our words)

| ID | Research question | Finding | Label | Decision affected |
|---|---|---|---|---|
| V01 | differentiation, organic, acquisition | Find an angle by mining reviews and ad comments for gaps. Organic video and SEO cost time, not cash. **Treats long-running competitor ads as demand proof**, which is an untested assumption (an active ad does not prove profit) | REPORTED (publisher advice) | zero-spend first test (file 07) |
| V02 | niche, suppliers, profit, samples, search | Profit = net after product, shipping, fees, ads and returns. A "15–25%" net target is cited but unsupported. Order samples before listing. Check that supplier stock is in-warehouse, plus return policy and fees. Use long-tail search terms | REPORTED | economics definitions (file 04), sample plan (file 05) |
| V03 | storefront, fulfillment, measurement | Configure shipping zones, tax and fulfillment. **Place test orders on several devices and addresses** before launch. Connect analytics or pixel before removing the password. The page's own prices conflict ($29 vs $39) | REPORTED. Prices rechecked against the pricing page (OBSERVED $39 monthly / $29 yearly) | owner launch checklist (file 06) |
| V04 | durable process | Choose the business model, then channels, then fulfillment. Interface paths likely outdated | REPORTED, low confidence | — |
| V05 | measurement, attribution, CAC, ROAS | **No content coverage** | — | CAC and ROAS assumptions rest on our own formulas, not on V05 |
| V06 | tool purposes | The pixel tracks events for measurement, retargeting and lookalikes. The server-side Conversions API survives ad blockers. Verify in Events Manager. Get consent. Creative fatigues and must be refreshed | REPORTED | measurement plan (file 07) |
| V07 | research and testing vs revenue claims | Tally pain points from comments and lead with the most frequent. Use dropshipping as a cheap test before building a brand. Creative effort matters most, especially a hook in the first 3 seconds. **$1.8M is revenue only**, with no ad spend, COGS, refunds or margin given. The months as reported imply a plateau. The guest sells a mentorship program, and the "$50M students" figure has no denominator. **Selection-biased outlier** | Revenue: REPORTED, unverified. Lessons: REPORTED | ignore income claims. Customer-language method used in file 07 |
| V08 | positioning, channel fit, economics | Build social proof and personas, and pass a "grandma test" on the landing page. Get early customers without paid ads, then use paid to amplify what works. Diagnose with CPM and CTR, then on-site conversion. The article says a low CPM means the platform dislikes the creative, which is probably garbled and **needs checking against the video**. Guest runs agencies, invests in startups and has a newsletter | REPORTED. Commercial interests disclosed on the page | channel order (file 07). Do not rely on the CPM claim |

## B. Official and regulatory sources (S01–S09, M01)

| ID | URL | Actual title | Publisher / type | Date shown | Access | Commercial interest | Key findings | Limitation | Decision affected |
|---|---|---|---|---|---|---|---|---|---|
| S01 | shopify.com/blog/dropshipping-guide | Dropshipping on Shopify: Complete 2027 Beginner's Guide | Shopify / blog-marketing | 2026-12-10 | fetched | high | No margin or startup figures. Test a few samples. Merchant owns support and consumer-protection compliance. US de minimis suspended, so duties apply. Some free supplier-app plans cap imports at 25 | marketing, survivorship example | cost lines, samples, duty risk |
| S02 | help.shopify.com/en/manual/products/dropshipping | Dropshipping | Shopify / docs | not shown | fetched | medium | Merchant "remain[s] responsible for customer service and order tracking". Suppliers that charge monthly fees are a red flag | high level | operating model |
| S03 | …/choosing-suppliers | Choosing suppliers | Shopify / docs | not shown | fetched | medium | **Test orders** check packing, timing, defects, tracking and communication. Central US warehouse ships in about 2–3 days vs about a week coast to coast. Returns policy should match the store's | no IP content | supplier checklist (file 05) |
| S04 | …/compliance/legal/dropshipping | Legal requirements for dropshipping | Shopify / docs (not legal advice) | not shown (cites 2026 events) | fetched | medium | Merchant treated "as if you're a retailer". Could be liable for unsafe products and recalls. Shipping times and fees disclosed before purchase. Accurate refund policy required, or the account can be actioned | EU-heavy | product exclusions, policies |
| S05 | ftc.gov/…/selling-internet-prompt-delivery-rules | Selling on the Internet: Prompt Delivery Rules | FTC / regulator | Oct 2001 | fetched. Supplemented by the FTC Business Guide to the Mail, Internet or Telephone Order Rule (Sep 2011, Jan 2025 penalty edit) | none | Reasonable basis needed for any ship time (30 days if none stated). Delay notice with revised date and cancel/refund option. Silence = consent only for a definite delay of ≤30 days. *Business Guide:* shipment = placed with carrier. Refund within 7 working days (cash-like) or one billing cycle (credit). Seller liable for drop shipper. Civil penalties up to $53,088 per violation | 16 CFR 435 text blocked by a bot check | delivery promises, service playbook (file 09) |
| S06 | ftc.gov/…/consumer-reviews-testimonials-rule-questions-answers | The Consumer Reviews and Testimonials Rule: Q&A | FTC / regulator | Nov 2024 | fetched | none | Effective 2024-10-21. Civil penalties for knowing violations. Bans fake reviews, sentiment-conditioned paid reviews, undisclosed insider reviews, company-controlled "independent" review sites, suppression and fake social indicators. Showing testimonials on your own site = **disseminating** | Q&A, not rule text. An explicit AI-review statement was not seen | **no imported or seeded reviews** (files 06, 07) |
| S07 | support.google.com/merchants/answer/12756116 | Follow Merchant Center guidelines to keep your account approved | Google / policy | not shown | fetched. Supplemented by answer/12159029 | medium | Visible contact info, a completable checkout, full cost disclosure and an explicit return policy. *Supplement:* HTML price must "match exactly" the feed, and a mismatch can lead to suspension | overview page | Google Shopping needs price and stock sync |
| S08 | help.shopify.com/…/eligibility | Shopify Payments eligibility | Shopify / docs | not shown | fetched | medium-high | US eligible. Must be **18+**. Prohibited-business list, non-exhaustive | payout holds and reserves not covered | owner eligibility |
| S09 | shopify.com/legal/terms | Shopify Terms of Service | Shopify / legal | updated 2026-10-20 | fetched (≈99.6% of text) | high | Merchant is seller of record (4.2). Must publish refund and shipping policies (4.1). Shopify may suspend "for any reason, without notice" (14.3). No fee refunds (5.10) | Payments terms (holds, reserves) not read | platform risk, policies |
| M01 | facebook.com/business/learn/courses/advertising | Get started with Facebook and Instagram advertising courses from Meta Blueprint | Meta / training | not shown | fetched, **landing page only**. No module titles visible; no course page opened | high | Mentions account protection and Advertising Standards compliance. **No definitions of ROAS, CAC, attribution or CAPI**, so these are UNKNOWN from Meta. Supplementary page: Meta Advertising Standards (truncated). Bans deceptive offers and counterfeits; reviews landing pages | modules not accessible without logging in. Before/after rules not seen | ad claims constraints |

## C. Supplementary sources used for facts in the model

| Fact | Source | Label |
|---|---|---|
| Shopify Basic $39/mo monthly, $29/mo yearly. Online card rate 2.9% + 30¢. Premium cards 3.5% + 30¢. +1% international. 2% third-party gateway fee | shopify.com/pricing, accessed 2026-12-15 | OBSERVED |
| De minimis duty-free treatment suspended indefinitely for all modes (postal and non-postal) | Federal Register, 2026-06-24, docs 2026-12669 and 2026-12670 (federalregister.gov). White House "Continuing the Suspension…" Feb 2026 | OBSERVED in search results. The exact duty rate for each product is **UNKNOWN** |
| Shopify Payments US chargeback fee $15 | help.shopify.com chargeback-process page (seen in search results) and third-party guides | REPORTED |

## D. Gaps that could change a decision

1. **The videos were not watched.** If the owner can open them, the fastest check is V05 (Meta ads), the only source that might give concrete CAC/ROAS methods. Our economics do not depend on any video claim.
2. **Shopify Payments US terms** (payout holds, reserves) were not read. These affect the cash forecast. A downside case with a 7-day hold is modelled in file 04.
3. **Exact US duty rate** for each product's HTS code and origin is UNKNOWN. It is modelled as a sensitivity in file 04.
4. Meta's official metric definitions are UNKNOWN. We use our own reproducible formulas (file 04).
