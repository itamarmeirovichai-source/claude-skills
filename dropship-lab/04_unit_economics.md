# 04 · Editable unit economics, sensitivity analysis and cash forecast

**Editable files:** `model/economics_inputs.csv` (one row per product × case; blank = UNKNOWN), `routine/econ.py` (formulas), `model/sensitivity.py`, `model/scorecard.py`.
**Regenerate:** `cd routine && python3 econ.py screen ../model/economics_inputs.csv` and `cd model && python3 sensitivity.py`.
**Arithmetic self-test** (fictional figures from the brief): `python3 econ.py selftest` → **PASS**. Results: C = 25, after CAC = 10, break-even orders = 11, break-even ROAS = 2.0.

## 1. Definitions (first-order; one order = one new customer, **explicitly assumed**)

- R = item price after discounts + shipping charged, before refunds. Sales tax is excluded.
- L = landed merchandise + packaging + outbound shipping + duties borne by the merchant.
- F = R × fee rate + fixed fee.
- V = other incremental app, service and support cost per order.
- E = Σ p(outcome) × net incremental loss, over mutually exclusive outcomes:
  - refund, item kept: R − recovered item value
  - return: R + return label − recovered value
  - replacement: L
  - lost chargeback: R + $15 fee
- **Avoiding double counts:** merchandise is already in L and fees already in F, so E counts only the *increment* relative to a normal delivered order. Recovery is 0 in all cases (dropship returns are rarely resaleable).
- C = R − L − F − V − E. First-order break-even CAC = C. Contribution after acquisition = C − CAC. Break-even revenue ROAS = R ÷ C (only for C > 0). Break-even monthly orders = ⌈fixed ÷ (C − CAC)⌉, with no finite value if C − CAC ≤ 0.
- Contribution is **not** net profit. Repeat purchases are excluded from every case.

## 2. Inputs and labels

| Input | Low / Base / High | Label and source |
|---|---|---|
| Test price | one per product, held constant across cases | **ASSUMED**, set against OBSERVED/REPORTED competitor prices (file 03). Same variant as the competitors cited |
| Landed cost L | low = cheapest non-promo single-unit delivered listing; base = mid; high = upper listing **+20% duty/fees** | Listings OBSERVED/REPORTED (evidence files). Duty uplift **ASSUMED**: de minimis is suspended (Federal Register 2026-06-24, OBSERVED), but each product's rate is UNKNOWN. Promo and new-shopper prices excluded |
| Fee rate | 2.9% / 3.2% / 3.5% + $0.30 | 2.9% + 30¢ and 3.5% + 30¢ (premium cards) OBSERVED on shopify.com/pricing. The 3.2% blend is ASSUMED |
| V | $0.30 / $0.50 / $1.00 | ASSUMED (apps and support time). No quotes |
| Refund-keep / return / replace / chargeback | 2/2/1/0.2% · 4/3/2/0.5% · 8/6/4/1% | **ASSUMED** illustrative ranges. No store data. Never treated as observed rates |
| Return label | per product $6–18, scaled 0.75× / 1× / 1.25× | ASSUMED by size and weight |
| Chargeback fee | $15 | REPORTED (Shopify Help via search result) |
| CAC | $8 / $15 / $25 | **ASSUMED, illustrative only. Actual CAC is UNKNOWN.** The decision uses affordable CAC (= C) |
| Fixed monthly | $39 / $39 / $69 | Shopify Basic monthly $39 OBSERVED. +$30 apps ASSUMED in the high case |
| Required contribution per customer after ads | $0 | **Owner has not set a target**, so the break-even threshold is shown. A $5 variant appears in §4.1 |

Shipping charged to the customer is $0 in all screening rows (free-shipping norm at competitors). §4.2 shows the effect of charging it.

## 3. Screening table, every product × case

