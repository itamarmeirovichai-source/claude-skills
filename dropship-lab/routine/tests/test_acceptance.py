"""Acceptance tests from the project brief, run on FICTIONAL fixtures only.

    python3 -m unittest discover -s tests -v     (from routine/)

Each test records input, expectation and observed outcome into tests/RESULTS.md.
Synthetic data here is never business evidence.
"""
import csv
import datetime as dt
import io
import json
import os
import shutil
import socket
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import dsops  # noqa: E402
import econ  # noqa: E402

BASE = os.path.join(HERE, "fixtures", "base")
RECORDS = []
AS_OF = dt.date(2026, 3, 2)


def record(tid, given, expected, observed, ok):
    RECORDS.append((tid, given, expected, observed, "PASS" if ok else "FAIL"))


class Sandbox:
    """Temp copy of the base fixtures; helpers to edit CSVs; network disabled during runs."""

    def __init__(self):
        self.root = tempfile.mkdtemp(prefix="dsops_")
        self.inputs = os.path.join(self.root, "inputs")
        shutil.copytree(BASE, self.inputs)
        self.state = os.path.join(self.root, "state")
        self.out = os.path.join(self.root, "out")

    def rows(self, name):
        with open(os.path.join(self.inputs, name), newline="") as fh:
            return list(csv.DictReader(r for r in fh if not r.startswith("#")))

    def write(self, name, rows):
        with open(os.path.join(self.inputs, name), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)

    def append(self, name, row):
        rows = self.rows(name)
        rows.append({k: row.get(k, "") for k in rows[0].keys()})
        self.write(name, rows)

    def remove(self, name):
        os.remove(os.path.join(self.inputs, name))

    def run(self, as_of=AS_OF, **kw):
        real = socket.socket

        def blocked(*a, **k):
            raise AssertionError("routine attempted network access")
        socket.socket = blocked
        try:
            return dsops.run(self.inputs, self.state, self.out, as_of, run_id=kw.pop("run_id", "test"), **kw)
        finally:
            socket.socket = real

    def read_out(self, name):
        with open(os.path.join(self.out, name), encoding="utf-8") as fh:
            return fh.read()

    def cleanup(self):
        shutil.rmtree(self.root, ignore_errors=True)


def snapshot(folder):
    out = {}
    for f in sorted(os.listdir(folder)):
        with open(os.path.join(folder, f), "rb") as fh:
            out[f] = fh.read()
    return out


def kinds(res):
    return {i.kind for i in res["issues"]}


def by_kind(res, kind):
    return [i for i in res["issues"] if i.kind == kind]


