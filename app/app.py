from pathlib import Path
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="EV Infrastructure Analytics", layout="wide", initial_sidebar_state="expanded")

# Professional, light analytics theme
C = {
    "blue": "#1A73E8", "blue_light": "#E8F0FE", "teal": "#0F9D8A",
    "green": "#188038", "amber": "#F9AB00", "red": "#D93025",
    "ink": "#202124", "muted": "#5F6368", "line": "#DADCE0",
    "canvas": "#F8F9FA", "white": "#FFFFFF", "grid": "#E8EAED"
}

st.markdown(f"""
<style>
:root {{ color-scheme: light; }}
html, body, [class*="css"] {{ font-family: Inter, Roboto, Arial, sans-serif; }}
.stApp {{ background: {C['canvas']}; color: {C['ink']}; }}
[data-testid="stHeader"] {{ background: rgba(248,249,250,.92); }}
[data-testid="stSidebar"] {{ background: #fff; border-right: 1px solid {C['line']}; }}
[data-testid="stSidebar"] * {{ color: {C['ink']}; }}
.block-container {{ max-width: 1500px; padding-top: 1.5rem; padding-bottom: 3rem; }}
h1,h2,h3,h4,p,label {{ color: {C['ink']}; }}
h1 {{ font-size: 1.85rem !important; font-weight: 650 !important; letter-spacing: -.035em; }}
h2 {{ font-size: 1.25rem !important; font-weight: 650 !important; }}
h3 {{ font-size: 1.02rem !important; font-weight: 650 !important; }}
[data-testid="stMetric"] {{ background: #fff; border: 1px solid {C['line']}; border-radius: 12px; padding: 16px 18px; box-shadow: 0 1px 2px rgba(60,64,67,.05); }}
[data-testid="stMetricLabel"] p {{ color: {C['muted']} !important; font-size: .83rem !important; }}
[data-testid="stMetricValue"] {{ color: {C['ink']} !important; font-size: 1.7rem !important; font-weight: 650 !important; }}
[data-testid="stMetricDelta"] {{ font-size: .78rem !important; }}
.stTabs [data-baseweb="tab-list"] {{ gap: 8px; border-bottom: 1px solid {C['line']}; }}
.stTabs [data-baseweb="tab"] {{ color: {C['muted']}; font-weight: 550; }}
.stTabs [aria-selected="true"] {{ color: {C['blue']} !important; }}
.stButton button, .stDownloadButton button {{ border-radius: 8px; border: 1px solid {C['line']}; }}
div[data-testid="stDataFrame"] {{ border: 1px solid {C['line']}; border-radius: 10px; overflow: hidden; }}
hr {{ border-color: {C['line']}; }}
.eyebrow {{ color: {C['blue']}; font-size: .72rem; font-weight: 700; letter-spacing: .09em; text-transform: uppercase; margin-bottom: .35rem; }}
.subtle {{ color: {C['muted']}; font-size: .88rem; }}
.panel {{ background: #fff; border: 1px solid {C['line']}; border-radius: 12px; padding: 16px 18px; }}
.sidebar-brand {{ font-size: 1.1rem; font-weight: 700; letter-spacing: -.02em; }}
.sidebar-caption {{ color: {C['muted']}; font-size: .78rem; margin-top: .2rem; }}
</style>
""", unsafe_allow_html=True)

ROOT = Path(__file__).resolve().parent.parent

@st.cache_data(show_spinner=False)
def load_main_data():
    candidates = [ROOT / "Outputs" / "Data" / "ev_data_cleaned_final.csv", ROOT / "Outputs" / "cleaned_ev_data.csv", ROOT / "Data" / "europe_ev_dataset.csv"]
    for p in candidates:
        if p.exists():
            data = pd.read_csv(p)
            data.columns = [str(x).strip().lower() for x in data.columns]
            if "date" not in data and {"year", "month"}.issubset(data.columns):
                data["date"] = pd.to_datetime(dict(year=data.year, month=data.month, day=1), errors="coerce")
            else:
                data["date"] = pd.to_datetime(data["date"], errors="coerce")
            for col in ["country", "city", "infra_status", "city_tier"]:
                if col in data: data[col] = data[col].astype("string").str.strip()
            return data.dropna(subset=["date"]).copy(), str(p.relative_to(ROOT))
    return None, None

@st.cache_data(show_spinner=False)
def load_csv(relative_path):
    p = ROOT / relative_path
    return pd.read_csv(p) if p.exists() else None

def fmt(value, decimals=0):
    if pd.isna(value): return "—"
    return f"{value:,.{decimals}f}"

def style_fig(fig, height=360):
    fig.update_layout(
        height=height, paper_bgcolor="white", plot_bgcolor="white",
        font=dict(family="Inter, Roboto, Arial", color=C["ink"], size=12),
        margin=dict(l=12, r=12, t=42, b=12),
        title=dict(font=dict(size=14, color=C["ink"]), x=0.02, xanchor="left"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, title=None),
        hoverlabel=dict(bgcolor="white", bordercolor=C["line"], font_color=C["ink"]),
    )
    fig.update_xaxes(showgrid=False, linecolor=C["line"], tickfont=dict(color=C["muted"]))
    fig.update_yaxes(showgrid=True, gridcolor=C["grid"], zeroline=False, tickfont=dict(color=C["muted"]))
    return fig

def section(title, note=None):
    st.markdown(f"### {title}")
    if note: st.markdown(f'<div class="subtle">{note}</div>', unsafe_allow_html=True)

def download_csv(frame, filename, label="Export CSV"):
    st.download_button(label, frame.to_csv(index=False).encode("utf-8"), filename, "text/csv", use_container_width=True)

df, source_file = load_main_data()