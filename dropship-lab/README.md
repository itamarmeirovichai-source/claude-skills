# dropship-lab: private research, planning and QA workspace

Status (2026-12-15): **catalog dropshipping stopped** by the owner after 4 rounds (28 products screened + 39 mapped, 0 pass). Now: zero-cost **private-label** test, pick = matched wood desk set (file 15). Authorized spend: **$0**. Nothing in this folder is live, sent or published.

| File | Contents |
|---|---|
| [01_owner_brief.md](01_owner_brief.md) | Owner brief (Hebrew + English), decision request, decision register |
| [02_source_register.md](02_source_register.md) | Videos V01–V08, official sources S01–S09 and M01, coverage gaps |
| [03_product_scorecard.md](03_product_scorecard.md) | Scorecard, competitor evidence, shortlist, investment case |
| [04_unit_economics.md](04_unit_economics.md) | Editable economics, sensitivity, downside, cash timing |
| [05_suppliers_inquiries_samples.md](05_suppliers_inquiries_samples.md) | Supplier comparison, unsent inquiries, sample checklist |
| [06_brand_prototype_copy_qa.md](06_brand_prototype_copy_qa.md) | Names, style guide, asset ledger, copy, claim ledger, QA |
| [07_creative_testing_budget.md](07_creative_testing_budget.md) | Message matrix, scripts, calendar, experiment cards, budget limits, measurement |
| [08_integrations_and_owner_decisions.md](08_integrations_and_owner_decisions.md) | Capability audit, integrations, costs, data exposure, owner-only list |
| [09_fulfillment_service.md](09_fulfillment_service.md) | Order states, exception rules, FTC delay handling, reply drafts |
| [10_reporting_routine.md](10_reporting_routine.md) | Routine spec, data dictionary, metrics, tests, templates |
| [11_action_log_checkpoint.md](11_action_log_checkpoint.md) | Action log, restart steps, recovery block (+ `checkpoint.json`) |
| [12_run2_screen.md](12_run2_screen.md) | Run 2: buy-box grid, 8 higher-price products, P10R re-check, US-warehouse platforms, D8 |
| [13_run3_screen.md](13_run3_screen.md) | Run 3: 9 specialist/hobby products with a Step 0 anchor and buy-box gate, D9 |
| [14_run4_absence_map.md](14_run4_absence_map.md) | Run 4 phase 1: absence-first map of 39 specialist items |
| [15_private_label.md](15_private_label.md) | Private-label test: 3 candidates, margins, pick (matched wood desk set), go/no-go gate |

Code and data:
- `routine/`: `econ.py`, `dsops.py`, tests, and `example_output/` (fictional)
- `model/`: inputs CSV, scorecard, sensitivity, buy-box grid (`target_grid.py`)
- `prototype/`: the generic store and its QA
- `evidence/`: research notes with URLs and labels

Run everything:

```bash
cd routine && python3 econ.py selftest && python3 -m unittest discover -s tests && cd ..
python3 model/scorecard.py && python3 model/sensitivity.py && python3 model/target_grid.py
node prototype/qa/test_prototype.js   # needs Playwright + Chromium
```
