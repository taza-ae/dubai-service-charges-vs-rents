#!/usr/bin/env python3
"""Charts of this repository, drawn from data/summary.csv and data/city_lines.csv. Plain Python 3, no packages.

  python figures/build_charts.py

Writes:
  figures/Dubai_service_charges_vs_rents_by_base_year.svg   neutral, for Wikimedia Commons and newsrooms (CC BY 4.0)
  figures/Dubai_service_charges_vs_rents_since_2019.svg     neutral
  img/base-years-light.svg, img/base-years-dark.svg         README versions in the Taza palette
  img/since-2019-light.svg, img/since-2019-dark.svg
"""
import csv, os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT = "'DejaVu Sans', 'Liberation Sans', Arial, Helvetica, sans-serif"

THEMES = {
    # validated two-series palettes (charge, rent); renewals use the rent hue as a hollow mark or dashed line
    "neutral": dict(bg="#ffffff", ink="#202122", ink2="#54595d", grid="#dcdcdc", axis="#a2a9b1", charge="#D9541E", rent="#008C7E"),
    "light": dict(bg="#ffffff", ink="#14213a", ink2="#4d5b70", grid="#e3e8ee", axis="#9aa6b5", charge="#D9541E", rent="#008C7E"),
    "dark": dict(bg="#0f2440", ink="#e8eef5", ink2="#a9b7c9", grid="#1d3554", axis="#5d7290", charge="#E8662E", rent="#21A89A"),
}
SOURCE = "Source: Dubai Land Department open data (service-charge and Ejari registers); figures by Taza (taza.ae), CC BY 4.0"


def t(s):
    return escape(str(s))


def pct(v):
    v = float(v)
    return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):.0f}%"


def write_if_changed(path, text):
    data = text.encode("utf-8")
    if os.path.exists(path) and open(path, "rb").read() == data:
        print("same   ", os.path.relpath(path, ROOT)); return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "wb").write(data)
    print("written", os.path.relpath(path, ROOT), f"{len(data) / 1024:.0f} KB")


