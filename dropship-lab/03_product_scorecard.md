# 03 · Product scorecard, competitor evidence and shortlist

> **Run 2 update (2026-12-15):** P10R moved **HOLD → REJECT** (Target sells its own acacia-wood cable box, 4.65★/31). Eight more products (P12–P19) were screened and rejected. The regenerated table in `model/scorecard_output.md` now covers P01–P19. See [file 12](12_run2_screen.md). The run-1 text below is kept as history.

Research window: 2026-12-15 (single day, US market, USD). 11 products across **seven categories**: kitchen, home organization, pet, laundry, car, garden and home office. All are ordinary, non-regulated goods. Children's goods, ingestibles, cosmetics, electronics and protective equipment were excluded up front.

Evidence files, with every fact tagged OBSERVED / REPORTED / UNKNOWN plus URL and access date: `evidence/products_A.md` (P01–P03), `evidence/products_B.md` (P04–P07), `evidence/products_C.md` (P08–P11). Section numbers below (e.g. "A§10") point into those files.

**Access limits that weaken every demand finding.** Amazon returned 503 or a CAPTCHA, and Walmart, Reddit, Google Trends (HTTP 429) and CJdropshipping were bot-walled. No block was bypassed. Amazon sales ranks and "bought in past month" figures are therefore REPORTED second-hand or UNKNOWN. Google Trends direction is **UNKNOWN for all products**. Review counts are self-selected samples, not population rates.

## 1. Decision

| ID | Product | Verdict | Decisive reason |
|---|---|---|---|
| P01 | Roll-up over-sink dish rack | **REJECT** | Target own-brand $8 and an Amazon leader at about $6.64 (A§3). The same-variant landed cost of $14–24 leaves a base C of $0.04 |
| P02 | Expandable under-sink shelf | **REJECT** | The only true expandable listing lands at $38.49, above US retail of $12–35. Active US 10,881,198 telescopic sink-shelf patent (A§7) |
| P03 | Drawer dividers 4-pack | **REJECT** | Single-unit landed cost about equals US retail. Base C $2.84. Lock-mechanism patents (A§7) |
| P04 | Pet hair roller | **REJECT** | CHOMCHOM ROLLER trademark actively enforced (B§7). The leader sells at $12–15, about our landed cost |
| P05 | Cat window perch | **REJECT** | Safety: suction-failure falls and cracked glass, and the failure mode is the core feature (B§4, §6) |
| P06 | Dog lick mat | **REJECT** | Safety: ingestion and blockage reports. $7.59–7.99 store brands (B§4) |
| P07 | Wool dryer balls | **REJECT** | Big-box floor $7.97–8.99. Efficacy doubts from consumer testers (B§4). Base break-even CAC $5.45 |
| P08 | Car seat gap filler | **REJECT** | Drop Stop patent US 8,267,291 active to about 2031. Live bulk seller lawsuits and an ITC case on a related patent (C§7). Buckle-obstruction concern |
| P09 | Garden kneeler seat | **REJECT** | Landed $32–35 (US-ship $50–78) vs retail $35–70. 8 lb returns. Collapse complaints. Off-season |
| P10 | Cable box, generic plastic | **REJECT** | IKEA $7.99 and Target $13.99 anchors. Base break-even CAC $7.56 |
| **P10R** | **Cable box, premium wood/bamboo (paper redesign)** | **HOLD** | A missing fact could reverse it: delivered landed cost ≤ $14.83 **and** a channel delivering CAC ≤ about $15. Neither is known. Paid social looks structurally unviable (file 04 §3) |
| P11 | Terracotta watering spikes | **REJECT** | Core complaint is that it doesn't water long enough. About $1 anchors. Off-season |

**No candidate is READY FOR OWNER REVIEW.** The well-supported outcome of this run is: **do not launch any of these products.**

## 2. Scorecard

Weights in the header. Scores 0–5, higher is more favorable. **U** = no evidence (0 points in the conservative total). Contribution and acquisition scores are computed from the base economics case (file 04) by fixed rules in `model/scorecard.py`, so they cannot be tuned by hand. Supplier and delivery reliability are **U for every product**: no written terms, no samples, no observed shipments.

