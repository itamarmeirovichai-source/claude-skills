"""Weighted product scorecard. Scores 0-5 (higher = more favorable) or 'U' (no evidence).

Conservative total awards 0 for U; 'best possible' treats every U as 5. Coverage = share of
weight with evidence. Hard gates (safety / IP / economics) override any total.
Contribution and acquisition scores are derived from the base economics case in
economics_inputs.csv (C/R and break-even CAC) so they cannot drift from the model.

    python3 scorecard.py            -> prints markdown table
"""
import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "routine"))
import econ  # noqa: E402

WEIGHTS = {"demand": 15, "differentiation": 10, "contribution": 15, "supplier": 10, "delivery": 10,
           "returns": 10, "acquisition": 10, "brand_demo": 5, "legal_safety": 10, "validation": 5}

# Manual scores with compact reasons (evidence IDs refer to file 03 evidence notes).
MANUAL = {
 "P01": dict(demand=4, differentiation=1, returns=2, brand_demo=4, legal_safety=3, validation=3,
             gate="ECONOMICS: Target own-brand $8 / Amazon ~$6.64 floor; same-variant landed $14-24 -> base C $0.04"),
 "P02": dict(demand=3, differentiation=1, returns=1, brand_demo=3, legal_safety=2, validation=3,
             gate="ECONOMICS+IP: only true expandable listing lands at $38.49 > US retail; US 10,881,198 telescopic sink-shelf patent active"),
 "P03": dict(demand=3, differentiation=1, returns=2, brand_demo=3, legal_safety=3, validation=3,
             gate="ECONOMICS: single-unit landed ~= US retail; base C $2.84; lock-mechanism patents to ~2035-37"),
 "P04": dict(demand=4, differentiation=1, returns=3, brand_demo=4, legal_safety=1, validation=3,
             gate="IP: CHOMCHOM ROLLER trademark (Reg. 5328663) actively enforced; look-alike supply chain"),
 "P05": dict(demand=3, differentiation=1, returns=1, brand_demo=4, legal_safety=1, validation=2,
             gate="SAFETY: suction-failure falls and cracked glass reported; core feature is the failure mode"),
 "P06": dict(demand=3, differentiation=0, returns=2, brand_demo=3, legal_safety=1, validation=3,
             gate="SAFETY: ingestion/blockage reports; unverified 'food-grade' claims"),
 "P07": dict(demand=3, differentiation=0, returns=3, brand_demo=2, legal_safety=5, validation=4,
             gate="ECONOMICS: big-box floor $7.97-8.99; base break-even CAC $5.45"),
 "P08": dict(demand=4, differentiation=1, returns=2, brand_demo=4, legal_safety=0, validation=3,
             gate="IP/LEGAL: Drop Stop US 8,267,291 active to ~2031; bulk seller suits and ITC case on related patent; buckle-obstruction concern"),
 "P09": dict(demand=3, differentiation=1, returns=1, brand_demo=3, legal_safety=2, validation=1,
             gate="ECONOMICS: dropship landed $32-35 (US-ship $50-78) vs retail $35-70; ~8 lb returns; off-season"),
 "P10": dict(demand=3, differentiation=1, returns=2, brand_demo=3, legal_safety=3, validation=3,
             gate="ECONOMICS (generic plastic): IKEA $7.99 / Target $13.99 anchors; base break-even CAC $7.56. Premium redesign P10R kept as HOLD"),
 "P11": dict(demand=3, differentiation=1, returns=1, brand_demo=3, legal_safety=3, validation=2,
             gate="PRODUCT: core complaint is that it doesn't work long enough; ~$1 price anchors; off-season"),
 # ---- Run 2 (2026-12-15): higher-price screen; evidence in evidence/products_D/E/F.md ----
 "P12": dict(demand=3, differentiation=2, returns=2, brand_demo=4, legal_safety=4, validation=2,
             gate="MARKET: bamboo/MDF risers $23-50 at Target/Walmart/Amazon; no US-warehouse solid hardwood found, hardwood lands >=~$45"),
 "P13": dict(demand=3, differentiation=1, returns=3, brand_demo=3, legal_safety=4, validation=2,
             gate="ECONOMICS+MARKET: price ceiling ~$30-40 (Monoprice $29.99 at Target, VIVO $39.99); base break-even CAC $13.31"),
 "P14": dict(demand=2, differentiation=3, returns=2, brand_demo=4, legal_safety=4, validation=1,
             gate="SUPPLY/MODEL: no matching-finish dropship supplier; only Alibaba bamboo factories at MOQ 300-1,000 = inventory model (owner decision D8)"),
 "P15": dict(demand=3, differentiation=1, returns=1, brand_demo=3, legal_safety=3, validation=2,
             gate="MARKET: Target Brightroom wall rack $37, IKEA BOAXEL $8; transit breakage and wall-install returns"),
 "P16": dict(demand=3, differentiation=0, returns=3, brand_demo=3, legal_safety=2, validation=2,
             gate="MARKET+CLAIMS: 12-packs $27-33 at Target/Home Depot/Walmart; rivals use unsubstantiated soundproof/flame-retardant claims"),
 "P17": dict(demand=2, differentiation=1, returns=3, brand_demo=3, legal_safety=3, validation=1,
             gate="MARKET+LABELING: Target lidded fabric hampers $14-17 (1,038 reviews); margin only with polyester, which cannot be sold as linen"),
 "P18": dict(demand=4, differentiation=1, returns=2, brand_demo=3, legal_safety=3, validation=2,
             gate="MARKET: squeezed between $15-35 mass covers and $66-140 warrantied brands; vehicle-fit returns; safety-claim pressure"),
 "P19": dict(demand=3, differentiation=1, returns=1, brand_demo=3, legal_safety=3, validation=1,
             gate="MARKET+SEASON: US-warehouse makers sell direct at Target/Walmart $65-140 free ship; 26-47 lb returns; spring-only demand"),
 # ---- Run 3 (2026-12-15): specialist/hobby niches; evidence in evidence/products_G/H/I.md (Step-0 anchor gate) ----
 "P21": dict(demand=3, differentiation=1, returns=3, brand_demo=4, legal_safety=4, validation=1,
             gate="ANCHOR+ECONOMICS: Walmart C4Labs tower+tray $34.99 (58% of price), generics $10-25; base landed $37 > $26.81 buy-box"),
 "P22": dict(demand=3, differentiation=1, returns=2, brand_demo=3, legal_safety=4, validation=1,
             gate="ANCHOR+ECONOMICS: Crosley solid-wood crate $25-45 at Target/Walmart/Home Depot (~7K Amazon reviews); base landed $39 > $35.56"),
 "P23": dict(demand=3, differentiation=1, returns=3, brand_demo=3, legal_safety=4, validation=1,
             gate="ANCHOR: Donner DB-2 $44.61 (4,397 ratings) at 50% of price; Pedaltrain/Gator own $100-140 tier"),
 "P24": dict(demand=3, differentiation=0, returns=3, brand_demo=3, legal_safety=4, validation=1,
             gate="ANCHOR: same weight-activated mechanism $22-36 at Walmart/Home Depot (31-51% of price); Brome owns premium and is also at big box"),
 "P25": dict(demand=2, differentiation=1, returns=1, brand_demo=3, legal_safety=3, validation=1,
             gate="ECONOMICS: US-warehouse sellers retail the same kit at $121-135; lowest landed $106 > $88.08 buy-box; heavy, seasonal"),
 "P26": dict(demand=3, differentiation=1, returns=1, brand_demo=3, legal_safety=3, validation=1,
             gate="ANCHOR: Walmart Yaheetech $49.99, Target VEVOR $54.99 (56% of price); Amazon leaders ~10K ratings"),
 "P27": dict(demand=2, differentiation=2, returns=3, brand_demo=3, legal_safety=4, validation=1,
             gate="ECONOMICS: all-wood set lands ~$53 vs $35.56 buy-box; combos $20-50 at Walmart/Amazon/eBay; Knit Picks $65.99"),
 "P28": dict(demand=2, differentiation=1, returns=2, brand_demo=3, legal_safety=4, validation=1,
             gate="ANCHOR: wooden floor stands $24-43 at Walmart (ratings unconfirmed); base landed $40 > $35.56"),
 "P29": dict(demand=4, differentiation=0, returns=3, brand_demo=3, legal_safety=3, validation=1,
             gate="ANCHOR: 2-stone kits $24.69 Walmart, $31.95 Target 3P, Sharp Pebble ~$39 (~11K ratings); base landed $22 > $18.05"),
}


