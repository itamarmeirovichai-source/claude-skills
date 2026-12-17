"""First-order unit economics and cash-timing model (standard library only).

Definitions follow the project brief:
  R = item revenue after discounts + shipping charged, before refunds
  L = merchandise + packaging + pick/pack + outbound shipping + duties borne by merchant
  F = payment/platform transaction fees on the applicable fee base, incl. fixed charges
  V = other incremental app/service/support cost per order
  E = expected incremental loss from mutually exclusive bad outcomes, net of recovery
  C = R - L - F - V - E
Every function returns None where a value is undefined (never a silent zero).

Usage:
  python3 econ.py screen  <inputs.csv>          -> markdown screening table
  python3 econ.py cash    <inputs.csv> <id> <case> [orders_per_day] [days]
  python3 econ.py selftest                       -> arithmetic test from the brief
"""
from __future__ import annotations

import csv
import math
import sys
from dataclasses import dataclass, field


# ---------------------------------------------------------------- formulas
def contribution(R, L, F, V, E):
    if None in (R, L, F, V, E):
        return None
    return round(R - L - F - V - E, 4)


def breakeven_cac(C):
    """First-order: one order == one acquired customer."""
    return C


def target_cac_ceiling(C, required_per_customer):
    if C is None or required_per_customer is None:
        return None
    return round(C - required_per_customer, 4)


def contribution_after_acquisition(C, cac):
    if C is None or cac is None:
        return None
    return round(C - cac, 4)


def breakeven_roas(R, C):
    """Revenue ROAS at which ad spend per order equals C. Undefined unless C > 0."""
    if R is None or C is None or C <= 0:
        return None
    return round(R / C, 4)


def breakeven_monthly_orders(fixed_monthly, contribution_after_acq):
    """Rounded up. None == no finite break-even volume (contribution <= 0)."""
    if fixed_monthly is None or contribution_after_acq is None or contribution_after_acq <= 0:
        return None
    return math.ceil(fixed_monthly / contribution_after_acq - 1e-9)


def ratio(numerator, denominator):
    """Safe ratio: undefined (None -> shown as N/A) for missing or zero denominator."""
    if numerator is None or denominator in (None, 0):
        return None
    return numerator / denominator


# ---------------------------------------------------------------- per-order model
@dataclass
class Case:
    """One product/scenario row. Money in the row's currency; rates are fractions."""
    id: str
    case: str
    currency: str
    price: float | None           # item price after discount
    ship_charged: float | None    # shipping charged to customer
    landed_cost: float | None     # L: item + packaging + outbound shipping + duties
    fee_rate: float | None        # processor + platform % on fee base
    fee_fixed: float | None       # fixed fee per order
    other_var: float | None       # V
    p_refund_keep: float = 0.0    # refund without return (non-delivery, damage)
    p_return: float = 0.0         # buyer returns item, refunded, merchant pays label
    return_label: float = 0.0
    p_replace: float = 0.0        # reship at merchant cost
    p_chargeback: float = 0.0     # dispute lost
    chargeback_fee: float = 0.0
    recovery_rate: float = 0.0    # share of a refunded item's cost recovered (supplier credit / resale)
    cac: float | None = None
    required_per_customer: float | None = None
    fixed_monthly: float | None = None
    notes: str = ""
    missing: list = field(default_factory=list)

    # R
    def R(self):
        if self.price is None or self.ship_charged is None:
            return None
        return self.price + self.ship_charged

    def F(self):
        R = self.R()
        if R is None or self.fee_rate is None or self.fee_fixed is None:
            return None
        return round(R * self.fee_rate + self.fee_fixed, 4)

    def E(self):
        """Mutually exclusive outcomes; losses are increments vs. a normal delivered order.
        - refund_keep: customer refunded R; fees usually not returned (already in F); merchandise
          already in L, so the increment is R, less any recovery of item cost.
        - return: refund R + return label, less recovered item value.
        - replace: a second landed cost.
        - chargeback: R reversed + dispute fee.
        """
        R, L = self.R(), self.landed_cost
        if R is None or L is None:
            return None
        probs = self.p_refund_keep + self.p_return + self.p_replace + self.p_chargeback
        if probs > 1:
            raise ValueError(f"{self.id}/{self.case}: outcome probabilities sum to {probs} > 1")
        rec = self.recovery_rate * L
        e = (self.p_refund_keep * (R - rec)
             + self.p_return * (R + self.return_label - rec)
             + self.p_replace * L
             + self.p_chargeback * (R + self.chargeback_fee))
        return round(e, 4)

    def C(self):
        return contribution(self.R(), self.landed_cost, self.F(), self.other_var, self.E())

    def summary(self):
        R, C = self.R(), self.C()
        after = contribution_after_acquisition(C, self.cac)
        return {
            "id": self.id, "case": self.case, "currency": self.currency,
            "R": R, "L": self.landed_cost, "F": self.F(), "V": self.other_var, "E": self.E(),
            "C": C,
            "breakeven_cac": breakeven_cac(C),
            "target_cac_ceiling": target_cac_ceiling(C, self.required_per_customer),
            "cac": self.cac,
            "after_acq": after,
            "breakeven_roas": breakeven_roas(R, C),
            "breakeven_orders": breakeven_monthly_orders(self.fixed_monthly, after),
            "max_viable_landed": self.max_viable_landed(),
            "notes": self.notes,
        }

    def max_viable_landed(self):
        """Highest landed cost L at which C - CAC - required >= 0 (solved numerically)."""
        if self.R() is None or self.cac is None or self.required_per_customer is None:
            return None
        lo, hi = 0.0, self.R()
        orig = self.landed_cost
        try:
            def ok(l):
                self.landed_cost = l
                c = self.C()
                return c is not None and c - self.cac - self.required_per_customer >= 0
            if not ok(lo):
                return None
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if ok(mid) else (lo, mid)
            return round(lo, 2)
        finally:
            self.landed_cost = orig


