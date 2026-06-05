import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# ── Global theme ────────────────────────────────────────────
SPOTIFY_GREEN = "#1DB954"
SPOTIFY_BLACK = "#191414"
SPOTIFY_WHITE = "#FFFFFF"
ACCENT       = "#1ED760"
PALETTE      = "viridis"

sns.set_theme(style="darkgrid", rc={
    "axes.facecolor":  "#1e1e2e",
    "figure.facecolor":"#1e1e2e",
    "axes.edgecolor":  "#444466",
    "axes.labelcolor": "#ccccdd",
    "xtick.color":     "#ccccdd",
    "ytick.color":     "#ccccdd",
    "text.color":      "#ccccdd",
    "grid.color":      "#333355",
    "grid.linewidth":  0.5,
})

def _fig(w=8, h=5):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.patch.set_facecolor("#1e1e2e")
    return fig, ax

def _no_data(ax, title):
    ax.set_title(title, color=SPOTIFY_GREEN, fontsize=13, fontweight="bold")
    ax.text(0.5, 0.5, "Not enough data", ha="center", va="center",
            transform=ax.transAxes, color="#888", fontsize=12)
    ax.set_axis_off()


# ── 1. Pie Chart ─────────────────────────────────────────────
def pie_chart(df: pd.DataFrame):
    fig, ax = _fig(7, 5)
    if "track_genre" not in df.columns or df.empty:
        _no_data(ax, "Genre Distribution"); return fig
    counts = df["track_genre"].value_counts().head(8)
    colors = sns.color_palette("viridis", len(counts))
    wedges, texts, autotexts = ax.pie(
        counts, labels=counts.index, autopct="%1.1f%%",
        colors=colors, startangle=140,
        wedgeprops={"edgecolor": "#1e1e2e", "linewidth": 1.5},
    )
    for t in texts:   t.set_color("#ccccdd"); t.set_fontsize(9)
    for a in autotexts: a.set_color("white"); a.set_fontsize(8)
    ax.set_title("🎵 Top Genres – Proportional Distribution",
                 color=SPOTIFY_GREEN, fontsize=13, fontweight="bold", pad=15)
    ax.legend(counts.index, loc="lower right", fontsize=8,
              facecolor="#2a2a3e", edgecolor="#444", labelcolor="#ccc")
    plt.tight_layout()
    return fig


# ── 2. Histogram ─────────────────────────────────────────────
def histogram(df: pd.DataFrame):
    fig, ax = _fig(8, 4)
    if "popularity" not in df.columns or df.empty:
        _no_data(ax, "Popularity Distribution"); return fig
    sns.histplot(df["popularity"].dropna(), bins=30, kde=True,
                 color=SPOTIFY_GREEN, ax=ax, edgecolor="#1e1e2e", linewidth=0.4)
    ax.lines[0].set_color(ACCENT) if ax.lines else None
    ax.set_title("📊 Popularity Distribution (Histogram)",
                 color=SPOTIFY_GREEN, fontsize=13, fontweight="bold")
    ax.set_xlabel("Popularity Score (0–100)", color="#ccccdd")
    ax.set_ylabel("Number of Tracks", color="#ccccdd")
    plt.tight_layout()
    return fig


# ── 3. Line Chart ─────────────────────────────────────────────
def line_chart(df: pd.DataFrame):
    fig, ax = _fig(8, 4)
    if "tempo" not in df.columns or df.empty:
        _no_data(ax, "Tempo Trend"); return fig
    data = df["tempo"].dropna().reset_index(drop=True).head(300)
    ax.plot(data.index, data.values, color=SPOTIFY_GREEN, linewidth=1.2, alpha=0.9)
    ax.fill_between(data.index, data.values,
                    alpha=0.12, color=SPOTIFY_GREEN)
    ax.set_title("📈 Tempo Trend – First 300 Tracks",
                 color=SPOTIFY_GREEN, fontsize=13, fontweight="bold")
    ax.set_xlabel("Track Index", color="#ccccdd")
    ax.set_ylabel("Tempo (BPM)", color="#ccccdd")
    plt.tight_layout()
    return fig


# ── 4. Bar Chart ─────────────────────────────────────────────
def bar_chart(df: pd.DataFrame):
    fig, ax = _fig(8, 5)
    if "track_genre" not in df.columns or "popularity" not in df.columns or df.empty:
        _no_data(ax, "Avg Popularity by Genre"); return fig
    avg = (df.groupby("track_genre")["popularity"]
             .mean().sort_values(ascending=False).head(10))
    bars = ax.barh(avg.index[::-1], avg.values[::-1],
                   color=sns.color_palette("viridis", 10))
    for bar, val in zip(bars, avg.values[::-1]):
        ax.text(val + 0.5, bar.get_y() + bar.get_height() / 2,
                f"{val:.1f}", va="center", ha="left",
                color="#ccc", fontsize=9)
    ax.set_title("🎸 Average Popularity by Genre (Top 10)",
                 color=SPOTIFY_GREEN, fontsize=13, fontweight="bold")
    ax.set_xlabel("Average Popularity", color="#ccccdd")
    ax.set_ylabel("Genre", color="#ccccdd")
    plt.tight_layout()
    return fig


