# 13 · Run 3: specialist and hobby niches (owner choice D8 = B2)

Run 3 · 2026-12-15 · US · USD · **authorized spend $0**. Nothing was sent, published or bought.
Owner decision D8 = **B2** ("another round of catalog screening"). Run 2 showed that the binding constraint is the big-box anchor, not arithmetic, so run 3 aimed at hobby and specialist niches that mass retailers are less likely to stock, and added a **Step 0 gate** applied before any deep research:

1. **Anchor gate:** a mass retailer (Target, Walmart, IKEA, Home Depot/Lowe's) or Amazon sells a similar item at ≤ 60% of our proposed price → REJECT (anchor).
2. **Buy-box gate:** best realistic delivered landed cost above the CAC $25 limit from `model/target_grid_output.md` → REJECT (economics).

Products failing Step 0 got only sections 1, 3, 9 and 10 (plus short safety/IP/returns notes). Evidence: `evidence/products_G.md` (P21–P23), `evidence/products_H.md` (P24–P26), `evidence/products_I.md` (P27–P29). Blocked and **not bypassed**: Amazon (503), Walmart (bot check), Home Depot, Lowe's, Kohl's, Sweetwater, Knit Picks, eBay (403), Target product pages for one agent (404). Most mass-retailer prices are therefore **REPORTED** from search snippets; where an anchor's ratings could not be seen, that is stated.

## 1. Decision

| ID | Product | Price | Anchor (similar item, price, share of ours) | Base landed vs buy-box (CAC $25) | Base C | Verdict |
|---|---|---|---|---|---|---|
| P21 | Wooden dice tower + rolling tray | $59.99 | Walmart C4Labs tower + tray $34.99 (58%), 4.7★/305 REPORTED; generics $10–25 | $37 > $26.81 | $14.72 | **REJECT** (anchor + economics) |
| P22 | Solid-wood vinyl record crate | $69.99 | Target: Crosley $44.95, Vinyl Styl $29.99 (43%) (both OBSERVED); Crosley ~7K Amazon reviews REPORTED | $39 > $35.56 | $21.49 | **REJECT** (anchor + economics) |
| P23 | Aluminum pedalboard frame | $89.99 | Donner DB-2 with bag $44.61 (50%), 4.6★/4,397 REPORTED | $52 ≈ $53.06 (fails at CAC $40) | $26.15 | **REJECT** (anchor) |
| P24 | Squirrel-resistant metal bird feeder | $69.99 | Walmart weight-activated feeders $22.09–24.99, Home Depot $35.97 (31–51%) REPORTED | $22 ≤ $35.56 | **$38.89** | **REJECT** (anchor) |
| P25 | Beginner hive kit (no bees, no PPE) | $129.99 | No cheaper complete kit; but US-warehouse sellers retail the same kit at $121–135 | $121 > $88.08 (even low $106 fails) | −$9.26 | **REJECT** (economics) |
| P26 | Folding bike repair stand | $89.99 | Walmart Yaheetech $49.99 (56%) REPORTED; Target VEVOR $54.99 | $50 ≈ $53.06 | $27.89 | **REJECT** (anchor) |
| P27 | Wooden yarn swift + ball winder | $69.99 | Near-anchor: combos $20–50 (Walmart, Amazon, eBay; ratings unknown) | $53 > $35.56 | $7.33 | **REJECT** (economics) |
| P28 | Wooden embroidery floor stand | $69.99 | Walmart wooden floor stands $24–43, e.g. Peakora $26.49 (cheapest at 35%; ratings unconfirmed) | $40 > $35.56 | $20.47 | **REJECT** (anchor + economics) |
| P29 | Whetstone kit (no knives) | $49.99 | Walmart 2-stone kit $24.69 (4.6★/189), Target 3P $31.95, Sharp Pebble ~$39 (~11K ratings) | $22 > $18.05 | $21.09 | **REJECT** (anchor + economics) |

Base C and the buy-box figures are CALCULATED (`model/economics_inputs.csv` rows P21–P29, `model/scorecard.py`). Landed costs are China-shipped AliExpress prices plus an ASSUMED 30% duty (no US-warehouse source was found for any of the nine); shipping was assumed where listings did not show it.

**Run 3 result: 9 screened, 0 pass. Across three runs: 28 products screened, 0 pass.**

## 2. What run 3 adds to the pattern

1. **The niche shift did not escape the anchor.** In 7 of 9 cases a mass retailer or Amazon already sells a similar item at 31–60% of our price. Hobby goods that ship well from a catalog are, for the same reason, easy for Walmart marketplace and Amazon sellers to list.
2. **When there is no anchor, the supplier is the competitor.** P25 repeats P19: the US-warehouse sellers retail the same kit themselves at about our price.
3. **The best unit economics sit behind the strongest anchor.** P24 has the highest base C of run 3 ($38.89, positive even in the high case at $21.59) because the item is cheap to make. Walmart sells an equivalent for about what it costs us delivered.
4. **Specialist incumbents define the bar a new store must beat:** Brome ($52–130), Mann Lake ($163–170 complete kit), Park Tool ($280), Knit Picks ($65.99), Pedaltrain ($100–140), Turntable Lab ($119.95). Each has reviews, brand trust and return terms a new store lacks.

## 3. Recommendation (D9)

| Option | Meaning | Cost / risk | My view |
|---|---|---|---|
| **C. (Recommended) Stop catalog dropshipping** | Archive; tooling stays reusable | $0 | 28 screens, 0 pass, with the same two failure modes each time. Another screen is unlikely to change the answer |
| D. Zero-spend validation of a private-label product (P14 wood desk set, or a differentiated version of P24) | Desk research on demand; I draft factory MOQ inquiries, you send them | $0 now; later an inventory purchase with capital at risk, only with a budget you set | The only route where we control what competitors cannot list. A different, riskier business |
| B3. Another catalog screen | Same Step 0 method, new niches | $0, your time | Low expected value; I would not recommend it |

I cannot promise sales or profit from any option.
