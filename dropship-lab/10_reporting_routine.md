# 10 · Private reporting routine, data dictionary, tests and report templates

Status vocabulary: **DESIGNED** (written spec) · **BUILT** (local artifact exists) · **TESTED** (observed results match stated tests) · **SCHEDULED** (an authorized host confirmed a recurring job) · **OBSERVED RUN** (dated execution record) · **BLOCKED**.

| Workflow | Status | Proof |
|---|---|---|
| Unit economics engine `routine/econ.py` | BUILT, TESTED | `python3 econ.py selftest` → PASS (C=25, after CAC=10, 11 orders, ROAS 2.0) |
| Daily/weekly reporting routine `routine/dsops.py` | BUILT, TESTED | 16/16 acceptance tests PASS on fictional fixtures, see `routine/tests/RESULTS.md` |
| Recurring daily run | **NOT SCHEDULED** | No authorized scheduler job exists. This routine runs only when someone runs it. It does not run in the background. Each invocation resumes from `state/checkpoint.json`. |
| Run on real store data | **BLOCKED** | No store exists and no de-identified exports were provided. Owner action needed. |

## How to run (owner or operator, on any machine with Python 3.10+)

```bash
cd dropship-lab/routine
python3 dsops.py run --inputs ./inputs --state ./state --out ./out --as-of 2026-03-02
python3 -m unittest discover -s tests -v
python3 econ.py screen ../model/economics_inputs.csv
```

- No logins, no network, no external writes. The tests run the routine with networking disabled and assert this.
- Every run with the same inputs gives the same totals, the same issue IDs and no duplicate cases (test T01).
- Outputs: `out/daily_<date>.md` (one phone screen), `out/weekly_<date>.md` (Sundays or `--weekly`), `out/decision_queue.md` + `.json`, `out/drafts/*.md` (all marked **DRAFT, UNSENT**). State: `state/store.json`, `state/checkpoint.json`, `state/action_log.jsonl`.

## Workflow specification

| Step | Trigger | Input | Checks | Output | Fallback | Stop condition | Owner | Proof of success |
|---|---|---|---|---|---|---|---|---|
| 1 Load | invocation | checkpoint, input manifest (SHA-256 per file) | new / changed / unchanged / missing files | `input_changes` in checkpoint | missing file → affected outputs say DATA UNAVAILABLE | — | operator | checkpoint written |
| 2 Ingest | step 1 | 5 CSVs | schema, dates, 3-letter currency, negatives, in-file duplicates, PII-looking columns | idempotent store; corrections keep the prior version and a delta | rejected rows → DATA_INVALID issue; PII file → whole file rejected | — | operator | stats `new/unchanged/corrected/rejected` |
| 3 Metrics | step 2 | store-total rows only | channel rows reconciled against the total (never added on top); currencies kept apart; refund basis | per market/currency metrics | unknown inputs → N/A, never 0 | — | — | metrics block in briefing |
| 4 Exceptions | step 3 | store, thresholds | spend vs limits, stock, quote age, cost change, margin, promises, label-only, safety, disputes | issues with priority, scope, evidence needed, owner decision | threshold missing/expired/unapproved → check not evaluated + THRESHOLD_UNRESOLVED | any P0 → **STOP FOR OWNER REVIEW** at top of briefing | owner | issue IDs stable across runs |
| 5 Group | step 4 | case issues | same kind + same supplier → one incident with count and anonymous IDs | incidents | — | — | — | T10 grouped 2 late cases into 1 incident |
| 6 Draft & report | step 5 | issues | — | drafts (unsent), briefing, weekly, queue, checkpoint, action log | — | — | owner sends nothing automatically | files exist; T07 shows no "shipped" claim without carrier scan |

## Data dictionary

All money is in the row's `currency`. Different currencies are never summed. Blank = UNKNOWN (not zero). The store-total row has `channel=ALL`, `level=total`. Channel rows have `level=channel`.

**`daily.csv`**, key `date, market, currency, channel`

| Field | Meaning | Unit |
|---|---|---|
| sessions, carts, checkout_starts, completed_checkouts | funnel counts from store analytics | count |
| valid_orders | orders not cancelled or flagged as test | count |
| new_customers | first-time buyers in the period | count |
| gross_sales | item revenue **before** discounts and refunds, unless `refund_basis=included_in_sales` | money |
| discounts, shipping_collected | discounts given; shipping charged to customers | money |
| taxes | tax collected for remittance. **Excluded** from revenue | money |
| refunds | refunds issued in the period | money |
| refund_basis | `separate` (subtract) or `included_in_sales` (already netted). Blank with refunds>0 leaves net revenue **UNKNOWN** and raises an issue | enum |
| chargebacks | disputed amounts lost, plus fees | money |
| variable_costs | actual supplier, shipping, fees and app costs for the period's orders | money |
| ad_spend | advertising expense reported by the ad platform for the date | money |
| fixed_expenses | fixed costs allocated to the date (e.g. plan ÷ days) | money |
| payouts | processor payouts **received** that day. This is cash, not sales | money |
| source_report | export identifier, for lineage | text |

