"""
Retail Sales & Profitability Analysis
------------------------------------
1. Loads the Superstore CSV from data/
2. Cleans it (dates, duplicates, nulls)
3. Loads it into an in-memory SQLite DB
4. Runs every named query in sql/analysis.sql
5. Saves each result to results/*.csv and charts to charts/*.png

Usage (from the project root):
    pip install -r requirements.txt
    python python/analysis.py
"""

import re
import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "superstore.csv"
SQL_FILE = ROOT / "sql" / "analysis.sql"
RESULTS_DIR = ROOT / "results"
CHARTS_DIR = ROOT / "charts"


def load_and_clean(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"CSV not found at {path}. Kaggle se 'Superstore' CSV download karke "
            f"data/superstore.csv naam se rakhein."
        )

    # Encoding fallback: Kaggle files kabhi cp1252 mein hoti hain
    try:
        df = pd.read_csv(path)
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding="cp1252")

    # Column names ko trim karein
    df.columns = [c.strip() for c in df.columns]

    # Date columns parse karein
    for col in ["Order Date", "Ship Date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], dayfirst=False, errors="coerce")

    # Duplicates hatayein
    before = len(df)
    df = df.drop_duplicates()
    print(f"Duplicates removed: {before - len(df)}")

    # Numeric columns ko zabardasti numeric banayein
    for col in ["Sales", "Profit", "Discount", "Quantity"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Sales/Profit blank wali rows hatayein (analysis ke liye zaroori)
    df = df.dropna(subset=["Sales", "Profit"])

    print(f"Rows after cleaning: {len(df):,}")
    return df


def read_named_queries(path: Path) -> dict:
    """Split the SQL file on '-- name: xyz' markers."""
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^--\s*name:\s*(\S+)\s*$", text, flags=re.MULTILINE)
    queries = {}
    for i in range(1, len(parts), 2):
        name = parts[i].strip()
        sql = parts[i + 1].strip().rstrip(";")
        queries[name] = sql
    return queries


def run_queries(df: pd.DataFrame, queries: dict) -> dict:
    conn = sqlite3.connect(":memory:")
    df.to_sql("superstore", conn, index=False, if_exists="replace")

    results = {}
    RESULTS_DIR.mkdir(exist_ok=True)
    for name, sql in queries.items():
        out = pd.read_sql_query(sql, conn)
        out.to_csv(RESULTS_DIR / f"{name}.csv", index=False)
        results[name] = out
        print(f"\n--- {name} ---")
        print(out.to_string(index=False))
    conn.close()
    return results


def make_charts(results: dict) -> None:
    CHARTS_DIR.mkdir(exist_ok=True)
    plt.rcParams.update({"figure.dpi": 120, "axes.spines.top": False, "axes.spines.right": False})

    # 1. Sub-category profit (loss-making ones in red)
    sub = results["02_category_subcategory"].sort_values("profit")
    colors = ["#c0392b" if p < 0 else "#2e86c1" for p in sub["profit"]]
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.barh(sub["Sub-Category"], sub["profit"], color=colors)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_title("Profit by Sub-Category (red = loss)")
    ax.set_xlabel("Profit")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "01_subcategory_profit.png")
    plt.close(fig)

    # 2. Discount band vs margin
    disc = results["04_discount_band_impact"]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(disc["discount_band"], disc["margin_pct"],
                  color=["#c0392b" if m < 0 else "#2e86c1" for m in disc["margin_pct"]])
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_title("Profit Margin % by Discount Band")
    ax.set_ylabel("Margin %")
    for b, v in zip(bars, disc["margin_pct"]):
        ax.text(b.get_x() + b.get_width() / 2, v, f"{v:.1f}%", ha="center",
                va="bottom" if v >= 0 else "top")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "02_discount_margin.png")
    plt.close(fig)

    # 3. Monthly sales vs profit
    m = results["05_monthly_trend"]
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(m["month"], m["sales"], marker="o", label="Sales")
    ax.plot(m["month"], m["profit"], marker="o", label="Profit")
    ax.set_title("Monthly Sales and Profit")
    ax.legend()
    plt.xticks(rotation=60, ha="right")
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "03_monthly_trend.png")
    plt.close(fig)


def main() -> None:
    df = load_and_clean(DATA_FILE)
    queries = read_named_queries(SQL_FILE)
    results = run_queries(df, queries)
    make_charts(results)
    print("\nDone. Results saved in results/ and charts in charts/.")


if __name__ == "__main__":
    main()
