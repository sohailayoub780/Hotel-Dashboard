"""Data loading, cleaning and filtering."""
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"


def load_and_clean():
    df = pd.read_csv(next(DATA_DIR.glob("*.csv")))
    report = {"Original rows": len(df)}

    df = df.drop_duplicates()
    report["After removing duplicates"] = len(df)

    for col in df.columns:
        if col in ("children", "agent", "company"):
            df[col] = df[col].fillna(0)
        elif df[col].isna().any():
            fill = df[col].median() if pd.api.types.is_numeric_dtype(df[col]) else "Unknown"
            df[col] = df[col].fillna(fill)

    if {"adults", "children", "babies"} <= set(df.columns):
        df = df[df[["adults", "children", "babies"]].sum(axis=1) > 0]
        report["After removing zero-guest rows"] = len(df)

    if "adr" in df.columns:
        df = df[df["adr"].between(0, 1000)]
        report["After removing invalid prices"] = len(df)

    parts = ["arrival_date_year", "arrival_date_month", "arrival_date_day_of_month"]
    if set(parts) <= set(df.columns):
        text = df[parts[0]].astype(str) + "-" + df[parts[1]].astype(str) + "-" + df[parts[2]].astype(str)
        df["arrival_date"] = pd.to_datetime(text, format="%Y-%B-%d")

    return df.reset_index(drop=True), report


def apply_filters(df, dates, hotels, lead_range, segments, search, extra_col, extra_vals):
    mask = df["lead_time"].between(*lead_range)
    if len(dates) == 2:
        mask &= df["arrival_date"].between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))
    if hotels:
        mask &= df["hotel"].isin(hotels)
    if segments:
        mask &= df["market_segment"].isin(segments)
    if search:
        mask &= df["country"].str.contains(search, case=False, regex=False)
    if extra_vals:
        mask &= df[extra_col].isin(extra_vals)
    return df[mask]