| id | case | R | L | F | V | E | C | cac | after_acq | breakeven_roas | target_cac_ceiling | max_viable_landed | breakeven_orders |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | low | 22.99 | 14.00 | 0.97 | 0.30 | 1.26 | 6.47 | 8.00 | -1.53 | 3.55 | 6.47 | 12.48 | N/A |
| P01 | base | 22.99 | 19.00 | 1.04 | 0.50 | 2.42 | 0.04 | 15.00 | -14.96 | 654.99 | 0.04 | 4.33 | N/A |
| P01 | high | 22.99 | 28.80 | 1.10 | 1.00 | 5.35 | -13.27 | 25.00 | -38.27 | N/A | -13.27 | N/A | N/A |
| P02 | low | 24.99 | 38.49 | 1.02 | 0.30 | 1.67 | -16.50 | 8.00 | -24.50 | N/A | -16.50 | 14.23 | N/A |
| P02 | base | 24.99 | 38.49 | 1.10 | 0.50 | 3.14 | -18.24 | 15.00 | -33.24 | N/A | -18.24 | 5.90 | N/A |
| P02 | high | 24.99 | 46.19 | 1.17 | 1.00 | 6.80 | -30.17 | 25.00 | -55.17 | N/A | -30.17 | N/A | N/A |
| P03 | low | 24.99 | 13.00 | 1.02 | 0.30 | 1.33 | 9.34 | 8.00 | 1.34 | 2.68 | 9.34 | 14.32 | 30.00 |
| P03 | base | 24.99 | 18.00 | 1.10 | 0.50 | 2.55 | 2.84 | 15.00 | -12.16 | 8.80 | 2.84 | 6.08 | N/A |
| P03 | high | 24.99 | 28.80 | 1.17 | 1.00 | 5.65 | -11.64 | 25.00 | -36.64 | N/A | -11.64 | N/A | N/A |
| P04 | low | 19.99 | 12.84 | 0.88 | 0.30 | 1.12 | 4.85 | 8.00 | -3.15 | 4.12 | 4.85 | 9.72 | N/A |
| P04 | base | 19.99 | 13.67 | 0.94 | 0.50 | 2.09 | 2.79 | 15.00 | -12.21 | 7.16 | 2.79 | 1.70 | N/A |
| P04 | high | 19.99 | 17.40 | 1.00 | 1.00 | 4.44 | -3.85 | 25.00 | -28.85 | N/A | -3.85 | N/A | N/A |
| P05 | low | 29.99 | 9.42 | 1.17 | 0.30 | 1.56 | 17.54 | 8.00 | 9.54 | 1.71 | 17.54 | 18.86 | 5.00 |
| P05 | base | 29.99 | 17.00 | 1.26 | 0.50 | 3.02 | 8.21 | 15.00 | -6.79 | 3.65 | 8.21 | 10.34 | N/A |
| P05 | high | 29.99 | 30.00 | 1.35 | 1.00 | 6.75 | -9.11 | 25.00 | -34.11 | N/A | -9.11 | N/A | N/A |
| P06 | low | 9.99 | 4.79 | 0.59 | 0.30 | 0.59 | 3.72 | 8.00 | -4.28 | 2.68 | 3.72 | 0.56 | N/A |
| P06 | base | 9.99 | 5.70 | 0.62 | 0.50 | 1.12 | 2.05 | 15.00 | -12.95 | 4.87 | 2.05 | N/A | N/A |
| P06 | high | 9.99 | 8.02 | 0.65 | 1.00 | 2.42 | -2.10 | 25.00 | -27.10 | N/A | -2.10 | N/A | N/A |
| P07 | low | 12.99 | 3.33 | 0.68 | 0.30 | 0.70 | 7.98 | 8.00 | -0.02 | 1.63 | 7.98 | 3.31 | N/A |
| P07 | base | 12.99 | 5.00 | 0.72 | 0.50 | 1.33 | 5.45 | 15.00 | -9.55 | 2.39 | 5.45 | N/A | N/A |
| P07 | high | 12.99 | 8.02 | 0.75 | 1.00 | 2.87 | 0.35 | 25.00 | -24.65 | 37.54 | 0.35 | N/A | N/A |
| P08 | low | 19.99 | 3.05 | 0.88 | 0.30 | 0.99 | 14.77 | 8.00 | 6.77 | 1.35 | 14.77 | 9.75 | 6.00 |
| P08 | base | 19.99 | 4.34 | 0.94 | 0.50 | 1.84 | 12.37 | 15.00 | -2.63 | 1.62 | 12.37 | 1.76 | N/A |
| P08 | high | 19.99 | 7.20 | 1.00 | 1.00 | 3.89 | 6.90 | 25.00 | -18.10 | 2.90 | 6.90 | N/A | N/A |
| P09 | low | 44.99 | 32.00 | 1.60 | 0.30 | 2.51 | 8.58 | 8.00 | 0.58 | 5.25 | 8.58 | 32.57 | 68.00 |
| P09 | base | 44.99 | 35.00 | 1.74 | 0.50 | 4.69 | 3.06 | 15.00 | -11.94 | 14.70 | 3.06 | 23.30 | N/A |
| P09 | high | 44.99 | 60.00 | 1.87 | 1.00 | 10.65 | -28.53 | 25.00 | -53.53 | N/A | -28.53 | 8.53 | N/A |
| P10 | low | 19.99 | 2.80 | 0.88 | 0.30 | 1.02 | 14.99 | 8.00 | 6.99 | 1.33 | 14.99 | 9.72 | 6.00 |
| P10 | base | 19.99 | 9.00 | 0.94 | 0.50 | 1.99 | 7.56 | 15.00 | -7.44 | 2.65 | 7.56 | 1.70 | N/A |
| P10 | high | 19.99 | 19.91 | 1.00 | 1.00 | 4.54 | -6.46 | 25.00 | -31.46 | N/A | -6.46 | N/A | N/A |
| P11 | low | 14.99 | 5.00 | 0.73 | 0.30 | 0.80 | 8.16 | 8.00 | 0.16 | 1.84 | 8.16 | 5.15 | 251.00 |
| P11 | base | 14.99 | 9.00 | 0.78 | 0.50 | 1.56 | 3.15 | 15.00 | -11.85 | 4.76 | 3.15 | N/A | N/A |
| P11 | high | 14.99 | 19.20 | 0.82 | 1.00 | 3.62 | -9.65 | 25.00 | -34.65 | N/A | -9.65 | N/A | N/A |
| P10R | low | 34.99 | N/A | 1.31 | 0.30 | N/A | N/A | 8.00 | N/A | N/A | N/A | 23.52 | N/A |
| P10R | base | 34.99 | N/A | 1.42 | 0.50 | N/A | N/A | 15.00 | N/A | N/A | N/A | 14.83 | N/A |
| P10R | high | 34.99 | N/A | 1.52 | 1.00 | N/A | N/A | 25.00 | N/A | N/A | N/A | 1.41 | N/A |

