# KPI tree: launch attractiveness of the shortlist

## North Star
**Launch attractiveness of the shortlist** = mean weighted score of the ten shortlisted districts = 12.8126 / 10 = **1.2813**.
(Source: the sum of the ten `score` values in `outputs/part_c_top10.csv`.)
Owner: Head of Strategy.

## Influencing metrics (they move the North Star)

| Metric | Formula or column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Mean growth z-score | mean of `z_growth` over the ten rows of `outputs/part_c_top10.csv` | 1.5227 | Faster-growing shortlisted districts raise this, and it carries weight 0.40. | Market Expansion Manager |
| Mean literacy z-score | mean of `z_literacy` over the same ten rows | 1.2624 | More literate shortlisted districts raise this, and it carries weight 0.30. | Consumer Insights Manager |
| Mean internet z-score | mean of `z_internet` over the same ten rows | 0.9782 | Better-connected shortlisted districts raise this, and it carries weight 0.30. | Digital and E-commerce Lead |

The three metrics reproduce the North Star: 0.40 x 1.5227 + 0.30 x 1.2624 + 0.30 x 0.9782 = 0.6091 + 0.3787 + 0.2935 = 1.2813.

Raising the Tier-2 pool means (`tier2_mean_growth_pct` = 11.3003, `tier2_mean_literacy_pct` = 75.5271, `tier2_mean_internet_pct` = 27.3951) would not raise the North Star, because z-scores are centred on the pool means, so the pool means set the zero point and only a district's position relative to them moves its score.

## Guardrails (must not be harmed while pushing the North Star)

| Guardrail | Current value | How pushing the North Star could damage it | Owner |
|---|---|---|---|
| Purchasing power: `tier2_mean_income_inr` | INR 85338.1682 (Tier-2 pool mean) | Income has no weight in the score, so chasing a high score could pick districts where shoppers cannot afford the product. | Pricing Manager |
| Share of imputed internet values: `blank_internet / economy_rows` | 14 / 246 = 0.0569 | Internet use carries 0.30 of the score, so leaning on districts whose value was filled with the mean makes the score rest on a guess. | Data Analytics Lead |
| Districts lost: `economy_only_rows` and districts dropped in step 7 (`inner_merge_rows - rows_after_dropping_zero_population`) | 10 lost to the join; 236 - 234 = 2 dropped for zero 2021 population | Pushing for a cleaner, stronger list could quietly remove awkward districts and narrow the choice. | Data Quality Owner |

## What kind of tree is this?
The tree is mainly descriptive, because it shows how the shortlisted districts compare on the data; Part C adds a prescriptive step by turning the score into a ranked list with stable and borderline districts, but it does not predict sales.