def contribution_score(C, R):
    if C is None or R in (None, 0):
        return "U"
    m = C / R
    return 5 if m >= .40 else 4 if m >= .30 else 3 if m >= .20 else 2 if m >= .10 else 1 if m >= 0 else 0


def acquisition_score(be_cac):
    # 5 is reserved for an OBSERVED CAC below break-even; affordability alone caps at 4.
    if be_cac is None:
        return "U"
    return 4 if be_cac >= 20 else 3 if be_cac >= 12 else 2 if be_cac >= 6 else 1 if be_cac >= 2 else 0


def load_base(path):
    cases = {}
    for c in econ.load_cases(path):
        cases.setdefault(c.id, {})[c.case] = c.summary()
    return cases


def score(pid, econ_rows):
    s = dict(MANUAL[pid])
    gate = s.pop("gate")
    base = econ_rows.get(pid, {}).get("base")
    s["contribution"] = contribution_score(base["C"], base["R"]) if base else "U"
    s["acquisition"] = acquisition_score(base["breakeven_cac"]) if base else "U"
    s["supplier"] = "U"   # no written terms, no samples: UNVERIFIED for every candidate
    s["delivery"] = "U"   # quoted windows are REPORTED promises; no observed shipments
    cons = sum(WEIGHTS[k] * v / 5 for k, v in s.items() if v != "U")
    best = sum(WEIGHTS[k] * (5 if v == "U" else v) / 5 for k, v in s.items())
    cov = sum(WEIGHTS[k] for k, v in s.items() if v != "U")
    return s, round(cons, 1), round(best, 1), cov, gate, base


def main():
    path = os.path.join(os.path.dirname(__file__), "economics_inputs.csv")
    rows = load_base(path)
    keys = list(WEIGHTS)
    hdr = ["ID"] + [f"{k} ({WEIGHTS[k]})" for k in keys] + ["Points /100", "Evidence coverage", "Best if U favorable",
                                                            "Low-case C", "Base C", "High-case C", "Hard gate"]
    print("| " + " | ".join(hdr) + " |\n|" + "---|" * len(hdr))
    for pid in MANUAL:
        if pid not in rows:
            continue
        s, cons, best, cov, gate, base = score(pid, rows)
        lc, hc = rows[pid]["low"]["C"], rows[pid]["high"]["C"]
        print("| " + " | ".join([pid] + [str(s[k]) for k in keys] +
                                [f"{cons}", f"{cov}%", f"{best}", econ.fmt(lc), econ.fmt(base['C']), econ.fmt(hc),
                                 gate or "—"]) + " |")


if __name__ == "__main__":
    main()
