import pandas as pd
import numpy as np


def load_data(filepath: str) -> pd.DataFrame:
    """Load and clean the Spotify dataset."""
    df = pd.read_csv(filepath)

    # ── Basic cleaning ──────────────────────────────────────
    # Drop fully duplicate rows
    df.drop_duplicates(inplace=True)

    # Drop unnamed index columns if present
    df = df.loc[:, ~df.columns.str.match(r"^Unnamed")]

    # Strip whitespace from string columns
    str_cols = df.select_dtypes(include="object").columns
    for col in str_cols:
        df[col] = df[col].astype(str).str.strip()

    # Convert 'explicit' to bool-friendly int if it exists
    if "explicit" in df.columns:
        df["explicit"] = df["explicit"].map(
            {True: 1, False: 0, "True": 1, "False": 0, 1: 1, 0: 0}
        ).fillna(0).astype(int)

    # Ensure numeric columns are numeric
    num_cols = [
        "popularity", "duration_ms", "danceability", "energy",
        "loudness", "speechiness", "acousticness", "instrumentalness",
        "liveness", "valence", "tempo", "key", "mode", "time_signature",
    ]
    for col in num_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop rows where all audio features are NaN
    audio_cols = [c for c in num_cols if c in df.columns]
    df.dropna(subset=audio_cols, how="all", inplace=True)
    df.reset_index(drop=True, inplace=True)

    return df


def apply_filters(
    df: pd.DataFrame,
    search_text: str = "",
    selected_genres: list = None,
    popularity_range: tuple = (0, 100),
    selected_keys: list = None,
    explicit_filter: str = "All",
) -> pd.DataFrame:
    """Apply all sidebar filters and return filtered DataFrame."""
    filtered = df.copy()

    # 1. Search / Text filter
    if search_text.strip():
        mask = filtered.apply(
            lambda row: row.astype(str)
            .str.contains(search_text.strip(), case=False, na=False)
            .any(),
            axis=1,
        )
        filtered = filtered[mask]

    # 2. Genre multi-select (Category filter)
    if selected_genres and "track_genre" in filtered.columns:
        filtered = filtered[filtered["track_genre"].isin(selected_genres)]

    # 3. Popularity range slider (Numerical range)
    if "popularity" in filtered.columns:
        filtered = filtered[
            (filtered["popularity"] >= popularity_range[0])
            & (filtered["popularity"] <= popularity_range[1])
        ]

    # 4. Key multi-select
    if selected_keys and "key" in filtered.columns:
        filtered = filtered[filtered["key"].isin(selected_keys)]

    # 5. Explicit filter (Category dropdown)
    if explicit_filter != "All" and "explicit" in filtered.columns:
        val = 1 if explicit_filter == "Explicit" else 0
        filtered = filtered[filtered["explicit"] == val]

    return filtered.reset_index(drop=True)