| ID | demand (15) | differentiation (10) | contribution (15) | supplier (10) | delivery (10) | returns (10) | acquisition (10) | brand_demo (5) | legal_safety (10) | validation (5) | Points /100 | Evidence coverage | Best if U favorable | Low-case C | Base C | High-case C | Hard gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | 4 | 1 | 1 | U | U | 2 | 0 | 4 | 3 | 3 | 34.0 | 80% | 54.0 | 6.47 | 0.04 | -13.27 | ECONOMICS: Target own-brand $8 / Amazon ~$6.64 floor; same-variant landed $14-24 -> base C $0.04 |
| P02 | 3 | 1 | 0 | U | U | 1 | 0 | 3 | 2 | 3 | 23.0 | 80% | 43.0 | -16.50 | -18.24 | -30.17 | ECONOMICS+IP: only true expandable listing lands at $38.49 > US retail; US 10,881,198 telescopic sink-shelf patent active |
| P03 | 3 | 1 | 2 | U | U | 2 | 1 | 3 | 3 | 3 | 35.0 | 80% | 55.0 | 9.34 | 2.84 | -11.64 | ECONOMICS: single-unit landed ~= US retail; base C $2.84; lock-mechanism patents to ~2035-37 |
| P04 | 4 | 1 | 2 | U | U | 3 | 1 | 4 | 1 | 3 | 37.0 | 80% | 57.0 | 4.85 | 2.79 | -3.85 | IP: CHOMCHOM ROLLER trademark (Reg. 5328663) actively enforced; look-alike supply chain |
| P05 | 3 | 1 | 3 | U | U | 1 | 2 | 4 | 1 | 2 | 34.0 | 80% | 54.0 | 17.54 | 8.21 | -9.11 | SAFETY: suction-failure falls and cracked glass reported; core feature is the failure mode |
| P06 | 3 | 0 | 3 | U | U | 2 | 1 | 3 | 1 | 3 | 32.0 | 80% | 52.0 | 3.72 | 2.05 | -2.10 | SAFETY: ingestion/blockage reports; unverified 'food-grade' claims |
| P07 | 3 | 0 | 5 | U | U | 3 | 1 | 2 | 5 | 4 | 48.0 | 80% | 68.0 | 7.98 | 5.45 | 0.35 | ECONOMICS: big-box floor $7.97-8.99; base break-even CAC $5.45 |
| P08 | 4 | 1 | 5 | U | U | 2 | 3 | 4 | 0 | 3 | 46.0 | 80% | 66.0 | 14.77 | 12.37 | 6.90 | IP/LEGAL: Drop Stop US 8,267,291 active to ~2031; bulk seller suits and ITC case on related patent; buckle-obstruction concern |
| P09 | 3 | 1 | 1 | U | U | 1 | 1 | 3 | 2 | 1 | 26.0 | 80% | 46.0 | 8.58 | 3.06 | -28.53 | ECONOMICS: dropship landed $32-35 (US-ship $50-78) vs retail $35-70; ~8 lb returns; off-season |
| P10 | 3 | 1 | 4 | U | U | 2 | 2 | 3 | 3 | 3 | 43.0 | 80% | 63.0 | 14.99 | 7.56 | -6.46 | ECONOMICS (generic plastic): IKEA $7.99 / Target $13.99 anchors; base break-even CAC $7.56. Premium redesign P10R kept as HOLD |
| P11 | 3 | 1 | 3 | U | U | 1 | 1 | 3 | 3 | 2 | 35.0 | 80% | 55.0 | 8.16 | 3.15 | -9.65 | PRODUCT: core complaint is that it doesn't work long enough; ~$1 price anchors; off-season |

Rules:
- Contribution: base C ÷ R. ≥40% → 5, 30–40% → 4, 20–30% → 3, 10–20% → 2, 0–10% → 1, <0 → 0.
- Acquisition: CALCULATED base break-even CAC. ≥$20 → 4, $12–20 → 3, $6–12 → 2, $2–6 → 1, <$2 → 0. A 5 requires an observed CAC.
- A hard gate overrides any total.

**Robustness check under less favorable assumptions.** In the high-cost case (landed +20% duty, higher refunds, fees and V), 9 of 11 products have **negative contribution before any advertising**. Only P07 ($0.35) and P08 ($6.90) stay positive, and both are gated. The ranking does not produce a candidate under any case.

## 3. Customer job and competition (compressed; full detail in the evidence files)

