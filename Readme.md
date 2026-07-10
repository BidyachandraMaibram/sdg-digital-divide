# The Global Digital Divide — SDG Dashboard

An interactive dashboard exploring the relationship between internet access and GDP per capita across 180+ countries (2000–2025), built as an SDG / Development Progress tracker.

**Data source:** World Bank Open Data API
- `IT.NET.USER.ZS` — Individuals using the Internet (% of population)
- `NY.GDP.PCAP.CD` — GDP per capita (current US$)

## What's in this repo

```
sdg-digital-divide/
├── data/
│   ├── raw/                          # unprocessed API pulls
│   └── clean/
│       └── digital_divide_clean.csv  # merged, cleaned dataset
├── etl.py                            # extract, clean, and merge pipeline
├── dashboard.py                      # Streamlit dashboard
├── insights_memo.md                  # plain-language findings + policy implications
└── README.md
```

## Setup

Requires Python 3.9+.

```bash
git clone <this-repo-url>
cd sdg-digital-divide

python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

pip install pandas requests streamlit plotly pycountry
```

## Usage

**1. Run the ETL pipeline** to fetch fresh data from the World Bank API and produce the clean dataset:

```bash
python etl.py
```

This pulls both indicators for all countries (2000–2025), filters out regional aggregates (e.g. "World", "Sub-Saharan Africa"), drops rows with missing values, and merges the two datasets into `data/clean/digital_divide_clean.csv`.

**2. Launch the dashboard:**

```bash
streamlit run dashboard.py
```

Opens at `http://localhost:8501`. Features:
- Year slider (2000–2025)
- Country multi-select for trend comparison
- Scatter plot: internet access vs. GDP per capita (log scale)
- Time-series trend lines by country
- World choropleth map of internet access
- Raw data table (filterable, sortable)

## Key findings

See [`insights_memo.md`](./insights_memo.md) for the full write-up. Headline findings:
1. GDP predicts internet access closely above ~$10K/capita, but far more loosely below it — meaning policy, not just wealth, drives outcomes for low-income countries.
2. India and Nigeria started at the same point in 2000 but diverged sharply after 2016 — a natural case study in what drives (or blocks) rapid digital adoption.
3. The remaining global gap is concentrated in a specific Central/West African belt, not spread evenly across the developing world.
4. High-income countries have converged near-universal access — the remaining gap there is about quality (speed, cost, skills), not availability.

## Notes on data quality

- Recent years (2024–2025) have limited country coverage since not all countries have reported yet — treat the most recent 1–2 years as provisional.
- Regional aggregates (e.g. "Arab World", "East Asia & Pacific") are excluded; only individual countries are included, determined via the World Bank's country metadata endpoint.

## Possible extensions

- Add a third indicator (e.g. mobile subscriptions, literacy rate) for a multi-dimensional view
- Deploy the dashboard publicly via Streamlit Community Cloud
- Automate the ETL step on a schedule (e.g. GitHub Actions) to keep data current