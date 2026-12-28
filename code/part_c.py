import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import fmt, count_distinct
from part_a import build

# Part C: weights as (growth, literacy, internet). Income is not used.
WEIGHTS = {
    "base": (0.40, 0.30, 0.30),
    "growth": (0.60, 0.20, 0.20),
    "literacy": (0.20, 0.50, 0.30),
    "digital": (0.25, 0.25, 0.50),
}

if __name__ == "__main__":
    joined, tier2, ra, fp = build()
    df = tier2.copy()
    # z-score: distance from the Tier-2 pool mean, in standard deviations.
    df["z_growth"] = (df["growth_pct"] - df["growth_pct"].mean()) / df["growth_pct"].std()
    df["z_literacy"] = (df["literacy_pct"] - df["literacy_pct"].mean()) / df["literacy_pct"].std()
    df["z_internet"] = (df["internet_users_pct"] - df["internet_users_pct"].mean()) / df["internet_users_pct"].std()

    def score(w):
        return w[0] * df["z_growth"] + w[1] * df["z_literacy"] + w[2] * df["z_internet"]

    # Base score; the ten highest form the shortlist.
    df["score"] = score(WEIGHTS["base"])
    ranked = df.sort_values(by="score", ascending=False)
    top10 = ranked.head(10)
    top10[["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]].to_csv(
        "outputs/part_c_top10.csv", index=False, float_format="%.4f")

    # Stability test: which base districts stay in the top ten under each other weight set.
    base_ids = set(top10["district_id"])
    overlap = {}
    stable = set(base_ids)
    for name in ("growth", "literacy", "digital"):
        alt = df.copy()
        alt["s"] = score(WEIGHTS[name])
        alt_top = set(alt.sort_values(by="s", ascending=False).head(10)["district_id"])
        overlap[name] = len(base_ids & alt_top)
        stable &= alt_top
    stable_ids = sorted(int(x) for x in stable)

    # Results, in the key order the brief fixes.
    res = {
        "rank_1_district_id": int(ranked.iloc[0]["district_id"]), "rank_1_score": ranked.iloc[0]["score"],
        "rank_2_district_id": int(ranked.iloc[1]["district_id"]), "rank_2_score": ranked.iloc[1]["score"],
        "rank_3_district_id": int(ranked.iloc[2]["district_id"]), "rank_3_score": ranked.iloc[2]["score"],
        "rank_10_district_id": int(ranked.iloc[9]["district_id"]), "rank_10_score": ranked.iloc[9]["score"],
        "rank_11_score": ranked.iloc[10]["score"],
        "overlap_with_base_growth": overlap["growth"],
        "overlap_with_base_literacy": overlap["literacy"],
        "overlap_with_base_digital": overlap["digital"],
        "stable_in_all_four_count": len(stable_ids),
        "stable_in_all_four_ids": "; ".join(str(i) for i in stable_ids) if stable_ids else "none",
        "top10_states_distinct": count_distinct(top10["state"]),
    }
    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in res.items():
            f.write("%s = %s\n" % (k, fmt(v)))
    print("part_c done:", len(res), "keys")
