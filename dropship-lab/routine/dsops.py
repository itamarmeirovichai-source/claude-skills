"""dsops - private, offline reporting routine for a small dropshipping test.

Standard library only. No network, no logins, no external writes, no customer PII.
It reads de-identified CSV inputs, validates them, keeps an idempotent local store,
computes metrics, detects exceptions, drafts (unsent) actions, and writes a daily
summary, a weekly report, a decision queue, an action log and a restart checkpoint.

    python3 dsops.py run --inputs DIR --state DIR --out DIR --as-of YYYY-MM-DD [--weekly]

Missing inputs produce DATA UNAVAILABLE, never zero activity. Undefined ratios are N/A.
Different currencies are never summed. Thresholds that are missing, unapproved or
expired are reported as unresolved and the dependent check is not evaluated.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import sys
from collections import defaultdict
from dataclasses import dataclass, field, asdict

VERSION = "0.1.0"

# ------------------------------------------------------------------ schema
DAILY_KEY = ("date", "market", "currency", "channel")
DAILY_NUM = ("sessions", "carts", "checkout_starts", "completed_checkouts", "valid_orders",
             "new_customers", "gross_sales", "discounts", "shipping_collected", "taxes", "refunds",
             "chargebacks", "variable_costs", "ad_spend", "fixed_expenses", "payouts")
DAILY_COLS = DAILY_KEY + ("level",) + DAILY_NUM + ("refund_basis", "source_report")
SUPPLIER_COLS = ("sku", "supplier_id", "quote_date", "warehouse", "stock_status", "stock_evidence_date",
                 "landed_cost", "currency", "promised_processing_days", "promised_transit_days",
                 "quote_expiry")
CATALOG_COLS = ("sku", "currency", "price", "ship_charged", "fee_rate", "fee_fixed", "other_var",
                "expected_loss")
CASE_COLS = ("case_id", "event_id", "timestamp", "status", "deadline", "category", "supplier_id",
             "evidence_flags")
THRESHOLD_COLS = ("name", "scope", "value", "currency", "valid_from", "valid_to", "source", "status")

INPUT_FILES = {"daily.csv": DAILY_COLS, "suppliers.csv": SUPPLIER_COLS, "catalog.csv": CATALOG_COLS,
               "cases.csv": CASE_COLS, "thresholds.csv": THRESHOLD_COLS}

SHIPMENT_STATES = ("payment_reported", "supplier_accepted", "label_created", "carrier_possession",
                   "in_transit", "delivered", "exception")
SHIPPED_EVIDENCE = {"carrier_possession", "in_transit", "delivered"}
PII_HINTS = ("name", "email", "phone", "address", "tracking_number", "card", "message")

PRIORITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}


# ------------------------------------------------------------------ helpers
def d(s):
    return dt.date.fromisoformat(s.strip()[:10])


def num(v):
    v = (v or "").strip()
    if v == "" or v.upper() in ("UNKNOWN", "NA", "N/A"):
        return None
    return float(v)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def stable_id(*parts):
    return hashlib.sha1("|".join(str(p) for p in parts).encode()).hexdigest()[:10]


def fmt_money(v, cur=""):
    return "N/A" if v is None else f"{v:,.2f} {cur}".strip()


def fmt_n(v):
    if v is None:
        return "N/A"
    return f"{int(v)}" if float(v).is_integer() else f"{v:g}"


def fmt_pct(v):
    return "N/A" if v is None else f"{v * 100:.1f}%"


def ratio(n, dnm):
    if n is None or dnm in (None, 0):
        return None
    return n / dnm


@dataclass
class Issue:
    kind: str
    priority: str              # P0 urgent .. P3 info
    scope: str                 # smallest affected scope
    reason: str
    evidence_needed: str
    owner_decision: str
    affected: list = field(default_factory=list)
    id: str = ""

    def __post_init__(self):
        if not self.id:
            self.id = stable_id(self.kind, self.scope)


# ------------------------------------------------------------------ input loading
def read_csv(path, cols):
    """Returns (rows, problems). Rejects files with PII-looking columns."""
    problems = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(r for r in fh if not r.lstrip().startswith("#"))
        header = [h.strip() for h in (reader.fieldnames or [])]
        bad = [h for h in header if h not in cols and any(p in h.lower() for p in PII_HINTS)]
        if bad:
            return [], [f"rejected: columns look like personal data: {bad}"]
        missing = [c for c in cols if c not in header and c not in ("evidence_flags", "refund_basis",
                                                                     "source_report", "level")]
        if missing:
            problems.append(f"missing columns {missing}")
        rows = [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in reader]
    return rows, problems


def manifest_for(inputs_dir):
    m = {}
    for name in INPUT_FILES:
        p = os.path.join(inputs_dir, name)
        m[name] = sha(p) if os.path.exists(p) else None
    return m


# ------------------------------------------------------------------ store
def load_json(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return default


def save_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=2, sort_keys=True)
    os.replace(tmp, path)


def empty_store():
    return {"daily": {}, "suppliers": {}, "catalog": {}, "cases": {}, "thresholds": {},
            "corrections": []}


def ingest_daily(store, rows, issues, run_id):
    seen_in_file = {}
    stats = {"new": 0, "unchanged": 0, "corrected": 0, "rejected": 0, "dup_in_file": 0}
    for r in rows:
        try:
            d(r["date"])
            if len(r["currency"]) != 3:
                raise ValueError("currency must be a 3-letter code")
            rec = {k: r.get(k, "") for k in DAILY_KEY}
            rec["level"] = r.get("level") or ("total" if r["channel"].upper() == "ALL" else "channel")
            for k in DAILY_NUM:
                v = num(r.get(k))
                if v is not None and v < 0:
                    raise ValueError(f"negative {k}")
                rec[k] = v
            rec["refund_basis"] = (r.get("refund_basis") or "").lower()
            rec["source_report"] = r.get("source_report", "")
        except (KeyError, ValueError) as e:
            stats["rejected"] += 1
            issues.append(Issue("DATA_INVALID", "P2", f"daily:{r.get('date')}:{r.get('channel')}",
                                f"Row rejected: {e}", "Corrected source export",
                                "None until data is fixed"))
            continue
        key = "|".join(rec[k] for k in DAILY_KEY)
        if key in seen_in_file:
            if seen_in_file[key] == rec:
                stats["dup_in_file"] += 1
                continue
            issues.append(Issue("DUPLICATE_CONFLICT", "P2", f"daily:{key}",
                                "Two different rows for the same date/market/currency/channel in one "
                                "import; this scope is excluded from metrics.",
                                "The authoritative export for this day", "Pick the correct export"))
            store["daily"].pop(key, None)
            seen_in_file[key] = rec
            store.setdefault("_conflicted", []).append(key)
            continue
        seen_in_file[key] = rec
        prior = store["daily"].get(key)
        if prior is None:
            stats["new"] += 1
        elif prior == rec:
            stats["unchanged"] += 1
        else:
            delta = {k: (prior.get(k), rec.get(k)) for k in rec if prior.get(k) != rec.get(k)}
            store["corrections"].append({"key": key, "run_id": run_id, "prior": prior, "delta": delta})
            stats["corrected"] += 1
        store["daily"][key] = rec
    return stats


def ingest_simple(store_part, rows, keyfn, cols_num=()):
    stats = {"new": 0, "unchanged": 0, "changed": 0}
    for r in rows:
        rec = dict(r)
        for k in cols_num:
            rec[k] = num(r.get(k))
        key = keyfn(r)
        prior = store_part.get(key)
        stats["new" if prior is None else ("unchanged" if prior == rec else "changed")] += 1
        store_part[key] = rec
    return stats


# ------------------------------------------------------------------ thresholds
def threshold(store, name, as_of, currency=None):
    """Returns (value, status) where status is 'ok' or an unresolved reason."""
    cands = [t for t in store["thresholds"].values() if t["name"] == name and
             (currency is None or not t.get("currency") or t["currency"] == currency)]
    if not cands:
        return None, "missing"
    approved = [t for t in cands if t.get("status", "").lower() == "approved"]
    if not approved:
        return None, "not approved by owner"
    live = [t for t in approved if (not t.get("valid_from") or d(t["valid_from"]) <= as_of)
            and (not t.get("valid_to") or d(t["valid_to"]) >= as_of)]
    if not live:
        return None, "expired or not yet valid"
    vals = {num(t["value"]) for t in live}
    if len(vals) > 1:
        return None, "conflicting approved values"
    return vals.pop(), "ok"


# ------------------------------------------------------------------ metrics
def day_metrics(rec):
    """Metrics for one total-level row. Returns dict; None means unknown/undefined."""
    g = rec
    rev_before_refunds = None
    if None not in (g["gross_sales"], g["discounts"], g["shipping_collected"]):
        rev_before_refunds = g["gross_sales"] - g["discounts"] + g["shipping_collected"]
    basis = g.get("refund_basis")
    refunds = g["refunds"] or 0.0
    if rev_before_refunds is None:
        net = None
    elif basis == "separate":
        net = rev_before_refunds - refunds
    elif basis == "included_in_sales":
        net = rev_before_refunds          # refund already netted: count exactly once
    elif refunds == 0 and g["refunds"] is not None:
        net = rev_before_refunds
    else:
        net = None                        # basis unknown with refunds present -> unresolved
    cb = g["chargebacks"] or 0.0
    before_ads = None if net is None or g["variable_costs"] is None else net - g["variable_costs"] - cb
    after_ads = None if before_ads is None or g["ad_spend"] is None else before_ads - g["ad_spend"]
    op = None if after_ads is None or g["fixed_expenses"] is None else after_ads - g["fixed_expenses"]
    return {
        "revenue_before_refunds": rev_before_refunds,
        "net_revenue": net,
        "contribution_before_ads": before_ads,
        "contribution_after_ads": after_ads,
        "operating_result": op,
        "cac": ratio(g["ad_spend"], g["new_customers"]),
        "roas": ratio(rev_before_refunds, g["ad_spend"]),
        "conversion": ratio(g["completed_checkouts"], g["sessions"]),
        "add_to_cart_rate": ratio(g["carts"], g["sessions"]),
        "checkout_abandonment": (None if ratio(g["completed_checkouts"], g["checkout_starts"]) is None
                                 else 1 - ratio(g["completed_checkouts"], g["checkout_starts"])),
        "aov": ratio(None if g["gross_sales"] is None or g["discounts"] is None
                     else g["gross_sales"] - g["discounts"], g["valid_orders"]),
    }


def sum_field(rows, k):
    vals = [r[k] for r in rows]
    return None if any(v is None for v in vals) or not vals else sum(vals)


def aggregate(rows):
    """Aggregate total-level rows of ONE currency into a pseudo-row (None if any part unknown)."""
    agg = {k: sum_field(rows, k) for k in DAILY_NUM}
    bases = {r.get("refund_basis") for r in rows}
    agg["refund_basis"] = bases.pop() if len(bases) == 1 else "mixed"
    if agg["refund_basis"] == "mixed":
        net = 0.0
        for r in rows:
            m = day_metrics(r)["net_revenue"]
            if m is None:
                net = None
                break
            net += m
        agg["_net_override"] = net
    return agg


def window_metrics(store, start, end):
    """Per (market, currency) metrics over [start, end] using total-level rows only."""
    groups = defaultdict(list)
    for r in store["daily"].values():
        if r["level"] == "total" and start <= d(r["date"]) <= end:
            groups[(r["market"], r["currency"])].append(r)
    out = {}
    for k, rows in groups.items():
        agg = aggregate(rows)
        m = day_metrics(agg)
        if "_net_override" in agg:
            m["net_revenue"] = agg["_net_override"]
        out[k] = {"rows": agg, "metrics": m, "days": sorted({r["date"] for r in rows})}
    return out


# ------------------------------------------------------------------ checks
def check_daily(store, as_of, issues):
    conflicted = set(store.pop("_conflicted", []))
    by_day = defaultdict(list)
    for key, r in store["daily"].items():
        if key in conflicted:
            continue
        by_day[(r["date"], r["market"], r["currency"])].append(r)
    for (day, market, cur), rows in by_day.items():
        totals = [r for r in rows if r["level"] == "total"]
        chans = [r for r in rows if r["level"] != "total"]
        if totals and chans:
            for k in ("sessions", "gross_sales", "ad_spend", "valid_orders"):
                t, c = totals[0][k], sum_field(chans, k)
                if t is not None and c is not None and abs(t - c) > 0.005:
                    issues.append(Issue("RECONCILE_MISMATCH", "P2", f"daily:{day}:{market}:{cur}:{k}",
                                        f"Channel rows sum to {c:,.2f} but store total is {t:,.2f} for {k}. "
                                        "Store total used; channel rows not added on top.",
                                        "Channel-level export for the day", "None unless gap persists"))
        for t in totals:
            if (t["refunds"] or 0) > 0 and t["refund_basis"] not in ("separate", "included_in_sales"):
                issues.append(Issue("REFUND_BASIS_UNKNOWN", "P2", f"daily:{day}:{market}:{cur}",
                                    "Refunds present but report does not say whether they are already "
                                    "netted in sales; net revenue left UNKNOWN to avoid double counting.",
                                    "Report definition of 'sales' (gross vs net of refunds)",
                                    "Confirm report basis"))
            if (t["ad_spend"] or 0) > 0 and t["new_customers"] in (None, 0):
                issues.append(Issue("CAC_UNDEFINED", "P3", f"daily:{day}:{market}:{cur}",
                                    f"Ad spend {fmt_money(t['ad_spend'], cur)} with zero/unknown new "
                                    "customers: CAC is N/A (spend still counted).",
                                    "New-customer count", "None"))
    currencies = {r["currency"] for r in store["daily"].values()}
    if len(currencies) > 1:
        fx, st = threshold(store, "fx_rate_verified", as_of)
        issues.append(Issue("MIXED_CURRENCY", "P3", "daily:currencies",
                            f"Data in {sorted(currencies)}; kept separate (no verified exchange rate: {st}).",
                            "Verified exchange rate with date and source, if a combined view is wanted",
                            "None"))
    # coverage of as_of
    if not any(r["level"] == "total" and r["date"] == as_of.isoformat() for r in store["daily"].values()):
        issues.append(Issue("DATA_UNAVAILABLE", "P2", f"daily:{as_of.isoformat()}",
                            f"No store-total report for {as_of.isoformat()}. Activity is UNKNOWN, not zero.",
                            "Daily store export for that date", "Provide export or confirm store closed"))


def check_spend(store, as_of, issues):
    by_cur_total = defaultdict(float)
    by_cur_day = defaultdict(float)
    for r in store["daily"].values():
        if r["level"] == "total" and r["ad_spend"]:
            if d(r["date"]) <= as_of:
                by_cur_total[r["currency"]] += r["ad_spend"]
            if r["date"] == as_of.isoformat():
                by_cur_day[r["currency"]] += r["ad_spend"]
    for cur, spent in by_cur_total.items():
        lim, st = threshold(store, "max_ad_spend_cumulative", as_of, cur)
        if st != "ok":
            issues.append(Issue("STOP_FOR_OWNER_REVIEW", "P0", f"spend:cumulative:{cur}",
                                f"Reported ad spend {fmt_money(spent, cur)} but the cumulative ad limit is "
                                f"unresolved ({st}). Authorized spend without an approved limit is 0.",
                                "Owner-approved cumulative ad limit, or confirmation spend is not ours",
                                "Approve a limit or stop spend (owner action in ad account)"))
        elif spent >= lim:
            issues.append(Issue("STOP_FOR_OWNER_REVIEW", "P0", f"spend:cumulative:{cur}",
                                f"Cumulative ad spend {fmt_money(spent, cur)} reached the approved limit "
                                f"{fmt_money(lim, cur)}.", "Ad account billing summary",
                                "Stop or re-approve (this routine cannot pause campaigns)"))
    for cur, spent in by_cur_day.items():
        lim, st = threshold(store, "max_daily_ad_spend", as_of, cur)
        if st == "ok" and spent > lim:
            issues.append(Issue("STOP_FOR_OWNER_REVIEW", "P0", f"spend:daily:{as_of}:{cur}",
                                f"Daily ad spend {fmt_money(spent, cur)} exceeds approved "
                                f"{fmt_money(lim, cur)}.", "Ad account daily spend",
                                "Stop or re-approve"))
    # report unresolved thresholds that matter even without spend
    for name in ("max_ad_spend_cumulative", "max_test_loss", "max_stock_age_days",
                 "max_cost_increase_pct", "min_contribution_per_order"):
        v, st = threshold(store, name, as_of)
        if st != "ok":
            issues.append(Issue("THRESHOLD_UNRESOLVED", "P3", f"threshold:{name}",
                                f"Threshold '{name}' is {st}; dependent checks are not evaluated.",
                                "Owner decision with scope, currency, dates and source", f"Set {name}"))


def latest_snapshots(store):
    by = defaultdict(list)
    for s in store["suppliers"].values():
        by[(s["sku"], s["supplier_id"])].append(s)
    return {k: sorted(v, key=lambda s: s["quote_date"]) for k, v in by.items()}


def sku_contribution(store, sku, landed):
    c = store["catalog"].get(sku)
    if not c or landed is None:
        return None
    vals = [c.get(k) for k in ("price", "ship_charged", "fee_rate", "fee_fixed", "other_var", "expected_loss")]
    if any(v is None for v in vals):
        return None
    price, ship, rate, fixed, other, eloss = vals
    R = price + ship
    return R - landed - (R * rate + fixed) - other - eloss


def check_suppliers(store, as_of, issues):
    max_age, st_age = threshold(store, "max_stock_age_days", as_of)
    max_inc, st_inc = threshold(store, "max_cost_increase_pct", as_of)
    min_c, st_minc = threshold(store, "min_contribution_per_order", as_of)
    for (sku, sup), snaps in latest_snapshots(store).items():
        cur = snaps[-1]
        scope = f"sku:{sku}:{sup}"
        if cur.get("stock_status", "").lower() in ("out_of_stock", "unavailable"):
            issues.append(Issue("SKU_UNAVAILABLE", "P1", scope + ":stock",
                                f"Supplier reports {sku} unavailable (snapshot {cur['quote_date']}).",
                                "Fresh stock confirmation or backup supplier quote",
                                "Pause selling this SKU or switch supplier"))
        if cur.get("stock_evidence_date") and st_age == "ok":
            age = (as_of - d(cur["stock_evidence_date"])).days
            if age > max_age:
                issues.append(Issue("STALE_INVENTORY", "P2", scope + ":stale",
                                    f"Stock evidence for {sku} is {age} days old (limit {max_age:g}).",
                                    "Current stock confirmation", "Request refresh"))
        if cur.get("quote_expiry") and d(cur["quote_expiry"]) < as_of:
            issues.append(Issue("STALE_QUOTE", "P2", scope + ":quote",
                                f"Quote for {sku} expired {cur['quote_expiry']}.",
                                "New written quote", "Request requote before further orders"))
        if len(snaps) >= 2 and snaps[-2]["landed_cost"] is not None and cur["landed_cost"] is not None:
            prev, now = snaps[-2]["landed_cost"], cur["landed_cost"]
            if now > prev:
                pct = (now - prev) / prev * 100 if prev else None
                over = st_inc != "ok" or pct is None or pct > max_inc
                if over:
                    issues.append(Issue("COST_INCREASE", "P1", scope + ":cost",
                                        f"Landed cost for {sku} rose {prev:.2f} -> {now:.2f} "
                                        f"({'N/A' if pct is None else f'{pct:.1f}%'})"
                                        + ("" if st_inc == "ok" else " (no approved tolerance)") + ".",
                                        "Written quote confirming new cost", "Reprice, absorb or pause"))
        if cur["landed_cost"] is None:
            issues.append(Issue("MARGIN_UNKNOWN_HOLD", "P1", scope + ":margin",
                                f"No supplier landed cost for {sku}: contribution UNKNOWN; SKU on HOLD.",
                                "Written landed-cost quote to the same destination", "Keep on hold"))
        else:
            c = sku_contribution(store, sku, cur["landed_cost"])
            if c is None:
                issues.append(Issue("MARGIN_UNKNOWN_HOLD", "P1", scope + ":margin",
                                    f"Catalog price/fee inputs incomplete for {sku}: contribution UNKNOWN; HOLD.",
                                    "Complete catalog row", "Keep on hold"))
            elif st_minc == "ok" and c < min_c:
                issues.append(Issue("MARGIN_BELOW_TARGET", "P1", scope + ":margin",
                                    f"Per-order contribution for {sku} is {c:.2f}, below target {min_c:.2f}.",
                                    "Cost and price confirmation", "Reprice, renegotiate or stop"))


def case_timeline(store):
    by = defaultdict(list)
    for e in store["cases"].values():
        by[e["case_id"]].append(e)
    return {k: sorted(v, key=lambda e: e["timestamp"]) for k, v in by.items()}


CATEGORY_RULES = {
    "safety_complaint": ("P0", "Safety complaint", "Photos/description of the hazard; product batch",
                         "Stop selling pending review; decide customer remedy; consider CPSC report"),
    "data_exposure": ("P0", "Possible customer data exposure", "What data, where, since when",
                      "Contain and decide on notifications (legal advice)"),
    "unauthorized_spend": ("P0", "Possible unauthorized spending", "Billing record",
                           "Freeze payment method / contact provider"),
    "legal_threat": ("P1", "Legal threat received", "The message (kept outside this system)",
                     "Escalate to counsel; no automated reply"),
    "chargeback": ("P1", "Payment dispute", "Order and fulfillment evidence", "Respond or accept"),
    "defect": ("P1", "Defect reported", "Photos; supplier batch", "Replace, refund, or claim from supplier"),
    "lost_parcel": ("P1", "Parcel reported lost", "Carrier scan history", "Reship or refund; supplier claim"),
    "damage": ("P1", "Item arrived damaged", "Photos", "Replace or refund; supplier claim"),
    "refund_request": ("P2", "Refund request", "Order status; policy terms", "Approve per policy"),
    "refund_nonstandard": ("P1", "Non-standard refund request", "Request details", "Owner decision"),
    "address_flag": ("P1", "Address flag from authorized source", "The source's flag reason",
                     "Verify with customer before fulfilling"),
    "fraud_flag": ("P1", "Fraud flag from authorized source", "The source's flag reason (never demographics)",
                   "Hold or cancel per processor guidance"),
}


def check_cases(store, as_of, issues):
    grouped = defaultdict(list)
    for cid, events in case_timeline(store).items():
        statuses = [e["status"] for e in events if e.get("status")]
        last = statuses[-1] if statuses else "unknown"
        sup = next((e.get("supplier_id") for e in reversed(events) if e.get("supplier_id")), "unknown")
        deadlines = [d(e["deadline"]) for e in events if e.get("deadline")]
        delivered = "delivered" in statuses
        shipped_evidence = bool(SHIPPED_EVIDENCE & set(statuses))
        flags = set(f for e in events for f in (e.get("evidence_flags") or "").split(";") if f)
        if deadlines and min(deadlines) < as_of and not delivered:
            grouped[("LIKELY_MISSED_PROMISE", sup)].append(cid)
        if "label_created" in statuses and not shipped_evidence:
            grouped[("LABEL_ONLY_NOT_SHIPPED", sup)].append(cid)
        progressed = {"supplier_accepted", "label_created"} | SHIPPED_EVIDENCE
        if "payment_reported" in statuses and not (progressed & set(statuses)):
            first = d(events[0]["timestamp"])
            sla, st = threshold(store, "acceptance_sla_days", as_of)
            if st == "ok" and (as_of - first).days > sla:
                grouped[("MISSING_SUPPLIER_ACCEPTANCE", sup)].append(cid)
        if "tracking_invalid" in flags:
            grouped[("INVALID_TRACKING", sup)].append(cid)
        if last == "exception":
            grouped[("CARRIER_EXCEPTION", sup)].append(cid)
        for e in events:
            cat = (e.get("category") or "").lower()
            if cat in CATEGORY_RULES:
                grouped[(cat.upper(), sup)].append(cid)
    meta = {
        "LIKELY_MISSED_PROMISE": ("P1", "Promised ship/delivery date passed without delivery evidence",
                                  "Carrier scans; the promise shown at checkout",
                                  "Send delay notice with consent/cancel option per FTC rule (human review)"),
        "LABEL_ONLY_NOT_SHIPPED": ("P2", "Label created but no carrier possession scan. Do NOT tell the "
                                   "customer it shipped.", "First carrier acceptance scan",
                                   "Chase supplier if no scan within agreed time"),
        "MISSING_SUPPLIER_ACCEPTANCE": ("P1", "Paid order not accepted by supplier within SLA",
                                        "Supplier order confirmation", "Chase or cancel/refund"),
        "INVALID_TRACKING": ("P2", "Tracking reported invalid", "Valid tracking from supplier",
                             "Request corrected tracking"),
        "CARRIER_EXCEPTION": ("P1", "Carrier exception", "Carrier exception reason", "Decide reship/refund"),
    }
    for (kind, sup), cids in grouped.items():
        cids = sorted(set(cids))
        if kind in meta:
            pr, reason, ev, dec = meta[kind]
        else:
            pr, reason, ev, dec = CATEGORY_RULES[kind.lower()]
        issues.append(Issue(kind, pr, f"cases:{kind}:{sup}",
                            f"{reason}. {len(cids)} case(s), supplier {sup}.", ev, dec, affected=cids))


# ------------------------------------------------------------------ drafts
CUSTOMER_TEMPLATES = {
    "LIKELY_MISSED_PROMISE": (
        "Subject: Update on your order [ORDER REF]\n\n"
        "Hi [FIRST NAME OR 'there'],\n\nYour order has not shipped by the date we gave you ([PROMISED DATE]). "
        "We're sorry. Our new estimate is [REVISED DATE — ONLY IF SUPPLIER CONFIRMED IN WRITING].\n\n"
        "You can choose to (1) keep your order with the new date, or (2) cancel for a full refund of "
        "[AMOUNT]. [STATE WHAT HAPPENS IF THE CUSTOMER DOES NOT REPLY — OWNER/LEGAL REVIEW REQUIRED]\n\n"
        "[STORE NAME] support"),
    "LABEL_ONLY_NOT_SHIPPED": (
        "Subject: Your order [ORDER REF]\n\nHi [NAME],\n\nA shipping label has been created for your order. "
        "The carrier has not yet scanned the parcel, so it is not in transit yet. We'll send tracking "
        "once the carrier confirms pickup.\n\n[STORE NAME] support"),
    "LOST_PARCEL": (
        "Subject: Your missing parcel [ORDER REF]\n\nHi [NAME],\n\nThanks for telling us. The last carrier "
        "update we have is [LAST SCAN + DATE]. We can [OPTION A: send a replacement] or [OPTION B: refund "
        "AMOUNT] — [OWNER DECISION]. We will not describe a refund as issued until it is.\n\n[STORE NAME] support"),
    "DAMAGE": (
        "Subject: Sorry your item arrived damaged [ORDER REF]\n\nHi [NAME],\n\nWe're sorry. Could you reply "
        "with a photo of the item and packaging? Once received, we can offer [REPLACEMENT/REFUND — OWNER "
        "DECISION].\n\n[STORE NAME] support"),
    "DEFECT": (
        "Subject: Problem with your item [ORDER REF]\n\nHi [NAME],\n\nThanks for reporting this. Please send "
        "a photo or short video showing the problem. Next step: [OWNER DECISION].\n\n[STORE NAME] support"),
    "SAFETY_COMPLAINT": (
        "Subject: Your safety report [ORDER REF]\n\nHi [NAME],\n\nThank you for telling us. Please stop "
        "using the item. We are reviewing this now and will contact you by [DATE — OWNER]. "
        "[ANY REMEDY: OWNER/LEGAL REVIEW]\n\n[STORE NAME] support"),
    "REFUND_REQUEST": (
        "Subject: Your refund request [ORDER REF]\n\nHi [NAME],\n\nWe've received your request. Under our "
        "policy [POLICY SECTION], [ELIGIBILITY — OWNER CONFIRMS]. We'll confirm once a refund is actually "
        "issued.\n\n[STORE NAME] support"),
}


def write_drafts(issues, out_dir):
    ddir = os.path.join(out_dir, "drafts")
    os.makedirs(ddir, exist_ok=True)
    for name in os.listdir(ddir):
        os.remove(os.path.join(ddir, name))   # drafts mirror current open issues only
    for i in issues:
        if i.priority == "P3":
            continue
        body = [f"# DRAFT — UNSENT — {i.kind} ({i.priority})", "",
                f"Scope: {i.scope}", f"Affected anonymous IDs: {', '.join(i.affected) or '-'}", "",
                "## Internal action", i.reason, f"Evidence needed: {i.evidence_needed}", "",
                "## Owner decision", i.owner_decision, ""]
        tpl = CUSTOMER_TEMPLATES.get(i.kind)
        if tpl:
            body += ["## Customer reply draft (fill placeholders from confirmed facts only; human sends)",
                     "", tpl, ""]
        with open(os.path.join(ddir, f"{i.priority}_{i.kind}_{i.id}.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(body))


# ------------------------------------------------------------------ reports
def metrics_block(wm, label):
    lines = []
    if not wm:
        return [f"**{label}: DATA UNAVAILABLE** (no store-total report in window)"]
    for (market, cur), v in sorted(wm.items()):
        r, m = v["rows"], v["metrics"]
        lines += [f"**{label} — {market} / {cur}** (days with data: {len(v['days'])})",
                  f"- Money in: payouts {fmt_money(r['payouts'], cur)}; net revenue {fmt_money(m['net_revenue'], cur)}"
                  f" (before refunds {fmt_money(m['revenue_before_refunds'], cur)}; taxes excluded "
                  f"{fmt_money(r['taxes'], cur)})",
                  f"- Money out: ads {fmt_money(r['ad_spend'], cur)}; variable {fmt_money(r['variable_costs'], cur)};"
                  f" fixed {fmt_money(r['fixed_expenses'], cur)}; refunds {fmt_money(r['refunds'], cur)}"
                  f" (basis: {r['refund_basis'] or 'unknown'})",
                  f"- Contribution before ads {fmt_money(m['contribution_before_ads'], cur)}; after ads "
                  f"{fmt_money(m['contribution_after_ads'], cur)}; operating result {fmt_money(m['operating_result'], cur)}",
                  f"- Orders {fmt_n(r['valid_orders'])} | new customers "
                  f"{fmt_n(r['new_customers'])} | CAC {fmt_money(m['cac'], cur)} "
                  f"| ROAS {('N/A' if m['roas'] is None else f'{m['roas']:.2f}')} | conv {fmt_pct(m['conversion'])} "
                  f"(={fmt_n(r['completed_checkouts'])}/{fmt_n(r['sessions'])}) | ATC {fmt_pct(m['add_to_cart_rate'])} | "
                  f"checkout abandon {fmt_pct(m['checkout_abandonment'])} | AOV {fmt_money(m['aov'], cur)}"]
    return lines


def issue_line(i, status):
    aff = f" [{len(i.affected)}: {', '.join(i.affected[:8])}{'…' if len(i.affected) > 8 else ''}]" if i.affected else ""
    return f"- **{i.priority} {i.kind}** ({status}) — {i.reason}{aff} → _{i.owner_decision}_"


def write_reports(store, issues, lifecycle, as_of, out_dir, run_id, weekly, ingest_stats):
    os.makedirs(out_dir, exist_ok=True)
    open_sorted = sorted(issues, key=lambda i: (PRIORITY_ORDER[i.priority], i.kind, i.scope))
    urgent = [i for i in open_sorted if i.priority in ("P0", "P1")]
    today = window_metrics(store, as_of, as_of)
    prev = window_metrics(store, as_of - dt.timedelta(days=1), as_of - dt.timedelta(days=1))
    lines = [f"# Daily briefing {as_of.isoformat()} (run {run_id})", ""]
    if urgent:
        lines += ["## Decide first"] + [issue_line(i, lifecycle[i.id]) for i in urgent[:5]]
        if len(urgent) > 5:
            lines.append(f"- …and {len(urgent) - 5} more in decision_queue.md")
    else:
        lines += ["No owner action needed today."]
    lines += [""] + metrics_block(today, "Today")
    if today and prev:
        for k in today:
            if k in prev:
                a, b = today[k]["metrics"]["net_revenue"], prev[k]["metrics"]["net_revenue"]
                if a is not None and b is not None:
                    lines.append(f"- Change vs prior day ({k[1]}): net revenue {a - b:+,.2f}")
    lines += ["", f"Unresolved risks: {sum(1 for i in issues if i.priority == 'P2')} P2, "
                  f"{sum(1 for i in issues if i.priority == 'P3')} P3. Resolved since last run: "
                  f"{sum(1 for s in lifecycle.values() if s == 'resolved')}.",
              f"Work completed: imported {json.dumps(ingest_stats, sort_keys=True)}.",
              "External notification: NONE — no verified notification path; owner has not been notified externally."]
    with open(os.path.join(out_dir, f"daily_{as_of.isoformat()}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    q = [f"# Decision queue as of {as_of.isoformat()}", "",
         "All actions are drafts for the owner. Nothing here was sent, paused, refunded or changed.", ""]
    for i in open_sorted:
        q.append(issue_line(i, lifecycle[i.id]))
        q.append(f"  - scope `{i.scope}` · evidence needed: {i.evidence_needed} · id `{i.id}`")
    resolved = [k for k, s in lifecycle.items() if s == "resolved"]
    if resolved:
        q += ["", "## Resolved since last run", *[f"- `{k}`" for k in sorted(resolved)]]
    with open(os.path.join(out_dir, "decision_queue.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(q) + "\n")
    with open(os.path.join(out_dir, "decision_queue.json"), "w", encoding="utf-8") as fh:
        json.dump([asdict(i) | {"status": lifecycle[i.id]} for i in open_sorted], fh, indent=2)

    if weekly or as_of.weekday() == 6:
        this_start = as_of - dt.timedelta(days=6)
        last_end = this_start - dt.timedelta(days=1)
        cur_w = window_metrics(store, this_start, as_of)
        prev_w = window_metrics(store, last_end - dt.timedelta(days=6), last_end)
        w = [f"# Weekly review {this_start} to {as_of}", ""] + metrics_block(cur_w, "This week") + [""] + \
            metrics_block(prev_w, "Prior week") + ["", "## What changed (decomposition, same market/currency)"]
        for k in cur_w:
            if k in prev_w:
                a, b = cur_w[k]["rows"], prev_w[k]["rows"]
                aov_a, aov_b = cur_w[k]["metrics"]["aov"], prev_w[k]["metrics"]["aov"]
                if None not in (aov_a, aov_b, a["valid_orders"], b["valid_orders"]):
                    vol = (a["valid_orders"] - b["valid_orders"]) * aov_b
                    price = (aov_a - aov_b) * a["valid_orders"]
                    w.append(f"- {k}: sales change {vol + price:+,.2f} = volume {vol:+,.2f} + price/mix {price:+,.2f}; "
                             f"ad spend change {((a['ad_spend'] or 0) - (b['ad_spend'] or 0)):+,.2f}; "
                             f"variable cost change {((a['variable_costs'] or 0) - (b['variable_costs'] or 0)):+,.2f}")
                else:
                    w.append(f"- {k}: decomposition N/A (missing orders or AOV)")
        if len(prev_w) == 0:
            w.append("- Prior week DATA UNAVAILABLE; no comparison made.")
        w += ["", "Note: co-movement of metrics is not evidence of causation. Rates affected by delivery/return "
                  "windows are provisional for orders younger than the return window.", "",
              "## Next three actions"] + [f"{n + 1}. {i.owner_decision} ({i.kind}, {i.priority})"
                                          for n, i in enumerate(open_sorted[:3])]
        with open(os.path.join(out_dir, f"weekly_{as_of.isoformat()}.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(w) + "\n")


# ------------------------------------------------------------------ main run
def run(inputs, state, out, as_of, weekly=False, run_id=None):
    os.makedirs(state, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    run_id = run_id or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    ckpt_path = os.path.join(state, "checkpoint.json")
    store_path = os.path.join(state, "store.json")
    ckpt = load_json(ckpt_path, {})
    store = load_json(store_path, empty_store())
    issues: list[Issue] = []

    # 1. manifest
    manifest = manifest_for(inputs)
    prev_manifest = ckpt.get("manifest", {})
    changes = {n: ("missing" if h is None else "new" if prev_manifest.get(n) is None else
                   "unchanged" if prev_manifest.get(n) == h else "changed") for n, h in manifest.items()}

    # 2. ingest
    stats = {}
    for name, cols in INPUT_FILES.items():
        path = os.path.join(inputs, name)
        if manifest[name] is None:
            continue
        rows, problems = read_csv(path, cols)
        for p in problems:
            issues.append(Issue("INPUT_PROBLEM", "P1" if "personal" in p else "P2", f"file:{name}", p,
                                "Corrected de-identified export", "Fix input"))
        if name == "daily.csv":
            stats[name] = ingest_daily(store, rows, issues, run_id)
        elif name == "suppliers.csv":
            stats[name] = ingest_simple(store["suppliers"], rows,
                                        lambda r: f"{r['sku']}|{r['supplier_id']}|{r['quote_date']}",
                                        ("landed_cost", "promised_processing_days", "promised_transit_days"))
        elif name == "catalog.csv":
            stats[name] = ingest_simple(store["catalog"], rows, lambda r: r["sku"],
                                        ("price", "ship_charged", "fee_rate", "fee_fixed", "other_var",
                                         "expected_loss"))
        elif name == "cases.csv":
            stats[name] = ingest_simple(store["cases"], rows, lambda r: r["event_id"])
        elif name == "thresholds.csv":
            store["thresholds"] = {}
            stats[name] = ingest_simple(store["thresholds"], rows,
                                        lambda r: f"{r['name']}|{r.get('scope', '')}|{r.get('valid_from', '')}")

    # 3-4. checks
    check_daily(store, as_of, issues)
    check_spend(store, as_of, issues)
    check_suppliers(store, as_of, issues)
    check_cases(store, as_of, issues)

    # de-duplicate issues by id (same root cause, same scope)
    uniq = {}
    for i in issues:
        if i.id in uniq:
            uniq[i.id].affected = sorted(set(uniq[i.id].affected) | set(i.affected))
        else:
            uniq[i.id] = i
    issues = list(uniq.values())

    prev_open = set(ckpt.get("open_issue_ids", []))
    lifecycle = {i.id: ("continuing" if i.id in prev_open else "new") for i in issues}
    for k in prev_open - set(lifecycle):
        lifecycle[k] = "resolved"

    # 5-6. drafts, reports, checkpoint
    write_drafts(issues, out)
    write_reports(store, issues, lifecycle, as_of, out, run_id, weekly, stats)
    save_json(store_path, store)
    new_ckpt = {
        "version": VERSION, "run_id": run_id, "as_of": as_of.isoformat(), "manifest": manifest,
        "input_changes": changes, "open_issue_ids": sorted(i.id for i in issues),
        "last_successful_step": "reports_written", "next_safe_task": "run again with next day's exports",
    }
    save_json(ckpt_path, new_ckpt)
    with open(os.path.join(state, "action_log.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"run_id": run_id, "as_of": as_of.isoformat(), "input_changes": changes,
                             "ingest": stats, "open_issues": len(issues),
                             "result": "ok", "external_actions": 0}, sort_keys=True) + "\n")
    return {"issues": issues, "lifecycle": lifecycle, "store": store, "stats": stats, "changes": changes}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--inputs", required=True)
    r.add_argument("--state", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--as-of", required=True)
    r.add_argument("--weekly", action="store_true")
    a = ap.parse_args(argv)
    res = run(a.inputs, a.state, a.out, d(a.as_of), a.weekly)
    p = defaultdict(int)
    for i in res["issues"]:
        p[i.priority] += 1
    print(f"ok: {len(res['issues'])} open issues {dict(sorted(p.items()))}; reports in {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
