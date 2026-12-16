# EV Charging Infrastructure Demand Analysis

A data analysis project for exploring electric vehicle adoption and charging infrastructure coverage across European cities. It combines a prepared city-by-month dataset, exploratory analysis, SQL business questions, model outputs, and an interactive Streamlit dashboard.

The dashboard helps explore where EV registrations and charging provision appear out of balance. Its source CSV and notebook do not identify an upstream data provider or collection method. The data should therefore be treated as a project-supplied analysis dataset until its provenance is documented; do not present it as verified official statistics.

## Project at a glance

| Item | Included project data |
|---|---:|
| Raw input file | 14,120 rows and 27 columns |
| Prepared dashboard file | 13,375 rows and 58 columns |
| Period in prepared file | January 2021–December 2025 |
| Countries | 24 |
| Distinct cities | 227 |
| Latest prepared month | December 2025 |

The dashboard loads `Outputs/Data/ev_data_cleaned_final.csv` first. The figures in `Screenshots/` are static, data-backed previews, not screenshots of the running Streamlit interface. The application provides interactive filters, navigation, charts, and CSV downloads.

## What the project contains

- A Streamlit dashboard with country, year, and infrastructure-status filters, plus Overview, Priority Cities, Geography, and Data tabs.
- Summary metrics, a monthly EV registration trend, an infrastructure-status view, a city priority ranking, a location plot, and filtered-data and priority-city CSV downloads.
- A Jupyter notebook covering data loading, validation, cleaning, feature engineering, exploratory analysis, SQL analysis, and modeling.
- MySQL schema and analytical queries for investment priorities, monthly and yearly growth, infrastructure status, charging deserts, and city-tier gaps.
- CSV results, model evaluation summaries, a forecast output, and analysis charts in `Outputs/`.

## Dashboard preview

The following PNGs are static, data-backed previews. Run the Streamlit app for interactive filters and hover details.

### Overview

![Dashboard overview preview](Screenshots/Dashboard%20Home%20Overview.png)

### Priority cities

![Priority city ranking preview](Screenshots/Priority%20Cities.png)

### EV and infrastructure trends

![Monthly trend preview](Screenshots/Trends%20Analysis.png)

### Geographic distribution

![City infrastructure status by location](Screenshots/Geographic%20Analysis.png)

## Analysis workflow

```mermaid
flowchart LR
    A[Raw city-month CSV<br/>14,120 rows, 27 fields] --> B[Notebook<br/>validate, clean, explore]
    B --> C[Prepared CSV<br/>13,375 rows, 58 fields]
    C --> D[Streamlit dashboard<br/>filters, metrics, charts, table]
    B --> E[SQL analysis<br/>MySQL schema and views]
    E --> F[Business query result CSVs]
    B --> G[Modeling and evaluation]
    G --> H[Forecast, model summary, charts]
```

### Process

1. **Load the project-supplied CSV.** `Data/europe_ev_dataset.csv` contains monthly city-level observations and base adoption, infrastructure, population, and geography fields. The repository does not cite its upstream source.
2. **Prepare and enrich the data.** The notebook drops exact duplicate rows, filters to valid months in 2021–2025, imputes selected numeric fields, removes rows missing a city or with negative station counts, clips two numeric fields, and adds calendar, lag, rolling-average, and city-average features.
3. **Explore adoption and coverage.** Notebook analysis and dashboard charts summarize registrations, charging availability, infrastructure status, and priority fields over time and by city.
4. **Answer business questions in SQL.** The SQL script defines the MySQL table and analyses cities, growth, status groups, charging deserts, and city tiers. Query results are also stored as CSV files under `Outputs/SQL_Results/`.
5. **Review model artifacts.** The notebook includes prediction and evaluation work. Summaries and forecast outputs are saved under `Outputs/Model Outputs/`.
6. **Explore and export from Streamlit.** The app loads the prepared CSV, applies sidebar filters across each tab, and can export the filtered rows or priority-city table.

## Dataset guide

### Files and grain

