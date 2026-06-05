"""
╔══════════════════════════════════════════════════════════════╗
║       🎵  SPOTIFY TRACKS — EDA DASHBOARD                    ║
║       Course  : Exploratory Data Analysis                   ║
║       Dataset : Spotify Tracks (SAP ID 70154626)            ║
╚══════════════════════════════════════════════════════════════╝
Run:  streamlit run app.py
"""

import streamlit as st
import pandas as pd
import os

from filters import load_data, apply_filters
from charts import (
    pie_chart, histogram, line_chart, bar_chart,
    scatter_plot, box_plot, heatmap,
    area_chart, count_plot, violin_plot,
)

# ── 1. Page configuration ────────────────────────────────────
st.set_page_config(
    page_title="🎵 Spotify EDA Dashboard",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── 2. Custom CSS (dark Spotify feel) ────────────────────────
st.markdown("""
<style>
    /* Main background */
    .stApp { background-color: #121212; color: #e0e0e0; }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #1a1a2e;
        border-right: 1px solid #333;
    }

    /* KPI cards */
    .kpi-card {
        background: linear-gradient(135deg, #1DB954 0%, #158a3e 100%);
        border-radius: 12px;
        padding: 18px 20px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(29,185,84,0.3);
    }
    .kpi-card h2 { margin: 0; font-size: 2rem; font-weight: 800; }
    .kpi-card p  { margin: 4px 0 0 0; font-size: 0.85rem; opacity: 0.9; }

    /* Section headers */
    .section-header {
        color: #1DB954;
        font-size: 1.25rem;
        font-weight: 700;
        border-left: 4px solid #1DB954;
        padding-left: 10px;
        margin: 25px 0 10px 0;
    }

    /* Chart containers */
    .chart-box {
        background: #1e1e2e;
        border-radius: 10px;
        padding: 10px;
        border: 1px solid #2a2a4a;
    }

    /* Divider */
    hr { border-color: #333; }
</style>
""", unsafe_allow_html=True)

# ── 3. Header ────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; padding: 20px 0 5px 0;'>
    <h1 style='color:#1DB954; font-size:2.6rem; margin-bottom:5px;'>
        🎵 Spotify Tracks EDA Dashboard
    </h1>
    <p style='color:#aaa; font-size:1rem;'>
        Exploratory Data Analysis &nbsp;|&nbsp; EDA Course Project &nbsp;|&nbsp;
        Instructor: Ali Hassan Sherazi
    </p>
</div>
<hr>
""", unsafe_allow_html=True)

# ── 4. Load data ─────────────────────────────────────────────
# ⚠️  IMPORTANT: Place your downloaded CSV inside the  data/  folder.
#    Keep the EXACT filename from Kaggle — do NOT rename it.
#    Update the filename below to match yours.
DATA_FOLDER = "data"

@st.cache_data(show_spinner="Loading dataset…")
def get_data(path):
    return load_data(path)

# Auto-detect CSV in data/ folder
csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")] \
            if os.path.exists(DATA_FOLDER) else []

if not csv_files:
    st.error(
        "⚠️  No CSV found in the `data/` folder.  \n"
        "Please download the Spotify Tracks dataset from Kaggle and place the "
        "**unzipped CSV** inside the `data/` folder, then refresh this page."
    )
    st.stop()

DATA_PATH = os.path.join(DATA_FOLDER, csv_files[0])
df_raw = get_data(DATA_PATH)

# ── 5. Sidebar filters ───────────────────────────────────────
st.sidebar.markdown(
    "<h2 style='color:#1DB954;'>🎛️ Dashboard Filters</h2>",
    unsafe_allow_html=True,
)
st.sidebar.markdown(f"**Dataset:** `{csv_files[0]}`")
st.sidebar.markdown(f"**Total Rows:** {len(df_raw):,}")
st.sidebar.markdown("---")

# 5a. Search / Text filter
search = st.sidebar.text_input("🔍 Search (any column keyword)", "")

# 5b. Genre multi-select
genres_selected = []
if "track_genre" in df_raw.columns:
    all_genres = sorted(df_raw["track_genre"].dropna().unique().tolist())
    genres_selected = st.sidebar.multiselect(
        "🎸 Genre(s)", all_genres, default=all_genres[:6],
    )

# 5c. Popularity range slider
pop_min, pop_max = 0, 100
if "popularity" in df_raw.columns:
    pop_min = int(df_raw["popularity"].min())
    pop_max = int(df_raw["popularity"].max())
pop_range = st.sidebar.slider(
    "🌟 Popularity Range", pop_min, pop_max, (pop_min, pop_max)
)

# 5d. Key multi-select
keys_selected = []
if "key" in df_raw.columns:
    key_names = {
        0:"C", 1:"C♯/D♭", 2:"D", 3:"D♯/E♭", 4:"E",
        5:"F", 6:"F♯/G♭", 7:"G", 8:"G♯/A♭", 9:"A",
        10:"A♯/B♭", 11:"B",
    }
    all_keys = sorted(df_raw["key"].dropna().unique().tolist())
    key_labels = [key_names.get(int(k), str(k)) for k in all_keys]
    selected_labels = st.sidebar.multiselect(
        "🎹 Musical Key(s)", key_labels, default=key_labels,
    )
    label_to_key = {v: k for k, v in key_names.items()}
    keys_selected = [label_to_key[l] for l in selected_labels
                     if l in label_to_key]

# 5e. Explicit dropdown
explicit_opt = st.sidebar.selectbox(
    "🔞 Explicit Content", ["All", "Non-Explicit", "Explicit"]
)

# 5f. Reset button
if st.sidebar.button("🔄 Reset All Filters"):
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown(
    "<small style='color:#888;'>Filters apply to ALL charts simultaneously.</small>",
    unsafe_allow_html=True,
)

# ── 6. Apply filters ─────────────────────────────────────────
df = apply_filters(
    df_raw,
    search_text=search,
    selected_genres=genres_selected if genres_selected else None,
    popularity_range=pop_range,
    selected_keys=keys_selected if keys_selected else None,
    explicit_filter=explicit_opt,
)

# ── 7. KPI summary cards ─────────────────────────────────────
st.markdown(
    "<div class='section-header'>📌 Key Metrics (filtered data)</div>",
    unsafe_allow_html=True,
)

k1, k2, k3, k4, k5 = st.columns(5)

with k1:
    st.markdown(f"""
    <div class='kpi-card'>
        <h2>{len(df):,}</h2><p>Total Tracks</p>
    </div>""", unsafe_allow_html=True)

with k2:
    val = f"{df['popularity'].mean():.1f}" if "popularity" in df.columns and not df.empty else "–"
    st.markdown(f"""
    <div class='kpi-card'>
        <h2>{val}</h2><p>Avg Popularity</p>
    </div>""", unsafe_allow_html=True)

with k3:
    val = f"{df['tempo'].mean():.0f}" if "tempo" in df.columns and not df.empty else "–"
    st.markdown(f"""
    <div class='kpi-card'>
        <h2>{val}</h2><p>Avg Tempo (BPM)</p>
    </div>""", unsafe_allow_html=True)

with k4:
    val = f"{df['energy'].mean():.2f}" if "energy" in df.columns and not df.empty else "–"
    st.markdown(f"""
    <div class='kpi-card'>
        <h2>{val}</h2><p>Avg Energy</p>
    </div>""", unsafe_allow_html=True)

with k5:
    val = f"{df['danceability'].mean():.2f}" if "danceability" in df.columns and not df.empty else "–"
    st.markdown(f"""
    <div class='kpi-card'>
        <h2>{val}</h2><p>Avg Danceability</p>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

if df.empty:
    st.warning("⚠️  No tracks match the current filters. Please widen your selection.")
    st.stop()

# ── 8. Charts ─────────────────────────────────────────────────

# Row 1 — Distribution & Composition
st.markdown("<div class='section-header'>🎼 Distribution & Composition</div>",
            unsafe_allow_html=True)
c1, c2 = st.columns(2)
with c1:
    with st.container():
        st.pyplot(pie_chart(df), use_container_width=True)
with c2:
    with st.container():
        st.pyplot(histogram(df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# Row 2 — Trends
st.markdown("<div class='section-header'>📈 Trends Over Sequence</div>",
            unsafe_allow_html=True)
c3, c4 = st.columns(2)
with c3:
    st.pyplot(line_chart(df), use_container_width=True)
with c4:
    st.pyplot(area_chart(df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# Row 3 — Category comparisons
st.markdown("<div class='section-header'>📊 Category Comparisons</div>",
            unsafe_allow_html=True)
c5, c6 = st.columns(2)
with c5:
    st.pyplot(bar_chart(df), use_container_width=True)
with c6:
    st.pyplot(count_plot(df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# Row 4 — Relationships
st.markdown("<div class='section-header'>🔗 Relationships Between Features</div>",
            unsafe_allow_html=True)
c7, c8 = st.columns(2)
with c7:
    st.pyplot(scatter_plot(df), use_container_width=True)
with c8:
    st.pyplot(heatmap(df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# Row 5 — Statistical distributions
st.markdown("<div class='section-header'>🎻 Statistical Distributions</div>",
            unsafe_allow_html=True)
c9, c10 = st.columns(2)
with c9:
    st.pyplot(box_plot(df), use_container_width=True)
with c10:
    st.pyplot(violin_plot(df), use_container_width=True)

# ── 9. Raw data preview ───────────────────────────────────────
st.markdown("<br><hr>", unsafe_allow_html=True)
with st.expander("🗂️  Preview Filtered Data"):
    st.dataframe(df.head(200), use_container_width=True)
    st.caption(f"Showing first 200 of {len(df):,} filtered rows.")

# ── 10. Footer ────────────────────────────────────────────────
st.markdown("""
<hr>
<div style='text-align:center; color:#555; font-size:0.8rem; padding:10px;'>
    🎵 Spotify Tracks EDA Dashboard &nbsp;|&nbsp;
    EDA Course &nbsp;|&nbsp;
    Instructor: Ali Hassan Sherazi &nbsp;|&nbsp;
    Built with Python · Pandas · Matplotlib · Seaborn · Streamlit
</div>
""", unsafe_allow_html=True)
