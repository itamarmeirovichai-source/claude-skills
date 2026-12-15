# 06 · Brand, private store prototype, copy, policies and quality checks

**No product has been selected by the owner**, and no candidate is ready. So the store is a **clearly labeled generic prototype with placeholders** (`prototype/index.html`). It does not present any candidate as a selected product. Sections marked *P10R direction* are optional drafts in case the owner later selects that HOLD candidate.

## 1. Customer definition (template, with the P10R direction as the worked example)

| Element | Template | *P10R direction (draft, unverified)* |
|---|---|---|
| Ideal customer | who, where, what they already tried | home-office worker or TV-stand owner who bought a cheap box that was too small |
| Moment of need | the trigger | new desk setup, moving, a video-call background, a pet or toddler near cords |
| Realistic benefit | what changes, with no exaggeration | the power strip and bricks are out of sight in a box big enough for them |
| Alternatives | including doing nothing | IKEA $7.99, Target $13.99, D-Line $17–23, a basket, nothing |
| Objections | from complaint evidence | "will my strip fit?", "is it flimsy?", "is it a fire risk?" |
| Value proposition (≤ 15 words) | — | "A cable box big enough for your actual power strip, built to stay shut." Claims need sample proof |

## 2. Three original names (for the P10R direction only)

Search scope: general web search for the exact name, 2026-12-15 (US results). **USPTO trademark search and domain availability were NOT checked.** A preliminary web search does not establish legal clearance.

| Name | Idea | Tradeoffs | Preliminary result |
|---|---|---|---|
| **Cordhaven** | a safe place for cords | clear meaning; "haven" is common in marks (e.g. HAVEN & WILLOW in the TM records seen) | no brand found with this exact name |
| **Hidewell** | hides things well | short and broad enough for other tidy products; less literal | no brand found. The nearest is "Hideaway Home Fragrances" (different goods) |
| **Plainstack** | calm, plain desk goods | flexible across products | **caution:** "Plainsity" has a 2023 US filing for furniture, which is similar in sound and goods area |

Recommendation if a name is needed: **Hidewell**, pending a USPTO search (classes 20/21) by the owner or counsel.

## 3. Style guide (applied in the prototype)

- **Colours (contrast measured in QA Q12):** ink #1F2933 on white 14.76:1 · muted #52606D 6.46:1 · brand teal #0F766E with white text 5.47:1 · placeholder #7C2D12 on #FEF3C7 8.42:1 · error #B91C1C 6.47:1. All pairs pass WCAG AA (≥4.5:1).
- **Type:** system UI stack, 16 px base, 1.5 line height. H1 26 px, H2 20 px. No web fonts, so no external requests.
- **Spacing:** 16 px base unit. Touch targets ≥ 44 px (QA Q10). Radius 10 px.
- **Voice:** plain, specific and calm. Lead with fit and limits. No urgency tricks, no "viral", no superlatives without proof.
- **Image direction:** real photos of the actual supplied item: a real strip inside, the lid closed, a hand for scale. No supplier stock photos unless the license is confirmed. AI-generated images may be used only as labeled mood references, never as product photos.

## 4. Asset ledger

| Asset | Creator | Source | License | Permitted use | Proof |
|---|---|---|---|---|---|
| Prototype HTML/CSS/JS | this workspace | original | owner's to use | any | `prototype/index.html` |
| Striped image placeholder | CSS gradient | original | — | prototype | inline CSS |
| Product photos | **none yet** | — | — | — | needed from samples (owner-shot) |
| Third-party images, fonts, icons | **none used** | — | — | — | QA Q13: 0 external requests |

## 5. Pages and copy in the prototype

Every page is built and reachable: home, product detail (variants, out-of-stock state, specs, limitations, instructions, total-cost line), cart, mock checkout, simulated confirmation, FAQ, shipping, returns, contact, privacy, terms, search.
- **Placeholders** are shown visibly in an amber dashed style: price logic, delivery window, return address, legal entity and jurisdiction.
- **Illustrative numbers** ($24 item, $4.95 shipping, free over $40) exist **only to test cart math** and are labeled as such on the page.
- **Merchant vs supplier:** the returns draft says "Our obligations to you don't depend on whether our supplier reimburses us."
- **Jurisdiction-specific text** (privacy rights, terms, governing law, delay-notice wording) is flagged **[LEGAL REVIEW]**.

### Claim ledger (customer-facing wording → evidence)

| Claim in prototype | Status | Evidence |
|---|---|---|
| "We will only show reviews from verified buyers of this store" | allowed (policy commitment) | FTC Reviews Rule, S06 |
| "If we can't ship by the date we gave you, we'll tell you and you can cancel for a full refund" | allowed (restates the legal duty) | S05 + FTC Business Guide |
| "We will only say 'shipped' after the carrier has scanned the parcel" | allowed | Business Guide definition of shipment |
| Delivery window "[X–Y BUSINESS DAYS]" | **withheld** until samples are observed | — |
| "No import fees are charged to you" | **withheld: [CONFIRM]** | depends on DDP terms (file 05) |
| Any material, fit, heat or "fireproof" claim | **withheld** | needs a sample and a test report |

**Consistency check.** The ad concepts (file 07), product page, FAQ and policies use the same placeholders and promises. Reviews, delivery and import-fee statements match across all four. No discount, deadline, stock count, testimonial or sales total appears anywhere.

## 6. Quality checks (Playwright + headless Chromium, fictional data)

Full table: `prototype/qa/RESULTS.md`. Screenshots: `prototype/qa/shot_{mobile,desktop}_{home,product}.png`.

| ID | Check | Result |
|---|---|---|
| Q01 | 9 internal links render | PASS |
| Q02 | Search: hit, no-hit, blank-error | PASS (after fixing a test timing bug) |
| Q03 | Out-of-stock variant disabled and labeled | PASS |
| Q04 | Quantity errors (0, 11, 1.5) | PASS |
| Q05 | Cart math 28.95 → 48.00 → 72.00 → 28.95 | PASS |
| Q06 | Checkout validation and focus to first invalid field | PASS |
| Q07 | Simulated confirmation, cart emptied | PASS |
| Q08 | Empty cart and checkout states | PASS |
| Q09 | No horizontal scroll at 320 and 390 px | PASS (**after fixing a real 64 px overflow**) |
| Q10 | Labels, single h1, lang, ≥44 px targets, skip link first | PASS (**after fixing a real bug: focus jumped past the skip link on load**) |
| Q11 | Keyboard-only variant choice and add to cart | PASS |
| Q12 | Colour contrast ≥ 4.5:1 | PASS |
| Q13 | 0 external requests, 0 storage, 0 JS errors | PASS |

**Not proven by this mock** (owner checklist): the real Shopify checkout, tax, shipping rates, inventory sync, payments, order emails, a screen-reader walkthrough (NVDA/VoiceOver), and live pixel or consent behaviour. **A mock checkout never proves a live checkout works.** V03's companion article also recommends real test orders on several devices and addresses before launch.
