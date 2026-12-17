# 15 · Private-label test (owner decision after run 4)

2026-12-15 · US · USD · **spend $0. No supplier contacted. Nothing bought or published.**
Owner decision (in another chat, approved with "כן, תשלח"): **stop catalog dropshipping** and do not run run-4 phase 2. Start a zero-cost private-label test instead: one product with the owner's own design and brand that Walmart, Target and Amazon don't sell in that form. At most 2–3 candidates, best first.

Evidence: `evidence/private_label_L.md`. Every fact is tagged OBSERVED, REPORTED, UNKNOWN or ASSUMED. Blocked sources were noted and not bypassed:
- hts.usitc.gov (403), so **duty rates are REPORTED** from a third-party site and need a customs broker.
- Grovemade (403).
- Chewy (429).

**Private label is a different model from dropshipping.** A factory makes our design to order at a minimum order quantity (MOQ). It ships by sea to a US third-party warehouse (3PL), which ships each order to the customer. Inventory is bought **before** any sale, so capital is at risk.

## 1. Shared cost inputs

| Input | Value | Tag |
|---|---|---|
| Sea freight Shanghai → Los Angeles | $477 per m³ (Dec 2026 spot); a 20-ft container to Long Beach is $5,677 | OBSERVED (gatewaylines.com) |
| Freight incl. customs, filing and trucking | $267–727 per m³ | ASSUMED |
| Duty, Chinese wood/bamboo articles | ~40.8% (3.3% base + 37.5% surcharges) | REPORTED, broker must confirm |
| 3PL pick/pack | $1.50–4.00 per order (ShipBob and ShipMonk publish no rates) | REPORTED |
| Lacey Act (wood declaration) | applies? | UNKNOWN |

## 2. Candidates (best first)

| # | Candidate | Unit cost @MOQ | MOQ | Landed per unit incl. freight + duty (low/base/high) | 3PL + US shipping per order | Price | Capital at risk (first order) | Sold in this form by Walmart/Target/Amazon? |
|---|---|---|---|---|---|---|---|---|
| **1** | **Matched wood desk set:** cable box (box only, no electrical parts), monitor riser and under-desk tray, all in one finish | $18–35 per set (riser $7.70–15.20, box $4.20–6.80, wood tray UNKNOWN, assumed $5–10) | 300–500 sets | $38 / $59 / $84 | $18–31 | $149 | ~$12k–27k (300 sets) to ~$20k–44k (500) | **No, not as a matched set.** The pieces sell separately (Target acacia riser $50 + box $20). KIRIGEN on Amazon sells matching stand and boxes separately |
| 2 | Sprinter van rear-door organizer panels (pair) | UNKNOWN; assumed $12–30 (no B2B listing found) | 500–1,000 per vehicle variant | $23 / $42 / $61 | $13–22 | $179 | ~$12k–30k per variant | **Yes.** 7+ specialist brands, and generic panels are already on Amazon (price not visible) |
| 3 | Hardwood chinchilla/rabbit furniture bundle | assumed $5–12 | ~500 per piece | $10.50 / $18.50 / $26.50 | $11–18 | $64 | ~$5k–13k | **Yes, at parity.** Walmart $39.99 vs Chewy $40.99 for the same US maker's ledge set |

## 3. Margin after fees and shipping (CALCULATED)

Computed with `routine/econ.py`. Each order's cost = landed per unit + 3PL and US shipping. Fees, refund, return, replacement and chargeback rates are the same low/base/high scenarios as runs 1–3. The return label is $15/20/25 for the large sets and $8/10/12 for C. CAC = the cost to win one customer.

| Candidate | Case | Cost per order | Contribution before ads (C) | C ÷ price | After CAC $25 | After CAC $40 |
|---|---|---|---|---|---|---|
| 1 Desk set $149 | low | $56 | $80.93 | 54% | $55.93 | $40.93 |
| | **base** | **$83** | **$46.92** | **31%** | **$21.92** | **$6.92** |
| | high | $115 | −$1.11 | −1% | −$26.11 | −$41.12 |
| 2 Sprinter pair $179 | low | $36 | $129.00 | 72% | $104.00 | $89.00 |
| | base | $59 | $98.19 | 55% | $73.19 | $58.19 |
| | high | $83 | $56.62 | 32% | $31.62 | $16.62 |
| 3 Chinchilla bundle $64 | low | $21.50 | $36.95 | 58% | $11.95 | −$3.05 |
| | base | $32.50 | $22.83 | 36% | −$2.17 | −$17.17 |
| | high | $44.50 | $3.71 | 6% | −$21.29 | −$36.29 |

**Why the ranking is not by margin.** The Sprinter panels have the best numbers on paper. But their factory price is unquoted, their duty treatment is unresolved, and they fail the owner's condition: they are already sold in this form (7+ brands plus Amazon generics). They also serve a small market (US Sprinter sales ~33k in 2025, down ~23%, REPORTED) and carry fitment-return risk.

