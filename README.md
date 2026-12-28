# India Tier-2 Opportunity Map

A shortlist of ten Tier-2 districts for a consumer-brand launch. The data is simulated.

## The answer

Ten districts across 5 states. **6 stay in the top ten under all four weightings**; the other 4 are borderline.

| Rank | ID | District | State | Score | Under all four weightings |
|---|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 | Stable |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 | Stable |
| 3 | 1150 | Surnagar | Kerala | 1.5521 | Stable |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 | Stable |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 | Stable |
| 6 | 1148 | Devganj | Kerala | 1.1946 | Stable |
| 7 | 1210 | Bhaur | Odisha | 1.0724 | Borderline |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 | Borderline |
| 9 | 1142 | Laknagar | Kerala | 0.9229 | Borderline |
| 10 | 1167 | Ramwada | Punjab | 0.8868 | Borderline |

Score = 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet. Income is not weighted.

## How to run

Run from the repository root with Python 3.9 or newer.

```bash
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

## Data fingerprint

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Cleaning rules

| # | Rule | Why it is reasonable |
|---|---|---|
| 1 | Drop exact duplicate rows | A district listed twice would be counted twice in every count, average and ranking. |
| 2 | Count the defects | Counting after removing duplicates, but before any repair, records how many defects the data really had. |
| 3 | Standardise state names | One state spelled many ways would split into several states and break the state view; after this step there are exactly 12 states. |
| 4 | Replace literacy above 100 with the valid median | A percentage above 100 is impossible, so it is replaced with the median, which is not pulled by extreme values. |
| 5 | Fill blank internet and smartphone values with the observed mean | Filling a blank with the observed mean keeps the district in the analysis without adding new information or changing the column's average. |
| 6 | Inner join on district_id | A district can be scored only if it has both demographic and digital data, and the rows lost are counted, not hidden. |
| 7 | Drop zero 2021 population | A zero population is a recording error, not a real 100% fall, so any growth rate worked out from it would be false. |
| 8 | Derive growth_pct | Percentage growth makes districts of different sizes comparable. |
| 9 | Keep the Tier-2 pool | The launch question is about Tier-2 districts only. |

The median of valid literacy values is computed before any value is replaced. The internet and smartphone means are computed before any blank is filled.

## Where to find things

| Part | Code | Results | Written answers |
|---|---|---|---|
| A | `code/part_a.py` | `outputs/part_a_results.txt` | `docs/kpi_tree.md`, `docs/data_dictionary.md` |
| B | `code/part_b.py` | `outputs/part_b_results.txt`, two CSVs | `docs/part_b_findings.md` |
| C | `code/part_c.py` | `outputs/part_c_results.txt`, one CSV | `docs/part_c_findings.md` |
| D | none | none | `docs/chart_spec.md`, `docs/executive_memo.md`, `agent/` |

## AI-help note

I wrote the raw code. Claude, an AI assistant, helped fix, organise and comment it.
