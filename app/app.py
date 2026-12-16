"""Interactive dashboard for the EV charging infrastructure analysis."""

from pathlib import Path

import pandas as pd
import plotly.express as px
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


df, source_path = load_data()
st.title("EV Charging Infrastructure Demand Analysis")
st.caption("Explore EV adoption, charging coverage, and city-level infrastructure priorities.")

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

overview_tab, priority_tab, geography_tab, data_tab = st.tabs(
    ["Overview", "Priority cities", "Geography", "Data and exports"]
)

with overview_tab:
    left, right = st.columns(2)
    with left:
        st.subheader("Monthly EV registrations")
        if {"date", "ev_registrations"}.issubset(filtered.columns):
            trend = filtered.groupby("date", as_index=False)["ev_registrations"].sum()
            trend_chart = px.line(
                trend,
                x="date",
                y="ev_registrations",
                markers=True,
                labels={"date": "Month", "ev_registrations": "Registrations"},
            )
            trend_chart.update_layout(template="plotly_white", height=390)
            st.plotly_chart(trend_chart, use_container_width=True)
        else:
            st.info("Date and EV registration fields are required for this chart.")

    with right:
        st.subheader("Infrastructure status · latest snapshot")
        if "infra_status" in snapshot.columns:
            status_counts = snapshot["infra_status"].value_counts().rename_axis("status").reset_index(name="city_markets")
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
            st.plotly_chart(status_chart, use_container_width=True)
        else:
            st.info("Infrastructure status is unavailable in this dataset.")

    if latest_date is not None:
        st.caption(f"Latest snapshot shown: {latest_date:%B %Y}.")

with priority_tab:
    st.subheader("Highest-priority city markets")
    st.caption("Ranking uses the source-provided priority score in the latest filtered snapshot.")
    if "priority_score" in snapshot.columns and "city" in snapshot.columns:
        priority = snapshot.sort_values("priority_score", ascending=False).head(20).copy()
        if "country" in priority.columns:
            priority["location"] = priority["city"].astype(str) + ", " + priority["country"].astype(str)
        else:
            priority["location"] = priority["city"].astype(str)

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
        st.plotly_chart(bar_chart, use_container_width=True)

        display_columns = [
            column for column in (
                "country", "state", "city", "priority_score", "coverage_gap",
                "ev_registrations", "charging_stations", "infra_status",
            ) if column in priority.columns
        ]
        st.dataframe(priority[display_columns], hide_index=True, use_container_width=True)
        st.download_button(
            "Download priority city markets",
            data=csv_bytes(priority[display_columns]),
            file_name="priority_city_markets.csv",
            mime="text/csv",
        )
    else:
        st.info("City and priority-score fields are required for this view.")

with geography_tab:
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
            st.plotly_chart(geo_chart, use_container_width=True)
        else:
            st.info("No valid coordinates are available for this selection.")
    else:
        st.info("Latitude and longitude fields are required for the location view.")

with data_tab:
    st.subheader("Filtered records")
    st.write(f"{len(filtered):,} records match the current sidebar filters.")
    st.download_button(
        "Download filtered records",
        data=csv_bytes(filtered),
        file_name="filtered_ev_charging_records.csv",
        mime="text/csv",
    )
    st.dataframe(filtered, hide_index=True, use_container_width=True)