**`suppliers.csv`**, key `sku, supplier_id, quote_date`: warehouse (country), stock_status (`in_stock`/`out_of_stock`/`unknown`), stock_evidence_date, landed_cost (item + packing + shipping + duty to the same destination), currency, promised_processing_days and promised_transit_days (**REPORTED** promises), quote_expiry.

**`catalog.csv`**, key `sku`: price, ship_charged, fee_rate, fee_fixed, other_var (V), expected_loss (E per order).

**`cases.csv`** (optional, anonymous), key `event_id`: case_id (stable, non-identifying), timestamp, status (`payment_reported, supplier_accepted, label_created, carrier_possession, in_transit, delivered, exception`), deadline (the promise shown to the customer), category (`safety_complaint, data_exposure, unauthorized_spend, legal_threat, chargeback, defect, damage, lost_parcel, refund_request, refund_nonstandard, address_flag, fraud_flag, delay`), supplier_id, evidence_flags (`;`-separated, e.g. `tracking_invalid`). **Never include** names, emails, phones, addresses, full tracking numbers, free-text messages or payment data. Files with such columns are rejected (test X14).

**`thresholds.csv`**: name, scope, value, currency, valid_from, valid_to, source, status. Only `status=approved` and in-date rows count. Recognised names: `max_ad_spend_cumulative`, `max_daily_ad_spend`, `max_test_loss`, `max_stock_age_days`, `max_cost_increase_pct`, `min_contribution_per_order`, `acceptance_sla_days`, `fx_rate_verified`.

## Metric definitions

| Metric | Numerator | Denominator | Window | Undefined when |
|---|---|---|---|---|
| Revenue before refunds (R basis) | gross − discounts + shipping collected | — | day/week | any input blank |
| Net revenue | R basis − refunds (if `separate`) | — | day/week | refund basis unknown and refunds>0 |
| Contribution before ads | net revenue − variable costs − chargebacks | — | | inputs blank |
| Contribution after ads | before ads − ad spend | — | | |
| Operating result | after ads − fixed expenses | — | | |
| CAC (blended) | ad spend | new customers | same window | new customers 0/blank → N/A, spend still shown |
| ROAS (blended, revenue before refunds) | R basis | ad spend | same window | spend 0 → N/A |
| Purchase conversion | completed checkouts | sessions | | sessions 0 |
| Add-to-cart rate | carts | sessions | | |
| Checkout abandonment | 1 − completed / checkout starts | | | starts 0 |
| AOV | gross − discounts | valid orders | | orders 0 |

Platform-attributed sales (Meta, Google) are **never summed** with each other or with store totals. Attribution is a separate column per platform and is reported only with its source.

## Acceptance tests (fictional data only), last run 2026-12-15

See `routine/tests/RESULTS.md` for the input, expectation and observed outcome of each test. Summary: **T01–T12 PASS. Extra tests X13 (correction history), X14 (PII rejection), X15 (no channel double count) and X16 (a label implies supplier acceptance) PASS.** No unresolved failures.

A fictional example of every output is in `routine/example_output/` (daily briefing, weekly review, decision queue, unsent drafts).

During review, T01 originally passed trivially because the base fixture had 0 open issues. It was strengthened to seed 3 real issues before importing twice. It still passes (3 → 3).

The example run surfaced a false alarm: an order with a supplier-created label was flagged "missing supplier acceptance". The rule now treats a label or any carrier scan as evidence of acceptance. Test X16 guards this.

## Report templates

- **Daily briefing**: urgent decisions first (max 5), then money in, money out, contribution, change vs. prior day, unresolved risk count and work completed. It states once whether owner action is needed. It always says the owner has **not** been notified externally.
- **Weekly review**: this week vs prior week per market and currency, a volume/price decomposition, ad-spend and cost changes, a causation caveat and the next three actions. Experiments, reliability and counterevidence are added by hand from file 07 until experiment data exists.

## Manual fallback (no Python)

Spreadsheet formulas per row:
- `R = price + ship_charged`
- `F = R*fee_rate + fee_fixed`
- `C = R - L - F - V - E`
- `CAC = IF(new_customers=0,"N/A",ad_spend/new_customers)`
- `ROAS = IF(ad_spend=0,"N/A",R_total/ad_spend)`
- `BreakEvenOrders = IF(C-CAC<=0,"no finite break-even",ROUNDUP(fixed/(C-CAC),0))`