# ── 5. Scatter Plot ───────────────────────────────────────────
def scatter_plot(df: pd.DataFrame):
    fig, ax = _fig(7, 5)
    if "energy" not in df.columns or "danceability" not in df.columns or df.empty:
        _no_data(ax, "Energy vs Danceability"); return fig
    sample = df.sample(min(1500, len(df)), random_state=42)
    sc = ax.scatter(
        sample["energy"], sample["danceability"],
        c=sample["popularity"] if "popularity" in sample.columns else SPOTIFY_GREEN,
        cmap="viridis", alpha=0.55, s=18, edgecolors="none",
    )
    cbar = fig.colorbar(sc, ax=ax)
    cbar.set_label("Popularity", color="#ccccdd")
    cbar.ax.yaxis.set_tick_params(color="#ccccdd")
    plt.setp(cbar.ax.yaxis.get_ticklabels(), color="#ccccdd")
    ax.set_title("⚡ Energy vs Danceability (coloured by Popularity)",
                 color=SPOTIFY_GREEN, fontsize=12, fontweight="bold")
    ax.set_xlabel("Energy", color="#ccccdd")
    ax.set_ylabel("Danceability", color="#ccccdd")
    plt.tight_layout()
    return fig


# ── 6. Box Plot ───────────────────────────────────────────────
def box_plot(df: pd.DataFrame):
    fig, ax = _fig(9, 5)
    if "track_genre" not in df.columns or "energy" not in df.columns or df.empty:
        _no_data(ax, "Energy by Genre"); return fig
    top_genres = df["track_genre"].value_counts().head(6).index
    data = df[df["track_genre"].isin(top_genres)]
    sns.boxplot(data=data, x="track_genre", y="energy",
                palette="viridis", ax=ax,
                medianprops={"color": SPOTIFY_GREEN, "linewidth": 2})
    ax.set_title("📦 Energy Distribution by Genre (Box Plot)",
                 color=SPOTIFY_GREEN, fontsize=13, fontweight="bold")
    ax.set_xlabel("Genre", color="#ccccdd")
    ax.set_ylabel("Energy", color="#ccccdd")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    return fig


# ── 7. Heatmap ────────────────────────────────────────────────
def heatmap(df: pd.DataFrame):
    fig, ax = _fig(9, 6)
    num_cols = [c for c in [
        "popularity", "danceability", "energy", "loudness",
        "speechiness", "acousticness", "instrumentalness",
        "liveness", "valence", "tempo",
    ] if c in df.columns]
    if len(num_cols) < 3 or df.empty:
        _no_data(ax, "Correlation Heatmap"); return fig
    corr = df[num_cols].corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f",
                cmap="RdYlGn", linewidths=0.5, ax=ax,
                annot_kws={"size": 8},
                cbar_kws={"shrink": 0.8})
    ax.set_title("🌡️ Feature Correlation Heatmap",
                 color=SPOTIFY_GREEN, fontsize=13, fontweight="bold")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    return fig


# ── 8. Area Chart ─────────────────────────────────────────────
def area_chart(df: pd.DataFrame):
    fig, ax = _fig(8, 4)
    if "loudness" not in df.columns or df.empty:
        _no_data(ax, "Loudness Area Chart"); return fig
    data = df["loudness"].dropna().reset_index(drop=True).head(300)
    ax.fill_between(data.index, data.values,
                    color=SPOTIFY_GREEN, alpha=0.45)
    ax.plot(data.index, data.values,
            color=ACCENT, linewidth=1.2)
    ax.set_title("📉 Loudness Area Chart – First 300 Tracks",
                 color=SPOTIFY_GREEN, fontsize=13, fontweight="bold")
    ax.set_xlabel("Track Index", color="#ccccdd")
    ax.set_ylabel("Loudness (dB)", color="#ccccdd")
    plt.tight_layout()
    return fig


# ── 9. Count Plot ─────────────────────────────────────────────
def count_plot(df: pd.DataFrame):
    fig, ax = _fig(6, 4)
    if "explicit" not in df.columns or df.empty:
        _no_data(ax, "Explicit Tracks Count"); return fig
    order_vals = sorted(df["explicit"].dropna().unique())
    labels = {0: "Non-Explicit", 1: "Explicit"}
    df_plot = df.copy()
    df_plot["explicit_label"] = df_plot["explicit"].map(labels).fillna("Unknown")
    sns.countplot(data=df_plot, x="explicit_label",
                  palette=[SPOTIFY_GREEN, "#FF4C4C"],
                  order=["Non-Explicit", "Explicit"], ax=ax,
                  edgecolor="#1e1e2e")
    for p in ax.patches:
        ax.annotate(f"{int(p.get_height()):,}",
                    (p.get_x() + p.get_width() / 2, p.get_height()),
                    ha="center", va="bottom", color="#ccc", fontsize=10)
    ax.set_title("🔞 Explicit vs Non-Explicit Tracks (Count Plot)",
                 color=SPOTIFY_GREEN, fontsize=12, fontweight="bold")
    ax.set_xlabel("Track Type", color="#ccccdd")
    ax.set_ylabel("Count", color="#ccccdd")
    plt.tight_layout()
    return fig


# ── 10. Violin Plot ───────────────────────────────────────────
def violin_plot(df: pd.DataFrame):
    fig, ax = _fig(9, 5)
    if "track_genre" not in df.columns or "valence" not in df.columns or df.empty:
        _no_data(ax, "Valence by Genre"); return fig
    top_genres = df["track_genre"].value_counts().head(5).index
    data = df[df["track_genre"].isin(top_genres)]
    sns.violinplot(data=data, x="track_genre", y="valence",
                   palette="viridis", ax=ax,
                   inner="quartile", linewidth=1.2)
    ax.set_title("🎻 Valence (Mood) Distribution by Genre (Violin Plot)",
                 color=SPOTIFY_GREEN, fontsize=12, fontweight="bold")
    ax.set_xlabel("Genre", color="#ccccdd")
    ax.set_ylabel("Valence (0 = Sad → 1 = Happy)", color="#ccccdd")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    return fig
