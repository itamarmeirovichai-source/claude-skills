# 09 · Fulfillment review, exception queue and customer-service drafts

All actions below go to the **owner queue**. No message is sent, no refund is issued and no order is changed by this workspace. Customer replies are **drafts with placeholders**. Fill them only with confirmed facts. Legally sensitive wording needs human review.

## 1. Order states: what each one proves

| State | Evidence that establishes it | What it does NOT prove |
|---|---|---|
| Payment reported | Processor/order record | That funds have settled or been paid out |
| Supplier acceptance | Supplier order confirmation | That stock was physically picked |
| Label created | Label/tracking number issued | **Not shipped.** The carrier does not have the parcel |
| Carrier possession | First carrier acceptance scan | That it will arrive on time |
| In transit | Carrier movement scans | Delivery |
| Delivered | Carrier delivery scan (and/or customer confirmation) | That the item is correct or undamaged |
| Exception | Carrier exception code | Its cause |

Under the FTC Mail, Internet or Telephone Order Rule, "shipment" means the goods are physically placed in the possession of the carrier (FTC Business Guide, OBSERVED, source S05-supp). **Delivery is never inferred from elapsed time.**

## 2. Flags and the evidence needed to resolve them

Priority: **P0** safety complaint, exposed customer data, possible unauthorized spend, spend at or over a limit. **P1** time-sensitive customer obligation (missed promise, missing supplier acceptance), legal threat, disputed payment, defect or damage, lost parcel, unavailable SKU, cost increase, non-standard refund. **P2** stale quote or stock, label-only, invalid tracking, data gaps. **P3** informational.

| Flag | Detection (implemented in `dsops.py`) | Evidence to resolve | Owner decision |
|---|---|---|---|
| Unavailable inventory | supplier `stock_status=out_of_stock` | fresh stock confirmation or backup quote | pause SKU or switch supplier |
| Stale stock evidence | evidence older than `max_stock_age_days` | current confirmation | request refresh |
| Stale quote | `quote_expiry` passed | new written quote | requote |
| Supplier cost change | landed cost up by more than `max_cost_increase_pct` (or any increase if unset) | written quote | reprice, absorb or pause |
| Missing acceptance | paid, no acceptance after `acceptance_sla_days` | supplier confirmation | chase, or cancel and refund |
| Limit missing, expired or exceeded | thresholds file | owner-approved limit | approve or stop (owner acts in the ad account) |
| Address or fraud flag | **only** from an authorized source's flag (processor, Shopify fraud analysis) | that source's reason | verify or hold. **Never infer fraud from demographics** |
| Invalid tracking | `tracking_invalid` evidence flag | corrected tracking | chase supplier |
| Delayed or likely missed promise | promise date passed, no delivery evidence | carrier scans and the promise shown at checkout | FTC delay notice and options (below) |
| Lost parcel, defect, damage | case category | carrier history, photos | reship or refund. Supplier claim |
| Chargeback | case category | order, fulfillment and tracking evidence | respond or accept |
| Unusual refund request | `refund_nonstandard` | request details | owner decision |

Grouping: one supplier delay that hits many orders creates **one incident** with a count and the anonymous case IDs (tested in T10).

## 3. Delay handling (US). Check the actual promise first

1. Find the **exact promise shown** at checkout or in the ad for that order. With no promise, the rule's default is 30 days (S05, OBSERVED).
2. If you can't ship by the promise, send a delay notice **before the promised date passes**. It must give a revised date (or say that none is known) and explain the right to cancel for a full, prompt refund, with a free way to cancel (FTC Business Guide, OBSERVED).
3. Silence counts as consent only for a definite delay of 30 days or less. Longer, indefinite or repeat delays need explicit consent, otherwise refund promptly (S05, OBSERVED).
4. Refund timing: 7 working days for cash-like payment, or one billing cycle for credit where the seller is the creditor (Business Guide, OBSERVED). How this maps to card refunds through Shopify Payments needs **professional confirmation**.
5. The seller is liable for its drop shipper's violations (Business Guide, OBSERVED). Supplier reimbursement is a **separate** matter from what the merchant owes the customer.

