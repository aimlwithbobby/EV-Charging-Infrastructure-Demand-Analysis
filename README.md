<div align="center">
 
<h1>EV Charging Infrastructure Demand Analysis</h1>
 
<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue.svg" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Streamlit-1.55%2B-red.svg" alt="Streamlit 1.55+">
  <img src="https://img.shields.io/badge/MySQL-8.0%2B-orange.svg" alt="MySQL 8.0+">
  <img src="https://img.shields.io/badge/Scikit--Learn-1.3%2B-yellow.svg" alt="Scikit-learn 1.3+">
  <img src="https://img.shields.io/badge/Status-Active-success.svg" alt="Project status: active">
</p>
 
<p>This project analyzes city-level EV adoption and charging availability to identify potential coverage gaps and prioritize areas for further review.</p>
 
</div>
 
The project combines a prepared city-by-month dataset, exploratory analysis, SQL business questions, model outputs, and an interactive Streamlit dashboard.
 
The dashboard helps explore where EV registrations and charging provision appear out of balance. Its source CSV and notebook do not identify an upstream data provider or collection method. The data should therefore be treated as a project-supplied analysis dataset until its provenance is documented; do not present it as verified official statistics.
 
## Project at a glance
 
<table align="center">
<thead><tr><th align="center">Item</th><th align="center">Included project data</th></tr></thead>
<tbody>
<tr><td align="center">Raw input file</td><td align="center">14,120 rows and 27 columns</td></tr>
<tr><td align="center">Prepared dashboard file</td><td align="center">13,375 rows and 58 columns</td></tr>
<tr><td align="center">Period in prepared file</td><td align="center">January 2021–December 2025</td></tr>
<tr><td align="center">Countries</td><td align="center">24</td></tr>
<tr><td align="center">Distinct cities</td><td align="center">227</td></tr>
<tr><td align="center">Latest prepared month</td><td align="center">December 2025</td></tr>
</tbody></table>
 
The dashboard loads `Outputs/Data/ev_data_cleaned_final.csv` first. The figures in `Screenshots/` are static, data-backed previews, not screenshots of the running Streamlit interface. The application provides interactive filters, navigation, charts, and CSV downloads.
 
## What the project contains
 
- A Streamlit dashboard with country, year, and infrastructure-status sidebar filters, four headline metric cards, and nine sections: Overview, Trends, Priority Cities, Geography, Feature Intelligence, SQL Insights, Forecast, Data and Exports, and About.
- Charts for infrastructure-status mix, top-priority markets, monthly EV registrations, a city priority ranking, a location plot, observed correlations with registrations, and a saved forecast.
- Four CSV downloads: the filtered records, the priority-city table, the selected saved SQL result, and the saved forecast.
- A Jupyter notebook covering data loading, validation, cleaning, feature engineering, exploratory analysis, SQL analysis, and modeling.
- MySQL schema and analytical queries for investment priorities, monthly and yearly growth, infrastructure status, charging deserts, and city-tier gaps.
- CSV results, model evaluation summaries, a forecast output, and analysis charts in `Outputs/`.
- A Power BI file and related assets in `Power BI Dashboards/`.
 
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
 
## Dashboard guide
 
### Sidebar filters
 
The sidebar offers three multi-select filters: **Country**, **Year**, and **Infrastructure status**. All options are selected by default. The filters are applied in sequence, so the Year options depend on the selected countries and the Infrastructure status options depend on both. Deselecting every option in a filter, or choosing a combination with no matching rows, shows a "No records match" message instead of the dashboard.
 
### Headline metrics
 
