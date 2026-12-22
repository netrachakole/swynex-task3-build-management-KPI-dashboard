#!/usr/bin/env python3
"""Rebuild cleaned data and execute the documented validation checks."""
from pathlib import Path
import pandas as pd
BASE = Path(__file__).resolve().parent
RAW = BASE / "retail-sales-raw_original.csv"

def validate_input(frame):
    if frame.empty:
        raise ValueError("Input contains no rows")
    if (frame["quantity"] <= 0).any():
        raise ValueError("Constraint violation: quantity must be positive")
    if not frame["returned"].isin([0, 1]).all():
        raise ValueError("Constraint violation: returned must be 0 or 1")
    if (frame["unit_price"].dropna() < 0).any() or (frame["unit_cost"] < 0).any():
        raise ValueError("Constraint violation: prices and costs must be non-negative")

def main():
    raw = pd.read_csv(RAW)
    validate_input(raw)
    df = raw.drop_duplicates(keep="first").copy()
    df["parsed_date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df[df["parsed_date"].notna() & df["unit_price"].notna()].copy()
    df["region"] = df["region"].astype(str).str.strip().str.title()
    df["category"] = df["category"].astype(str).str.strip().str.title()
    df["month"] = df["parsed_date"].dt.strftime("%Y-%m")
    df["is_return"] = df["returned"].eq(1).astype(int)
    df["net_sales"] = (df["quantity"] * df["unit_price"]).where(df["returned"].eq(0), 0)
    df["cost"] = (df["quantity"] * df["unit_cost"]).where(df["returned"].eq(0), 0)
    df["gross_profit"] = df["net_sales"] - df["cost"]
    df.to_csv(BASE / "retail-sales-working-cleaned.csv", index=False)
    print(f"Raw rows={len(raw)}; clean rows={len(df)}; net sales={df.net_sales.sum():.2f}; gross profit={df.gross_profit.sum():.2f}")

if __name__ == "__main__":
    main()