## 4. Customer-reply drafts (English, DRAFT, UNSENT)

Each one acknowledges the issue, says what is known, gives the next available option and names the owner decision. Bracketed text is a placeholder. Never state that a refund, shipment or investigation happened without evidence.

**Order status**
> Hi [NAME], thanks for checking in on order [ORDER REF]. Current status: [STATUS FROM TABLE ABOVE, e.g. "label created, not yet scanned by the carrier"]. The latest confirmed update is [DATE]. We'll email you when [NEXT EVENT]. [STORE NAME] support

**Missing tracking**
> Hi [NAME], we don't have a carrier scan for order [ORDER REF] yet. We've asked our fulfillment partner for one and expect an answer by [DATE THE OWNER COMMITS TO]. We won't call the order shipped until the carrier confirms it has the parcel.

**Delay** (see section 3, which needs human review before sending)
> Hi [NAME], order [ORDER REF] will not ship by [PROMISED DATE]. Our revised shipping date is [DATE, OR "we don't yet have a revised date"]. You can keep the order, or cancel for a full refund of [AMOUNT] by replying "cancel" [OR FREE LINK]. [IF DELAY ≤30 DAYS AND DEFINITE: "If we don't hear from you, we'll treat that as agreement to the new date."] [OWNER/LEGAL REVIEW]

**Cancellation**
> Hi [NAME], we've received your request to cancel order [ORDER REF]. [IF NOT YET SHIPPED AND OWNER APPROVES: "Your order is cancelled. A refund of [AMOUNT] will be issued to your original payment method; we'll confirm when it has been processed."] [IF ALREADY WITH CARRIER: describe return option per policy]

**Return**
> Hi [NAME], you can return [ITEM] within [RETURN WINDOW] of delivery. Please reply with the reason and photos if it's damaged. The return address is [RETURN ADDRESS, OWNER CONFIRMS]. [WHO PAYS RETURN SHIPPING PER POLICY].

**Damage**
> Hi [NAME], sorry your item arrived damaged. Could you send a photo of the item and the box? Once we have it we can offer [REPLACEMENT / REFUND, OWNER DECISION].

**Lost parcel**
> Hi [NAME], the last carrier update for order [ORDER REF] was [LAST SCAN, DATE]. Options: [A: we send a replacement] or [B: refund AMOUNT], [OWNER DECISION]. We'll confirm when it is done.

**Refund status**
> Hi [NAME], [IF ISSUED, WITH PROCESSOR RECORD: "a refund of [AMOUNT] was issued on [DATE]; banks usually take [X] business days to show it"] / [IF NOT: "your refund has not been issued yet; the next step is [STEP] by [DATE]"].

**Use instructions**
> Hi [NAME], here's how to [TASK] with [PRODUCT]: [STEPS FROM VERIFIED PRODUCT INSTRUCTIONS ONLY]. If it still doesn't fit or work, reply with a photo and we'll help.

**Unknown information**
> Hi [NAME], good question. We don't have confirmed information about [TOPIC] yet. We've asked [SOURCE] and will reply by [DATE] rather than guess.

**Safety complaint** (P0. A human handles it; the draft is only a holding note)
> Hi [NAME], thank you for telling us. Please stop using the item. We are reviewing this now and will contact you by [DATE]. [ANY REMEDY: OWNER/LEGAL REVIEW]

## 5. Merchant vs supplier responsibility

| Event | What the merchant owes the customer (S04, S09 4.2) | What the supplier may owe the merchant (only if written terms say so) |
|---|---|---|
| Late shipment | FTC delay notice, cancel or refund rights | delay credit, per terms (UNKNOWN) |
| Lost parcel | reship or refund per store policy | reimbursement after carrier claim, per terms (UNKNOWN) |
| Defect | remedy per policy and law | replacement or credit, per terms (UNKNOWN) |
| Recall | removal and remedy (S04) | per contract |

The supplier terms are **UNVERIFIED** for every candidate (see file 05). The merchant must budget for these outcomes without counting on reimbursement.

## 6. Current exception queue

**Empty. No store, no orders, no data.** The routine reports DATA UNAVAILABLE rather than "no issues". Nothing has been notified externally.