<table align="center">
<thead><tr><th align="center">Metric</th><th align="center">Calculation</th></tr></thead>
<tbody>
<tr><td align="center">EV registrations · selected period</td><td align="center">Sum of <code>ev_registrations</code> across all filtered city-month rows.</td></tr>
<tr><td align="center">Charging stations · latest snapshot</td><td align="center">Sum of <code>charging_stations</code> in the latest-month snapshot; the delta label shows the snapshot month.</td></tr>
<tr><td align="center">City markets · latest snapshot</td><td align="center">Number of distinct country/state/city markets in the snapshot.</td></tr>
<tr><td align="center">Mean coverage gap · latest snapshot</td><td align="center">Average <code>coverage_gap</code> across the snapshot markets.</td></tr>
</tbody></table>
 
The **latest snapshot** is the most recent month remaining after the sidebar filters are applied, with one row kept per country/state/city. If you filter out recent years or statuses, the snapshot month and its market count change accordingly.
 
### Sections
 
<table align="center">
<thead><tr><th align="center">Section</th><th align="center">What it shows</th><th align="center">Responds to sidebar filters?</th></tr></thead>
<tbody>
<tr><td align="center">Overview</td><td align="center">Donut chart of infrastructure status for the snapshot, plus a bar chart of the 8 highest-priority markets.</td><td align="center">Yes</td></tr>
<tr><td align="center">Trends</td><td align="center">Line chart of monthly EV registrations, summed across the filtered city-level rows.</td><td align="center">Yes</td></tr>
<tr><td align="center">Priority Cities</td><td align="center">Top 20 snapshot markets by the supplied <code>priority_score</code>, as a bar chart and table, with a CSV download.</td><td align="center">Yes</td></tr>
<tr><td align="center">Geography</td><td align="center">Europe-scoped map of snapshot markets, colored by infrastructure status, with country, priority score, and coverage gap on hover.</td><td align="center">Yes</td></tr>
<tr><td align="center">Feature Intelligence</td><td align="center">Pearson correlations between <code>ev_registrations</code> and up to 13 candidate fields; the 12 with the largest absolute correlation are charted. Descriptive only.</td><td align="center">Yes</td></tr>
<tr><td align="center">SQL Insights</td><td align="center">Selectable saved SQL result tables with a CSV download. Four results are wired in: top priority cities (q1), charging deserts (q4), coverage gap by city tier (q5), and year-over-year growth (q6).</td><td align="center">No — saved files</td></tr>
<tr><td align="center">Forecast</td><td align="center">Saved forecast line with an optional model interval, read from <code>Outputs/Model Outputs/forecast.csv</code>. Needs <code>ds</code> and <code>yhat</code> columns; uses <code>yhat_lower</code> and <code>yhat_upper</code> when present.</td><td align="center">No — saved file</td></tr>
<tr><td align="center">Data and Exports</td><td align="center">Row count, a download of the filtered records, and the filtered table.</td><td align="center">Yes</td></tr>
<tr><td align="center">About</td><td align="center">Project summary, methodology, and limitations.</td><td align="center">—</td></tr>
</tbody></table>
 
Sections render only when their tab is open, and the page reruns when you switch tabs.
 
If a section's required columns, or the saved SQL and forecast CSVs, are missing, the dashboard shows an informational message for that section instead of failing.
 
## Analysis workflow
 
```mermaid
flowchart LR
    A[Raw city-month CSV<br/>14,120 rows, 27 fields] --> B[Notebook<br/>validate, clean, explore]
    B --> C[Prepared CSV<br/>13,375 rows, 58 fields]
    C --> D[Streamlit dashboard<br/>filters, metrics, charts, table]
    B --> E[SQL analysis<br/>MySQL schema and views]
    E --> F[Business query result CSVs]
    F --> D
    B --> G[Modeling and evaluation]
    G --> H[Forecast, model summary, charts]
    H --> D
```
 
### Process
 
