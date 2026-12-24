# %% [markdown]
# # Dubai service charges vs rents: starter notebook
#
# How the service charge and the rent moved in the same Dubai apartment buildings from every base year 2019 to 2025,
# from Dubai Land Department open data, counted by [Taza](https://taza.ae/). City figures only.
#
# GitHub: [taza-ae/dubai-service-charges-vs-rents](https://github.com/taza-ae/dubai-service-charges-vs-rents) ·
# Interactive chart: [taza-ae.github.io/dubai-service-charges-vs-rents](https://taza-ae.github.io/dubai-service-charges-vs-rents/) ·
# Service charge, rent and yield of each building: [taza.ae](https://taza.ae/)

# %%
import glob

import matplotlib.pyplot as plt
import pandas as pd

RELEASE = "v1.0.3"


def table(name):
    """Find a CSV of the dataset on Kaggle; elsewhere read it from the GitHub release."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    if hits:
        return pd.read_csv(hits[0])
    return pd.read_csv(f"https://raw.githubusercontent.com/taza-ae/dubai-service-charges-vs-rents/{RELEASE}/data/{name}")


summary = table("summary.csv")
lines = table("city_lines.csv")
summary[summary.contract_type == "new"][["base_year", "buildings", "charge_change_pct", "rent_change_pct", "gap_pts"]]

# %% [markdown]
# ## The base year decides the story
# Change to 2026 from each base year: the charge stays in a narrow band, the rent swings.

# %%
fig, ax = plt.subplots(figsize=(8, 4.5))
for kind, style in (("new", "o-"), ("renewal", "o--")):
    s = summary[summary.contract_type == kind]
    ax.plot(s.base_year, s.rent_change_pct, style, color="#008C7E", label=f"Rent, {kind}")
s = summary[summary.contract_type == "new"]
ax.plot(s.base_year, s.charge_change_pct, "o-", color="#D9541E", label="Service charge")
ax.axhline(0, color="#999", lw=1)
ax.set_xlabel("Base year")
ax.set_ylabel("Change to 2026, %")
ax.legend(frameon=False)
ax.set_title("Dubai: change in service charge and rent to 2026, same buildings")
plt.show()

# %% [markdown]
# ## Year by year from 2019

# %%
l = lines[(lines.base_year == 2019)]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(l[l.contract_type == "new"].year, l[l.contract_type == "new"].charge_change_pct, "o-", color="#D9541E", label="Service charge")
ax.plot(l[l.contract_type == "new"].year, l[l.contract_type == "new"].rent_change_pct, "o-", color="#008C7E", label="Rent, new leases")
ax.plot(l[l.contract_type == "renewal"].year, l[l.contract_type == "renewal"].rent_change_pct, "o--", color="#008C7E", label="Rent, renewals")
ax.axhline(0, color="#999", lw=1)
ax.set_ylabel("Change from 2019, %")
ax.legend(frameon=False)
plt.show()

# %% [markdown]
# Source: Taza (https://taza.ae), dubai-service-charges-vs-rents. Records: Dubai Land Department open data.
