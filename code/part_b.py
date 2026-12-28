import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import fmt
from part_a import build

# Part B: state-level view of the Tier-2 pool and the indicator correlation check.
INDICATORS = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]

if __name__ == "__main__":
    joined, tier2, ra, fp = build()
    # One row per state, sorted by mean growth (highest first).
    state_table = pd.DataFrame({
        "districts": tier2.groupby("state")["district_id"].count(),
        "mean_growth_pct": tier2.groupby("state")["growth_pct"].mean(),
        "mean_literacy_pct": tier2.groupby("state")["literacy_pct"].mean(),
        "mean_internet_pct": tier2.groupby("state")["internet_users_pct"].mean(),
    }).sort_values(by="mean_growth_pct", ascending=False)
    state_table.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")

    # Correlation matrix of the four indicators.
    corr = tier2[INDICATORS].corr()
    corr.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")

    by_lit = state_table.sort_values(by="mean_literacy_pct", ascending=False)
    by_int = state_table.sort_values(by="mean_internet_pct", ascending=False)

    # List every pair whose correlation is above 0.70 in absolute value.
    pairs = []
    for i in range(len(INDICATORS)):
        for j in range(i + 1, len(INDICATORS)):
            a, b = INDICATORS[i], INDICATORS[j]
            if abs(corr.loc[a, b]) > 0.70:
                pairs.append("%s & %s" % (a, b))

    # Results, in the key order the brief fixes.
    res = {
        "state_count_tier2": len(state_table),
        "top_state_by_growth": state_table.index[0],
        "top_state_growth_pct": state_table.iloc[0]["mean_growth_pct"],
        "top_state_by_literacy": by_lit.index[0],
        "top_state_literacy_pct": by_lit.iloc[0]["mean_literacy_pct"],
        "top_state_by_internet": by_int.index[0],
        "top_state_internet_pct": by_int.iloc[0]["mean_internet_pct"],
        "corr_growth_literacy": corr.loc["growth_pct", "literacy_pct"],
        "corr_growth_internet": corr.loc["growth_pct", "internet_users_pct"],
        "corr_literacy_internet": corr.loc["literacy_pct", "internet_users_pct"],
        "corr_internet_income": corr.loc["internet_users_pct", "per_capita_income_inr"],
        "corr_literacy_income": corr.loc["literacy_pct", "per_capita_income_inr"],
        "pairs_above_0_70": "; ".join(pairs) if pairs else "none",
        "pairs_above_0_70_count": len(pairs),
    }
    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in res.items():
            f.write("%s = %s\n" % (k, fmt(v)))
    print("part_b done:", len(res), "keys")