1. **Load the project-supplied CSV.** `Data/europe_ev_dataset.csv` contains monthly city-level observations and base adoption, infrastructure, population, and geography fields. The repository does not cite its upstream source.
2. **Prepare and enrich the data.** The notebook drops exact duplicate rows, filters to valid months in 2021–2025, imputes selected numeric fields, removes rows missing a city or with negative station counts, clips two numeric fields, and adds calendar, lag, rolling-average, and city-average features.
3. **Explore adoption and coverage.** Notebook analysis and dashboard charts summarize registrations, charging availability, infrastructure status, and priority fields over time and by city.
4. **Answer business questions in SQL.** The SQL script defines the MySQL table and analyses cities, growth, status groups, charging deserts, and city tiers. Query results are also stored as CSV files under `Outputs/SQL_Results/`.
5. **Review model artifacts.** The notebook includes prediction and evaluation work. Summaries and forecast outputs are saved under `Outputs/Model Outputs/`.
6. **Explore and export from Streamlit.** The app loads the prepared CSV, applies the sidebar filters to the Overview, Trends, Priority Cities, Geography, Feature Intelligence, and Data and Exports sections, and displays the saved SQL results and forecast unfiltered. It can export the filtered rows, the priority-city table, a selected SQL result, and the forecast.
 
## Dataset guide
 
### Files and grain
 
<table align="center">
<thead><tr><th align="center">File</th><th align="center">Role</th><th align="center">Size</th></tr></thead>
<tbody>
<tr><td align="center"><code>Data/europe_ev_dataset.csv</code></td><td align="center">Source CSV used by the project</td><td align="center">14,120 rows, 27 columns</td></tr>
<tr><td align="center"><code>Outputs/Data/ev_data_cleaned_final.csv</code></td><td align="center">Prepared dataset loaded by the dashboard</td><td align="center">13,375 rows, 58 columns</td></tr>
<tr><td align="center"><code>Outputs/cleaned_ev_data.csv</code></td><td align="center">Additional cleaned-data export (dashboard fallback)</td><td align="center">See file for its current contents</td></tr>
</tbody></table>
 
The data is organized as city-level observations by month. The prepared file spans 2021–2025 and includes 24 countries and 227 distinct city names across the full period. The raw and prepared files differ because the notebook applies the documented cleaning steps below; it does not simply remove missing rows.
 
### Data provenance
 
The repository contains no source URL, license, collection date, or attribution for `europe_ev_dataset.csv`. The notebook loads the local file but does not cite where it came from. The project therefore cannot substantiate whether these values are official, simulated, or assembled from third-party sources. Record the original provider, dataset title, retrieval date, license, and any transformations here before using the results as real-world evidence. Until then, describe it as a repository-supplied dataset and frame findings as exploratory.
 
### Cleaning and row-count reconciliation
 
The notebook's recorded transformations account for the prepared row count:
 
<table align="center">
<thead><tr><th align="center">Step</th><th align="center">Rows remaining</th><th align="center">Change</th></tr></thead>
<tbody>
<tr><td align="center">Raw input</td><td align="center">14,120</td><td align="center">Starting row count</td></tr>
<tr><td align="center">Remove exact duplicate rows</td><td align="center">13,632</td><td align="center">488 removed</td></tr>
<tr><td align="center">Keep months 1–12 and years 2021–2025</td><td align="center">13,472</td><td align="center">160 removed</td></tr>
<tr><td align="center">Drop rows missing <code>city</code></td><td align="center">13,413</td><td align="center">59 removed</td></tr>
<tr><td align="center">Drop rows where <code>charging_stations</code> is negative</td><td align="center">13,375</td><td align="center">38 removed</td></tr>
</tbody></table>
 
The cleaning cell also imputes missing values in `ev_registrations`, `charging_stations`, `demand_score`, and `population` with each field's median. It caps `demand_score` at 200 and `ev_registrations` at the 99th percentile, title-cases `country` and `infra_status`, creates `date`, and sorts by country, state, city, and date. The 30 additional prepared fields are five calendar features, 18 one- and three-period lags, four prior three-period rolling means, and three city-level averages.
 
### Prepared dataset fields
 
The prepared file has 58 fields, grouped below by their purpose. Column names are shown exactly as they appear in the CSV.
 
