# Data dictionary

All files are UTF-8 CSV with a header row. Percentages are changes from the base year, rounded to 0.1. "Charge" is the
building service charge in AED per sq ft a year as in the DLD service-charge index; "rent" is the median yearly rent per
sq ft of flat contracts. Every row is a city figure: no file holds a building, project or service-charge group.

## data/city_lines.csv

One row per base year, contract type and year: the city lines drawn in the interactive chart. 105 rows.

| Column | Type | Meaning |
|---|---|---|
| `base_year` | integer | The year the line starts from, 2019 to 2025 |
| `contract_type` | text | `new`, `renewal` or `all`, from the rent register's field `contract_reg_type_en` (`New`, `Renew`, both) |
| `year` | integer | Year of the point, from `base_year` to 2026; 2026 contracts run to 11 December |
| `buildings` | integer | Buildings in the fixed set behind this line (the same in every year of the line) |
| `charge_change_pct` | number | Median change of the service charge from `base_year` to `year`, % |
| `rent_change_pct` | number | Median change of the rent per sq ft from `base_year` to `year`, % |
| `contracts_in_year` | integer | Rental contracts of this type in these buildings that started in `year` |

## data/summary.csv

One row per base year and contract type, from the base year to 2026. 21 rows.

| Column | Type | Meaning |
|---|---|---|
| `base_year`, `end_year`, `contract_type` | | as above; `end_year` is 2026 |
| `buildings` | integer | Buildings in the fixed set |
| `charge_change_pct`, `rent_change_pct` | number | Median change to 2026, % |
| `gap_pts` | number | `rent_change_pct` − `charge_change_pct`, percentage points |
| `gap_low90_pts`, `gap_high90_pts` | number | 90% interval of the gap from 400 bootstrap draws of buildings |
| `buildings_charge_rose_faster_pct` | number | Share of the buildings where the charge rose more than the rent, % |
| `buildings_charge_fell_pct` | number | Share of the buildings where the charge was lower in 2026 than in the base year, % |
| `charge_aed_psf_base`, `charge_aed_psf_end` | number | Median service charge of the set, AED per sq ft a year, base year and 2026 |
| `rent_aed_psf_base`, `rent_aed_psf_end` | number | Median of the buildings' median rent, AED per sq ft a year, base year and 2026 |
| `charge_added_aed_psf`, `rent_added_aed_psf` | number | Median amount added from the base year to 2026, AED per sq ft a year |
| `charge_share_of_rent_base_pct`, `charge_share_of_rent_end_pct` | number | Median of the buildings' charge ÷ rent, %, base year and 2026 |

## data/robustness.csv

The change to 2026 under other choices, to show how much the result depends on the set of buildings. Tests are described in
[METHOD.md](METHOD.md#6-tests-of-the-building-set-all-in-datarobustnesscsv).

| Column | Type | Meaning |
|---|---|---|
| `base_year`, `contract_type` | | as above; `any` for the charge-only test |
| `test` | text | Name of the test; `main` repeats the main figure |
| `buildings_or_cells` | text | Buildings in the set, or for the open recount the number of service-charge groups and of rent cells |
| `charge_change_pct`, `rent_change_pct` | number | Median change to 2026, %; empty where the test has no rent side |

## results/open_recount_freehold.csv, results/open_recount_all_flats.csv

Output of `scripts/open_recount.py`, which needs no link between the registers (see METHOD section 5).

| Column | Meaning |
|---|---|
| `rent_scope` | `freehold` (contracts with `is_free_hold` = 1) or `all flats` |
| `base_year`, `end_year`, `contract_type` | as above |
| `charge_groups` | Residential service-charge groups with a full budget in every year from the base year to the end year |
| `charge_change_pct` | Median change of their charge, % |
| `rent_cells` | DLD area × property sub-type cells with 30+ contracts of this type in every year |
| `rent_change_pct` | Median change of the cells' median rent per sq ft, % |

## docs/data.json

The same figures in one compact file for the interactive chart in `docs/index.html`.