def rows(name):
    with open(os.path.join(ROOT, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def svg(W, H, th, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}" '
            f'role="img" aria-labelledby="t d"><title id="t">{t(title)}</title><desc id="d">{t(desc)}</desc>'
            f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>' + "".join(body) + "</svg>\n")


def base_years(th):
    S = {(r["contract_type"], int(r["base_year"])): r for r in rows("summary.csv")}
    bases = list(range(2019, 2026))
    W, H = 900, 560
    L, R, T, B = 120, 40, 118, 70
    vals = [float(S[(k, b)][c]) for b in bases for k in ("new", "renewal") for c in ("charge_change_pct", "rent_change_pct")]
    lo, hi = -20, 100
    X = lambda v: L + (v - lo) / (hi - lo) * (W - L - R)
    rowh = (H - T - B) / len(bases)
    Y = lambda i: T + rowh * (i + 0.5)
    o = []
    o.append(f'<text x="{L - 100}" y="34" font-size="22" font-weight="bold" fill="{th["ink"]}">Dubai: change in service charge and rent to 2026, by base year</text>')
    o.append(f'<text x="{L - 100}" y="60" font-size="15" fill="{th["ink2"]}">Median change in the same apartment buildings from each base year to 2026 (contracts to 11 Dec 2026)</text>')
    ly = 86
    o.append(f'<circle cx="{L - 92}" cy="{ly}" r="7" fill="{th["charge"]}"/><text x="{L - 78}" y="{ly + 5}" font-size="15" fill="{th["ink"]}">Service charge</text>')
    o.append(f'<circle cx="{L + 62}" cy="{ly}" r="7" fill="{th["rent"]}"/><text x="{L + 76}" y="{ly + 5}" font-size="15" fill="{th["ink"]}">Rent, new leases</text>')
    o.append(f'<circle cx="{L + 228}" cy="{ly}" r="6" fill="{th["bg"]}" stroke="{th["rent"]}" stroke-width="2.5"/><text x="{L + 242}" y="{ly + 5}" font-size="15" fill="{th["ink"]}">Rent, renewals</text>')
    for v in range(lo, hi + 1, 20):
        o.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T - 6}" y2="{H - B + 6}" stroke="{th["axis"] if v == 0 else th["grid"]}" stroke-width="{1.3 if v == 0 else 1}"/>')
        o.append(f'<text x="{X(v):.1f}" y="{H - B + 26}" text-anchor="middle" font-size="14" fill="{th["ink2"]}">{pct(v) if v else "0%"}</text>')
    for i, b in enumerate(bases):
        n, rn = S[("new", b)], S[("renewal", b)]
        c, r, rr = float(n["charge_change_pct"]), float(n["rent_change_pct"]), float(rn["rent_change_pct"])
        y = Y(i)
        o.append(f'<text x="{L - 16}" y="{y + 5:.1f}" text-anchor="end" font-size="16" font-weight="bold" fill="{th["ink"]}">from {b}</text>')
        o.append(f'<line x1="{X(min(c, r, rr)):.1f}" x2="{X(max(c, r, rr)):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{th["grid"]}" stroke-width="4" stroke-linecap="round"/>')
        o.append(f'<circle cx="{X(rr):.1f}" cy="{y:.1f}" r="7" fill="{th["bg"]}" stroke="{th["rent"]}" stroke-width="2.5"/>')
        o.append(f'<circle cx="{X(r):.1f}" cy="{y:.1f}" r="8" fill="{th["rent"]}" stroke="{th["bg"]}" stroke-width="2"/>')
        o.append(f'<circle cx="{X(c):.1f}" cy="{y:.1f}" r="8" fill="{th["charge"]}" stroke="{th["bg"]}" stroke-width="2"/>')
        # labels: charge below-left, rent new to the right
        o.append(f'<text x="{X(c):.1f}" y="{y + 24:.1f}" text-anchor="middle" font-size="12.5" fill="{th["ink2"]}">{pct(c)}</text>')
        o.append(f'<text x="{X(max(r, rr, c)) + 14:.1f}" y="{y + 5:.1f}" font-size="13" fill="{th["ink2"]}">new {pct(r)} · renewals {pct(rr)}</text>')
    o.append(f'<text x="{L - 100}" y="{H - 14}" font-size="12" fill="{th["ink2"]}">{t(SOURCE)}</text>')
    title = "Dubai service charges and rents: change to 2026 by base year"
    desc = ("For each base year 2019 to 2025, median change to 2026 in the same apartment buildings: service charge, rent on new "
            "leases and rent on renewals. " + "; ".join(f"from {b}: charge {pct(S[('new', b)]['charge_change_pct'])}, new {pct(S[('new', b)]['rent_change_pct'])}, renewals {pct(S[('renewal', b)]['rent_change_pct'])}" for b in bases))
    return svg(W, H, th, title, desc, o)


def since_2019(th):
    D = {}
    for r in rows("city_lines.csv"):
        if r["base_year"] == "2019":
            D.setdefault(r["contract_type"], []).append((int(r["year"]), float(r["charge_change_pct"]), float(r["rent_change_pct"])))
    W, H = 900, 540
    L, R, T, B = 70, 190, 110, 92
    lo, hi = -30, 40
    xs = [y for y, _, _ in D["new"]]
    X = lambda y: L + (y - xs[0]) / (xs[-1] - xs[0]) * (W - L - R)
    Y = lambda v: T + (hi - v) / (hi - lo) * (H - T - B)
    o = []
    o.append(f'<text x="20" y="34" font-size="22" font-weight="bold" fill="{th["ink"]}">Dubai: service charges and rents since 2019</text>')
    o.append(f'<text x="20" y="60" font-size="15" fill="{th["ink2"]}">Median change from 2019 in the same apartment buildings, every year (2026: contracts to 11 Dec)</text>')
    for v in range(lo, hi + 1, 10):
        o.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{th["axis"] if v == 0 else th["grid"]}" stroke-width="{1.3 if v == 0 else 1}"/>')
        o.append(f'<text x="{L - 10}" y="{Y(v) + 5:.1f}" text-anchor="end" font-size="13" fill="{th["ink2"]}">{pct(v) if v else "0%"}</text>')
    for y in xs:
        o.append(f'<text x="{X(y):.1f}" y="{H - B + 24}" text-anchor="middle" font-size="13" fill="{th["ink2"]}">{y}</text>')
    series = [("Service charge", th["charge"], "", [(y, c) for y, c, _ in D["new"]]),
              ("Rent, new leases", th["rent"], "", [(y, r) for y, _, r in D["new"]]),
              ("Rent, renewals", th["rent"], "6 5", [(y, r) for y, _, r in D["renewal"]])]
    ends = []
    for name, col, dash, pts in series:
        d = "".join(("M" if i == 0 else "L") + f"{X(y):.1f},{Y(v):.1f}" for i, (y, v) in enumerate(pts))
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
        for y, v in pts:
            o.append(f'<circle cx="{X(y):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{col if not dash else th["bg"]}" stroke="{th["bg"] if not dash else col}" stroke-width="2"/>')
        ends.append([Y(pts[-1][1]), name, pts[-1][1], col])
    ends.sort()
    for i in range(1, len(ends)):
        if ends[i][0] - ends[i - 1][0] < 36: ends[i][0] = ends[i - 1][0] + 36
    for yy, name, v, col in ends:
        o.append(f'<text x="{W - R + 14}" y="{yy:.1f}" font-size="15" font-weight="bold" fill="{th["ink"]}">{pct(v)}</text>')
        o.append(f'<text x="{W - R + 14}" y="{yy + 17:.1f}" font-size="13" fill="{th["ink2"]}">{t(name)}</text>')
    nb = rows("summary.csv"); nn = {r["contract_type"]: r["buildings"] for r in nb if r["base_year"] == "2019"}
    o.append(f'<text x="20" y="{H - 30}" font-size="12.5" fill="{th["ink2"]}">Buildings: {nn["new"]} for new leases, {nn["renewal"]} for renewals; each has data in every year.</text>')
    o.append(f'<text x="20" y="{H - 12}" font-size="12" fill="{th["ink2"]}">{t(SOURCE)}</text>')
    title = "Dubai service charges and rents since 2019"
    desc = "Median change from 2019 in the same apartment buildings. " + "; ".join(
        f"{y}: charge {pct(c)}, new {pct(r)}, renewals {pct(dict((a, b) for a, _, b in D['renewal'])[y])}" for y, c, r in D["new"])
    return svg(W, H, th, title, desc, o)


def readme_pct(v):
    s = pct(v)
    return "0%" if s in ("+0%", "−0%") else s


def base_years_readme(th):
    """README version: large type for a phone, the numbers in columns beside the dots."""
    S = {(r["contract_type"], int(r["base_year"])): r for r in rows("summary.csv")}
    bases = list(range(2019, 2026))
    W, H = 680, 520
    L, PR, T, B = 84, 442, 112, 58
    cols = [500, 572, 644]
    lo, hi = -20, 80
    X = lambda v: L + (v - lo) / (hi - lo) * (PR - L)
    rowh = (H - T - B) / len(bases)
    Y = lambda i: T + rowh * (i + 0.5)

    def mark(x, y, k, r=8):
        if k == "renewal":
            return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 1}" fill="{th["bg"]}" stroke="{th["rent"]}" stroke-width="3"/>'
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{th["charge" if k == "charge" else "rent"]}" stroke="{th["bg"]}" stroke-width="2"/>'

    o = [f'<text x="20" y="38" font-size="23" font-weight="bold" fill="{th["ink"]}">Change to 2026, from each base year</text>']
    for x, k, name in ((30, "charge", "Service charge"), (208, "new", "Rent, new leases"), (408, "renewal", "Rent, renewals")):
        o.append(mark(x, 70, k) + f'<text x="{x + 15}" y="76" font-size="17" fill="{th["ink"]}">{name}</text>')
    for v in range(lo, hi + 1, 20):
        o.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T}" y2="{H - B}" stroke="{th["axis"] if v == 0 else th["grid"]}" stroke-width="{1.3 if v == 0 else 1}"/>')
        o.append(f'<text x="{X(v):.1f}" y="{H - B + 24}" text-anchor="middle" font-size="16" fill="{th["ink2"]}">{pct(v) if v else "0%"}</text>')
    for x, k in zip(cols, ("charge", "new", "renewal")):
        o.append(mark(x, T - 6, k, 7))
    for i, b in enumerate(bases):
        v = {"charge": float(S[("new", b)]["charge_change_pct"]), "new": float(S[("new", b)]["rent_change_pct"]),
             "renewal": float(S[("renewal", b)]["rent_change_pct"])}
        y = Y(i)
        o.append(f'<text x="20" y="{y + 6:.1f}" font-size="18" font-weight="bold" fill="{th["ink"]}">{b}</text>')
        o.append(f'<line x1="{X(min(v.values())):.1f}" x2="{X(max(v.values())):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{th["grid"]}" stroke-width="5" stroke-linecap="round"/>')
        o += [mark(X(v[k]), y, k, 9) for k in ("renewal", "new", "charge")]
        o += [f'<text x="{x}" y="{y + 6:.1f}" text-anchor="middle" font-size="18" fill="{th["ink"]}">{readme_pct(v[k])}</text>' for x, k in zip(cols, v)]
    o.append(f'<text x="20" y="{H - 8}" font-size="13" fill="{th["ink2"]}">Dubai Land Department open data; figures by Taza (taza.ae)</text>')
    title = "Dubai service charges and rents: change to 2026 by base year"
    desc = ("For each base year 2019 to 2025, median change to 2026 in the same apartment buildings: service charge, rent on new "
            "leases and rent on renewals. " + "; ".join(f"from {b}: charge {readme_pct(S[('new', b)]['charge_change_pct'])}, new {readme_pct(S[('new', b)]['rent_change_pct'])}, renewals {readme_pct(S[('renewal', b)]['rent_change_pct'])}" for b in bases))
    return svg(W, H, th, title, desc, o)


