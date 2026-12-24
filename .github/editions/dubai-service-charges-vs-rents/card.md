<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/dubai-service-charges-vs-rents"><img src="img/cover.png" alt="Dubai service charges vs rents: the same apartment buildings, year by year. Charges crept up, rents swung. Dubai Land Department open data. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Dubai service charges vs rents, 2019 to 2026

How the building service charge and the rent moved in **the same Dubai apartment buildings**, year by year, from every
base year 2019 to 2025, with new leases and renewals apart. City figures from Dubai Land Department open data (the owners'
association service-charge register and the Ejari rent register), counted by [Taza](https://taza.ae/).

**From every base year between 2019 and 2025, the median service charge was higher in 2026, by 5% to 16%, while the rent on
new leases ended between −6% and +71%.** Whether rents outran charges depends on the year you start from.

**[Interactive chart](https://taza-ae.github.io/dubai-service-charges-vs-rents/)** · **[Map of Dubai homes](https://taza.ae/)** ·
[GitHub]({{GITHUB_URL}}) (method, tests, open recount script) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-service-charges-vs-rents)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-service-charges-vs-rents)<!--/kaggle-->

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

## Credit

{{CREDIT}}. Name the Dubai Land Department as the source of the records. Taza is a Dubai company that makes a free map of
Dubai homes and publishes open data and tools about the city; it also helps people let and sell homes in Dubai.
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