<table align="center">
<thead><tr><th align="center">Field group</th><th align="center">Columns</th><th align="center">Description</th></tr></thead>
<tbody>
<tr><td align="center">Location and time (7)</td><td align="center"><code>country</code>, <code>state</code>, <code>city</code>, <code>year</code>, <code>month</code>, <code>date</code>, <code>quarter</code></td><td align="center">Geographic identifiers and observation period.</td></tr>
<tr><td align="center">Population and geography (4)</td><td align="center"><code>population</code>, <code>population_density</code>, <code>latitude</code>, <code>longitude</code></td><td align="center">City population context and coordinates.</td></tr>
<tr><td align="center">EV registrations and mix (6)</td><td align="center"><code>ev_registrations</code>, <code>bev_registrations</code>, <code>phev_registrations</code>, <code>ev_stock_city</code>, <code>ev_market_share_pct</code>, <code>bev_share_pct</code></td><td align="center">Monthly registrations, estimated stock, and market-share fields.</td></tr>
<tr><td align="center">Charging and coverage (5)</td><td align="center"><code>charging_stations</code>, <code>charging_points</code>, <code>ev_per_station</code>, <code>station_density</code>, <code>coverage_gap</code></td><td align="center">Charging availability and coverage indicators. In the prepared file, <code>coverage_gap</code> exactly matches <code>max(ev_per_station - 22, 0)</code>; the project does not document why 22 is the chosen reference point.</td></tr>
<tr><td align="center">Growth, demand, and status (6)</td><td align="center"><code>monthly_growth_pct</code>, <code>yoy_growth_pct</code>, <code>demand_score</code>, <code>priority_score</code>, <code>infra_status</code>, <code>city_tier</code></td><td align="center">Growth, prioritization, and infrastructure classification fields.</td></tr>
<tr><td align="center">Adoption and calendar features (5)</td><td align="center"><code>adoption_stage</code>, <code>month_name</code>, <code>month_sin</code>, <code>month_cos</code>, <code>season</code></td><td align="center">Adoption-stage and seasonal/calendar encodings.</td></tr>
<tr><td align="center">One- and three-period lags (18)</td><td align="center"><code>ev_registrations_lag1</code>, <code>ev_registrations_lag3</code>, <code>bev_registrations_lag1</code>, <code>bev_registrations_lag3</code>, <code>phev_registrations_lag1</code>, <code>phev_registrations_lag3</code>, <code>charging_stations_lag1</code>, <code>charging_stations_lag3</code>, <code>charging_points_lag1</code>, <code>charging_points_lag3</code>, <code>monthly_growth_pct_lag1</code>, <code>monthly_growth_pct_lag3</code>, <code>yoy_growth_pct_lag1</code>, <code>yoy_growth_pct_lag3</code>, <code>demand_score_lag1</code>, <code>demand_score_lag3</code>, <code>priority_score_lag1</code>, <code>priority_score_lag3</code></td><td align="center">Historical values from one or three periods earlier. Early periods may not have a prior value.</td></tr>
<tr><td align="center">Three-period rolling averages (4)</td><td align="center"><code>ev_registrations_roll3_mean</code>, <code>charging_stations_roll3_mean</code>, <code>demand_score_roll3_mean</code>, <code>priority_score_roll3_mean</code></td><td align="center">Prior three-period rolling averages for the listed measures.</td></tr>
<tr><td align="center">City summary features (3)</td><td align="center"><code>city_avg_ev</code>, <code>city_avg_gap</code>, <code>city_avg_priority</code></td><td align="center">Per-city averages calculated across the full dataset history. These features include future periods relative to earlier rows and should not be used for time-based prediction without recomputing them inside each training fold.</td></tr>
</tbody></table>
 
### How to interpret dashboard measures
 
