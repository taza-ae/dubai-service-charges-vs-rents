# Changelog

The first number is the edition, the month it was published in; the number in brackets is the release.

## 2026.12 (v1.0.3), 25 December 2026

No change in the main tables.

- README, cards, `FACTS.md`, `llms.txt` and the interactive chart now say that the changes are for the buildings followed, not for
  all of Dubai, and give the count across the city beside them: new-lease rents −1.0% from 2025 and +7.4% from 2024 (January to
  October), against −6.3% and +0.2% in the buildings followed.
- `METHOD.md`: how 2026 runs by quarter, and why the official Residential Rent Price Index shows a rise where these buildings
  show a fall. That the index behaves like a twelve-month average is our inference; its publisher does not state it.
- `METHOD.md` and the README describe the method in general terms. Sources, definitions, the period, the tests of the building
  set and the limits stay.
- `scripts/open_recount.py` no longer trims rents before taking a median, and its results are refreshed. No recount figure for
  freehold flats moves by more than 0.2 points; for all flats, by no more than 1.0.
- README: shorter, with larger charts that can be read on a phone. The year buttons of the interactive chart fit in one row on
  a phone.
- Hugging Face and Kaggle cards: main findings first, how to load the tables, short answers and an Arabic summary.

## 2026.12 (v1.0.2), 24 December 2026

No change in the data.

- Hugging Face and Kaggle cards: the base years are printed as years, 2019 and not 2,019; every file is described and the
  archive on Zenodo is linked.
- The starter notebook reads the tables of the release it came with.
- Checks of the links and of the release number on every push.

## 2026.12 (v1.0.1), 17 December 2026

- First release archived on Zenodo, with a DOI. No change in the data.

## 2026.12 (v1.0.0), 17 December 2026
- First edition. Service-charge register file of 22 September 2026 (budget years 2019 to 2026); Ejari rent register file
  of 11 December 2026 (contracts starting 1 January 2019 to 11 December 2026).
- City lines for every base year 2019 to 2025, new contracts, renewals and all contracts; tests of the building set;
  open recount without a building link.
