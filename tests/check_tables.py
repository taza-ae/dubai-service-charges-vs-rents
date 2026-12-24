#!/usr/bin/env python3
"""Checks of data/*.csv: columns, ranges and consistency between the files. Standard library only."""
import csv, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = []


def rows(name):
    with open(os.path.join(ROOT, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(cond, msg):
    if not cond:
        bad.append(msg)


KINDS = {"new", "renewal", "all"}
BASES = set(range(2019, 2026))
lines, summ, rob = rows("city_lines.csv"), rows("summary.csv"), rows("robustness.csv")
check(list(lines[0]) == ["base_year", "contract_type", "year", "buildings", "charge_change_pct", "rent_change_pct", "contracts_in_year"], "city_lines columns")
check(len(summ) == 21, f"summary has {len(summ)} rows, expected 21")
seen = set()
for r in lines:
    b, y, k = int(r["base_year"]), int(r["year"]), r["contract_type"]
    check(k in KINDS and b in BASES and b <= y <= 2026, f"bad key {r}")
    seen.add((k, b, y))
    if y == b:
        check(float(r["charge_change_pct"]) == 0 and float(r["rent_change_pct"]) == 0, f"base year not zero {r}")
    check(-60 < float(r["charge_change_pct"]) < 100 and -60 < float(r["rent_change_pct"]) < 150, f"out of range {r}")
    check(int(r["buildings"]) >= 100, f"line on fewer than 100 buildings {r}")
    check(int(r["contracts_in_year"]) >= 5 * int(r["buildings"]), f"too few contracts for the buildings {r}")
for k in KINDS:
    for b in BASES:
        for y in range(b, 2027):
            check((k, b, y) in seen, f"missing line point {k} {b} {y}")
L = {(r["contract_type"], int(r["base_year"]), int(r["year"])): r for r in lines}
for s in summ:
    k, b = s["contract_type"], int(s["base_year"])
    e = L[(k, b, 2026)]
    check(s["charge_change_pct"] == e["charge_change_pct"] and s["rent_change_pct"] == e["rent_change_pct"], f"summary differs from lines {k} {b}")
    check(s["buildings"] == e["buildings"], f"building count differs {k} {b}")
    check(abs(float(s["gap_pts"]) - (float(s["rent_change_pct"]) - float(s["charge_change_pct"]))) < 0.11, f"gap {k} {b}")
    check(float(s["gap_low90_pts"]) <= float(s["gap_pts"]) + 0.5 and float(s["gap_pts"]) - 0.5 <= float(s["gap_high90_pts"]), f"gap outside its interval {k} {b}")
    check(0 <= float(s["buildings_charge_rose_faster_pct"]) <= 100, f"share {k} {b}")
    check(5 < float(s["charge_aed_psf_base"]) < 40 and 5 < float(s["charge_aed_psf_end"]) < 40, f"charge level {k} {b}")
    check(10 < float(s["charge_share_of_rent_end_pct"]) < 40, f"share of rent {k} {b}")
for r in rob:
    check(r["test"] and r["base_year"], f"robustness row {r}")
mains = {(r["contract_type"], r["base_year"]): r for r in rob if r["test"] == "main"}
check(len(mains) == 21, "robustness main rows")
# the page copy is the same data
js = json.load(open(os.path.join(ROOT, "docs", "data.json")))
for s in summ:
    j = js["summary"][f"{s['contract_type']}_{s['base_year']}"]
    check(str(j["rent_change_pct"]) == s["rent_change_pct"] and str(j["charge_change_pct"]) == s["charge_change_pct"], f"docs/data.json differs {s['contract_type']} {s['base_year']}")
# nothing building-level: no column may name a building, project or group
for name in ("city_lines.csv", "summary.csv", "robustness.csv"):
    cols = " ".join(rows(name)[0]).lower()
    check(not any(w in cols for w in ("building_name", "project", "group_id", "parcel", "tower")), f"{name}: building-level column")
if bad:
    print("\n".join(bad))
    sys.exit(1)
print(f"ok: {len(lines)} line points, {len(summ)} summaries, {len(rob)} robustness rows")
