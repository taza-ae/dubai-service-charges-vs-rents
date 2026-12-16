#!/usr/bin/env python3
"""Runs scripts/open_recount.py on a tiny made-up sample (not register data) and checks the arithmetic."""
import csv, gzip, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = tempfile.mkdtemp()
ch = os.path.join(d, "charges.csv")
with open(ch, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["budget_year", "property_group_id", "service_category_name_en", "service_cost", "usage_name_en"])
    for y, base in ((2024, 10.0), (2025, 11.0), (2026, 12.0)):
        for c in ("Services", "Maintenance", "Management Services", "Utilities Services", "Insurance"):
            w.writerow([y, "g1", c, base / 5, "Residential"])
        w.writerow([y, "g1", "Income", 0.0, "Residential"])
        w.writerow([y, "g1", "Parking", 900, "Residential"])
rt = os.path.join(d, "rents.csv.gz")
cols = ["contract_reg_type_en", "contract_start_date", "property_usage_en", "ejari_bus_property_type_en", "ejari_property_type_en",
        "ejari_property_sub_type_en", "area_id", "no_of_prop", "line_number", "annual_amount", "actual_area", "is_free_hold"]
with gzip.open(rt, "wt", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for y, rent in ((2024, 50000), (2025, 55000), (2026, 60000)):
        for i in range(30):
            w.writerow(["New", f"{y}-03-01", "Residential", "Unit", "Flat", "1bed room+Hall", "1", 1, 1, rent, 50, 1])
out = os.path.join(d, "out.csv")
subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "open_recount.py"), "--charges", ch, "--rents", rt, "--first", "2024",
                "--cutoff", "2026-12-31", "--out", out], check=True, capture_output=True)
r = {(x["base_year"], x["contract_type"]): x for x in csv.DictReader(open(out))}
assert r[("2024", "new")]["charge_change_pct"] == "20.0", r
assert r[("2024", "new")]["rent_change_pct"] == "20.0", r
assert r[("2025", "new")]["charge_change_pct"] == "9.1", r
print("ok: open_recount arithmetic")
