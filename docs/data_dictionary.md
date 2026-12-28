# Data dictionary

Raw files: `demographics_raw.csv` (8 columns) and `digital_economy_raw.csv` (4 columns). Counts below are from `outputs/part_a_results.txt`.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| demographics | district_id | Unique code of a district; the join key between the two tables | Whole number, 1001 to 1240 | Census Data Team | Unmatched districts: 10 districts exist in the digital-economy table with no demographic record (economy_only_rows = 10), so they are lost in the join. The raw table also has 12 duplicate rows (duplicate_rows = 12) that repeat ids. |
| demographics | state | State the district belongs to | One of 12 states | Census Data Team | Spelled many ways: 19 distinct raw spellings for 12 states (distinct_state_spellings_before = 19), including case and spacing differences, so states would split if not standardised. |
| demographics | district | Name of the district | Text | Census Data Team | Names repeat across states (124 distinct names in the raw table), so the name cannot be used as a key; only district_id identifies a district. |
| demographics | city_tier | Size class of the district's main city | Tier-1, Tier-2 or Tier-3 | Regional Classification Team | The whole analysis depends on this label to choose the Tier-2 pool (107 districts after cleaning); one wrongly tiered district would be scored or left out by mistake. |
| demographics | population_2011 | People recorded in the 2011 census | Whole number of people | Census Data Team | It is the base of the growth rate and is over ten years old, so any error or change in district boundaries changes growth_pct. |
| demographics | population_2021 | Simulated 2021 population estimate | Whole number of people; 0 means not recorded | Census Data Team | Recorded as 0 for 2 districts (zero_population_2021 = 2), which would give a false growth of -100%, so those rows are dropped. |
| demographics | literacy_pct | Share of people who can read and write | Percent, 0 to 100 | Education Statistics Team | Impossible values: 3 rows are above 100 (impossible_literacy = 3) and are replaced with the median of the valid values (75.4000). |
| demographics | urban_pct | Share of the district's people living in urban areas | Percent, 0 to 100 | Census Data Team | It is not used in the score, and the definition of "urban" can differ between sources, so it should not be used as a stand-in for city size. |
| digital economy | district_id | Unique code of a district; the join key to the demographic table | Whole number, 1001 to 1240 and 9000 to 9005 | Digital Economy Data Team | Present in only one file for some districts: 10 rows have no demographic match (economy_only_rows = 10). |
| digital economy | per_capita_income_inr | Average income per person per year | Rupees (INR) per person per year | Income Statistics Team | An average hides differences inside a district, and it overlaps strongly with internet use (correlation 0.8077), so it is not given a weight. |
| digital economy | internet_users_pct | Share of people who use the internet | Percent, 0 to 100 | Digital Economy Data Team | Blank in 14 of 246 rows (blank_internet = 14), filled with the mean of the observed values (27.9530), so those districts look average. |
| digital economy | smartphone_users_pct | Share of people who use a smartphone | Percent, 0 to 100 | Digital Economy Data Team | Blank in 11 of 246 rows (blank_smartphone = 11), filled with the mean of the observed values (25.1102); it is not used in the score. |