| File | Role | Size |
|---|---|---:|
| `Data/europe_ev_dataset.csv` | Source CSV used by the project | 14,120 rows, 27 columns |
| `Outputs/Data/ev_data_cleaned_final.csv` | Prepared dataset loaded by the dashboard | 13,375 rows, 58 columns |
| `Outputs/cleaned_ev_data.csv` | Additional cleaned-data export | See file for its current contents |

The data is organized as city-level observations by month. The prepared file spans 2021–2025 and includes 24 countries and 227 distinct city names across the full period. The raw and prepared files differ because the notebook applies the documented cleaning steps below; it does not simply remove missing rows.

### Data provenance

The repository contains no source URL, license, collection date, or attribution for `europe_ev_dataset.csv`. The notebook loads the local file but does not cite where it came from. The project therefore cannot substantiate whether these values are official, simulated, or assembled from third-party sources. Record the original provider, dataset title, retrieval date, license, and any transformations here before using the results as real-world evidence. Until then, describe it as a repository-supplied dataset and frame findings as exploratory.

### Cleaning and row-count reconciliation

The notebook's recorded transformations account for the prepared row count:

| Step | Rows remaining | Change |
|---|---:|---:|
| Raw input | 14,120 | — |
| Remove exact duplicate rows | 13,632 | 488 removed |
| Keep months 1–12 and years 2021–2025 | 13,472 | 160 removed |
| Drop rows missing `city` | 13,413 | 59 removed |
| Drop rows where `charging_stations` is negative | 13,375 | 38 removed |

The cleaning cell also imputes missing values in `ev_registrations`, `charging_stations`, `demand_score`, and `population` with each field's median. It caps `demand_score` at 200 and `ev_registrations` at the 99th percentile, title-cases `country` and `infra_status`, creates `date`, and sorts by country, state, city, and date. The 30 additional prepared fields are five calendar features, 18 one- and three-period lags, four prior three-period rolling means, and three city-level averages.

### Prepared dataset fields

The prepared file has 58 fields, grouped below by their purpose. Column names are shown exactly as they appear in the CSV.

| Field group | Columns | Description |
|---|---|---|
| Location and time (7) | `country`, `state`, `city`, `year`, `month`, `date`, `quarter` | Geographic identifiers and observation period. |
| Population and geography (4) | `population`, `population_density`, `latitude`, `longitude` | City population context and coordinates. |
| EV registrations and mix (6) | `ev_registrations`, `bev_registrations`, `phev_registrations`, `ev_stock_city`, `ev_market_share_pct`, `bev_share_pct` | Monthly registrations, estimated stock, and market-share fields. |
| Charging and coverage (5) | `charging_stations`, `charging_points`, `ev_per_station`, `station_density`, `coverage_gap` | Charging availability and coverage indicators. In the prepared file, `coverage_gap` exactly matches `max(ev_per_station - 22, 0)`; the project does not document why 22 is the chosen reference point. |
| Growth, demand, and status (6) | `monthly_growth_pct`, `yoy_growth_pct`, `demand_score`, `priority_score`, `infra_status`, `city_tier` | Growth, prioritization, and infrastructure classification fields. |
| Adoption and calendar features (5) | `adoption_stage`, `month_name`, `month_sin`, `month_cos`, `season` | Adoption-stage and seasonal/calendar encodings. |
| One- and three-period lags (18) | `ev_registrations_lag1`, `ev_registrations_lag3`, `bev_registrations_lag1`, `bev_registrations_lag3`, `phev_registrations_lag1`, `phev_registrations_lag3`, `charging_stations_lag1`, `charging_stations_lag3`, `charging_points_lag1`, `charging_points_lag3`, `monthly_growth_pct_lag1`, `monthly_growth_pct_lag3`, `yoy_growth_pct_lag1`, `yoy_growth_pct_lag3`, `demand_score_lag1`, `demand_score_lag3`, `priority_score_lag1`, `priority_score_lag3` | Historical values from one or three periods earlier for the listed measures. Early periods may not have a prior value. |
| Three-period rolling averages (4) | `ev_registrations_roll3_mean`, `charging_stations_roll3_mean`, `demand_score_roll3_mean`, `priority_score_roll3_mean` | Rolling three-period averages for the listed measures. |
| City summary features (3) | `city_avg_ev`, `city_avg_gap`, `city_avg_priority` | Per-city averages calculated across the full dataset history. These features include future periods relative to earlier rows and should not be used for time-based prediction without recomputing them inside each training fold. |

