<p align="center">
  <a href="https://taza-ae.github.io/dubai-service-charges-vs-rents/"><img src="img/cover.png" alt="Dubai service charges vs rents: the same apartment buildings, year by year. Charges crept up, rents swung. Open data and an interactive chart by Taza, from Dubai Land Department open data." width="100%"></a>
</p>

# Dubai service charges vs rents

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25319439.svg)](https://doi.org/10.5281/zenodo.25319439)

How the service charge and the rent moved in **the same Dubai apartment buildings**, year by year from 2019 to 2026, with
new leases and renewals apart. Counted by Taza from open records of the Dubai Land Department (DLD).

**From every base year between 2019 and 2025, the median service charge in the same buildings was higher in 2026, by 5%
to 16%, while the rent on new leases in them ended anywhere between −6% and +71%.** Whether rents outran charges depends
on the year you start from.

**[Open the interactive chart](https://taza-ae.github.io/dubai-service-charges-vs-rents/)** · **[Open the map of Dubai homes](https://taza.ae/)** · [summary.csv](data/summary.csv) · [Method](METHOD.md) · [Facts](FACTS.md) · [How to cite](#how-to-cite)

**Also on:** [Zenodo](https://doi.org/10.5281/zenodo.25319439) · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-service-charges-vs-rents) · [Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-service-charges-vs-rents)

<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/base-years-dark.svg">
  <img src="img/base-years-light.svg" alt="For each base year 2019 to 2025, the median change to 2026 in the same Dubai apartment buildings: the service charge rose 5% to 16% from every base year; the rent on new leases ranged from −6% (from 2025) to +71% (from 2021); renewals from +4% to +62%. The figures are in data/summary.csv." width="760">
</picture></p>

## The figures in short

Change to 2026 in the same buildings, contracts to 11 December 2026 ([summary.csv](data/summary.csv)):

| From | Service charge | Rent, new leases | Rent, renewals |
|---|---|---|---|
| 2019 | +16.0% | **+33.1%** | **+21.5%** |
| 2020 | +13.3% | **+62.7%** | **+44.1%** |
| 2021 | +15.3% | **+71.0%** | **+61.7%** |
| 2022 | +15.3% | **+44.3%** | **+51.7%** |
| 2023 | +11.5% | **+15.8%** | **+33.3%** |
| 2024 | +9.5% | **+0.2%** | **+15.2%** |
| 2025 | +5.3% | **−6.3%** | **+3.7%** |

Each row follows its own fixed set: 256 buildings from 2019 to 652 from 2025 for new leases, 200 to 554 for renewals. The charge
is that of the new-lease buildings; in the renewal buildings it is within a point of it.

- **Charges crept up.** The city line stayed close to its 2019 level until 2022, then rose every year, by about 6% at most.
- **Rents swung.** From 2019, new-lease rents were 23% down in 2021, 38% up in 2025, then eased in 2026.
- **These buildings, not all of Dubai.** Our set shows −6.3% from 2025 and +0.2% from 2024. The same kind of count across the
  whole city, by area and flat size, gives −1.0% and +7.4% (January to October of each year).
- **The base year decides the story.** From 2020 or 2021, the bottom of the rent cycle, new-lease rents beat charges by
  about 50 points or more. From 2024 or 2025 the charge rose more than new-lease rents.
- **In money, from 2019:** the charge added about AED 2 per sq ft a year, new-lease rent about AED 20. In 2026 the charge
  took about 18% of the rent.

<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/since-2019-dark.svg">
  <img src="img/since-2019-light.svg" alt="From 2019, year by year, in the same buildings: the service charge stayed close to 2019 until 2022 and rose to +16% in 2026; new-lease rents fell to −23% in 2021, rose to +38% in 2025 and were +33% in 2026; renewals fell to −25% in 2021 and rose to +22% in 2026. The figures are in data/city_lines.csv." width="760">
</picture></p>

## Does it depend on the buildings chosen?

Little. Each line follows one fixed set of buildings. Other sets move both lines by less than two points; giving more weight to
buildings with more contracts moves the rent line by up to seven. The base year moves it by tens of points. New leases,
charge / rent:

| Test | From 2019 | From 2020 |
|---|---|---|
| Main figures | +16.0% / +33.1% | +13.3% / +62.7% |
| Buildings weighted by contracts | +15.7% / +33.5% | +14.5% / +64.8% |
| A second, independently built set of buildings | +16.8% / +32.4% | +15.1% / +62.4% |
| Open recount, no building link, freehold flats | +17.2% / +46.1% | +15.4% / +73.2% |

The open recount groups contracts by area and size, so new towers entering an area lift its new-lease rent. All tests:
[robustness.csv](data/robustness.csv), explained in [METHOD.md](METHOD.md).

## Check it yourself

Tying the service-charge register to buildings is Taza's own work and is **not published**. The direction of the result can
be checked without it, from the two open files alone (Python standard library, about 4 minutes on a laptop):

```bash
python scripts/open_recount.py --freehold-only \
  --charges oa_service_charges_*.csv.gz --rents rent_contracts_*.csv.gz
```

Whether rent or charge rose more comes out the same as in the main figures for 13 of the 14 base-year and contract-type
pairs; the 14th, renewals from 2025, is a near tie both ways. Results: [results/](results/).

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

- **Service charge:** the yearly charge for homes in the building's registered budget, AED per sq ft, counted the way the DLD
  service-charge index states it. Charges billed by use are not in it.
- **Rent:** median yearly rent per sq ft of Ejari flat contracts, by the year the contract starts. New and renewed contracts
  are told apart by the register's own field.
- **City line:** the median, over a fixed set of buildings with data in every year, of each building's change from the base year.
- Every figure was computed twice, by two separately written programs; they agree to the decimal.

**Limits.** The buildings are mostly freehold towers of the last twenty years; older single-owner rental stock has no service
charge and is not in it. 2026 is a part year (contracts to 11 December, budgets filed by September). Charges are budgets as
filed, not what owners finally paid. More in [METHOD.md](METHOD.md).

## FAQ

**Did service charges in Dubai rise faster than rents?** It depends on the base year. From 2019, no: charges +16%, new-lease
rents +33%, renewals +22%. From 2024 or 2025, yes for new leases in these buildings: charges rose 5 to 10% while new-lease
rents were flat or lower.

**The official rent index shows a rise from 2025. Why not here?** The Residential Rent Price Index of the Dubai Data and
Statistics Establishment covers the whole city and behaves like a twelve-month average, so it still carries the rents of
2025. The averaging is our inference from rebuilding the index; the publisher does not state it. See
[METHOD.md](METHOD.md), section 7.

**Why does the base year matter so much?** Rents fell in 2020 and 2021 and rose fast from 2022 to 2025. Charges moved little
in those years and rose mostly from 2023. Starting at the bottom of the rent cycle makes rents look far ahead.

**Why is 2019 the first year?** The service-charge register has budgets for very few buildings before 2019.

**Can I get the figures of one building?** Not in this repository. Each building's service charge, rent and yield are on its
page on [taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme).

**Who made this?** Taza: the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best. Taza also helps people let and sell homes in Dubai, so it has an interest in how owners read these figures; both
ways of reading them are shown here.

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=about)**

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

Studies on taza.ae: [service charges against rents](https://taza.ae/research/dubai-service-charges-against-rents/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme) and
[net rental yields](https://taza.ae/research/dubai-net-yields-2026/?utm_source=github&utm_medium=referral&utm_campaign=dubai-service-charges-vs-rents&utm_content=readme)

## ملخص بالعربية

<div dir="rtl" lang="ar">

يتتبع هذا المستودع رسوم الخدمات والإيجارات في **نفس المباني السكنية في دبي** سنة بسنة من 2019 إلى 2026، انطلاقًا من كل سنة أساس، مع فصل العقود الجديدة عن عقود التجديد. من كل سنة أساس بين 2019 و2025 كانت رسوم الخدمات الوسيطة في 2026 أعلى بنسبة 5% إلى 16%، بينما تراوح تغيّر إيجار العقود الجديدة في هذه المباني بين −6% و+71%. لذلك فإن الإجابة عن سؤال «هل ارتفعت الإيجارات أكثر من الرسوم؟» تتوقف على سنة البداية. المصدر: البيانات المفتوحة لدائرة الأراضي والأملاك في دبي، والحساب من شركة تازا. لا ينشر المستودع أرقام أي مبنى بعينه.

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