class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.sb = Sandbox()

    def tearDown(self):
        self.sb.cleanup()

    def test_01_same_report_twice(self):
        # seed real open issues so "unchanged" is not trivially 0 == 0
        self.sb.append("cases.csv", {"case_id": "C009", "event_id": "E090", "timestamp": "2026-02-10T09:00",
                                     "status": "payment_reported", "deadline": "2026-02-20", "supplier_id": "SUP2"})
        rows = self.sb.rows("suppliers.csv")
        rows[1]["stock_status"] = "out_of_stock"
        self.sb.write("suppliers.csv", rows)
        r1 = self.sb.run(run_id="r1")
        m1 = dsops.window_metrics(r1["store"], dt.date(2026, 3, 1), AS_OF)
        n1 = len(r1["issues"])
        r2 = self.sb.run(run_id="r2")
        m2 = dsops.window_metrics(r2["store"], dt.date(2026, 3, 1), AS_OF)
        n2 = len(r2["issues"])
        same = m1 == m2 and n1 == n2 and n1 > 0 and r2["stats"]["daily.csv"]["new"] == 0 \
            and r2["stats"]["cases.csv"]["new"] == 0
        cont = all(s == "continuing" for s in r2["lifecycle"].values())
        obs = (f"net revenue {m1[('US','USD')]['metrics']['net_revenue']} -> "
               f"{m2[('US','USD')]['metrics']['net_revenue']}; open issues {n1} -> {n2}; "
               f"2nd import stats {r2['stats']['daily.csv']}; all continuing={cont}")
        record("T01", "Import identical exports twice", "Totals and open issue counts unchanged", obs, same and cont)
        self.assertTrue(same and cont, obs)

    def test_02_missing_supplier_cost(self):
        rows = self.sb.rows("suppliers.csv")
        rows[0]["landed_cost"] = ""
        self.sb.write("suppliers.csv", rows)
        res = self.sb.run()
        hold = [i for i in by_kind(res, "MARGIN_UNKNOWN_HOLD") if "SKU-A" in i.scope]
        ok = bool(hold) and dsops.sku_contribution(res["store"], "SKU-A", None) is None
        obs = hold[0].reason if hold else "no hold issue"
        record("T02", "SKU-A landed cost removed", "Margin UNKNOWN and SKU held", obs, ok)
        self.assertTrue(ok, obs)

    def test_03_zero_new_customers(self):
        rows = self.sb.rows("daily.csv")
        rows[3]["new_customers"] = "0"
        self.sb.write("daily.csv", rows)
        res = self.sb.run()
        wm = dsops.window_metrics(res["store"], AS_OF, AS_OF)[("US", "USD")]
        ok = wm["metrics"]["cac"] is None and wm["rows"]["ad_spend"] == 100.0 and "CAC_UNDEFINED" in kinds(res)
        daily = self.sb.read_out(f"daily_{AS_OF}.md")
        ok = ok and "CAC N/A" in daily and "ads 100.00 USD" in daily
        obs = f"CAC={wm['metrics']['cac']}, spend shown={wm['rows']['ad_spend']}, briefing shows 'CAC N/A' and 'ads 100.00 USD'"
        record("T03", "new_customers=0, ad_spend=100", "CAC undefined; spend still visible", obs, ok)
        self.assertTrue(ok, obs)

    def test_04_zero_ad_spend(self):
        rows = self.sb.rows("daily.csv")
        rows[3]["ad_spend"] = "0"
        self.sb.write("daily.csv", rows)
        res = self.sb.run()
        m = dsops.window_metrics(res["store"], AS_OF, AS_OF)[("US", "USD")]["metrics"]
        ok = m["roas"] is None and "ROAS N/A" in self.sb.read_out(f"daily_{AS_OF}.md")
        record("T04", "ad_spend=0", "ROAS undefined (N/A)", f"ROAS={m['roas']}", ok)
        self.assertTrue(ok)

    def test_05_refund_basis(self):
        # (a) refund already netted in sales -> counted exactly once
        rows = self.sb.rows("daily.csv")
        rows[3]["gross_sales"] = "315.00"      # 350 gross minus a 35 refund already netted by the report
        rows[3]["refund_basis"] = "included_in_sales"
        self.sb.write("daily.csv", rows)
        res = self.sb.run()
        net_a = dsops.window_metrics(res["store"], AS_OF, AS_OF)[("US", "USD")]["metrics"]["net_revenue"]
        # (b) same refund, basis not stated -> conflict detected, net UNKNOWN
        rows[3]["refund_basis"] = ""
        self.sb.write("daily.csv", rows)
        res_b = self.sb.run(run_id="b")
        net_b = dsops.window_metrics(res_b["store"], AS_OF, AS_OF)[("US", "USD")]["metrics"]["net_revenue"]
        ok = net_a == 315.0 and net_b is None and "REFUND_BASIS_UNKNOWN" in kinds(res_b)
        obs = f"(a) included basis: net={net_a} (35 not subtracted twice); (b) unstated basis: net={net_b}, REFUND_BASIS_UNKNOWN raised"
        record("T05", "Refund already included in sales; then basis removed", "Count once, or flag basis conflict", obs, ok)
        self.assertTrue(ok, obs)

    def test_06_mixed_currency(self):
        self.sb.append("daily.csv", {"date": "2026-03-02", "market": "CA", "currency": "CAD", "channel": "ALL",
                                     "level": "total", "sessions": "50", "carts": "4", "checkout_starts": "2",
                                     "completed_checkouts": "1", "valid_orders": "1", "new_customers": "1",
                                     "gross_sales": "45", "discounts": "0", "shipping_collected": "0",
                                     "taxes": "0", "refunds": "0", "refund_basis": "separate", "chargebacks": "0",
                                     "variable_costs": "20", "ad_spend": "0", "fixed_expenses": "0",
                                     "payouts": "0", "source_report": "x"})
        res = self.sb.run()
        wm = dsops.window_metrics(res["store"], AS_OF, AS_OF)
        ok = set(wm) == {("US", "USD"), ("CA", "CAD")} and "MIXED_CURRENCY" in kinds(res) and \
            wm[("US", "USD")]["rows"]["gross_sales"] == 350.0
        obs = f"groups={sorted(wm)}; USD gross stays {wm[('US','USD')]['rows']['gross_sales']}; MIXED_CURRENCY flagged"
        record("T06", "USD and CAD rows, no FX rate", "Kept separate", obs, ok)
        self.assertTrue(ok, obs)

    def test_07_label_only(self):
        for e in [("C002", "E010", "2026-03-01T09:00", "payment_reported", "2026-03-20"),
                  ("C002", "E011", "2026-03-01T12:00", "supplier_accepted", ""),
                  ("C002", "E012", "2026-03-02T08:00", "label_created", "")]:
            self.sb.append("cases.csv", dict(zip(["case_id", "event_id", "timestamp", "status", "deadline"], e),
                                             supplier_id="SUP1"))
        res = self.sb.run()
        iss = by_kind(res, "LABEL_ONLY_NOT_SHIPPED")
        drafts = \
            "".join(v.decode() for v in snapshot(os.path.join(self.sb.out, "drafts")).values())
        claims = [w for w in ("has shipped", "is on its way", "was delivered") if w in drafts.lower()]
        ok = bool(iss) and "C002" in iss[0].affected and not claims and "not in transit yet" in drafts
        obs = f"issue={bool(iss)} affected={iss[0].affected if iss else []}; shipped/delivered claims in drafts={claims}"
        record("T07", "Case with label_created only", "No shipped/delivered claim", obs, ok)
        self.assertTrue(ok, obs)

    def test_08_supplier_three_reasons(self):
        rows = self.sb.rows("suppliers.csv")
        rows[0]["stock_evidence_date"] = "2026-02-01"          # stale (29 days > 7)
        rows[1]["stock_status"] = "out_of_stock"               # unavailable
        self.sb.write("suppliers.csv", rows)
        self.sb.append("suppliers.csv", {"sku": "SKU-C", "supplier_id": "SUP3", "quote_date": "2026-02-01",
                                         "warehouse": "CN", "stock_status": "in_stock",
                                         "stock_evidence_date": "2026-03-01", "landed_cost": "10.00",
                                         "currency": "USD", "quote_expiry": "2026-06-01"})
        self.sb.append("suppliers.csv", {"sku": "SKU-C", "supplier_id": "SUP3", "quote_date": "2026-03-01",
                                         "warehouse": "CN", "stock_status": "in_stock",
                                         "stock_evidence_date": "2026-03-01", "landed_cost": "11.50",
                                         "currency": "USD", "quote_expiry": "2026-06-01"})
        res = self.sb.run()
        got = {i.kind: i.scope for i in res["issues"] if i.kind in ("STALE_INVENTORY", "SKU_UNAVAILABLE", "COST_INCREASE")}
        ok = got.get("STALE_INVENTORY", "").startswith("sku:SKU-A") and \
            got.get("SKU_UNAVAILABLE", "").startswith("sku:SKU-B") and got.get("COST_INCREASE", "").startswith("sku:SKU-C")
        record("T08", "Stale stock (A), out of stock (B), +15% cost (C)", "Three separate reasons", str(got), ok)
        self.assertTrue(ok, got)

    def test_09_limits(self):
        # exceeded cumulative: 90 + 100 = 190 >= 150
        rows = self.sb.rows("thresholds.csv")
        for r in rows:
            if r["name"] == "max_ad_spend_cumulative":
                r["value"] = "150"
            if r["name"] == "max_test_loss":
                r["valid_to"] = "2026-02-01"                       # expired
            if r["name"] == "min_contribution_per_order":
                r["status"] = "proposed"                           # not approved
        rows = [r for r in rows if r["name"] != "max_stock_age_days"]  # missing
        self.sb.write("thresholds.csv", rows)
        before = snapshot(self.sb.inputs)
        res = self.sb.run()     # socket blocked inside run(): any network use fails the test
        after = snapshot(self.sb.inputs)
        stop = by_kind(res, "STOP_FOR_OWNER_REVIEW")
        unres = {i.scope: i.reason for i in by_kind(res, "THRESHOLD_UNRESOLVED")}
        ok = (any("reached the approved limit" in i.reason for i in stop)
              and "expired" in unres.get("threshold:max_test_loss", "")
              and "not approved" in unres.get("threshold:min_contribution_per_order", "")
              and "missing" in unres.get("threshold:max_stock_age_days", "")
              and before == after)
        obs = f"STOP={[i.reason[:60] for i in stop]}; unresolved={sorted(unres)}; inputs unchanged={before == after}; no network"
        record("T09", "Exceeded, expired, unapproved and missing limits", "Flagged; nothing external modified", obs, ok)
        self.assertTrue(ok, obs)

    def test_10_late_and_safety(self):
        for e in [("C003", "E020", "2026-02-10T09:00", "payment_reported", "2026-02-24", "", "SUP2"),
                  ("C003", "E021", "2026-02-11T09:00", "supplier_accepted", "", "", "SUP2"),
                  ("C004", "E030", "2026-02-12T09:00", "payment_reported", "2026-02-26", "", "SUP2"),
                  ("C004", "E031", "2026-02-13T09:00", "in_transit", "", "", "SUP2"),
                  ("C005", "E040", "2026-02-15T09:00", "delivered", "", "safety_complaint", "SUP1")]:
            self.sb.append("cases.csv", dict(zip(["case_id", "event_id", "timestamp", "status", "deadline",
                                                  "category", "supplier_id"], e)))
        res = self.sb.run()
        late = by_kind(res, "LIKELY_MISSED_PROMISE")
        safety = by_kind(res, "SAFETY_COMPLAINT")
        daily = self.sb.read_out(f"daily_{AS_OF}.md")
        decide = daily.split("## Decide first")[1] if "## Decide first" in daily else ""
        first_line = [ln for ln in decide.splitlines() if ln.startswith("- ")][:1]
        ok = (len(late) == 1 and late[0].affected == ["C003", "C004"] and late[0].priority == "P1"
              and safety and safety[0].priority == "P0" and first_line and "P0" in first_line[0]
              and "SAFETY_COMPLAINT" in decide and "LIKELY_MISSED_PROMISE" in decide)
        obs = (f"late incident grouped: {[(i.priority, i.affected) for i in late]}; safety: "
               f"{[(i.priority, i.affected) for i in safety]}; both in 'Decide first'; first line P0")
        record("T10", "Two late parcels (same supplier) + safety complaint", "Both surfaced; safety P0 first; late grouped", obs, ok)
        self.assertTrue(ok, obs)

    def test_11_empty_day(self):
        res = self.sb.run(as_of=dt.date(2026, 3, 5))
        daily = self.sb.read_out("daily_2026-03-05.md")
        ok = "DATA UNAVAILABLE" in daily and "DATA_UNAVAILABLE" in kinds(res) and "0.00 USD" not in daily.split("Unresolved")[0]
        record("T11", "Run for a date with no export", "Missing data shown, not zero activity",
               "Briefing says DATA UNAVAILABLE; no zero totals printed" if ok else daily[:200], ok)
        self.assertTrue(ok)

    def test_12_arithmetic(self):
        ok, res = econ.arithmetic_selftest()
        record("T12", "R=50 L=18 F=2 V=1 E=4; CAC=15; fixed=101",
               "C=25, after CAC=10, 11 orders, ROAS 2.0", json.dumps({k: v[0] for k, v in res.items()}), ok)
        self.assertTrue(ok)

    # ---- extra checks beyond the brief's list
    def test_13_correction_preserved(self):
        self.sb.run(run_id="r1")
        rows = self.sb.rows("daily.csv")
        rows[3]["gross_sales"] = "360.00"
        self.sb.write("daily.csv", rows)
        res = self.sb.run(run_id="r2")
        corr = res["store"]["corrections"]
        ok = len(corr) == 1 and list(corr[0]["delta"]["gross_sales"]) == [350.0, 360.0] \
            and corr[0]["prior"]["gross_sales"] == 350.0
        record("X13", "Corrected gross sales for an existing day", "Prior version kept with delta",
               f"corrections={len(corr)} delta={corr[0]['delta'] if corr else None}", ok)
        self.assertTrue(ok)

    def test_14_pii_rejected(self):
        rows = self.sb.rows("cases.csv")
        for r in rows:
            r["customer_email"] = "someone@example.invalid"
        self.sb.write("cases.csv", rows)
        res = self.sb.run()
        ok = any(i.kind == "INPUT_PROBLEM" and "personal" in i.reason for i in res["issues"]) and not res["store"]["cases"]
        record("X14", "cases.csv with an email column", "File rejected, nothing stored", f"rejected={ok}", ok)
        self.assertTrue(ok)

    def test_15_channel_not_double_counted(self):
        res = self.sb.run()
        m = dsops.window_metrics(res["store"], dt.date(2026, 3, 1), dt.date(2026, 3, 1))[("US", "USD")]
        ok = m["rows"]["sessions"] == 400 and m["rows"]["ad_spend"] == 90
        record("X15", "Total row + two channel rows", "Store total used once (sessions 400, not 800)",
               f"sessions={m['rows']['sessions']} ad_spend={m['rows']['ad_spend']}", ok)
        self.assertTrue(ok)

    def test_16_label_implies_acceptance(self):
        for e in [("C020", "E200", "2026-02-20T09:00", "payment_reported", "2026-03-20"),
                  ("C020", "E201", "2026-02-21T09:00", "label_created", ""),
                  ("C021", "E210", "2026-02-20T09:00", "payment_reported", "2026-03-20")]:
            self.sb.append("cases.csv", dict(zip(["case_id", "event_id", "timestamp", "status", "deadline"], e),
                                             supplier_id="SUP9"))
        res = self.sb.run()
        miss = by_kind(res, "MISSING_SUPPLIER_ACCEPTANCE")
        affected = miss[0].affected if miss else []
        ok = affected == ["C021"]
        record("X16", "Paid+label (C020) vs paid only (C021), 10 days, SLA 2", "Only C021 flagged missing acceptance",
               f"flagged={affected}", ok)
        self.assertTrue(ok, affected)


def tearDownModule():
    lines = ["# Acceptance test results (fictional fixtures)", "",
             f"Run: {dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} · Python {sys.version.split()[0]}",
             "", "| ID | Input | Expected | Observed | Result |", "|---|---|---|---|---|"]
    for r in sorted(RECORDS):
        lines.append("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")
    with open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    unittest.main(verbosity=2)