`target_cac_ceiling` = C − required contribution (here $0). `max_viable_landed` = highest landed cost at which C − CAC − required ≥ 0 for that row's CAC. N/A = undefined or no viable value.

**Reading the table**
- No product covers even the illustrative $15 CAC in the base case. The best base-case affordable CAC values are P08 $12.37 (gated by patents), P05 $8.21 (gated by safety), P10 $7.56 and P07 $5.45.
- In the high case, 9 of 11 have negative contribution **before any advertising**.

## 4. Deepened model for the HOLD candidate (P10R)


Price $34.99 ASSUMED, no shipping charged. Fees 3.2% + $0.30 (base blend). V $0.50. Outcome probabilities from the base case. **Landed cost UNKNOWN.**

## 1. Highest viable landed cost (threshold)

| CAC → | $8 | $12 | $15 | $20 | $25 |
|---|---|---|---|---|---|
| required contribution $0/order | 21.70 | 17.78 | 14.83 | 9.93 | 5.03 |
| required contribution $5/order | 16.80 | 12.87 | 9.93 | 5.03 | 0.13 |

Read: at an (illustrative) $15 CAC, P10R only works if a premium box lands at **≤ $14.83** delivered, duty included. The one observed higher-end AliExpress box was $16.59 (spec unverified).

## 2. One-at-a-time sensitivity at ILLUSTRATIVE landed $14.00

Base: R 34.99, L 14.00, F 1.42, V 0.50, E 3.22 → **C 15.85**; after $15 CAC 0.85; break-even ROAS 2.21