def since_2019_readme(th):
    """README version: large type for a phone."""
    D = {}
    for r in rows("city_lines.csv"):
        if r["base_year"] == "2019":
            D.setdefault(r["contract_type"], []).append((int(r["year"]), float(r["charge_change_pct"]), float(r["rent_change_pct"])))
    W, H = 680, 470
    L, R, T, B = 70, 158, 66, 62
    lo, hi = -30, 40
    xs = [y for y, _, _ in D["new"]]
    X = lambda y: L + (y - xs[0]) / (xs[-1] - xs[0]) * (W - L - R)
    Y = lambda v: T + (hi - v) / (hi - lo) * (H - T - B)
    o = [f'<text x="20" y="38" font-size="23" font-weight="bold" fill="{th["ink"]}">From 2019, year by year</text>']
    for v in range(lo, hi + 1, 10):
        o.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{th["axis"] if v == 0 else th["grid"]}" stroke-width="{1.3 if v == 0 else 1}"/>')
        o.append(f'<text x="{L - 10}" y="{Y(v) + 6:.1f}" text-anchor="end" font-size="16" fill="{th["ink2"]}">{pct(v) if v else "0%"}</text>')
    for y in xs:
        o.append(f'<text x="{X(y):.1f}" y="{H - B + 26}" text-anchor="middle" font-size="16" fill="{th["ink2"]}">{y}</text>')
    series = [("Service charge", th["charge"], "", [(y, c) for y, c, _ in D["new"]]),
              ("Rent, new leases", th["rent"], "", [(y, r) for y, _, r in D["new"]]),
              ("Rent, renewals", th["rent"], "6 5", [(y, r) for y, _, r in D["renewal"]])]
    ends = []
    for name, col, dash, pts in series:
        d = "".join(("M" if i == 0 else "L") + f"{X(y):.1f},{Y(v):.1f}" for i, (y, v) in enumerate(pts))
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
        for y, v in pts:
            o.append(f'<circle cx="{X(y):.1f}" cy="{Y(v):.1f}" r="5" fill="{col if not dash else th["bg"]}" stroke="{th["bg"] if not dash else col}" stroke-width="2"/>')
        ends.append([Y(pts[-1][1]), name, pts[-1][1], col])
    ends.sort()
    for i in range(1, len(ends)):
        if ends[i][0] - ends[i - 1][0] < 46: ends[i][0] = ends[i - 1][0] + 46
    for yy, name, v, col in ends:
        o.append(f'<text x="{W - R + 16}" y="{yy + 2:.1f}" font-size="19" font-weight="bold" fill="{th["ink"]}">{pct(v)}</text>')
        o.append(f'<text x="{W - R + 16}" y="{yy + 21:.1f}" font-size="16" fill="{th["ink2"]}">{t(name)}</text>')
    o.append(f'<text x="20" y="{H - 8}" font-size="13" fill="{th["ink2"]}">Dubai Land Department open data; figures by Taza (taza.ae)</text>')
    title = "Dubai service charges and rents since 2019"
    desc = "Median change from 2019 in the same apartment buildings. " + "; ".join(
        f"{y}: charge {pct(c)}, new {pct(r)}, renewals {pct(dict((a, b) for a, _, b in D['renewal'])[y])}" for y, c, r in D["new"])
    return svg(W, H, th, title, desc, o)


if __name__ == "__main__":
    write_if_changed(os.path.join(HERE, "Dubai_service_charges_vs_rents_by_base_year.svg"), base_years(THEMES["neutral"]))
    write_if_changed(os.path.join(HERE, "Dubai_service_charges_vs_rents_since_2019.svg"), since_2019(THEMES["neutral"]))
    for mode in ("light", "dark"):
        write_if_changed(os.path.join(ROOT, "img", f"base-years-{mode}.svg"), base_years_readme(THEMES[mode]))
        write_if_changed(os.path.join(ROOT, "img", f"since-2019-{mode}.svg"), since_2019_readme(THEMES[mode]))
