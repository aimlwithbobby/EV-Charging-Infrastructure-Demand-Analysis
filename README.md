<h1 align="center">EV Charging Infrastructure Demand Analysis</h1>
 
<p align="center">
  An end-to-end analytics project for identifying EV charging infrastructure gaps,<br>
  ranking priority investment cities, and forecasting future demand across European markets.
</p>
 
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/MySQL-8.0%2B-4479A1?logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/Power%20BI-Pending-F2C811?logo=powerbi&logoColor=black" alt="Power BI">
</p>
 
**Live Streamlit Demo:** Pending
 
---
 
## Table of Contents
 
- [Overview](#overview)
- [Key Features](#key-features)
- [How It Works](#how-it-works)
- [Dashboard](#dashboard)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Database and SQL Views](#database-and-sql-views)
- [Power BI Dashboard](#power-bi-dashboard)
- [Screenshots](#screenshots)
- [Future Improvements](#future-improvements)
- [Author](#author)
 
---
 
## Overview
 
EV adoption is increasing faster than charging infrastructure in many cities. This project combines EV registration data, station availability, population, geography, growth metrics, and infrastructure status into a decision-support system for transport planners and investors.
 
The system provides:
 
- City-level priority rankings
- Infrastructure gap detection
- Charging demand and EV growth trends
- Geographic demand analysis
- Reusable SQL business insights
- Forecast-ready data outputs
- CSV exports for further analysis
 
The dataset contains more than 14,000 records across European cities and countries.
 
---
 
## Key Features
 
### Analytics
 
- Identifies high-priority cities using priority score and coverage gap
- Compares EV registrations with charging station availability
- Tracks month-over-month and year-over-year growth
- Measures EVs per station and infrastructure stress
- Profiles city tiers and infrastructure status
- Highlights charging deserts and underserved markets
 
### Interactive Dashboard
 
- Dark, responsive Streamlit interface
- Country, year, city tier, and infrastructure filters
- Executive KPI cards
- Interactive Plotly charts and maps
- Filtered dataset downloads
- Priority-city summary exports
- Optional forecast views
 
### Database Layer
 
- MySQL storage for cleaned city-level EV data
- Reusable analytical SQL views
- CSV-to-MySQL upload workflow
- Environment-based database configuration
 
---
 
## How It Works
 
```text
CSV Dataset
    │
    ▼
Data Cleaning and Standardization
    │
    ▼
MySQL Table: ev_data
    │
    ▼
SQL Analytical Views
    │
    ▼
Streamlit Dashboard
    │
    ▼
Rankings, Trends, Maps, Forecasts, and Downloads
```
 
**Workflow**
 
1. Load city-level EV and infrastructure data from CSV.
2. Standardize country, city tier, and infrastructure values.
3. Store cleaned records in MySQL.
4. Generate business-ready results through SQL views.
5. Apply geographic, temporal, and market filters in Streamlit.
6. Export filtered records and priority-city summaries.
 
---
 
## Dashboard
 
The Streamlit application includes:
 
| Section | Purpose |
|---|---|
| Overview | Market-level KPIs and infrastructure health |
| Priority Cities | Investment priorities ranked by demand and gap metrics |
| Trends | Monthly and yearly EV growth analysis |
| Geography | City-level EV and charging station maps |
| Feature Intelligence | Variables associated with EV registrations |
| SQL Insights | Results from reusable analytical database views |
| Forecast | Optional future-demand visualization |
| About | Project scope, dataset, and technology summary |
 
---
 
## Tech Stack
 
| Layer | Technology |
|---|---|
| Language | Python 3.9+ |
| Dashboard | Streamlit |
| Charts | Plotly, Matplotlib, Seaborn |
| Data Processing | Pandas, NumPy |
| Modeling | Scikit-learn |
| Database | MySQL 8.0+ |
| Database Connectivity | SQLAlchemy, PyMySQL |
| Configuration | python-dotenv |
| Business Intelligence | Microsoft Power BI |
| Analysis | Jupyter Notebook |
 
---
 
## Project Structure
 
```text
EV-Charging-Infrastructure-Demand-Analysis/
├── app/
│   ├── app.py
│   └── db_connection.py
├── Data/
│   └── europe_ev_dataset.csv
├── Notebook/
│   └── EV_Charging_Analysis.ipynb
├── SQL/
│   └── ev_charging_analysis.sql
├── Outputs/
│   ├── Data/
│   ├── Model Outputs/
│   ├── SQL_Results/
│   └── charts/
├── Screenshots/
├── Power BI Dashboards/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```
 
---
 
## Getting Started
 
### Prerequisites
 
- Python 3.9 or later
- MySQL 8.0 or later
- pip
 
Check the installed versions:
 
```bash
python --version
mysql --version
pip --version
```
 
### 1. Clone the Repository
 
```bash
git clone https://github.com/aimlwithbobby/EV-Charging-Infrastructure-Demand-Analysis.git
cd EV-Charging-Infrastructure-Demand-Analysis
```
 
### 2. Create a Virtual Environment
 
**Windows**
 
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
 
**Linux or macOS**
 
```bash
python3 -m venv venv
source venv/bin/activate
```
 
### 3. Install Dependencies
 
```bash
pip install -r requirements.txt
```
 
### 4. Configure the Database
 
Copy `.env.example` to `.env` in the project root and fill in your own values:
 
```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=ev_charging_analysis
```
 
> **Note:** `.env` is listed in `.gitignore` and must never be committed. Only `.env.example` (with placeholder values) belongs in the repository.
 
Initialize the database and analytical views:
 
```bash
mysql -u root -p < SQL/ev_charging_analysis.sql
```
 
Alternatively, use the helper module to test the connection, create the schema, and upload the CSV:
 
```python
from app.db_connection import test_connection, ensure_schema, upload_csv_to_mysql
 
test_connection()
ensure_schema(verbose=True)
upload_csv_to_mysql("Data/europe_ev_dataset.csv")
```
 
### 5. Run the Dashboard
 
```bash
streamlit run app/app.py
```
 
Open the local URL shown in the terminal, normally `http://localhost:8501`.
 
---
 
## Database and SQL Views
 
### Main Table
 
The `ev_data` table stores city-level values including:
 
- Country and city
- Year and month
- Population and population density
- EV, BEV, and PHEV registrations
- Charging stations and charging points
- EVs per station
- Coverage gap
- Demand and priority scores
- Infrastructure status
- City tier
- EV market share
- Adoption stage
 
### Analytical Views
 
| View | Purpose |
|---|---|
| `v_top_priority_cities` | Highest-priority investment cities |
| `v_monthly_mom_growth` | Month-over-month EV growth |
| `v_infra_status_profile` | Infrastructure status profiles |
| `v_charging_deserts` | Most underserved charging markets |
| `v_city_tier_gap` | Coverage gaps across city tiers |
| `v_yoy_ev_growth` | EV and charging station growth comparison |
 
**Example query**
 
```sql
SELECT *
FROM v_top_priority_cities
ORDER BY avg_priority_score DESC
LIMIT 10;
```
 
---
 
## Power BI Dashboard
 
A four-page Power BI dashboard will provide a stakeholder-facing companion to the Streamlit application.
 
**Status:** Pending
 
---
 
## Screenshots
 
### Dashboard Home
 
![Dashboard Home](Screenshots/Dashboard%20Home%20Overview.png)
 
### Priority Cities
 
![Priority Cities](Screenshots/Priority%20Cities.png)
 
### Trends Analysis
 
![Trends Analysis](Screenshots/Trends%20Analysis.png)
 
### Geographic Analysis
 
![Geographic Analysis](Screenshots/Geographic%20Analysis.png)
 
### SQL Insights
 
![SQL Insights](Screenshots/SQL%20Insights.png)
 
### Forecast View
 
![Forecast View](Screenshots/Forecast%20View.png)
 
---
 
## Future Improvements
 
- [ ] Add advanced forecasting models and model comparison
- [ ] Add city clustering for market segmentation
- [ ] Add anomaly detection for infrastructure stress
- [ ] Add PDF report generation
- [ ] Add automated unit and data-quality tests
- [ ] Add Docker support
- [ ] Add cloud database deployment
- [ ] Add direct Power BI refresh integration
 
---
 
## Author
 
**Bobby**
 
- LinkedIn: [bobbybalyan](https://www.linkedin.com/in/bobbybalyan/)
- GitHub: [aimlwithbobby](https://github.com/aimlwithbobby)
- Email: bobbybalyanaiml@gmail.com
 
Project repository: [EV-Charging-Infrastructure-Demand-Analysis](https://github.com/aimlwithbobby/EV-Charging-Infrastructure-Demand-Analysis)
 