- **EV registrations** in the headline metric are summed across all filtered city-month rows; in the trend chart they are summed per month.
- **Charging stations**, **city markets**, and **mean coverage gap** in the summary use the latest month remaining after filtering. City markets are deduplicated by country, state, and city so a repeated city name in another country is not merged.
- **Filters and snapshots interact.** Because the snapshot is the latest month in the filtered data, excluding recent years or certain statuses changes which month and which markets the Overview, Priority Cities, and Geography sections show.
- **Coverage gap** is calculated in the prepared file as `max(ev_per_station - 22, 0)`. The threshold's rationale and unit are not documented in the project.
- **Infrastructure status** exactly follows the observed coverage-gap bands in the prepared file: `Adequate` when the gap is zero, `Needs Attention` when it is above zero and below 28, and `Critical Gap` when it is 28 or higher. This is an observed relationship in the included file; the notebook does not give the classification rule or its rationale.
- **Priority score** is present in the raw input and carried into the prepared output. Its calculation is not implemented or documented in the repository, so the app uses it only as a supplied ranking field.
- **City rankings** are comparisons within the selected data. A higher priority score indicates a higher rank in this dataset; it is not, by itself, a funding recommendation.
- **Feature Intelligence correlations** are plain Pearson correlations over the filtered rows. Several candidate fields (for example BEV/PHEV registrations and EV stock) are mathematically related to registrations, so the chart is descriptive and does not identify drivers of demand.
 
### Descriptive observations in the included prepared file
 
- In the December 2025 snapshot, the 222 country/state/city markets classify as 76 `Critical Gap`, 93 `Needs Attention`, and 53 `Adequate`.
- Iași, Romania has the highest supplied priority score in that snapshot (89.468), with a coverage gap of 201.60.
- Across the prepared monthly records, `priority_score` has a Pearson correlation of approximately 0.926 with `coverage_gap`. Because the score formula is unknown and may include the gap, this association is descriptive and should not be treated as independent evidence of need.
- These findings describe the included file; they are not independently verified estimates of current real-world conditions.
 
## SQL and business questions
 
The SQL script is [`SQL/ev_charging_analysis.sql`](SQL/ev_charging_analysis.sql). It creates the `ev_charging_analysis` database and the `ev_data` table, then provides queries and views for:
 
<table align="center">
<thead><tr><th align="center">Question</th><th align="center">Analysis</th></tr></thead>
<tbody>
<tr><td align="center">Which cities rank highest for infrastructure investment review?</td><td align="center">Average priority score and coverage gap by city.</td></tr>
<tr><td align="center">Where is EV adoption changing month to month?</td><td align="center">Monthly totals and a previous-month comparison using <code>LAG()</code>.</td></tr>
<tr><td align="center">How does infrastructure status differ across locations?</td><td align="center">City counts and average priority, gap, and EV-per-station measures.</td></tr>
<tr><td align="center">Which locations look like charging deserts?</td><td align="center">Cities marked <code>Critical Gap</code> or <code>Needs Attention</code>, ranked by coverage gap.</td></tr>
<tr><td align="center">How do gaps vary by city tier?</td><td align="center">Average registrations, stations, coverage gap, and priority by tier.</td></tr>
<tr><td align="center">How does EV adoption change year over year?</td><td align="center">Annual totals and year-over-year growth.</td></tr>
</tbody></table>
 
Saved query outputs are in `Outputs/SQL_Results/`. The dashboard's SQL Insights section displays four of the six results, read from these files:
 
- `sql_q1_priority_cities.csv`
- `sql_q4_charging_deserts.csv`
- `sql_q5_city_tier_gap.csv`
- `sql_q6_yoy_growth.csv`
 
The month-over-month and infrastructure-status results are not shown in the dashboard. The database is optional for running the Streamlit dashboard.
 
## Model and analysis outputs
 
The notebook records regression, classification, priority-score prediction, and time-series forecasting work. Current exported artifacts include:
 
- `Outputs/Model Outputs/models_summary.csv` — model names, algorithms, and evaluation metrics.
- `Outputs/Model Outputs/forecast.csv` — forecast output. The dashboard expects `ds` and `yhat` columns and optionally `yhat_lower` and `yhat_upper` for the model interval. It is a saved file, so it does not change with the sidebar filters.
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
 