The desk set is the only candidate that is **absent in this form** at all three retailers. Its base case clears CAC $25 by about $22 per order. It is thin at CAC $40 and loses money in the high case (duty, freight and refunds all bad at once).

## 4. Pick: matched wood desk set (candidate 1)

**Scale of the outcome (illustrative, not a forecast).** In the base case, selling all 300 sets at CAC $25 leaves about 300 × $21.92 ≈ **$6.6k** before monthly fixed costs. At CAC $40 it leaves about **$2.1k**. In the high case the batch loses money. The first order puts ~$12k–27k of inventory at risk before the first sale.

**What would make it defensible**
- **Owned design language** across the set: one finish, one edge profile, one ventilation pattern, so buyers want the set rather than pieces.
- **The wood under-desk tray:** none was found at retail (Oakywood's is steel). It is the piece that makes the set unusual.
- **The bundle itself:** the retailers sell pieces only, so price and messaging can compare the set, not single items.
- **A US design patent** on the set's ornamental design is possible. It costs money and time, so it is an owner decision.
- **Brand and content:** desk-setup photos and video, and owner-made content, which keeps CAC down.

**Honest limits:** the set is easy to copy once it sells, and KIRIGEN-type sellers already sell matching pieces separately. No demand signal was found for this exact trio. Branded wood desk bundles are proven at $180–290 (Oakywood ~1,870 Trustpilot reviews, Woodcessories ~1,800 store reviews, both OBSERVED), but that is brand-level demand, not demand for this set.

**IP:** risk low to moderate. The patent search was weak (snippets only). Avoid Oakywood, Grovemade, Threshold and KIRIGEN names in copy, and avoid copying Grovemade's edge profile.

## 5. Next zero-cost checks (in order; none involves contacting anyone)

1. **Design-patent search** on Google Patents for matched desk sets, wood cable boxes and wood risers (public, $0).
2. **Demand for the trio:** Etsy and Amazon search-snippet counts for "desk set" bundles in wood at $100–200, and Keyword Planner volume (owner's free account).
3. **Duty:** whether Vietnam-origin wood or bamboo is materially below ~40.8%. Ask a customs broker; the owner sends.
4. **Only after 1–3 pass:** I draft RFQs for 2–3 factories (one finish, three pieces, 300-set MOQ, sample terms). The owner decides whether to send them.

**Go/no-go gate before any money:** written factory quotes giving a base landed cost per set ≤ **$59**, **and** at least one demand signal for the trio. If either fails, stop. I cannot promise sales or profit.

## 6. Update 2026-12-17: design-patent scan (check 1 of §5)

Evidence: `evidence/patent_scan_M.md`. This is a free scan of public pages, **not legal advice and not exhaustive**.
- Google Patents search pages returned empty, so hits came from patent-site web searches and from citation tables. Some patent pages returned 503 and Justia returned 403; no block was bypassed.
- About 20 patents had their drawings viewed (OBSERVED); the rest are REPORTED.
- I re-checked one key hit myself on its patent page: USD782287S1, "ornamental design for a cable management container", status Active, anticipated expiration 2032-03-28.

| Piece | Closest active patents | Design features to avoid | Risk (provisional) |
|---|---|---|---|
| Cable box | USD782287S1 / USD803667S1 (to 2032): HIGH similarity if the box has rounded edges, U-notches at both ends and a lid slot. USD870536S1 (to 2034): MED | U-notches dropping from the top edge with rounded edges; I- or T-shaped end slots; two slots in the lid; hinged rounded lid on four round feet; keyhole, plus or diamond vents | **MED** |
| Monitor riser | USD1045474S1 (to 2039) and USD1026000S1 (to 2039): MED–HIGH for a desk-width shelf on open frame legs, or two knobbed drawers | desk-width slab on open rectangular frame legs; twin drawers with side panels rising above the top; phone slot + pen groove + cup recess | **MED** (LOW–MED for a plain single-monitor shelf on two solid legs) |
| Under-desk tray | USD764259S1 (to 2030), USD1034160S1 (to 2039): MED. Utility US9022329B2 (to 2031): LOW (its claim needs cable-wrap hooks) | tall back wall with centre notch and raised tabs; Z-shaped end brackets with oval holes; rows of floor slots; cable-wrap hooks | **LOW–MED** |

**What this means for the set**
- Nothing found blocks the idea. Each piece has designs to steer around.
- The original Bluelounge CableBox design patents are reported expired, so that shape is public prior art patent-wise (trade dress not checked).
- No matched desk-set design patent was found. A distinctive edge or joint detail shared by all three pieces could become **our own** design-patent filing (owner decision, costs money).

**Still open before any tooling**
1. Two 2026 cable-box design patents, USD1112102S1 and USD1117103S1, have titles matching ours, but their drawings could not be loaded. Someone must look at them.
2. About 12 monitor-stand titles were seen only as REPORTED titles.
3. A patent attorney clearance search on our final drawings.

Check 1 is **passed provisionally**: no blocker found, with the design constraints above. Checks 2 and 3 of §5 are next: demand for the trio needs Keyword Planner in your own free account, and the duty question needs a broker that you send it to.

## 7. Update 2026-12-17: public demand check (check 2 of §5, desk-research half)

Evidence: `evidence/demand_N.md`. Public sources only, $0, nobody contacted. The pass criteria were written **before** the search, so the result could not be read to fit. Reddit was refused by the search tool, Google Trends returned 429, and Grovemade and Newegg returned 403. No block was bypassed. Amazon, Walmart, Etsy and Target were seen through search snippets only.

I checked three claims myself on the live pages:
- Woodcessories Desk Bundle Small: €179.90, product shows "No reviews".
- Oakywood under-desk tray: powder-coated steel, $109 / $142.
- Oakywood Desk Shelf Bundle: no bundle-level review count visible.

| Criterion (set in advance) | Result |
|---|---|
| **A.** A wood bundle with ≥2 of our 3 pieces, $100–200, ≥50 reviews **on the bundle** | **Not met.** The nearest, Oakywood's shelf + drawer bundle, costs $245–299 and shows no bundle reviews. Woodcessories' €179.90 bundle shows "No reviews". |
| **B.** ≥3 independent forum or editorial items seeking or recommending a matching wood desk set | **Not met, strictly.** One review recommends NOOE's $395 walnut set. One design-blog concept was found, availability unknown. One reader wanted a shelf to match a desk, which is not an accessory set. Four items point the other way: price-sensitive DIY, "wood tones need not match", and a gift guide mocking cable organizers. Reddit unchecked (blocked). |
| **C (against us).** An Amazon or Etsy wood bundle comparable to the trio at ≤ $90 | **Partial.** An Etsy walnut stand with a *metal* under-desk drawer starts at $39–52+ (full-set price unknown, 136 reviews, REPORTED). No cable box + riser + tray bundle exists at any price. |

**What this changes (CALCULATED / judgment, not evidence)**
- **No demand signal for the trio** was found in public sources. The gate in §5 needs at least one. The pieces sell in volume separately: risers and cable boxes each have listings with 1,000+ ratings. The *set* is unproven.
- **The piece meant to make us different is the weakest one.** The best wood under-desk drawer found has 28 ratings (REPORTED), against thousands for risers and cable boxes. The tray that makes the set unusual may also be the piece few people look for.
- **The premium brands discount their bundles all the time.** Oakywood shows 11–25% off on every bundle with inconsistent prices; Woodcessories 18–27%. That is a sign that bundles need a push to sell, and it squeezes a $149 set from above.
- **Absence of evidence is partly a blind spot.** Reddit and Trends were blocked. That is why Keyword Planner, in your own account, is now the deciding check.

**Keyword Planner: the deciding test (threshold fixed now, ASSUMED)**
Run US, last 12 months, for: `wooden desk set`, `wood desk accessories set`, `matching desk accessories`, `wood desk organizer set`, `wood monitor stand with drawer`, `desk setup bundle`, `wooden cable management box`, `under desk drawer wood`.
- **Signal = at least one *set-intent* term** (the first four, or `desk setup bundle`) **in the 1K–10K monthly range or higher.** Free accounts show ranges, not exact numbers, so the threshold is a range.
- The single-piece terms (monitor stand, cable box, under-desk drawer) are for sizing only and cannot pass the gate on their own.
- If no set-intent term reaches 1K–10K: **stop the desk set.** A documented rejection counts as a successful outcome under the brief. I would not switch to selling the pieces separately, because that is exactly what Target, Walmart and Amazon already do cheaply (runs 1–4).
- **Owner decision D12 (2026-12-17):** if the threshold fails, look for another private-label product rather than stopping. Lesson for that search: start from a demand signal for the *exact form* we would sell, then check that big-box retailers do not sell it. The desk set was picked the other way round (absent first, demand after) and failed on demand.

Check 2 status: **desk-research half failed; Keyword Planner half pending (owner).** Check 3 (duty) still pending. No RFQ will be drafted until both pass.

## 8. Update 2026-12-17: alternatives, demand-first (owner: "להתחיל עכשיו", D12)

Evidence: `evidence/pl_candidates_O.md` (hobby, workshop, garden, outdoor, fitness: 22 ideas) and `evidence/pl_candidates_P.md` (home, pets, travel, office: 20 ideas). $0, nobody contacted, no block bypassed. Most figures are REPORTED from search snippets; Amazon and Walmart were snippets only.

**Method (gates fixed before the search):**
1. **Demand:** the exact product form at $60–200, with one listing of ≥300 reviews or two independent sellers with ≥100 each.
2. **Absence:** no Walmart, Target, IKEA or Amazon equivalent with ≥50 reviews at ≤60% of our price.
3. **Delivered cost** (factory, sea freight, duty, 3PL, last-mile) within the CAC $25 ceiling.

| Funnel (42 ideas) | Home/pets/travel (P) | Hobby/garden/outdoor (O) | Total |
|---|---|---|---|
| Failed step 1, demand | 11 | 17 | 28 |
| Failed step 2, cheap equivalent | 6 | 4 | 10 |
| Failed step 3, delivered cost | 3 | 0 | 3 |
| Conditional survivor | 0 | 1 (broadfork) | 1 |

The two agents' own tallies were off by two each; I corrected them from their funnel tables.

**The one conditional survivor: 5-tine steel broadfork at $129.99**
- **Demand is not proven by the pre-set rule.** Home Depot shows 103 reviews (REPORTED). The only ≥300 figure is ~604 on Desertcart, a cross-border reseller that probably mirrors Amazon. I re-ran the search myself and saw the same: 604 on Desertcart, 61–70 at Tractor Supply, no Amazon count in snippets. The Amazon count for the reference product (listing B01DLTMZPE) would settle it; you can read it in your own browser for free.
- **Even if demand passes, I do not recommend it.** Base delivered cost $82.85 against an $88.13 ceiling leaves about **$5 per order after CAC $25** (CALCULATED from the agent's ASSUMED cost lines). The high case loses money. We would be one more China-made copy against at least five already listed at $38–107, competing with a "Made in USA" brand at the same price. It is a 12 lb, 4 ft parcel with spring-only demand and reports of bent tines and broken welds.
- Illustrative scale: 300 units × ~$5 ≈ **$1.5k** before fixed costs, with roughly $15–25k of inventory and freight at risk. Not a good bet.

**Near-misses worth knowing**
- **Folding elevated dog bath tub:** strong demand (~3,000–5,000 Amazon ratings at $125–175), but base delivered cost $106 against an $88 ceiling, mainly sea freight on a bulky carton. Listings also claim a patented folding mechanism.
- **Push garden seeder:** strong demand (EarthWay ~1,964 ratings at $104–170). The agent rejected it at a $129.99 price because a VEVOR copy sits at $74.99. At EarthWay's own $103.99 the copy is at 72% and would pass step 2 by the letter. Step 3 was not run, the factory price is unknown, and it needs molded hopper tooling. We would be a copy of EarthWay at EarthWay's price, so I did not pursue it.

**The pattern across all five rounds (~112 ideas, 0 clean passes)**
- Proven demand at $60–200 almost always attracts a cheap Amazon or Walmart copy.
- Where no cheap copy exists, the item is usually bulky, and sea freight plus the large-parcel last-mile eats the margin.
- The two together leave a very small window for a new store that buys customers at ~$25 each and imports from China at 25–40% duty.

The binding constraint is the **business model**, not the product search. A further product round under the same constraints is unlikely to change the answer. What could change it is a different constraint:
- **lower CAC**, from an audience or content channel the owner already has;
- **non-China or US sourcing**, which removes the duty and gives a "made in" story;
- **a niche the owner knows personally**, where trust and content replace paid ads.

## 9. Documented stop (owner decision D13, 2026-12-17)

**Decision:** the owner stopped the product search. No new rounds. The customs-broker question is **not** sent. The desk set, the broadfork and every other candidate are closed. Keyword Planner is no longer needed for a gate. Spend was $0 throughout; nobody was contacted, and nothing was bought, published or sent.

**What was tested:** about 112 ideas across 6 rounds: 28 catalog products screened, 39 mapped for absence, 3 private-label candidates, and 42 demand-first alternatives. **None passed every gate.**

**Why it stopped (evidence, not opinion):**
- **Catalog dropshipping:** Walmart, Target, IKEA or Amazon sold an equivalent at a price that left no room after realistic fees, refunds and a ~$15–25 cost per customer (runs 1–4).
- **Private label:**
  - The one form absent at big-box, the matched desk set, showed no public demand signal (§7).
  - Where demand was proven, cheap copies already existed.
  - Where no cheap copy existed, the item was bulky, and freight plus duty ate the margin (§8).

**What would justify reopening (all owner decisions):**
- **A lower-cost way to reach customers,** such as an audience or content channel the owner already has.
- **US or non-China sourcing,** which removes the 25–40% duty and adds a "made in" story.
- **A niche the owner knows personally.**

If any of these changes, the routine, model and gates in this folder can be rerun as they are; start from `checkpoint.json`.
