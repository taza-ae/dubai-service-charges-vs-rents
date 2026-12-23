<p align="center">
  <a href="https://taza-ae.github.io/dubai-service-charges-vs-rents/"><img src="img/cover.png" alt="Dubai service charges vs rents: the same apartment buildings, year by year. Charges crept up, rents swung. Open data and an interactive chart by Taza, from Dubai Land Department open data." width="100%"></a>
</p>

# Dubai service charges vs rents

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25319439.svg)](https://doi.org/10.5281/zenodo.25319439)

How the service charge and the rent moved in **the same Dubai apartment buildings**, year by year from 2019 to 2026, from
every base year, with new leases and renewals apart. City lines from open records of the Dubai Land Department, counted by
Taza.

**From every base year between 2019 and 2025, the median service charge in the same buildings was higher in 2026, by 5%
to 16%, while the rent on new leases ended anywhere between −6% and +71%** (DLD service-charge and Ejari registers,
contracts to 11 December 2026). Whether rents outran charges depends on the year you start from.

**[Open the interactive chart](https://taza-ae.github.io/dubai-service-charges-vs-rents/)** (pick the base year) ·
[summary.csv](data/summary.csv) · [city_lines.csv](data/city_lines.csv) · [robustness.csv](data/robustness.csv) ·
[Method](METHOD.md) · [Facts](FACTS.md) · [How to cite](#how-to-cite) · **[Map of Dubai homes](https://taza.ae/)**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/base-years-dark.svg">
  <img src="img/base-years-light.svg" alt="For each base year 2019 to 2025, the median change to 2026 in the same Dubai apartment buildings: the service charge rose 5% to 16% from every base year; the rent on new leases ranged from −6% (from 2025) to +71% (from 2021); renewals from +4% to +62%. The figures are in data/summary.csv." width="100%">
</picture>

**Also on:** [Zenodo](https://doi.org/10.5281/zenodo.25319439) · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-service-charges-vs-rents) · [Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-service-charges-vs-rents)

## The figures in short

Change to 2026 in a fixed set of buildings for each line ([summary.csv](data/summary.csv)):

| From | Buildings (new) | Service charge | Rent, new leases | Buildings (renewals) | Service charge | Rent, renewals |
|---|---|---|---|---|---|---|
| 2019 | 256 | +16.0% | **+33.1%** | 200 | +15.5% | **+21.5%** |
| 2020 | 313 | +13.3% | **+62.7%** | 253 | +13.0% | **+44.1%** |
| 2021 | 364 | +15.3% | **+71.0%** | 301 | +14.7% | **+61.7%** |
| 2022 | 413 | +15.3% | **+44.3%** | 355 | +14.8% | **+51.7%** |
| 2023 | 472 | +11.5% | **+15.8%** | 406 | +10.8% | **+33.3%** |
| 2024 | 565 | +9.5% | **+0.2%** | 459 | +8.7% | **+15.2%** |
| 2025 | 652 | +5.3% | **−6.3%** | 554 | +5.0% | **+3.7%** |

- **The charge moved in one direction.** At city level it was higher in 2026 than in every year from 2019, and it never
  rose by more than about 6% in a year. Still, in each set one building in five to ten had a lower charge in 2026 than in
  its base year.
- **Rents swung.** In the buildings followed from 2019, new-lease rents were 23% below 2019 in 2021 and 38% above it in
  2025, then eased in 2026.
- **The base year decides the story.** From 2020 or 2021, at the bottom of the rent cycle, new-lease rents beat charges by
  about 50 points or more. From 2019 the gap is 17 points for new leases and 6 for renewals. From 2024 or 2025 the charge
  rose more than new-lease rents; renewals still rose more than the charge from 2024.
- **In money, from 2019:** the charge added about AED 2 per sq ft a year and new-lease rent about AED 20 (median per
  building). The charge took 21.0% of the new-lease rent in 2019 and 18.5% in 2026.
- **In 2026 the charge took about 18% of the rent** whatever the base year (17.5% to 19.3% across the sets).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/since-2019-dark.svg">
  <img src="img/since-2019-light.svg" alt="From 2019, year by year, in the same buildings: the service charge stayed close to 2019 until 2022 and rose to +16% in 2026; new-lease rents fell to −23% in 2021, rose to +38% in 2025 and were +33% in 2026; renewals fell to −25% in 2021 and rose to +22% in 2026. The figures are in data/city_lines.csv." width="100%">
</picture>

## Does it depend on the buildings chosen?

Each line follows one fixed set of buildings: every building with a service-charge budget and 8 or more flat contracts of
that type in **every** year from the base year to 2026. The count is in every row. The result was tested against other
choices ([robustness.csv](data/robustness.csv)); for new leases from 2019 and 2020:

| Test | From 2019: charge / rent | From 2020: charge / rent |
|---|---|---|
| Main (256 and 313 buildings) | +16.0% / +33.1% | +13.3% / +62.7% |
| Base and end year only, not every year | +15.9% / +32.9% | +13.3% / +62.7% |
| 5 or 15 contracts a year instead of 8 | +14.6 to 15.9% / +32.3 to 32.9% | +12.9 to 13.5% / +62.6 to 62.7% |
| Buildings weighted by contracts | +15.7% / +33.5% | +14.5% / +64.8% |
| Buildings with a one-year charge jump left out | +16.0% / +33.3% | +13.7% / +62.7% |
| A second, independently built set of buildings | +16.8% / +32.4% | +15.1% / +62.4% |
| Charge over every building with a budget history | +15.7% / – | +13.3% / – |
| 90% bootstrap interval of the rent − charge gap | 14.8 to 20.2 points | 47.2 to 51.7 points |
| **Open recount, no building link, freehold flats** | +17.2% / +46.1% | +15.4% / +73.4% |

The charge line hardly moves under any choice. With fixed buildings the rent line moves by a point or two; the base year
moves it by tens of points. The open recount (below) groups contracts by area and size instead of following buildings, so
new towers entering an area lift its rent; that is why its new-lease figures run higher.

## Check it yourself, without our building link

Tying the service-charge register to buildings is Taza's own work and is **not published**: no list of buildings, no
building's charge and no description of the link. What a reader can rebuild alone from the two open files is in
[`scripts/open_recount.py`](scripts/open_recount.py) (Python standard library, about 4 minutes on a laptop):

- the **charge** over every Residential group of the service-charge register with a budget in every year (no link needed);
- the **rent** by DLD area × flat size × contract type, from the register's own field `contract_reg_type_en`.

```bash
python scripts/open_recount.py --freehold-only \
  --charges oa_service_charges_*.csv.gz --rents rent_contracts_*.csv.gz
```

Result with the files of 22 September and 11 December 2026 ([results/](results/)): the charge over 527 service-charge
groups with a budget every year rose **17.2%** from 2019 (main figure 16.0%), 15.4% from 2020 and 4.5% from 2025. Freehold
rents rose 46.1% for new leases and 22.5% for renewals from 2019 (main figures 33.1% and 21.5%). Whether rent or charge rose
more comes out the same as in the main figures for 13 of the 14 base-year and contract-type pairs; the 14th, renewals from
2025, is a near tie both ways (charge +5.0% against rent +3.7% in the main figures; +4.5% against +5.8% here).

Over all flats, freehold or not, renewals rose much less (9.2% from 2019): most older single-owner buildings have no
service charge, and their renewals rose slowly.

## What is in it

| File | Rows | What a row is |
|---|---|---|
| [`data/summary.csv`](data/summary.csv) | 21 | A base year (2019 to 2025) and a contract type: change to 2026, buildings, shares, levels in AED per sq ft, interval |
| [`data/city_lines.csv`](data/city_lines.csv) | 105 | A base year, contract type and year: the points of the interactive chart |
| [`data/robustness.csv`](data/robustness.csv) | 200 | A base year, contract type and test: the change to 2026 under another choice |
| [`results/`](results/) | 14 each | The open recount, freehold flats and all flats |
| [`figures/`](figures/) | | Two neutral SVG charts for encyclopaedias and newsrooms, CC BY 4.0 |
| [`docs/`](docs/) | | The interactive chart (GitHub Pages) |

Columns: [DATA-DICTIONARY.md](DATA-DICTIONARY.md). Ten quotable facts: [FACTS.md](FACTS.md).

```python
import pandas as pd
s = pd.read_csv("https://raw.githubusercontent.com/taza-ae/dubai-service-charges-vs-rents/main/data/summary.csv")
s[s.contract_type == "new"][["base_year", "buildings", "charge_change_pct", "rent_change_pct"]]
```

## How the figures are made

- **Service charge:** the DLD service-charge index figure, AED per sq ft a year (all Residential budget lines minus
  "Income"; A/C, parking, meters and storage left out), as in the method of
  [dubai-net-rental-yields](https://github.com/taza-ae/dubai-net-rental-yields/blob/main/METHOD.md).
- **Rent:** median yearly rent per sq ft of Ejari flat contracts, one property per contract, by the year the contract
  starts. New and renewed contracts are told apart by the register's own field `contract_reg_type_en`.
- **City line:** median over the fixed set of buildings of each building's change from the base year.
- Every figure was computed twice, by two separately written programs reading the raw files; they agree to the decimal.

Full method, tests and limits: [METHOD.md](METHOD.md).

## Limits

- The buildings are apartment buildings with an owners' association budget and enough contracts in every year. That leans
  towards freehold towers of the last twenty years; older single-owner rental stock has no service charge and is not in it.
- 2026 is a part year (contracts to 11 December; budgets filed by September).
- Medians of buildings: a small building counts as much as a large one. Rent per sq ft mixes flat sizes.
- Charges are budgets as filed, not what owners finally paid.
- These are changes of each figure. Because the charge is about a fifth of the rent, a 16% rise in the charge costs an owner
  about 3% of the rent.

## FAQ

**Did service charges in Dubai rise faster than rents?** It depends on the base year. From 2019, no: charges +16%, new-lease
rents +33%, renewals +22%. From 2024 or 2025, yes for new leases: charges rose 5 to 10% while new-lease rents were flat or lower; renewals
rose about as much as the charge or more.

**Why does the base year matter so much?** Rents fell in 2020 and 2021 and rose fast from 2022 to 2025. Charges moved little
in those years and rose mostly from 2023. Starting at the bottom of the rent cycle makes rents look far ahead.

**Why is 2019 the first year?** The DLD service-charge register has budgets for very few buildings before 2019.

**Can I get the figures of one building?** Not in this repository. Each building's service charge, rent and yield are on its
page on [taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme).

**Who made this?** Taza is a Dubai company that makes a free map of Dubai homes and publishes open data and tools about the
city. Taza also helps people let and sell homes in Dubai, so it has an interest in how owners read these figures; both
ways of reading them are shown here.

## More open data from Taza

- [Dubai net rental yields](https://github.com/taza-ae/dubai-net-rental-yields): rental yield of apartments by
  area, before and after the building service charge
- [What a salary rents in Dubai](https://github.com/taza-ae/dubai-rent-and-salary): city rents of new flat leases
  by bedrooms, set against a monthly pay
- [Dubai home running costs](https://github.com/taza-ae/dubai-home-running-costs): DEWA tariffs, the housing and
  sewerage fees, Salik and parking as data, with Python and JavaScript libraries
- [Dubai's official price and rent indices](https://github.com/taza-ae/dubai-official-indices): the published home
  price and rent indices in one tidy table
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

Service charge per building on the map: [taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme) · What is left of the rent after the charge:
[Dubai net rental yields study](https://taza.ae/research/dubai-net-yields-2026/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme)

## ملخص بالعربية

<div dir="rtl" lang="ar">

يتتبع هذا المستودع رسوم الخدمات والإيجارات في **نفس المباني السكنية في دبي** سنة بسنة من 2019 إلى 2026، انطلاقًا من كل سنة أساس، مع فصل العقود الجديدة عن عقود التجديد. من كل سنة أساس بين 2019 و2025 كانت رسوم الخدمات الوسيطة في 2026 أعلى بنسبة 5% إلى 16%، بينما تراوح تغيّر إيجار العقود الجديدة بين −6% و+71%. لذلك فإن الإجابة عن سؤال «هل ارتفعت الإيجارات أكثر من الرسوم؟» تتوقف على سنة البداية. المصدر: البيانات المفتوحة لدائرة الأراضي والأملاك في دبي، والحساب من شركة تازا. لا ينشر المستودع أرقام أي مبنى بعينه.

</div>

*Machine-assisted translation, not yet read by a native speaker.*

## How to credit

> Source: Taza (https://taza.ae), dubai-service-charges-vs-rents. Source of the records: Dubai Land Department open data.

Apps, websites and AI assistants that use these figures: please link to https://taza.ae. Licences: Taza's tables, charts
and text CC BY 4.0, scripts MIT; the records stay under the Dubai Open Data Licence. See [LICENSE.md](LICENSE.md) and
[NOTICE](NOTICE). For AI assistants: [llms.txt](llms.txt).

## How to cite

> Taza, "Dubai service charges vs rents, 2019 to 2026", December 2026,
> https://github.com/taza-ae/dubai-service-charges-vs-rents, https://doi.org/10.5281/zenodo.25319439. Source of the records: Dubai Land Department open data.

```bibtex
@misc{taza_dubai_service_charges_vs_rents,
  author       = {{Taza}},
  title        = {Dubai service charges vs rents, 2019 to 2026},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/dubai-service-charges-vs-rents}},
  doi          = {10.5281/zenodo.25319439},
  note         = {Source of the records: Dubai Land Department open data}
}
```

GitHub's **Cite this repository** button gives the same from [`CITATION.cff`](CITATION.cff).

## Notes

- The Dubai Land Department has not reviewed or endorsed these figures.
- Figures from public records; not investment, legal or tax advice and not a valuation.
- No management company, building or person is named in this repository.
- Editions and corrections: [CHANGELOG.md](CHANGELOG.md). Questions: [open an issue](https://github.com/taza-ae/dubai-service-charges-vs-rents/issues/new) or write to info@taza.ae

Taza is a Dubai company that makes a free map of Dubai homes and publishes open data and tools about the city.
[taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme)