| Change | C | C − $15 CAC | Verdict |
|---|---|---|---|
| Landed +20% (duty/tariff or freight) | 12.99 | -2.01 | fails |
| Landed +40% | 10.14 | -4.86 | fails |
| Refund-without-return 4% → 8% | 14.45 | -0.55 | fails |
| Returns 3% → 8%, label $12 | 13.38 | -1.62 | fails |
| Replacement 2% → 6% (transit breakage) | 15.29 | 0.29 | holds |
| Price cut to $29.99 | 11.39 | -3.61 | fails |
| Charge $4.95 shipping | 20.27 | 5.27 | holds |

## 3. CAC implied by click cost and conversion (ILLUSTRATIVE ranges, not observed)

Affordable (break-even) CAC at landed $14.00 = **$15.85**. CAC = CPC ÷ purchase conversion rate.

| CPC ↓ / conversion → | 1.0% | 1.5% | 2.0% | 3.0% |
|---|---|---|---|---|
| $0.60 | $60 ✗ | $40 ✗ | $30 ✗ | $20 ✗ |
| $1.00 | $100 ✗ | $67 ✗ | $50 ✗ | $33 ✗ |
| $1.50 | $150 ✗ | $100 ✗ | $75 ✗ | $50 ✗ |

✓ = CAC at or below break-even. **0 of 12 grid cells clear it.** To break even: CPC $0.30 needs ≥1.9% conversion, CPC $0.60 needs ≥3.8% conversion, CPC $1.00 needs ≥6.3% conversion. Conversion and CPC for a new store with no reviews are UNKNOWN.

## 4. Combined downside

Landed +20%, refunds 8%, returns 6% with $12 label, replacements 4%, chargebacks 1%, fees 3.5%, V $1, CAC $25 → C **8.87**, after CAC **-16.13** per order. No finite break-even volume.

What fails first: **acquisition cost**. Even at the base case, any CAC above about $16 turns each order negative before fixed costs. Next is landed cost (duty), then refunds.

## 5. Cash timing (ILLUSTRATIVE: 3 orders/day for 30 days at landed $14.00, CAC $15, Basic plan $39)

| Scenario | Payout delay | Largest cumulative cash shortfall before financing |
|---|---|---|
| Base: payout 3 days, ads billed weekly | 3 d | -255.66 USD |
| Processor hold: payout 7 days | 7 d | -658.50 USD |
| Hold 14 days + daily ad billing | 14 d | -1,278.00 USD |
| Combined downside economics + 7-day hold | 7 d | -1,765.24 USD |

Assumptions: the supplier is charged on the order day; expected refunds paid 21 days after order; the plan fee is paid on day 1. Payout timing and holds for Shopify Payments US are **UNKNOWN** (terms not read). Revenue is not usable cash until paid out.

## 5. Competitor delivered prices vs highest viable landed cost (base case, $15 illustrative CAC)

| ID | Competitor delivered price range (US) | Our test price | Highest viable landed at $15 CAC | Observed dropship landed | Gap |
|---|---|---|---|---|---|
| P01 | $6.64–8 floor; $20–26 mainstream | $22.99 | $4.33 | $14–24 | fails |
| P03 | $17–27 | $24.99 | $6.08 | $13–24 | fails |
| P04 | $12.39–24.99 | $19.99 | $1.70 | $12.84–14.50 | fails |
| P05 | $19.87–55.99 | $29.99 | $10.34 | $9.42–25 | fails at base |
| P07 | $7.97–19.95 | $12.99 | N/A | $3.33–6.68 | fails |
| P08 | $7.99–24.99 | $19.99 | $1.76 | $3.05–6.00 | fails |
| P10 | $7.99–22.99 | $19.99 | $1.70 | $2.80–16.59 | fails |
| P10R | $28–250 (wood/premium) | $34.99 | **$14.83** | UNKNOWN | open question |

## 6. Cash timing: what must be true

- Customer payment, processor payout, supplier charge, ad billing and refunds all land on different dates. The routine and `econ.cash_forecast` keep them separate.
- At an illustrative 3 orders/day, the largest cumulative shortfall ranges from about **$256** (3-day payout) to about **$1,765** (downside economics with a 7-day hold). Payout timing for Shopify Payments US is **UNKNOWN** because those terms were not read. **Revenue is not usable cash.**
- Working capital must be approved separately from ad spend (file 07 §E).
