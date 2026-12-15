"""Reproduce the Key Findings in the README.

Run from the repo root:  python analysis/key_findings.py
Annual rent = average of StreetEasy monthly median asking rents.
Weighted crime = Felony x3 + Misdemeanor x2 + Violation x1 (same weights as the danger ratio).
Rent tiers = terciles of 2024 precinct median rent.
"""
import pandas as pd

RENT = "data/medianAskingRent.csv"
CRIME = "data/nyc_crime_2015_to_recent.csv"
MERGED = "data/nyc_rent&crime_2015_to_recent.csv"
WEIGHTS = {"FELONY": 3, "MISDEMEANOR": 2, "VIOLATION": 1}


def annual(df, year):
    cols = [c for c in df.columns if c.startswith(str(year))]
    return df[cols].astype(float).mean(axis=1)


rent = pd.read_csv(RENT)

# 1. Citywide rent trend
city = rent[rent.areaType == "city"]
print("1) NYC median asking rent (annual average)")
for y in [2015, 2019, 2021, 2024]:
    print(f"   {y}: ${annual(city, y).iloc[0]:,.0f}")
r21, r24 = annual(city, 2021).iloc[0], annual(city, 2024).iloc[0]
print(f"   2021 -> 2024: {r24 / r21 - 1:+.0%}")

# 2. Borough and neighborhood growth, 2019 -> 2024
boro = rent[rent.areaType == "borough"].copy()
boro["growth"] = annual(boro, 2024) / annual(boro, 2019) - 1
print("\n2) Rent growth 2019 -> 2024 by borough")
for _, r in boro.sort_values("growth", ascending=False).iterrows():
    print(f"   {r.areaName:<14} {r.growth:+.0%}")
nb = rent[rent.areaType == "neighborhood"].copy()
nb["growth"] = annual(nb, 2024) / annual(nb, 2019) - 1
nb = nb.dropna(subset=["growth"])
lo, hi = nb.loc[nb.growth.idxmin()], nb.loc[nb.growth.idxmax()]
print(f"   {len(nb)} neighborhoods: median {nb.growth.median():+.0%}, "
      f"range {lo.growth:+.0%} ({lo.areaName}) to {hi.growth:+.0%} ({hi.areaName})")

# 3. Rent vs. safety across precincts, 2024
m = pd.read_csv(MERGED)
m["year"] = m.date.str[:4].astype(int)
m["weighted"] = m["count"] * m.law_cat_cd.map(WEIGHTS)
p24 = (m[m.year == 2024].groupby("addr_pct_cd")
       .agg(weighted=("weighted", "sum"), rent=("median_rent", "mean")))
r = p24[["rent", "weighted"]].corr().iloc[0, 1]
p24["tier"] = pd.qcut(p24.rent, 3, labels=["low", "mid", "high"])
tiers = p24.groupby("tier", observed=True).agg(rent=("rent", "median"), weighted=("weighted", "median"))
print(f"\n3) {len(p24)} precincts in 2024: corr(rent, weighted crime) = {r:.2f}")
print(tiers.round(0).to_string())

# 4. Crime trend vs. rent trend, 2019 -> 2024
crime = pd.read_csv(CRIME)
crime["year"] = crime.month.str[:4].astype(int)
yearly = crime.groupby(["year", "law_cat_cd"])["count"].sum().unstack()
total = yearly.sum(axis=1)
p = m.groupby(["addr_pct_cd", "year"]).agg(weighted=("weighted", "sum"), rent=("median_rent", "mean")).unstack()
both = p["weighted"][[2019, 2024]].dropna()
crime_up = (both[2024] > both[2019]).mean()
rent_g = (p["rent"][2024] / p["rent"][2019] - 1).dropna()
print(f"\n4) Complaints 2019 -> 2024: total {total[2024] / total[2019] - 1:+.0%}, "
      f"felonies {yearly.loc[2024, 'FELONY'] / yearly.loc[2019, 'FELONY'] - 1:+.0%}")
print(f"   Weighted crime up in {crime_up:.0%} of {len(both)} precincts; rent up in {(rent_g > 0).mean():.0%} "
      f"(median {rent_g.median():+.0%})")
