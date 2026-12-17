# 08 · Capability audit, integration inventory, costs, permissions, data exposure, owner-only decisions

Audit date 2026-12-15. Statuses: **AVAILABLE** (listed, not exercised) · **VERIFIED BY SAFE TEST** · **UNAVAILABLE** · **OUT OF SCOPE** (exists, but using it would touch private accounts or need owner authority). Private accounts were **not probed**.

## A. Capabilities in this workspace

| Capability | Status | Evidence / note |
|---|---|---|
| Web search | VERIFIED BY SAFE TEST | Used for the de minimis check and by research agents |
| Public web page reading | VERIFIED BY SAFE TEST | All 10 official sources loaded (file 02). Some sites block automated fetch: help.shopify.com and cpsc.gov return 403 to plain curl but load through the fetch tool. reddit.com returns 403 |
| `/learn-video` skill | AVAILABLE; **run attempted, failed** | Script present and reviewed. All 8 caption fetches failed with YouTube's "Sign in to confirm you're not a bot" from this cloud IP |
| YouTube video, captions, transcripts | UNAVAILABLE | Same bot wall. Bypass methods were **not** used (blocked by policy, and correctly so) |
| YouTube oEmbed metadata | VERIFIED BY SAFE TEST | Title and channel confirmed for V01–V08 |
| File persistence | VERIFIED BY SAFE TEST | Files written to `dropship-lab/` in a git branch and re-read |
| Python 3.13 calculations and tests | VERIFIED BY SAFE TEST | 15/15 acceptance tests, econ self-test PASS |
| Local rendering (headless Chromium/Playwright) | VERIFIED BY SAFE TEST | Used to screenshot the prototype at 390 px and 1280 px (file 06) |
| Scheduling (scheduled-task tools exist) | AVAILABLE, **not used** | No authorization to create recurring jobs. **No job is scheduled.** |
| Push notification to owner | AVAILABLE, **not used / not verified** | The owner has **not** been notified externally by anything in this run |
| Shopify store connection (a myshopify store is attached to this session with injected credentials) and Shopify MCP tools | OUT OF SCOPE (not probed) | Store settings, products, checkout and payments are owner-only. Reading the private store was not needed for desk research |
| Gmail, Google Calendar, Drive, Sheets, Docs, Slides | OUT OF SCOPE (not probed) | Private accounts. No email will be sent |
| Motion Creative Analytics (Meta ad data) | OUT OF SCOPE (not probed) | Private ad data. No authorized de-identified report was provided |
| Canva / Adobe / Figma / Gamma | AVAILABLE, not used | No asset-rights decision has been made. The prototype uses no third-party imagery |
| Store reports, supplier quotes, sample results, analytics, ad accounts | UNAVAILABLE | None provided (`initial_context`: discover → nothing found) |

## B. Integration inventory for a future test (all owner-only to set up)

| Integration | Purpose | Cost | Cost evidence | Permissions it would need | Customer data it would see | Notes |
|---|---|---|---|---|---|---|
| Shopify Basic plan | storefront, checkout | $39/mo monthly or $29/mo billed yearly; trial "3 days free, then $1/month for 3 months" | OBSERVED shopify.com/pricing, 2026-12-15 | owner account, identity checks | all order data | ToS 14.3: suspension "for any reason"; fees non-refundable (S09) |
| Shopify Payments (US) | card processing | 2.9% + 30¢ online (Basic). +1% international cards. 3.5% + 30¢ premium cards | OBSERVED pricing page | owner KYC; 18+ (S08) | card data stays with the processor | payout holds and reserves: **UNKNOWN** (separate Payments terms not read) |
| Third-party gateway | alternative processing | +2% Shopify fee on Basic, plus gateway fees | OBSERVED | owner | — | avoid |
| Supplier app (DSers / CJdropshipping / AliExpress) | push orders to supplier | free tiers REPORTED. Some apps cap free imports (e.g. 25 on DropCommerce and Syncee, per S01) | REPORTED | order routing; sends customer name and address to the supplier | **name, address, phone** | privacy policy must disclose this sharing. Data-handling terms are UNVERIFIED |
| Meta Pixel / Conversions API | measurement | free | — | site script; Business Manager | hashed identifiers via CAPI | needs consent banner decisions (owner/legal) |
| Domain | brand | **UNKNOWN** (not checked) | — | owner | — | name candidates in file 06 |
| Email / SMS marketing app | retention | **UNKNOWN** | — | consent capture | emails | out of scope until a product is selected |
| Review app | reviews | **UNKNOWN** | — | — | review content | **Do not import supplier or marketplace reviews.** S06: displaying them on your own site is "disseminating" |

## C. Data exposure map

- This workspace holds **no customer data** and accepts none. The routine rejects files with PII-looking columns (test X14).
- In a live test, the supplier receives each customer's name and shipping address. That has to be disclosed in the privacy policy, and the supplier's data handling is **UNVERIFIED**.
- Ad platforms receive pixel events. Consent requirements depend on the owner's jurisdiction, which is **UNKNOWN**.

## D. Owner-only decisions (none taken by this workspace)

1. Choose the legal entity and jurisdiction, and name an escalation contact.
2. Open or confirm the Shopify account and plan, accept the ToS, and complete Shopify Payments KYC.
3. Approve budget limits: setup, samples, daily ad cap, cumulative ad cap, working capital, maximum loss (file 07, table E). **Currently all UNSET, so authorized spend is $0.**
4. Contact suppliers (drafts in file 05 are unsent) and buy samples.
5. Approve the store name, domain and trademark search depth.
6. Approve the final policies (legal review for the jurisdiction).
7. Turn on any live checkout, pixel, email capture or ad account.
8. Send any customer communication, issue any refund, and handle any dispute.