| ID | Customer and trigger | Today's workaround | Top objection | Strongest reason to buy elsewhere | Doing nothing |
|---|---|---|---|---|---|
| P01 | small kitchen, no counter space | countertop rack, mat, towel | fit (sink ≤ ~16.8 in, not farmhouse) | $7–8 at Amazon and Target | common |
| P02 | cluttered cabinet around pipes | bins, tension-rod DIY | fit around pipes, sturdiness | Target $12–30, IKEA $34.99 in store | common |
| P03 | messy drawers, January reset | trays, inserts | fit and shifting | Walmart, Target, IKEA same day | common |
| P04 | pet hair on furniture | sticky rollers $1.59–15.79 | doesn't work on clothing | ChomChom $13.99–24.99 with 100K+ reviews | sticky roller |
| P05 | bored cat, gift | cat tree, sill perch | "will suction hold my cat?" | trusted brands at Chewy and Target with easy returns | very common |
| P06 | anxious dog at bath time | peanut butter on the tub, KONG | dog chews it | $5.49–7.99 store brands | spoon |
| P07 | dryer sheets run out | sheets, a dry towel | "do they work?" | $7.97 Walmart, $1.25 Dollar Tree plastic | very common |
| P08 | phone drops between seats | fish it out | fit and buckle | Drop Stop brand and patent | very common |
| P09 | knee or back pain while gardening | kneeling pad $10–20 | stability, bulk | big-box and garden retailers | kneel |
| P10 | visible power strip | leave it, tray, basket | will my strip fit, flimsy, fire worry | IKEA $7.99, Target $13.99 | very common (purely cosmetic) |
| P11 | trip, heatwave | neighbour, DIY bottle | "does it work?" | $1 to $7 options | neighbour |

## 4. Shortlist: one HOLD (P10R)

| | P10R premium wood/bamboo cable box |
|---|---|
| **Strongest supporting evidence** | A premium price tier exists across **three source types**: retailer (IKEA MITTZON $40 OBSERVED; Yamazaki $49 OBSERVED, sold out), marketplace (Etsy wood boxes $28–250, REPORTED) and editorial (BestReviews price tiers including $40+, OBSERVED, "Updated June 2024"). Desk-setup content is abundant (OBSERVED existence). The top complaints about cheap boxes (too small, flimsy, latch) are things a better spec could fix (C§4) |
| **Strongest contrary evidence** | It is a cosmetic problem with a strong "do nothing" option. Generic boxes are anchored at $8–14 in store. **No observed sales volume for the premium tier** (Etsy sales counts not collected). A wood box needs QC that single-unit dropshipping does not provide. Supplier listings mix in electrical parts (C§6) |
| **Assumption most likely to reverse it** | That any channel acquires customers at ≤ about $15. On paid social it needs ≥3.8% purchase conversion at a $0.60 CPC (file 04 §3), which is implausible for a new store with no reviews |
| **Cheapest ethical check (zero spend)** | (1) Desk: record Etsy "sales" counts and review dates for the top 10 wood cable boxes. Record Google Keyword Planner volume and CPC for "wood cable management box" (free account, owner). (2) Send the 3 unsent supplier inquiries in file 05 to get **written** delivered quotes for one exact spec. Reject if no quote is ≤ $14.83 delivered with duty included |
| **What would change the verdict** | → RESEARCH FURTHER and samples: ≥2 written quotes ≤ $14.83 delivered **and** organic/search evidence of demand (e.g. top Etsy listings showing hundreds of recent sales). → REJECT: quotes above $14.83, or premium-tier demand evidence that is thin |

### Five-line investment case: P10R
1. **Problem:** visible power strips and cable clutter on desks and TV stands. Cheap plastic boxes are too small and flimsy.
2. **Proposed advantage:** a larger, vented, heat-resistant wood or bamboo box sized for real strips and bricks, honestly described, at $34.99.
3. **Economic requirement:** landed ≤ $14.83 delivered with duty included, **and** CAC ≤ about $15. That gives break-even ROAS of about 2.2 at a $14 landed cost (file 04).
4. **Strongest counterargument:** it is a cosmetic, postponable purchase with $8–14 in-store substitutes, and a paid-social CAC is very unlikely to reach $15.
5. **Rejection trigger:** no written delivered quote ≤ $14.83 for a verified box-only, vented, wood/bamboo SKU, **or** a sample that fails fit, finish or packaging.

## 5. Safety, recall and IP checks performed (preliminary; not legal clearance)

- CPSC recall searches (`site:cpsc.gov` via web search) for every product: **no recalls found** for the product types. A 2026 CPSC power-strip warning reinforces excluding any cable box sold with a strip or sockets (C§6).
- USPTO and Google Patents web-level checks found: CHOMCHOM ROLLER Reg. 5328663 (live); Drop Stop US 8,267,291 plus related litigation; US 10,881,198 (sink shelf); US 9,549,623 and US 10,219,623 (drawer-divider locks); design patents D957,777, D944019, D1031283, D1,070,543. Bluelounge D613,697 (cable box) is likely expired (our calculation; status UNKNOWN). **A professional freedom-to-operate review is needed before selling any design.**
- Food-contact (FDA) questions flagged for P01, P03 and P06. Not resolved.
