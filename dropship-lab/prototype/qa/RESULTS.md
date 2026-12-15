# Prototype QA results (fictional data)

Run: 2026-12-15T02:30:53.488Z · Chromium via Playwright · file index.html

| ID | Check | Expected | Observed | Result |
|---|---|---|---|---|
| Q01 | Navigation & links | All internal links render a page with an h1 | 9 links, broken: none | PASS |
| Q02 | Search | 'refund' finds pages; 'zzzz' shows no-results; blank shows error | hits=3, noresults=1, blankError=1 | PASS |
| Q03 | Out-of-stock state | Variant C disabled and labelled out of stock | disabled=true, label='[VARIANT C] — out of stock' | PASS |
| Q04 | Quantity error states | 0, 11 and 1.5 rejected with a message; cart stays 0 | 'Enter a whole number from 1 to 10.' / 'Enter a whole number from 1 to 10.' / 'Enter a whole number from 1 to 10.' / cart=0 | PASS |
| Q05 | Cart math (illustrative $24 item, $4.95 ship, free ≥ $40) | 28.95 → 48.00 → 72.00 → 28.95 | $24.00 $4.95 $28.95 / $48.00 $0.00 $48.00 / $72.00 $0.00 $72.00 / $24.00 $4.95 $28.95 | PASS |
| Q06 | Checkout validation | Empty submit → 4 errors, focus on first invalid; bad values still rejected | 'Please fix 4 fields.', focus=email; then 'Please fix 4 fields.' | PASS |
| Q07 | Simulated order confirmation | Mock ref, total $28.95, cart emptied, labelled simulated | ref=MOCK-852751, total=$28.95, cart=0, label=1 | PASS |
| Q08 | Empty states | Empty cart and empty checkout messages | cart=1, checkout=1 | PASS |
| Q09 | Small screens | No horizontal scroll at 320/390 px | none | PASS |
| Q10 | Accessibility basics | All inputs labelled; one h1; lang=en; targets ≥44px; first Tab = skip link → main | unlabeled=[], h1=1, lang=en, small=[], firstTab='Skip to content', afterSkip=main | PASS |
| Q11 | Keyboard use | Arrow key selects variant B; Enter adds to cart | chosen=v2, cart=1 | PASS |
| Q12 | Colour contrast | Every pair ≥ 4.5:1 | {"inkOnWhite":14.76,"mutedOnWhite":6.46,"whiteOnBrand":5.47,"warnInkOnWarn":8.42,"errOnWhite":6.47,"mutedOnSoft":6.02} | PASS |
| Q13 | Privacy / network | 0 external requests, 0 storage, 0 JS errors | requests=0, storage=0, errors=0 | PASS |

Not covered (owner checklist): real Shopify checkout, tax, shipping rates, inventory sync, payments, emails, screen-reader walkthrough with NVDA/VoiceOver.
