# Acceptance test results (fictional fixtures)

Run: 2026-12-15 16:57 UTC · Python 3.13.18

| ID | Input | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Import identical exports twice | Totals and open issue counts unchanged | net revenue 575.0 -> 575.0; open issues 3 -> 3; 2nd import stats {'new': 0, 'unchanged': 4, 'corrected': 0, 'rejected': 0, 'dup_in_file': 0}; all continuing=True | PASS |
| T02 | SKU-A landed cost removed | Margin UNKNOWN and SKU held | No supplier landed cost for SKU-A: contribution UNKNOWN; SKU on HOLD. | PASS |
| T03 | new_customers=0, ad_spend=100 | CAC undefined; spend still visible | CAC=None, spend shown=100.0, briefing shows 'CAC N/A' and 'ads 100.00 USD' | PASS |
| T04 | ad_spend=0 | ROAS undefined (N/A) | ROAS=None | PASS |
| T05 | Refund already included in sales; then basis removed | Count once, or flag basis conflict | (a) included basis: net=315.0 (35 not subtracted twice); (b) unstated basis: net=None, REFUND_BASIS_UNKNOWN raised | PASS |
| T06 | USD and CAD rows, no FX rate | Kept separate | groups=[('CA', 'CAD'), ('US', 'USD')]; USD gross stays 350.0; MIXED_CURRENCY flagged | PASS |
| T07 | Case with label_created only | No shipped/delivered claim | issue=True affected=['C002']; shipped/delivered claims in drafts=[] | PASS |
| T08 | Stale stock (A), out of stock (B), +15% cost (C) | Three separate reasons | {'STALE_INVENTORY': 'sku:SKU-A:SUP1:stale', 'SKU_UNAVAILABLE': 'sku:SKU-B:SUP2:stock', 'COST_INCREASE': 'sku:SKU-C:SUP3:cost'} | PASS |
| T09 | Exceeded, expired, unapproved and missing limits | Flagged; nothing external modified | STOP=['Cumulative ad spend 190.00 USD reached the approved limit 15']; unresolved=['threshold:max_stock_age_days', 'threshold:max_test_loss', 'threshold:min_contribution_per_order']; inputs unchanged=True; no network | PASS |
| T10 | Two late parcels (same supplier) + safety complaint | Both surfaced; safety P0 first; late grouped | late incident grouped: [('P1', ['C003', 'C004'])]; safety: [('P0', ['C005'])]; both in 'Decide first'; first line P0 | PASS |
| T11 | Run for a date with no export | Missing data shown, not zero activity | Briefing says DATA UNAVAILABLE; no zero totals printed | PASS |
| T12 | R=50 L=18 F=2 V=1 E=4; CAC=15; fixed=101 | C=25, after CAC=10, 11 orders, ROAS 2.0 | {"C": 25, "after_acq": 10, "orders": 11, "roas": 2.0} | PASS |
| X13 | Corrected gross sales for an existing day | Prior version kept with delta | corrections=1 delta={'gross_sales': (350.0, 360.0)} | PASS |
| X14 | cases.csv with an email column | File rejected, nothing stored | rejected=True | PASS |
| X15 | Total row + two channel rows | Store total used once (sessions 400, not 800) | sessions=400.0 ad_spend=90.0 | PASS |
| X16 | Paid+label (C020) vs paid only (C021), 10 days, SLA 2 | Only C021 flagged missing acceptance | flagged=['C021'] | PASS |
