import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

# Part A: clean and join the two raw tables, then keep the Tier-2 pool.
SYNONYMS = {"m.p.": "Madhya Pradesh", "u.p.": "Uttar Pradesh",
            "tamilnadu": "Tamil Nadu", "w. bengal": "West Bengal"}


def fix_state(s):
    s = str(s).strip().lower()
    if s in SYNONYMS:
        return SYNONYMS[s]
    return s.title()


def build():
    """Run the nine pinned cleaning steps. Returns (joined table, Tier-2 pool, results dict, fingerprint lines)."""
    demo_raw = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")
    fingerprint = [
        "demographics_raw.csv rows = %d" % len(demo_raw),
        "digital_economy_raw.csv rows = %d" % len(econ),
        "sum of population_2011 = %d" % int(demo_raw["population_2011"].sum()),
        "sum of per_capita_income_inr = %d" % int(econ["per_capita_income_inr"].sum()),
    ]
    r = {}
    r["raw_demographic_rows"] = len(demo_raw)

    # 1. duplicates (demographic table only)
    demo = drop_exact_duplicates(demo_raw)
    r["duplicate_rows"] = len(demo_raw) - len(demo)
    r["demographic_rows_after_dedupe"] = len(demo)

    # 2. count the defects (after dedupe, before any replacement)
    r["distinct_state_spellings_before"] = count_distinct(demo["state"])
    r["distinct_state_after"] = None  # holds line 5 in the results; filled in step 3
    r["impossible_literacy"] = int((demo["literacy_pct"] > 100).sum())
    r["zero_population_2021"] = int((demo["population_2021"] == 0).sum())

    # 3. standardise state
    demo = demo.copy()
    demo["state"] = demo["state"].map(fix_state)
    r["distinct_state_after"] = count_distinct(demo["state"])

    # 4. impossible literacy -> median of valid values (median computed BEFORE replacing)
    med_lit = float(demo[demo["literacy_pct"] <= 100]["literacy_pct"].median())
    r["median_valid_literacy"] = med_lit
    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = med_lit

    # 5. blank digital indicators -> mean of observed values (means computed on the table as read)
    r["blank_internet"] = int(econ["internet_users_pct"].isna().sum())
    r["blank_smartphone"] = int(econ["smartphone_users_pct"].isna().sum())
    mean_int = float(econ["internet_users_pct"].mean())
    mean_smart = float(econ["smartphone_users_pct"].mean())
    r["mean_internet_observed"] = mean_int
    r["mean_smartphone_observed"] = mean_smart
    r["economy_rows"] = len(econ)
    econ = econ.copy()
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_int)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smart)

    # 6. join
    joined = pd.merge(demo, econ, on="district_id", how="inner")
    r["inner_merge_rows"] = len(joined)
    r["economy_only_rows"] = len(econ) - len(joined)

    # 7. zero population
    joined = joined[joined["population_2021"] > 0].copy()
    r["rows_after_dropping_zero_population"] = len(joined)
    r["districts_Tier_1"] = int((joined["city_tier"] == "Tier-1").sum())
    r["districts_Tier_2"] = int((joined["city_tier"] == "Tier-2").sum())
    r["districts_Tier_3"] = int((joined["city_tier"] == "Tier-3").sum())

    # 8. growth
    joined["growth_pct"] = (joined["population_2021"] - joined["population_2011"]) / joined["population_2011"] * 100

    # 9. Tier-2 pool
    tier2 = joined[joined["city_tier"] == "Tier-2"].copy()
    r["tier2_mean_growth_pct"] = float(tier2["growth_pct"].mean())
    r["tier2_mean_literacy_pct"] = float(tier2["literacy_pct"].mean())
    r["tier2_mean_internet_pct"] = float(tier2["internet_users_pct"].mean())
    r["tier2_mean_income_inr"] = float(tier2["per_capita_income_inr"].mean())
    return joined, tier2, r, fingerprint


# Files are written only when this script is run directly, not when imported.
if __name__ == "__main__":
    joined, tier2, r, fingerprint = build()
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")
    with open("outputs/part_a_results.txt", "w") as f:
        for k, v in r.items():
            f.write("%s = %s\n" % (k, fmt(v)))
    print("\n".join(fingerprint))
    print("part_a_results.txt written:", len(r), "keys")
