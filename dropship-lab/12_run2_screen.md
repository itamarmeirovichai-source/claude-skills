# 12 · Run 2: higher-price screen (8 products + supply platforms) and P10R re-check

Run 2 · 2026-12-15 · US · USD · **authorized spend $0**. Nothing was sent, published or bought.
Owner instruction (D7): "whatever you think will bring us the most total profit". Interpreted as **A + B in parallel**: re-check P10R at zero cost, and screen new categories built around the run-1 lesson.

Evidence: `evidence/products_D.md` (P12–P14, P10R update), `evidence/products_E.md` (P15–P17), `evidence/products_F.md` (P18–P19, P20 supply platforms). Every fact is tagged OBSERVED / REPORTED / UNKNOWN with URL. Blocked sites were noted and **not bypassed**: Etsy, Amazon, Walmart, Home Depot, Chewy, Faire, Grovemade, Spocket pricing page, CJ catalog and Alibaba pages among them.

## 1. Why run 2 looked at higher prices (the "buy box")

`model/target_grid.py` → `model/target_grid_output.md`. CALCULATED from the same ASSUMED base case as run 1. Each cell is the highest delivered landed cost at which the first order breaks even after paying that acquisition cost (CAC).

| Price / CAC | $15 | $25 | $40 |
|---|---|---|---|
| $34.99 | $14.72 (42%) | $4.91 (14%) | ✗ |
| $69.99 | $45.36 (65%) | $35.56 (51%) | $20.85 (30%) |
| $119.99 | $89.13 (74%) | $79.33 (66%) | $64.62 (54%) |

Each extra dollar of price adds about $0.88 of room; CAC does not grow with price. So run 2 screened $40–150 items and asked for landed cost ≤ ~35–40% of price, preferably from US warehouses (de minimis is suspended).

## 2. Decision

| ID | Product | Price tested | Base C | Verdict | Decisive reason |
|---|---|---|---|---|---|
| **P10R** | Premium wood/bamboo cable box (run-1 HOLD) | $34.99 | — | **REJECT** (was HOLD) | Target sells its own **acacia-wood** "Wood Cable Management Box – Threshold" (material and 4.65★ from 31 ratings re-verified by me on the page; $20 price OBSERVED by the research agent, the price loads dynamically so I could not re-confirm it). The only US-warehouse wood box-only listing found was $39.10 before shipping |
| P12 | Solid wood monitor riser | $89 | $27.24 | **REJECT** | Target's own acacia riser $50 (OBSERVED, 4.22★/14); bamboo/MDF $23–31 elsewhere. No US-warehouse solid hardwood source found |
| P13 | Under-desk cable tray | $39 | $13.31 | **REJECT** | Price ceiling ~$30–40 (Monoprice $29.99 at Target, VIVO $39.99). Break-even CAC $13 |
| P14 | Wood desk set (box + riser + tray) | $149 | **$39.93** | **REJECT as dropshipping** | Best economics of either run, but **no supplier sells a matching-finish set**; only Alibaba bamboo factories at MOQ 300–1,000. That is an inventory business, not dropshipping (see D8) |
| P15 | Wall accordion drying rack | $69 | $14.48 | **REJECT** | Target Brightroom $37, IKEA BOAXEL $8. Breakage in transit and wall-install returns |
| P16 | Felt acoustic panels, 24-pack | $64 | $22.38 | **REJECT** | Generic 12-packs $27–33 at Target / Home Depot / Walmart. Competitors use unsubstantiated "soundproof" / "flame retardant" claims that honest copy cannot match |
| P17 | Lidded fabric hamper, premium | $64 | $29.52 | **REJECT** (agent suggested HOLD) | Target lidded fabric hampers $14–17, one with 1,038 reviews. Margin exists only with polyester "linen-look" stock, which cannot be sold as linen. No evidence that fabric (not woven) hampers sell at $60+. Same anchor rule that rejected P10R |
| P18 | Dog back-seat hammock | $69 | $19.70 | **REJECT** | Between $15–35 mass covers (one reportedly 27K+ ratings) and $66–140 warrantied brands. Vehicle-fit returns; competitor safety-claim pressure |
| P19 | Metal raised garden bed | $129 | $21.47 | **REJECT** | The US-warehouse makers sell the same beds themselves at Target/Walmart for $65–140 with free shipping. 26–47 lb returns. Spring-only demand |