### How to interpret dashboard measures

- **EV registrations** in the trend chart are summed across the selected city-month records for each month.
- **Charging stations**, **city markets**, and **mean coverage gap** in the summary use the latest selected month. City markets are deduplicated by country, state, and city so a repeated city name in another country is not merged.
- **Coverage gap** is calculated in the prepared file as `max(ev_per_station - 22, 0)`. The threshold's rationale and unit are not documented in the project.
- **Infrastructure status** exactly follows the observed coverage-gap bands in the prepared file: `Adequate` when the gap is zero, `Needs Attention` when it is above zero and below 28, and `Critical Gap` when it is 28 or higher. This is an observed relationship in the included file; the notebook does not give the classification rule or its rationale.
- **Priority score** is present in the raw input and carried into the prepared output. Its calculation is not implemented or documented in the repository, so the app uses it only as a supplied ranking field.
- **City rankings** are comparisons within the selected data. A higher priority score indicates a higher rank in this dataset; it is not, by itself, a funding recommendation.

### Descriptive observations in the included prepared file

- In the December 2025 snapshot, the 222 country/state/city markets classify as 76 `Critical Gap`, 93 `Needs Attention`, and 53 `Adequate`.
- Iași, Romania has the highest supplied priority score in that snapshot (89.468), with a coverage gap of 201.60.
- Across the prepared monthly records, `priority_score` has a Pearson correlation of approximately 0.926 with `coverage_gap`. Because the score formula is unknown and may include the gap, this association is descriptive and should not be treated as independent evidence of need.
- These findings describe the included file; they are not independently verified estimates of current real-world conditions.

## SQL and business questions

The SQL script is [`SQL/ev_charging_analysis.sql`](SQL/ev_charging_analysis.sql). It creates the `ev_charging_analysis` database and the `ev_data` table, then provides queries and views for:

| Question | Analysis |
|---|---|
| Which cities rank highest for infrastructure investment review? | Average priority score and coverage gap by city. |
| Where is EV adoption changing month to month? | Monthly totals and a previous-month comparison using `LAG()`. |
| How does infrastructure status differ across locations? | City counts and average priority, gap, and EV-per-station measures. |
| Which locations look like charging deserts? | Cities marked `Critical Gap` or `Needs Attention`, ranked by coverage gap. |
| How do gaps vary by city tier? | Average registrations, stations, coverage gap, and priority by tier. |
| How does EV adoption change year over year? | Annual totals and year-over-year growth. |

Saved query outputs are in `Outputs/SQL_Results/`. The database is optional for running the Streamlit dashboard.

## Model and analysis outputs

The notebook records regression, classification, priority-score prediction, and time-series forecasting work. Current exported artifacts include:

- `Outputs/Model Outputs/models_summary.csv` — model names, algorithms, and evaluation metrics.
- `Outputs/Model Outputs/forecast.csv` — forecast output.
- `Outputs/charts/` — charts produced by the notebook and SQL analysis.

The notebook's model metrics are exploratory, not validated estimates of future performance. The EV-registration and priority-score models use random row-level train/test splits, so observations from the same city and nearby months can appear on both sides. The cross-validation calls are also row-based rather than city-grouped or time-ordered. In addition, `city_avg_ev` is computed using each city's entire time series and is included as a model feature, which exposes future information to earlier rows. The classifier uses a city-grouped holdout, but its reported cross-validation is still row-based. Rebuild the feature and evaluation pipeline with time-aware, city-aware splits before quoting model metrics on a resume or using them for planning.

## Run the Streamlit dashboard

### Requirements

- Python 3.9 or newer
- pip

MySQL is not required for the dashboard. It is only needed for the optional database workflow.

### Install and launch

From the project root:

```bash
python -m venv .venv
```

