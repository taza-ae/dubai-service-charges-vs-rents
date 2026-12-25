<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/dubai-service-charges-vs-rents"><img src="img/cover.png" alt="Dubai service charges vs rents: the same apartment buildings, year by year. Charges crept up, rents swung. Dubai Land Department open data. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Dubai service charges vs rents, 2019 to 2026

How the building service charge and the rent moved in **the same Dubai apartment buildings**, year by year, from every
base year 2019 to 2025, with new leases and renewals apart. City figures from Dubai Land Department open data (the owners'
association service-charge register and the Ejari rent register), counted by [Taza](https://taza.ae/).

**From every base year between 2019 and 2025, the median service charge was higher in 2026, by 5% to 16%, while the rent on
new leases in those buildings ended between −6% and +71%.** Whether rents outran charges depends on the year you start from.

**[Interactive chart](https://taza-ae.github.io/dubai-service-charges-vs-rents/)** · **[Map of Dubai homes](https://taza.ae/)** ·
[GitHub]({{GITHUB_URL}}) (method, tests, open recount script) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-service-charges-vs-rents)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-service-charges-vs-rents)<!--/kaggle-->

## In short

<!--hf-->
<p align="center"><img src="img/base-years-light.svg" alt="For each base year 2019 to 2025, the median change to 2026 in the same Dubai apartment buildings: service charge, rent on new leases and rent on renewals. The same figures are in data/summary.csv." width="100%"></p>
<!--/hf-->

- **Charges crept up.** The city line stayed close to its 2019 level until 2022, then rose every year.
- **Rents swung.** In the buildings followed from 2019, new-lease rents were 23% down in 2021 and 38% up in 2025.
- **These buildings, not all of Dubai.** Our set shows −6.3% from 2025 and +0.2% from 2024. The same kind of count across the
  whole city, by area and flat size, gives −1.0% and +7.4% (January to October of each year).
- **The base year decides the story.** From 2020 or 2021 rents beat charges by about 50 points or more; from 2024 or 2025
  the charge rose more than new-lease rents.

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}). Service-charge register file of 22 September 2026, Ejari contracts
to 11 December 2026.

{{TABLE:data/summary.csv:base_year=From,contract_type=Contracts,buildings=Buildings,charge_change_pct=Service charge %,rent_change_pct=Rent %}}

## Files

| File | Rows | What a row is |
|---|---|---|
| `data/summary.csv` | {{ROWS:data/summary.csv}} | A base year and contract type: change to 2026, buildings, shares, levels, interval |
| `data/city_lines.csv` | {{ROWS:data/city_lines.csv}} | A base year, contract type and year: one point of a city line |
| `data/robustness.csv` | {{ROWS:data/robustness.csv}} | The change to 2026 under another choice of buildings, or without a building link |
| `results/open_recount_*.csv` | | Recount from the two open files alone, freehold flats and all flats |

Each line follows a fixed set of buildings with a service-charge budget and enough contracts of the type in every year. The
link from the service-charge register to buildings is Taza's own and is not published; no building's figures are included.
Method and limits: `METHOD.md`. Columns: `DATA-DICTIONARY.md`. Ten quotable facts: `FACTS.md`.

## Load it

<!--hf-->
```python
from datasets import load_dataset

summary = load_dataset("{{HF_ID}}/dubai-service-charges-vs-rents", "summary", split="train").to_pandas()
summary[summary.contract_type == "new"][["base_year", "buildings", "charge_change_pct", "rent_change_pct"]]
```

Tables (configs): `summary` (default), `city_lines`, `robustness`.
<!--/hf-->
<!--kaggle-->
```python
import glob
import pandas as pd

summary = pd.read_csv(glob.glob("/kaggle/input/**/summary.csv", recursive=True)[0])
summary[summary.contract_type == "new"][["base_year", "buildings", "charge_change_pct", "rent_change_pct"]]
```

A starter notebook with charts is in the **Code** tab.
<!--/kaggle-->

## FAQ

**Did service charges in Dubai rise faster than rents?**

It depends on the base year. From 2019, no: charges +16%, new-lease rents +33%, renewals +22%. From 2024 or 2025, yes for
new leases in these buildings: charges rose 5 to 10% while new-lease rents were flat or lower.

**How much of the rent does the service charge take?**

About 18% in 2026, in every set of buildings followed here.

**Can I get the figures of one building?**

Not in these tables. Each building's service charge, rent and yield are on its page on [taza.ae](https://taza.ae/).

## Credit

{{CREDIT}}. Name the Dubai Land Department as the source of the records. Taza: the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best. Taza also helps people let and sell homes in Dubai.
Not investment advice.

To cite: Taza, "Dubai service charges vs rents in the same apartment buildings",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_dubai_service_charges_vs_rents,
  author       = {{Taza}},
  title        = {Dubai service charges vs rents in the same apartment buildings},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-service-charges-vs-rents}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), dubai-service-charges-vs-rents}
}
```

## ملخص بالعربية

<div dir="rtl" lang="ar">

تتبع هذه الجداول رسوم الخدمات والإيجارات في **نفس المباني السكنية في دبي** سنة بسنة من 2019 إلى 2026، مع فصل العقود الجديدة عن عقود التجديد. من كل سنة أساس بين 2019 و2025 كانت رسوم الخدمات الوسيطة في 2026 أعلى بنسبة 5% إلى 16%، بينما تراوح تغيّر إيجار العقود الجديدة في هذه المباني بين −6% و+71%. المصدر: البيانات المفتوحة لدائرة الأراضي والأملاك في دبي، والحساب من شركة تازا.

</div>

*Machine-assisted translation, not yet read by a native speaker.*

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

## More open data from Taza

- [Dubai net rental yields](https://github.com/taza-ae/dubai-net-rental-yields): rental yield of apartments by area, before
  and after the building service charge
- [What a salary rents in Dubai](https://github.com/taza-ae/dubai-rent-and-salary): city rents of new flat leases by
  bedrooms, set against a monthly pay
- [Dubai's official price and rent indices](https://github.com/taza-ae/dubai-official-indices): the published home price and
  rent indices in one tidy table
- [All open data and tools from Taza](https://taza.ae/open-data/), also on [GitHub](https://github.com/taza-ae)
