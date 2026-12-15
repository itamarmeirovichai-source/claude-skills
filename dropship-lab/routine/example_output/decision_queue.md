> FICTIONAL EXAMPLE generated from test fixtures — not business data.

# Decision queue as of 2026-03-02

All actions are drafts for the owner. Nothing here was sent, paused, refunded or changed.

- **P0 SAFETY_COMPLAINT** (new) — Safety complaint. 1 case(s), supplier SUP1. [1: C005] → _Stop selling pending review; decide customer remedy; consider CPSC report_
  - scope `cases:SAFETY_COMPLAINT:SUP1` · evidence needed: Photos/description of the hazard; product batch · id `df369c4008`
- **P1 LIKELY_MISSED_PROMISE** (new) — Promised ship/delivery date passed without delivery evidence. 2 case(s), supplier SUP2. [2: C003, C004] → _Send delay notice with consent/cancel option per FTC rule (human review)_
  - scope `cases:LIKELY_MISSED_PROMISE:SUP2` · evidence needed: Carrier scans; the promise shown at checkout · id `8c1680541e`
- **P2 LABEL_ONLY_NOT_SHIPPED** (new) — Label created but no carrier possession scan. Do NOT tell the customer it shipped.. 1 case(s), supplier SUP2. [1: C004] → _Chase supplier if no scan within agreed time_
  - scope `cases:LABEL_ONLY_NOT_SHIPPED:SUP2` · evidence needed: First carrier acceptance scan · id `45235ff8c5`
