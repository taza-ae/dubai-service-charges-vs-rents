#!/usr/bin/env python3
"""Open recount: service charges and rents in Dubai by year, from the two DLD open files alone.

This script needs no link between the two registers. It is the check any reader can run:

  charge side  every Residential property group of the owners' association service-charge register that has a full
               budget in every year from the base year to the end year; its charge is the sum of the Residential lines
               minus "Income", with A/C, parking, meter and storage lines left out (the rule of the DLD service-charge
               index, as stated in the dubai-net-rental-yields method); city line = median of the groups' changes.
  rent side    Ejari rental contracts for flats, one property per contract; cells are DLD area x the register's
               property sub-type (studio, 1 bed, ...) x the register's own field contract_reg_type_en (New / Renew);
               a cell is kept when it has 30+ contracts in every year from the base year to the end year;
               city line = median of the cells' changes in median rent per sq ft.

Usage (Python 3.8+, standard library only):
  python scripts/open_recount.py --charges oa_service_charges_*.csv.gz --rents rent_contracts_*.csv.gz \
         [--freehold-only] [--end 2026] [--cutoff 2026-12-11] [--out results/open_recount.csv]

Files: data.dubai datasets "Owners Association Service Charges" and "Rent Contracts" (Dubai Land Department, Open Data Licence).
Output: one row per base year and contract type: groups, cells, charge change, rent change. No group, area or cell figures.
"""
import argparse, csv, glob, gzip, io, os, sys
from collections import defaultdict

SQFT_PER_SQM = 10.7639
NOT_SUMMED = {"Unit A/C (Charges)", "Unit A/C (Sq.Ft)", "Parking", "Meter Installation", "Storage Units"}
MIN_CELL = 30
csv.field_size_limit(1 << 30)


def opener(path):
    return gzip.open(path, "rt", encoding="utf-8-sig", newline="") if path.endswith(".gz") else open(path, encoding="utf-8-sig", newline="")


def median(a):
    a = sorted(a)
    n = len(a)
    return a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2


def expand(patterns):
    out = []
    for p in patterns:
        out += sorted(glob.glob(p)) or [p]
    return out


def read_charges(paths):
    lines = defaultdict(lambda: defaultdict(float))
    for path in paths:
        with opener(path) as f:
            for r in csv.DictReader(f):
                if r["usage_name_en"] != "Residential":
                    continue
                try:
                    lines[(r["property_group_id"], int(r["budget_year"]))][r["service_category_name_en"].strip()] += float(r["service_cost"])
                except ValueError:
                    continue
    out = defaultdict(dict)
    for (g, y), d in lines.items():
        kept = {c: v for c, v in d.items() if c not in NOT_SUMMED}
        if len(kept) >= 5:   # a full budget, not a single line
            out[g][y] = sum(-v if c == "Income" else v for c, v in kept.items())
    return out


def read_rents(paths, first_year, cutoff, freehold_only=False):
    cells = defaultdict(list)
    for path in paths:
        with opener(path) as f:
            for r in csv.DictReader(f):
                if r["property_usage_en"] != "Residential" or r["ejari_bus_property_type_en"] != "Unit":
                    continue
                if r["ejari_property_type_en"] not in ("Flat", "Studio"):
                    continue
                if freehold_only and r["is_free_hold"] != "1":
                    continue
                kind = r["contract_reg_type_en"]
                if kind not in ("New", "Renew"):
                    continue
                d = r["contract_start_date"][:10]
                if not (f"{first_year}-01-01" <= d <= cutoff):
                    continue
                try:
                    if int(r["no_of_prop"] or 1) != 1 or int(r["line_number"] or 1) != 1:
                        continue
                    rent, sqm = float(r["annual_amount"]), float(r["actual_area"])
                except ValueError:
                    continue
                if sqm < 18 or not 8000 <= rent <= 3_000_000:
                    continue
                psf = rent / (sqm * SQFT_PER_SQM)
                if 15 <= psf <= 700:
                    cells[(r["area_id"], r["ejari_property_sub_type_en"], kind, int(d[:4]))].append(psf)
    return cells


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--charges", nargs="+", required=True)
    ap.add_argument("--rents", nargs="+", required=True)
    ap.add_argument("--first", type=int, default=2019)
    ap.add_argument("--end", type=int, default=2026)
    ap.add_argument("--cutoff", default="2026-12-11", help="last contract start date read (the file's own end)")
    ap.add_argument("--freehold-only", action="store_true", help="keep contracts with is_free_hold = 1 (where owners' associations exist)")
    ap.add_argument("--out", default="results/open_recount.csv")
    a = ap.parse_args()

    ch = read_charges(expand(a.charges))
    rt = read_rents(expand(a.rents), a.first, a.cutoff, a.freehold_only)
    med = {k: median(v) for k, v in rt.items() if len(v) >= MIN_CELL}
    rows = []
    for base in range(a.first, a.end):
        ys = range(base, a.end + 1)
        gs = [h for h in ch.values() if all(y in h and h[y] > 0 for y in ys)]
        c = median([h[a.end] / h[base] for h in gs]) - 1 if gs else None
        for kind, label in (("New", "new"), ("Renew", "renewal")):
            keys = {(k[0], k[1]) for k in med if k[2] == kind}
            ok = [k for k in keys if all((k[0], k[1], kind, y) in med for y in ys)]
            r = median([med[(k[0], k[1], kind, a.end)] / med[(k[0], k[1], kind, base)] for k in ok]) - 1 if ok else None
            rows.append({"rent_scope": "freehold" if a.freehold_only else "all flats", "base_year": base, "end_year": a.end, "contract_type": label, "charge_groups": len(gs),
                         "charge_change_pct": round(100 * c, 1) if c is not None else "",
                         "rent_cells": len(ok), "rent_change_pct": round(100 * r, 1) if r is not None else ""})
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    open(a.out, "w", encoding="utf-8").write(buf.getvalue())
    sys.stdout.write(buf.getvalue())


if __name__ == "__main__":
    main()