Activate the environment and install packages:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

```bash
# macOS or Linux
source .venv/bin/activate
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run app/app.py
```

Streamlit prints the local address, usually `http://localhost:8501`. The app expects the prepared CSV at `Outputs/Data/ev_data_cleaned_final.csv`; it also checks `Outputs/cleaned_ev_data.csv` and `Data/europe_ev_dataset.csv` as fallback files.

## Optional MySQL setup

Install and start MySQL 8 or newer, then set these environment variables for the database helper:

```text
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_local_password
MYSQL_DATABASE=ev_charging_analysis
```

Keep real credentials in your local environment or an untracked `.env` file; do not commit them. The repository's `.gitignore` excludes `.env` files. The helper module reads `MYSQL_PASSWORD` when imported.

The project provides SQL scripts for schema and query setup. The database table is based on the 27 source fields. When loading CSV data with `upload_csv_to_mysql`, use a CSV whose columns match that table schema, such as the source dataset, rather than the 58-column feature-enriched dashboard export.

## Project structure

```text
EV-Charging-Infrastructure-Demand-Analysis/
├── app/
│   ├── app.py                         # Streamlit dashboard
│   └── db_connection.py               # Optional MySQL helper
├── Data/
│   └── europe_ev_dataset.csv          # Source data
├── Notebook/
│   └── EV_Charging_Analysis.ipynb     # Analysis, SQL, and modeling workflow
├── Outputs/
│   ├── Data/ev_data_cleaned_final.csv # Prepared dashboard data
│   ├── Model Outputs/                 # Evaluation summary and forecast CSV
│   ├── SQL_Results/                   # Saved SQL results
│   └── charts/                        # Analysis charts
├── Power BI Dashboards/               # Power BI file and related assets
├── Screenshots/                       # Static dashboard preview PNGs
├── SQL/ev_charging_analysis.sql       # Table, views, and business queries
├── requirements.txt
└── README.md
```

## Technology

| Purpose | Tools |
|---|---|
| Dashboard | Streamlit, Plotly |
| Data processing | Python, Pandas, NumPy |
| Analysis and modeling | Jupyter, scikit-learn, Matplotlib, Seaborn |
| Database analysis | MySQL, SQLAlchemy, PyMySQL |
| Configuration | python-dotenv |

## Resume-ready project summary

Use or adapt these bullets to describe the work accurately:

- Built a Streamlit analytics dashboard with country, year, and infrastructure-status filters, city-level trend and priority views, geographic exploration, and CSV exports for a 13,375-row, 58-field prepared dataset.
- Cleaned a 14,120-row monthly panel in pandas by removing 488 duplicate rows, filtering invalid dates, handling selected missing values, and excluding invalid city/station records; engineered 30 calendar, lag, rolling, and city-summary features.
- Translated six EV infrastructure questions into MySQL analyses covering priority rankings, adoption growth, infrastructure status, charging deserts, and city-tier coverage gaps.

Do not list a model-performance claim until the notebook evaluation is revised to use time-aware splits and leakage-safe features. Add the dataset provider and license to the project description once its origin is confirmed.

## Scope and limitations

- The dashboard reflects the CSV files stored in this repository and is not connected to a live EV or charging-station feed.
- The source CSV has no provider or license citation in this repository. Confirm provenance before making real-world claims or redistributing the data.
- The priority-score formula and the rationale for the 22-EV-per-station reference used by `coverage_gap` are not documented in the notebook.
- The city-average feature columns use full-period data and can leak future information into model training.
- The geographic chart plots city coordinates from the prepared data; it is a location comparison, not a routing or service-area analysis.
- Historical patterns and model results describe this dataset and do not establish causation or guarantee future outcomes.

## Author

**Bobby**

- GitHub: [aimlwithbobby](https://github.com/aimlwithbobby)
- LinkedIn: [bobbybalyan](https://www.linkedin.com/in/bobbybalyan/)
- Project repository: [EV-Charging-Infrastructure-Demand-Analysis](https://github.com/aimlwithbobby/EV-Charging-Infrastructure-Demand-Analysis)
