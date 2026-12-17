"""Interactive dashboard for the EV charging infrastructure analysis."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


st.set_page_config(
    page_title="EV Charging Infrastructure Demand Analysis",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).resolve().parent.parent
DATA_CANDIDATES = [
    ROOT / "Outputs" / "Data" / "ev_data_cleaned_final.csv",
    ROOT / "Outputs" / "cleaned_ev_data.csv",
    ROOT / "Data" / "europe_ev_dataset.csv",
]
STATUS_COLORS = {
    "Critical Gap": "#D93025",
    "Needs Attention": "#F9AB00",
    "Adequate": "#188038",
}


@st.cache_data(show_spinner="Loading the project dataset…")
def load_data():
    """Load the first available CSV and normalize fields used by the dashboard."""
    for path in DATA_CANDIDATES:
        if not path.exists():
            continue

        data = pd.read_csv(path)
        data.columns = data.columns.str.strip().str.lower()
        if "date" not in data.columns and {"year", "month"}.issubset(data.columns):
            data["date"] = pd.to_datetime(
                dict(year=data["year"], month=data["month"], day=1), errors="coerce"
            )
        elif "date" in data.columns:
            data["date"] = pd.to_datetime(data["date"], errors="coerce")

        numeric_columns = (
            "year", "ev_registrations", "charging_stations", "charging_points",
            "ev_per_station", "coverage_gap", "priority_score", "latitude", "longitude",
        )
        for column in numeric_columns:
            if column in data.columns:
                data[column] = pd.to_numeric(data[column], errors="coerce")
        return data, path

    return pd.DataFrame(), None


def csv_bytes(data):
    """Return UTF-8 CSV bytes that open cleanly in common spreadsheet apps."""
    return data.to_csv(index=False).encode("utf-8-sig")


@st.cache_data(show_spinner=False)
def load_output_csv(path):
    """Load a saved SQL or model result CSV when it exists."""
    return pd.read_csv(path)


df, source_path = load_data()
st.markdown(
    """
    <style>
        @keyframes section-change {
            from { opacity: 0; transform: translateY(7px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .dashboard-hero {
            margin: 0.25rem 0 1.25rem;
        }

        .dashboard-eyebrow {
            margin-bottom: 0.35rem;
            color: #1a73e8;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }

        .dashboard-hero h1 {
            margin: 0;
            color: #172b4d;
            font-size: clamp(1.7rem, 3vw, 2.35rem);
            font-weight: 750;
            letter-spacing: -0.035em;
            line-height: 1.16;
        }

        .dashboard-hero p {
            margin: 0.48rem 0 0;
            color: #52647a;
            font-size: 0.98rem;
        }

        [class*="st-key-section-"] {
            animation: section-change 320ms cubic-bezier(.2,.75,.25,1) both;
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                scroll-behavior: auto !important;
                transition-duration: 0.01ms !important;
            }
        }
    </style>
    <div class="dashboard-hero">
        <div class="dashboard-eyebrow">European EV market analysis</div>
        <h1>EV Charging Infrastructure Demand Analysis</h1>
        <p>Explore EV adoption, charging coverage, and city-level infrastructure priorities.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if df.empty:
    st.error("No dataset was found. Add a project CSV under Outputs/Data or Data and reload the app.")
    st.stop()

date_min = df["date"].min() if "date" in df.columns else pd.NaT
date_max = df["date"].max() if "date" in df.columns else pd.NaT
date_summary = (
    f"{date_min:%b %Y}–{date_max:%b %Y}"
    if pd.notna(date_min) and pd.notna(date_max)
    else "date range unavailable"
)
st.markdown(
    "### About this analysis\n"
    "This dashboard compares monthly EV registrations with reported charging "
    "infrastructure across city markets. It is intended for exploratory analysis: "
    "coverage gap, priority score, and infrastructure status are supplied by the "
    "prepared dataset and are not recalculated by this app."
)
st.caption(
    f"Loaded `{source_path.relative_to(ROOT)}` · {len(df):,} records · "
    f"{df['country'].nunique():,} countries · {df['city'].nunique():,} distinct city names · {date_summary}"
)

with st.expander("Data and metric notes"):
    st.write(
        "The repository does not document an upstream source URL for the included CSV. "
        "The notebook creates the prepared file from the repository's source CSV by "
        "removing duplicates and out-of-scope records, imputing selected numeric nulls, "
        "and adding calendar and historical features. The formulas and source definitions "
        "for coverage gap, priority score, and infrastructure status are not recorded; "
        "treat them as source-provided indicators, not independently verified measures."
    )

with st.sidebar:
    st.header("Dashboard filters")
    filtered = df.copy()

    if "country" in filtered.columns:
        country_options = sorted(filtered["country"].dropna().astype(str).unique())
        selected_countries = st.multiselect(
            "Country", country_options, default=country_options
        )
        filtered = filtered[filtered["country"].astype(str).isin(selected_countries)]

    if "year" in filtered.columns:
        year_values = pd.to_numeric(filtered["year"], errors="coerce")
        year_options = sorted(year_values.dropna().astype(int).unique().tolist())
        selected_years = st.multiselect("Year", year_options, default=year_options)
        filtered = filtered[year_values.isin(selected_years)]

    if "infra_status" in filtered.columns:
        status_options = sorted(filtered["infra_status"].dropna().astype(str).unique())
        selected_statuses = st.multiselect(
            "Infrastructure status", status_options, default=status_options
        )
        filtered = filtered[filtered["infra_status"].astype(str).isin(selected_statuses)]

    st.caption("Filters apply to every dashboard section and export.")

if filtered.empty:
    st.info("No records match these filters. Adjust the selections in the sidebar.")
    st.stop()

if "date" in filtered.columns and filtered["date"].notna().any():
    latest_date = filtered["date"].max()
    snapshot = filtered[filtered["date"].eq(latest_date)].copy()
else:
    latest_date = None
    snapshot = filtered.copy()

location_keys = [column for column in ("country", "state", "city") if column in snapshot]
if location_keys:
    snapshot = snapshot.drop_duplicates(subset=location_keys, keep="last")

ev_total = filtered["ev_registrations"].sum(min_count=1) if "ev_registrations" in filtered else None
station_total = snapshot["charging_stations"].sum(min_count=1) if "charging_stations" in snapshot else None
city_count = len(snapshot)
gap_average = snapshot["coverage_gap"].mean() if "coverage_gap" in snapshot else None

metric_columns = st.columns(4)
metric_columns[0].metric(
    "EV registrations · selected period",
    f"{ev_total:,.0f}" if pd.notna(ev_total) else "—",
)
metric_columns[1].metric(
    "Charging stations · latest snapshot",
    f"{station_total:,.0f}" if pd.notna(station_total) else "—",
    delta=f"{latest_date:%b %Y}" if latest_date is not None else None,
)
metric_columns[2].metric("City markets · latest snapshot", f"{city_count:,}")
metric_columns[3].metric(
    "Mean coverage gap · latest snapshot",
    f"{gap_average:,.2f}" if pd.notna(gap_average) else "—",
)

(
    overview_tab,
    trends_tab,
    priority_tab,
    geography_tab,
    feature_tab,
    sql_tab,
    forecast_tab,
    data_tab,
    about_tab,
) = st.tabs(
    [
        "Overview",
        "Trends",
        "Priority Cities",
        "Geography",
        "Feature Intelligence",
        "SQL Insights",
        "Forecast",
        "Data and Exports",
        "About",
    ],
    on_change="rerun",
    key="dashboard_navigation",
)

if overview_tab.open:
    with st.container(key="section-overview"):
        st.subheader("Infrastructure status · latest snapshot")
        left, right = st.columns([1, 1.4])
        with left:
            if "infra_status" in snapshot.columns:
                status_counts = (
                    snapshot["infra_status"]
                    .value_counts()
                    .rename_axis("status")
                    .reset_index(name="city_markets")
                )
                status_chart = px.pie(
                    status_counts,
                    names="status",
                    values="city_markets",
                    hole=0.48,
                    color="status",
                    color_discrete_map=STATUS_COLORS,
                    labels={"status": "Status", "city_markets": "City markets"},
                )
                status_chart.update_layout(template="plotly_white", height=390)
                st.plotly_chart(status_chart, width="stretch")
            else:
                st.info("Infrastructure status is unavailable in this dataset.")

        with right:
            st.markdown("#### Highest-priority markets")
            if {"city", "priority_score"}.issubset(snapshot.columns):
                top = snapshot.sort_values("priority_score", ascending=False).head(8).copy()
                top["location"] = top["city"].astype(str)
                if "country" in top.columns:
                    top["location"] += ", " + top["country"].astype(str)
                preview = px.bar(
                    top.sort_values("priority_score"),
                    x="priority_score",
                    y="location",
                    color="infra_status" if "infra_status" in top.columns else None,
                    color_discrete_map=STATUS_COLORS,
                    labels={"priority_score": "Priority score", "location": "City market"},
                )
                preview.update_layout(template="plotly_white", height=390, showlegend=False)
                st.plotly_chart(preview, width="stretch")

        if latest_date is not None:
            st.caption(f"Snapshot date: {latest_date:%B %Y}. Use the tabs to explore trends, rankings, SQL outputs, and the saved forecast.")

if trends_tab.open:
    with st.container(key="section-trends"):
        st.subheader("EV registrations over time")
        if {"date", "ev_registrations"}.issubset(filtered.columns):
            trend = filtered.groupby("date", as_index=False)["ev_registrations"].sum()
            trend_chart = px.line(
                trend,
                x="date",
                y="ev_registrations",
                markers=True,
                labels={"date": "Month", "ev_registrations": "Registrations"},
            )
            trend_chart.update_layout(template="plotly_white", height=480)
            st.plotly_chart(trend_chart, width="stretch")
            st.caption("Monthly registrations are summed across the city-level rows matching the current filters.")
        else:
            st.info("Date and EV registration fields are required for this chart.")

if priority_tab.open:
    with st.container(key="section-priority"):
        st.subheader("Highest-priority city markets")
        st.caption("Ranking uses the source-provided priority score in the latest filtered snapshot.")
        if "priority_score" in snapshot.columns and "city" in snapshot.columns:
            priority = snapshot.sort_values("priority_score", ascending=False).head(20).copy()
            priority["location"] = priority["city"].astype(str)
            if "country" in priority.columns:
                priority["location"] += ", " + priority["country"].astype(str)

            bar_chart = px.bar(
                priority.sort_values("priority_score"),
                x="priority_score",
                y="location",
                color="infra_status" if "infra_status" in priority.columns else None,
                color_discrete_map=STATUS_COLORS,
                labels={"priority_score": "Priority score (source field)", "location": "City market"},
                hover_data=[
                    column for column in ("country", "coverage_gap", "ev_registrations", "charging_stations", "infra_status")
                    if column in priority.columns
                ],
            )
            bar_chart.update_layout(template="plotly_white", height=570, showlegend=True)
            st.plotly_chart(bar_chart, width="stretch")

            display_columns = [
                column for column in (
                    "country", "state", "city", "priority_score", "coverage_gap",
                    "ev_registrations", "charging_stations", "infra_status",
                ) if column in priority.columns
            ]
            st.dataframe(priority[display_columns], hide_index=True, width="stretch")
            st.download_button(
                "Download priority city markets",
                data=csv_bytes(priority[display_columns]),
                file_name="priority_city_markets.csv",
                mime="text/csv",
            )
        else:
            st.info("City and priority-score fields are required for this view.")

if geography_tab.open:
    with st.container(key="section-geography"):
        st.subheader("City market locations")
        st.caption("Marker color shows the source-provided infrastructure status.")
        coordinate_fields = {"latitude", "longitude"}
        if coordinate_fields.issubset(snapshot.columns):
            map_data = snapshot.dropna(subset=["latitude", "longitude"])
            if not map_data.empty:
                geo_chart = px.scatter_geo(
                    map_data,
                    lat="latitude",
                    lon="longitude",
                    color="infra_status" if "infra_status" in map_data.columns else None,
                    color_discrete_map=STATUS_COLORS,
                    hover_name="city" if "city" in map_data.columns else None,
                    hover_data=[column for column in ("country", "priority_score", "coverage_gap") if column in map_data.columns],
                    projection="natural earth",
                    height=600,
                    labels={"latitude": "Latitude", "longitude": "Longitude"},
                )
                geo_chart.update_layout(template="plotly_white", geo_scope="europe")
                st.plotly_chart(geo_chart, width="stretch")
            else:
                st.info("No valid coordinates are available for this selection.")
        else:
            st.info("Latitude and longitude fields are required for the location view.")

if feature_tab.open:
    with st.container(key="section-feature-intelligence"):
        st.subheader("Observed associations with EV registrations")
        st.caption("These correlations are descriptive associations in the filtered data, not causal effects or validated model importance.")
        candidate_features = [
            "bev_registrations", "phev_registrations", "ev_stock_city",
            "charging_stations", "charging_points", "population",
            "population_density", "ev_market_share_pct", "bev_share_pct",
            "ev_per_station", "coverage_gap", "demand_score", "priority_score",
        ]
        usable_features = [column for column in candidate_features if column in filtered.columns]
        if "ev_registrations" in filtered.columns and usable_features:
            correlations = (
                filtered[["ev_registrations", *usable_features]]
                .corr(numeric_only=True)["ev_registrations"]
                .drop("ev_registrations")
                .dropna()
                .sort_values(key=lambda values: values.abs())
                .tail(12)
                .sort_values()
                .rename("correlation")
                .rename_axis("field").reset_index(name="correlation")
            )
            corr_chart = px.bar(
                correlations,
                x="correlation",
                y="field",
                color="correlation",
                color_continuous_scale="RdBu",
                color_continuous_midpoint=0,
                labels={"correlation": "Pearson correlation", "field": "Dataset field"},
            )
            corr_chart.update_layout(template="plotly_white", height=520)
            st.plotly_chart(corr_chart, width="stretch")
            st.info("Several fields may be mathematically related to registrations or to one another. Correlation does not establish a driver of demand.")
        else:
            st.info("Numeric EV registration and comparison fields are required for this view.")

if sql_tab.open:
    with st.container(key="section-sql-insights"):
        st.subheader("Saved SQL analysis results")
        sql_files = {
            "Top priority cities": ROOT / "Outputs" / "SQL_Results" / "sql_q1_priority_cities.csv",
            "Charging deserts": ROOT / "Outputs" / "SQL_Results" / "sql_q4_charging_deserts.csv",
            "Coverage gap by city tier": ROOT / "Outputs" / "SQL_Results" / "sql_q5_city_tier_gap.csv",
            "Year-over-year growth": ROOT / "Outputs" / "SQL_Results" / "sql_q6_yoy_growth.csv",
        }
        available_sql = {name: path for name, path in sql_files.items() if path.exists()}
        if available_sql:
            selected_sql = st.selectbox("SQL result", list(available_sql))
            sql_data = load_output_csv(str(available_sql[selected_sql]))
            st.write(f"{len(sql_data):,} result rows")
            st.dataframe(sql_data, hide_index=True, width="stretch")
            st.download_button(
                "Download this SQL result",
                data=csv_bytes(sql_data),
                file_name=available_sql[selected_sql].name,
                mime="text/csv",
            )
        else:
            st.info("No saved SQL result CSVs were found under Outputs/SQL_Results.")

if forecast_tab.open:
    with st.container(key="section-forecast"):
        st.subheader("Saved EV registration forecast")
        forecast_path = ROOT / "Outputs" / "Model Outputs" / "forecast.csv"
        if forecast_path.exists():
            forecast = load_output_csv(str(forecast_path))
            if {"ds", "yhat"}.issubset(forecast.columns):
                forecast["ds"] = pd.to_datetime(forecast["ds"], errors="coerce")
                forecast = forecast.dropna(subset=["ds", "yhat"]).sort_values("ds")
                figure = go.Figure()
                if {"yhat_lower", "yhat_upper"}.issubset(forecast.columns):
                    figure.add_trace(go.Scatter(
                        x=forecast["ds"], y=forecast["yhat_upper"],
                        mode="lines", line={"width": 0}, showlegend=False, hoverinfo="skip",
                    ))
                    figure.add_trace(go.Scatter(
                        x=forecast["ds"], y=forecast["yhat_lower"],
                        mode="lines", line={"width": 0}, fill="tonexty",
                        fillcolor="rgba(26,115,232,0.16)", name="Model interval",
                    ))
                figure.add_trace(go.Scatter(
                    x=forecast["ds"], y=forecast["yhat"], mode="lines+markers",
                    line={"color": "#1A73E8", "width": 2.5}, name="Forecast output",
                ))
                figure.update_layout(
                    template="plotly_white", height=480,
                    xaxis_title="Month", yaxis_title="EV registrations (model output)",
                )
                st.plotly_chart(figure, width="stretch")
                st.warning("This is a saved exploratory model output. It does not respond to the sidebar filters and has not been validated with a time-aware holdout.")
                st.download_button(
                    "Download forecast data",
                    data=csv_bytes(forecast),
                    file_name="ev_registration_forecast.csv",
                    mime="text/csv",
                )
            else:
                st.error("The forecast CSV is missing the expected ds and yhat columns.")
        else:
            st.info("No forecast CSV was found under Outputs/Model Outputs.")

if data_tab.open:
    with st.container(key="section-data-exports"):
        st.subheader("Filtered records")
        st.write(f"{len(filtered):,} records match the current sidebar filters.")
        st.download_button(
            "Download filtered records",
            data=csv_bytes(filtered),
            file_name="filtered_ev_charging_records.csv",
            mime="text/csv",
        )
        st.dataframe(filtered, hide_index=True, width="stretch")

if about_tab.open:
    with st.container(key="section-about"):
        st.subheader("About this project")
        st.write(
            "This portfolio project explores monthly EV adoption and charging "
            "infrastructure across European city markets using Python, Pandas, "
            "Streamlit, Plotly, MySQL, and scikit-learn. It combines data preparation, "
            "exploratory analysis, SQL business questions, and model artifacts."
        )
        st.markdown("#### Data and methodology")
        st.write(
            "The dashboard uses the prepared 2021–2025 CSV. The notebook removes exact "
            "duplicates and out-of-scope records, imputes selected numeric fields, "
            "drops rows with missing cities or negative station counts, and adds calendar, "
            "lag, rolling, and city-average features. The raw dataset's upstream source "
            "and license are not documented in this repository."
        )
        st.markdown("#### Important limitations")
        st.write(
            "Coverage gap matches max(ev_per_station - 22, 0) in the prepared file, but "
            "the 22-unit reference rationale is not documented. Priority score is a "
            "source-provided field with no recorded formula. Model artifacts are "
            "exploratory; the notebook currently contains time and city leakage risks, "
            "so its reported performance should not be treated as validated forecasts."
        )
        st.caption(f"Prepared data file: {source_path.relative_to(ROOT)} · {len(df):,} records · {date_summary}.")