def _num(v):
    v = (v or "").strip()
    if v == "" or v.upper() in ("UNKNOWN", "U", "NA", "N/A"):
        return None
    return float(v)


def load_cases(path):
    cases = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(r for r in fh if not r.lstrip().startswith("#")):
            kw = {"id": row["id"], "case": row["case"], "currency": row["currency"],
                  "notes": row.get("notes", "")}
            for k in ("price", "ship_charged", "landed_cost", "fee_rate", "fee_fixed", "other_var",
                      "cac", "required_per_customer", "fixed_monthly"):
                kw[k] = _num(row.get(k))
            for k in ("p_refund_keep", "p_return", "return_label", "p_replace", "p_chargeback",
                      "chargeback_fee", "recovery_rate"):
                kw[k] = _num(row.get(k)) or 0.0
            cases.append(Case(**kw))
    return cases


def fmt(v, money=True):
    if v is None:
        return "N/A"
    if isinstance(v, str):
        return v
    return f"{v:,.2f}" if money else f"{v:,.2f}"


def screen_table(cases):
    cols = ["id", "case", "R", "L", "F", "V", "E", "C", "cac", "after_acq", "breakeven_roas",
            "target_cac_ceiling", "max_viable_landed", "breakeven_orders"]
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for c in cases:
        s = c.summary()
        out.append("| " + " | ".join(fmt(s[k]) if k not in ("id", "case") else s[k] for k in cols) + " |")
    return "\n".join(out)


# ---------------------------------------------------------------- cash timing
def cash_forecast(case: Case, orders_per_day: int, days: int, *, payout_delay=3, ad_spend_per_day=None,
                  ad_bill_every=7, supplier_pay_delay=0, refund_delay=21, fixed_day=1,
                  start_cash=0.0):
    """Daily cash ledger. Returns (rows, largest cumulative shortfall).

    - customer pays on day d; processor pays out R - F on day d + payout_delay (holds ignored
      unless payout_delay is raised for a downside case)
    - supplier is charged L on day d + supplier_pay_delay
    - advertising billed in arrears every `ad_bill_every` days (default spend = orders * CAC)
    - expected refunds paid out at day d + refund_delay (E applied as cash out)
    - fixed monthly cost on day `fixed_day` of each 30-day block
    """
    R, F, L, E, V = case.R(), case.F(), case.landed_cost, case.E(), case.other_var
    if None in (R, F, L, E, V):
        raise ValueError("cash forecast needs R, F, L, E, V known")
    spend = ad_spend_per_day if ad_spend_per_day is not None else (
        orders_per_day * case.cac if case.cac is not None else None)
    if spend is None:
        raise ValueError("cash forecast needs CAC or ad_spend_per_day")
    horizon = days + max(payout_delay, refund_delay, supplier_pay_delay, ad_bill_every) + 1
    flows = [0.0] * horizon
    for d in range(days):
        n = orders_per_day
        flows[d + payout_delay] += n * (R - F)
        flows[d + supplier_pay_delay] -= n * (L + V)
        flows[d + refund_delay] -= n * E
    accrued = 0.0
    for d in range(days):
        accrued += spend
        if (d + 1) % ad_bill_every == 0 or d == days - 1:
            flows[d] -= accrued
            accrued = 0.0
    for d in range(horizon):
        if d % 30 == fixed_day - 1 and case.fixed_monthly:
            flows[d] -= case.fixed_monthly
    bal, low, rows = start_cash, start_cash, []
    for d, f in enumerate(flows):
        bal += f
        low = min(low, bal)
        rows.append((d, round(f, 2), round(bal, 2)))
    return rows, round(min(0.0, low), 2)


# ---------------------------------------------------------------- self test
def arithmetic_selftest():
    """Fictional figures from the brief: R=50 L=18 F=2 V=1 E=4 -> C=25; CAC 15 -> 10;
    fixed 101 -> 11 orders; break-even ROAS 2.0."""
    C = contribution(50, 18, 2, 1, 4)
    after = contribution_after_acquisition(C, 15)
    orders = breakeven_monthly_orders(101, after)
    roas = breakeven_roas(50, C)
    results = {"C": (C, 25), "after_acq": (after, 10), "orders": (orders, 11), "roas": (roas, 2.0)}
    ok = all(abs(got - exp) < 1e-9 for got, exp in results.values())
    return ok, results


def main(argv):
    if not argv or argv[0] == "selftest":
        ok, res = arithmetic_selftest()
        for k, (got, exp) in res.items():
            print(f"{k}: got {got} expected {exp}")
        print("PASS" if ok else "FAIL")
        return 0 if ok else 1
    if argv[0] == "screen":
        print(screen_table(load_cases(argv[1])))
        return 0
    if argv[0] == "cash":
        cases = [c for c in load_cases(argv[1]) if c.id == argv[2] and c.case == argv[3]]
        if not cases:
            print("no such case")
            return 1
        opd = int(argv[4]) if len(argv) > 4 else 3
        days = int(argv[5]) if len(argv) > 5 else 30
        rows, low = cash_forecast(cases[0], opd, days)
        print(f"Largest cumulative shortfall before financing: {low:,.2f} {cases[0].currency}")
        for d, f, b in rows:
            print(f"day {d:3d}  flow {f:10.2f}  balance {b:10.2f}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
