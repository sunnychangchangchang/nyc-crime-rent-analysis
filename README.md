# NYC Rental Submarket Analysis: Rent, Safety & Amenities

**An interactive analysis of how rent, crime, and neighborhood amenities vary across New York City (2015–2024).**

`Python` · `pandas` · `Plotly Dash` · `Dash Leaflet` · `Google Maps APIs`

![Dashboard Demo](https://raw.githubusercontent.com/sunnychangchangchang/nyc-crime-rent-analysis/master/assets/screenshots/dashboard_demo.gif)

---

## Overview

Renters and real estate investors usually compare neighborhoods on rent alone. This project adds two more dimensions, **safety** and **walkable amenities**, so areas can be compared on value rather than price.

It combines StreetEasy rent data with 4.8M+ NYPD complaint records, defines a rent-normalized safety metric (the **Danger Ratio**), and delivers the results in an interactive Dash dashboard.

**Questions addressed**

1. How have rents and crime changed across NYC since 2015?
2. Which boroughs and neighborhoods saw the fastest rent growth?
3. Does paying higher rent reliably buy a safer neighborhood?
4. What amenities are within walking distance of a given ZIP code?

---

## Key Findings

| # | Finding | Evidence |
|---|---|---|
| 1 | **Rents were flat before COVID, then surged.** | NYC median asking rent averaged $2,862 in 2015 and $2,847 in 2019, dipped to $2,626 in 2021, then rose **40%** to $3,677 in 2024. |
| 2 | **Growth varied widely by submarket.** | 2019–2024 rent growth ranged from **+3%** (Jamaica Hills) to **+70%** (Wakefield) across 132 neighborhoods. The Bronx grew fastest (+46%) and Manhattan slowest (+25%). |
| 3 | **Higher rent did not reliably buy safety.** | Across 69 precincts in 2024, rent and severity-weighted crime were only weakly correlated (r = −0.26). Mid-priced precincts cost **~28% more** than low-priced ones ($2,996 vs. $2,343 median rent) but had **more** weighted crime (15,089 vs. 13,137). Only the top tier was clearly safer (9,439 at $4,375). |
| 4 | **Rents rose even where crime rose.** | Reported crime increased 23% from 2019 to 2024 (felonies +28%), and weighted crime rose in 87% of precincts, yet median rent rose in every precinct (median +26%). |

Reproduce every number above with:

```bash
python analysis/key_findings.py
```

---

## Data

| Source | Content | Coverage |
|---|---|---|
| [StreetEasy Data Dashboard](https://streeteasy.com/blog/data-dashboard/) | Monthly median asking rent | 198 areas (177 neighborhoods, 15 submarkets, 5 boroughs, citywide), 2010–2025 |
| [NYPD Complaint Data Historic](https://data.cityofnewyork.us/Public-Safety/NYPD-Complaint-Data-Historic/qgea-i56i) | Crime complaints by date, offense level, and precinct | 4,858,918 complaints across 78 precincts, 2015–2024 |
| NYC ZIP Codes (Kaggle) | Borough, neighborhood, and ZIP code mapping | 177 neighborhood-to-ZIP mappings |
| Google Maps APIs | Points of interest and walking times | Queried live in the dashboard |

**Preparation**

- Built a crosswalk to align neighborhood and precinct names across sources.
- Reshaped rent data from wide to long format and converted dates to monthly periods.
- Flattened ZIP code lists into individual rows and removed null or zero values.
- Aggregated crime and rent to a **monthly, precinct-level dataset** (`data/nyc_rent&crime_2015_to_recent.csv`).

---

## Methodology

### Danger Ratio

To compare safety relative to cost of living:

```
Danger Ratio = Weighted Crime Count / Median Rent
Weights: Felony = 3, Misdemeanor = 2, Violation = 1
```

A higher ratio means more crime exposure per dollar of rent.

### Analysis definitions

- **Annual rent:** average of StreetEasy monthly median asking rents.
- **Rent tiers:** terciles of 2024 precinct median rent (low, mid, high).
- **Growth rates:** compare annual averages between the stated years.

---

## Dashboard

The dashboard, **NYC Rent & Crime Explorer**, has two tabs.

### 1. Map Explorer: screen a ZIP code

Enter a ZIP code and a walking time (5–60 minutes) to see:

- Nearby supermarkets, subway stations, hospitals, parks, schools, and libraries (Google Places API), with walking times from the Distance Matrix API.
- A summary card with the area's latest median rent, crime breakdown, Danger Ratio, and amenity counts.

![Map Explorer](assets/screenshots/map_explorer.png)

### 2. EDA Dashboard: compare trends

Filter by date range, borough, and crime category to explore:

- Rent and crime trends over time
- Crime counts by precinct
- Rent vs. crime scatter by borough
- Danger Ratio trends and heatmaps by precinct
- Median rent by ZIP code (choropleth)

![Dashboard Overview](assets/screenshots/dashboard_overview.png)

![Danger Ratio Heatmap](assets/screenshots/danger_ratio_heatmap.png)

---

## Getting Started

```bash
git clone https://github.com/sunnychangchangchang/nyc-crime-rent-analysis.git
cd nyc-crime-rent-analysis
pip install -r requirements.txt
python app.py
```

Open <http://localhost:8054> in your browser.

> The Map Explorer requires a Google Maps API key with the Geocoding, Places, and Distance Matrix APIs enabled. Set `GOOGLE_API_KEY` in `app.py` before running.

---

## Repository Structure

```text
.
├── app.py                                # Dash dashboard application
├── nyc-rent-crime-analysis.ipynb         # Data processing and EDA notebook
├── analysis/
│   └── key_findings.py                   # Reproduces the Key Findings
├── data/
│   ├── medianAskingRent.csv              # StreetEasy monthly median asking rent
│   ├── nyc_crime_2015_to_recent.csv      # Monthly NYPD complaints by precinct
│   ├── nyc_rent&crime_2015_to_recent.csv # Merged monthly, precinct-level dataset
│   └── nyc_zipcodes.csv                  # Borough, neighborhood, and ZIP mapping
├── figs/                                 # Static figures from the notebook
├── assets/
│   ├── screenshots/                      # Dashboard demo GIF and screenshots
│   └── Sunny_Chang_Final_Report_FRE6191.pdf
├── NYC_Rent_Crime_Analysis_Report.pdf    # Full written analysis
└── requirements.txt
```

---

## Limitations and Next Steps

- **Asking rent is not signed rent.** StreetEasy reports listing prices, which can differ from executed leases.
- **Crime is measured by complaints,** which depend on reporting behavior, and is not adjusted for population.
- **Precinct and neighborhood boundaries do not match exactly,** so the crosswalk is an approximation.
- **Correlation is not causation.** The findings describe patterns, not the effect of crime on rent.

Possible extensions: population-adjusted crime rates, rent forecasting by submarket, and an amenity score combined with the Danger Ratio.

---

## Report and Related Work

- **Full report:** [NYC_Rent_Crime_Analysis_Report.pdf](NYC_Rent_Crime_Analysis_Report.pdf)
- **D3.js version:** [NYC Rent & Crime Analysis on Observable](https://observablehq.com/@nyuinfovis/nye-crime-rent-analysis), a visualization-focused implementation of the same dataset and research question.

---

## Author

**Sunny Chang** · [GitHub](https://github.com/sunnychangchangchang) · [LinkedIn](https://www.linkedin.com/in/sunnychang100)
