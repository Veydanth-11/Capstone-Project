# Chart specification (three charts, none drawn)

Lie factor = size of the effect shown in the graphic divided by size of the effect in the data. A lie factor above 1 means the chart exaggerates.

## Chart 1. The shortlist

1. **Question:** Which ten Tier-2 districts score highest, and how close is the tenth to the rest?
2. **Chart type and why:** Horizontal bar chart. Rule: comparison, because it shows one value per category, ranked.
3. **Axes:** Vertical axis: district name with state, rank 1 at the top. Horizontal axis: weighted score, in z-score units (no percent or INR), from 0 to 2.
4. **Baseline:** Zero. All ten scores are positive, and bar length stands for the value. A baseline above zero would make rank 10 look far smaller than rank 1 (lie factor above 1).
5. **Colour:** Hue shows the category (state), using five colours from a colour-blind-friendly palette (Okabe-Ito), with no rainbow. A black outline marks the six Safe districts.

| Rank | District | State | Score | Status |
|---|---|---|---|---|
| 1 | Jainagar | West Bengal | 1.9207 | Safe |
| 2 | Jaigarh | Tamil Nadu | 1.5845 | Safe |
| 3 | Surnagar | Kerala | 1.5521 | Safe |
| 4 | Shivgarh | Kerala | 1.3984 | Safe |
| 5 | Devora | Tamil Nadu | 1.2279 | Safe |
| 6 | Devganj | Kerala | 1.1946 | Safe |
| 7 | Bhaur | Odisha | 1.0724 | Borderline |
| 8 | Lakpally | Tamil Nadu | 1.0523 | Borderline |
| 9 | Laknagar | Kerala | 0.9229 | Borderline |
| 10 | Ramwada | Punjab | 0.8868 | Borderline |

A dashed line at 0.7915 (the rank 11 score) shows how thin the cut-off is. Source: `outputs/part_c_top10.csv`, `outputs/part_c_results.txt`.

## Chart 2. The state view

1. **Question:** Which states grow fastest across their Tier-2 districts, and does one state stand out?
2. **Chart type and why:** Horizontal bar chart. Rule: comparison, because it shows one value for each of the 12 states, sorted.
3. **Axes:** Vertical axis: state, highest mean growth at the top. Horizontal axis: mean growth, in percent (population growth 2011 to 2021).
4. **Baseline:** Zero. The values run from 9.7468 to 15.7766, so the true ratio between the top and bottom state is 15.7766 / 9.7468 = 1.6186. A baseline above zero would make the top bar look several times the bottom one (lie factor above 1).
5. **Colour:** One hue, with saturation rising with growth (darker means higher), which suits an ordered magnitude. States that appear in the shortlist carry a black outline. No rainbow.

| State | Districts | Mean growth (%) |
|---|---|---|
| Tamil Nadu | 9 | 15.7766 |
| Odisha | 9 | 13.3074 |
| West Bengal | 9 | 12.2599 |
| Madhya Pradesh | 8 | 11.7846 |
| Rajasthan | 9 | 11.0295 |
| Kerala | 9 | 10.8830 |
| Punjab | 9 | 10.7597 |
| Gujarat | 9 | 10.4663 |
| Uttar Pradesh | 9 | 9.9677 |
| Karnataka | 9 | 9.9246 |
| Maharashtra | 9 | 9.7517 |
| Bihar | 9 | 9.7468 |

Source: `outputs/part_b_state_table.csv`.

## Chart 3. How the indicators relate

1. **Question:** Which indicators move together, and which pair would be counted twice if both were weighted?
2. **Chart type and why:** Heatmap of the correlation matrix. Rule: relationship, because it shows how each pair of variables moves together.
3. **Axes:** Both axes list the four indicators: growth_pct, literacy_pct, internet_users_pct, per_capita_income_inr. Each cell shows a correlation coefficient, which has no unit and runs from -1 to 1.
4. **Baseline:** Zero correlation is the neutral midpoint of the colour scale, so no cell is made to look related when it is not. The scale is fixed from -1 to 1, so cells are not stretched to fill the range (lie factor stays at 1).
5. **Colour:** A diverging scale for an ordered magnitude: blue for negative, white at zero, orange for positive, with saturation showing strength. It is colour-blind-friendly, with no red-green and no rainbow. The one cell above 0.70 has a black outline.

| Indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_inr |
|---|---|---|---|---|
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

Source: `outputs/part_b_correlation.csv`.

## Dashboard layout

The three charts sit in a tiled layout, with no floating or overlapping panels. Chart 1 takes the left half at full height because it carries the decision, and Charts 2 and 3 are stacked on the right. Chart 1 acts as the filter for the others: clicking a district's state highlights that state's bar in Chart 2. Chart 3 shows the whole Tier-2 pool, so it stays unchanged when a state is selected. The reader gets one filter, a state selector listing the five states in the shortlist (West Bengal, Tamil Nadu, Kerala, Odisha and Punjab). A note under the dashboard says that the weights are a judgement and that cause is unknown.
