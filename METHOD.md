# Method

How the city lines in `data/` are made, what they leave out, and how to check them without our building link.

## 1. Sources

| Register | Publisher | File used | Period read |
|---|---|---|---|
| Owners Association Service Charges | Dubai Land Department, [Dubai Data portal](https://data.dubai/) | file of 22 September 2026 | budget years 2019 to 2026 |
| Rent Contracts (Ejari) | Dubai Land Department, Dubai Data portal | file of 11 December 2026 | contracts starting 1 January 2019 to 11 December 2026 |

Both are published under the Dubai Open Data Licence. The year 2026 of the rent register is a part year (to 11 December).

## 2. The two figures

**Service charge.** The yearly charge for homes in the building's registered budget, in AED per sq ft, counted the way the DLD
service-charge index states it. Charges billed by use, such as the cooling of the flat itself, are not in it. A budget year
counts only when the building has a full budget for it.

**Rent.** Median yearly rent per sq ft of Ejari contracts for flats (property type Flat or Studio, usage Residential, one
property per contract), with entries that cannot be the yearly rent of one flat left out. A contract belongs to the calendar
year in which it starts. **New contracts and renewals are told
apart by the register's own field `contract_reg_type_en` (values `New` and `Renew`)**; "all contracts" takes both together.

## 3. The same buildings through time

For each base year (2019 to 2025) and each contract type, the set is every building that has:

- a service-charge budget in **every** year from the base year to 2026, and
- enough flat contracts of that type for a median in **every** year from the base year to 2026.

The set is fixed for that line: no building enters or leaves between the base year and 2026. Its size is in
`data/summary.csv` (`buildings`) and shown under the interactive chart. The set changes with the base year, because fewer
buildings have a budget and enough contracts in every year of a longer run (256 buildings for new leases from 2019, 652
from 2025).

**City line** for year *y* = median, over the buildings in the set, of (figure in *y* ÷ figure in the base year) − 1.
Charge and rent are both medians over the same buildings, so the two lines can be compared directly. Each building weighs
the same; a contract-weighted version is in `data/robustness.csv`.

2019 is the first base year: the service-charge register has budgets for very few buildings before 2019.

Also in `data/summary.csv`, for each line: the share of buildings in which the charge rose faster than the rent; the share
in which the charge fell; median levels in AED per sq ft in the base year and in 2026; the median amount added per sq ft;
and the charge as a share of the rent (median of the per-building ratio). A 90% interval of the gap between rent and charge
comes from 400 bootstrap draws of buildings.

## 4. What is ours and is not published

The service-charge register and the rent register do not name buildings the same way. **Tying service-charge groups to buildings is Taza's own work, and
neither the link, nor the list of buildings, nor any building's figure is published here.** The figures of a single building
are on its page on [taza.ae](https://taza.ae/).

## 5. How a reader can check this without our link

`scripts/open_recount.py` needs only the two open files and the Python standard library. It does not link the registers:

- **Charge side:** every Residential property group of the service-charge register with a full budget in every year from
  the base year to 2026; median change. This needs no link at all.
- **Rent side:** cells of DLD area × the register's property sub-type (studio, 1 bed, ...) × contract type, kept when they
  have 30 or more contracts in every year; median change of the cells' median rent per sq ft. With `--freehold-only`, only
  contracts with `is_free_hold` = 1, which is where owners' associations and service charges exist.

Its output is in `results/` and beside the main figures in `data/robustness.csv`. The charge side lands close to the main
figures (+17.2% from 2019 against +16.0%). For freehold renewals the rent side lands close too (+22.3% against +21.5%).
For new leases it runs higher (+46.1% against +33.1% from 2019), because an area-and-size cell is not a fixed set of
buildings: new towers that enter a cell lift its median. Which of rent and charge rose more comes out the same as in the
main figures for 13 of the 14 base-year and contract-type pairs; the 14th (renewals from 2025) is a near tie both ways.
Over all flats, freehold or not, renewals rose much less, because older single-owner buildings, which have no service
charge, are then included.

## 6. Tests of the building set (all in `data/robustness.csv`)

| Test | What changes |
|---|---|
| `base_and_end_year_only` | buildings need data only in the base year and 2026, not every year between |
| `min_5_contracts`, `min_15_contracts` | a lower and a higher minimum of contracts a year |
| `contract_weighted` | buildings weighted by their contracts (mean of log changes) instead of equally |
| `no_charge_jumps` | buildings whose charge ever jumped up or down in one year are left out |
| `end_2025_instead_of_2026` | the same set, read in 2025, as 2026 is a part year |
| `second_building_set` | a second set of buildings, built independently of the main one |
| `charge_all_buildings_with_history` | the charge line over every building with a budget history, with no rent condition |
| `open_recount_*` | the join-free recount of section 5 |

Every figure of `data/` was also computed twice, by two separately written programs reading the raw files; they agree to
the decimal.

## 7. Limits

1. **Which buildings.** The set is apartment buildings with an owners' association budget and enough registered contracts
   in every year. That leans towards freehold towers built in the last twenty years. Older rental stock with
   a single owner has no service charge and is not in it.
2. **2026 is a part year** (contracts to 11 December); 2026 budgets are those filed by September 2026. Comparing January to
   November of both years gives −6.4% instead of −6.3% for new leases from 2025. The year is uneven: +4.7% in the first
   quarter against the same months of 2025, −10.8% in October and November.
3. **Medians of buildings, not of homes.** A small building counts as much as a large one.
4. **Rent per sq ft mixes sizes.** Within one building, a change in the mix of flats let in a year moves its median.
5. **Charges are budgets**, as filed in the register, not what owners finally paid.
6. **The charge is about 15 to 20% of the rent** in these buildings, so a 16% rise in the charge moves an owner's net
   income by about 3% of the rent. The percentages in this repository compare the two figures' own changes.
7. **These buildings, not all of Dubai.** Across the city, comparing the same areas and flat sizes, new-lease rents were 1.0%
   lower in January to October 2026 than in the same months of 2025, and 7.4% higher than in 2024. In the buildings followed
   here the changes to 2026 are −6.3% and +0.2%.
8. **Not a city rent index.** From 2025 to 2026 the official Residential Rent Price Index (Dubai Data and Statistics
   Establishment) shows +6.7% for new flat leases, where this set of buildings shows −6.3%. The index behaves like a
   twelve-month average and covers the whole city. That averaging is inferred by rebuilding the index from the rent register,
   not stated by its publisher. It accounts for about half of the gap; 1.8 of the 13.0 points stay unexplained.
9. Not investment advice; figures from public records, not a valuation.