**No candidate is READY FOR OWNER REVIEW. Across both runs: 19 products screened, 0 pass.**

Scores and C values come from `model/scorecard.py` and `model/economics_inputs.csv` (rows P12–P19, low/base/high). In the high-cost case 5 of the 8 turn negative before any advertising; P12 ($2.58), P13 ($0.61) and P17 ($8.51) stay barely positive, and all three are gated.

## 3. The pattern (why this is structural, not bad luck)

1. **Raising the price fixed the arithmetic but exposed the market.** Base-case contribution rose from −$18…+$12 (run 1) to $13…$40 (run 2). But in all 9 cases a big-box retailer or the supplier itself sells a similar item for less: from about a quarter of our price (P17, Target $14–17 vs $64) to about the same per panel (P16), usually with same-day pickup and easy returns.
2. **Catalog dropshipping sells what everyone can buy.** Any item that a platform lists from a US warehouse is, by construction, available to every other store and often to Target/Walmart directly (P19 is the clearest case: the supplier *is* the retail competitor).
3. **Where we could be different (P14), dropshipping cannot supply it.** A coherent, matching product needs a factory order with a minimum quantity, i.e. inventory and capital at risk.

## 4. P20: US-warehouse supply platforms (public pages only)

Summary from `evidence/products_F.md`. All delivery and return terms are **REPORTED** and set per supplier, not by the platform.

| Platform | Public fees | US delivery stated | Branded packaging | Returns |
|---|---|---|---|---|
| Spocket | Free / $39.99 / $59.99 / $99.99 per month (via Shopify App Store; pricing page 403) | "in days"; 2–5 days per third parties | branded invoices from Pro | per supplier (none / 15 / 30 days) |
| Syncee | Free / $39.99 / $59.99 / $99.99 per month; 0% transaction fee | 3–4 business days (third party) | not stated | "hassle-free", no terms |
| CJdropshipping US | no setup/monthly fee; per-order fees not shown | 2–7 days; 4 US warehouses | custom packaging, private label | not shown |
| AliExpress (US stock) | none; DSers $0–499.90/mo | ~2–7 days US stock | not stated | US not named in free-returns list |
| Doba | $28.67–142.67/mo (quarterly) | 2–3 d processing + 2–18 d | not stated | per supplier |
| TopDawg | $0–139.99/mo + order fees | "2–5 day" | slips from $69.99 plan | not stated |
| Zendrop | Free / $49 / $79 per month | not stated | "Custom Branding" | not stated |

A platform plan is a fixed cost; at $39.99–99.99/month it raises break-even orders but does not change the verdicts above.

## 5. What would change the verdict

- **Any REJECT above → reconsider** only with new evidence that the big-box anchor is absent (item discontinued, out of stock for months) **and** a written delivered quote inside the buy box.
- **P14 → RESEARCH FURTHER** only under a different business model (owner decision D8): demand evidence that coordinated wood desk sets sell at ~$150 (public review/sales counts for Oakywood, Grovemade, Etsy makers), plus written MOQ, unit price, finish-matching and freight quotes from at least two factories.

## 6. Recommendation (D8)

| Option | What it means | Cost / risk | My view |
|---|---|---|---|
| **C. (Recommended) Stop catalog dropshipping** | Archive the work. Tooling (economics model, routine, prototype) stays reusable | $0. Forgoes an option with no candidate after 19 screens | Highest expected value: every further screen of catalog products is likely to hit the same big-box anchor |
| D. Zero-spend validation of a private-label wood desk set (P14) | Desk research on demand for $150 matching sets; owner sends MOQ inquiries to factories (I draft, owner sends) | $0 now. **If** pursued later: inventory purchase (MOQ 300–1,000 units) with capital at risk; needs a budget the owner sets | Only path found with workable margins, but it is a different, riskier business. Not a recommendation to buy inventory |
| B2. Another catalog screen | Same method, new categories | $0, owner time | Low expected value given the pattern in §3 |

I cannot promise sales or profit from any option.