Streamlit prints the local address, usually `http://localhost:8501`. The app expects the prepared CSV at `Outputs/Data/ev_data_cleaned_final.csv`; it also checks `Outputs/cleaned_ev_data.csv` and `Data/europe_ev_dataset.csv` as fallback files, using the first one found. If none exists, it shows an error and stops. The loaded file name, record count, country and city counts, and date range appear under the page header.
 
## Optional MySQL setup
 
Install and start MySQL 8 or newer, then set these environment variables for the database helper:
 
```text
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_local_password
MYSQL_DATABASE=ev_charging_analysis
```
 
Keep real credentials in your local environment or an untracked `.env` file; do not commit them. The repository's `.gitignore` excludes `.env` files. The helper module reads `MYSQL_PASSWORD` when imported. The dashboard itself does not use the helper.
 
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
 
<table align="center">
<thead><tr><th align="center">Purpose</th><th align="center">Tools</th></tr></thead>
<tbody>
<tr><td align="center">Dashboard</td><td align="center">Streamlit, Plotly (Express and Graph Objects)</td></tr>
<tr><td align="center">Data processing</td><td align="center">Python, Pandas, NumPy</td></tr>
<tr><td align="center">Analysis and modeling</td><td align="center">Jupyter, scikit-learn, Matplotlib, Seaborn</td></tr>
<tr><td align="center">Database analysis</td><td align="center">MySQL, SQLAlchemy, PyMySQL</td></tr>
<tr><td align="center">Configuration</td><td align="center">python-dotenv</td></tr>
</tbody></table>
 
## Resume-ready project summary
 
Use or adapt these bullets to describe the work accurately:
 
- Built a nine-section Streamlit analytics dashboard with country, year, and infrastructure-status filters, city-level trend and priority views, geographic exploration, saved SQL and forecast views, and CSV exports for a 13,375-row, 58-field prepared dataset.
- Cleaned a 14,120-row monthly panel in pandas by removing 488 duplicate rows, filtering invalid dates, handling selected missing values, and excluding invalid city/station records; engineered 30 calendar, lag, rolling, and city-summary features.
- Translated six EV infrastructure questions into MySQL analyses covering priority rankings, adoption growth, infrastructure status, charging deserts, and city-tier coverage gaps.
 
Do not list a model-performance claim until the notebook evaluation is revised to use time-aware splits and leakage-safe features. Add the dataset provider and license to the project description once its origin is confirmed.
 
## Scope and limitations
 
- The dashboard reflects the CSV files stored in this repository and is not connected to a live EV or charging-station feed.
- The source CSV has no provider or license citation in this repository. Confirm provenance before making real-world claims or redistributing the data.
- The priority-score formula and the rationale for the 22-EV-per-station reference used by `coverage_gap` are not documented in the notebook.
- The SQL Insights and Forecast sections show saved files and do not respond to the sidebar filters. The forecast has not been validated with a time-aware holdout.
- Snapshot-based views (Overview, Priority Cities, Geography, and three headline metrics) depend on the latest month left after filtering, and rankings show only the top 8 or top 20 markets.
- The city-average feature columns use full-period data and can leak future information into model training.
- The geographic chart plots city coordinates from the prepared data on a Europe-scoped map; it is a location comparison, not a routing or service-area analysis.
- Historical patterns, correlations, and model results describe this dataset and do not establish causation or guarantee future outcomes.
 
## Author
 
**Bobby**
 
- GitHub: [aimlwithbobby](https://github.com/aimlwithbobby)
- LinkedIn: [bobbybalyan](https://www.linkedin.com/in/bobbybalyan/)
- Project repository: [EV-Charging-Infrastructure-Demand-Analysis](https://github.com/aimlwithbobby/EV-Charging-Infrastructure-Demand-Analysis)
 