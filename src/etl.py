"""
Simple ETL script for Sales Dashboard project
"""

import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

def load_sample_data(filename="sample_sales.csv"):
    path = DATA_DIR / filename
    df = pd.read_csv(path)
    return df

def basic_clean(df):
    df = df.copy()
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(how="all")
    return df

def main():
    df = load_sample_data()
    df = basic_clean(df)
    print("Rows loaded:", len(df))
    print(df.head())

if __name__ == "__main__":
    main()
