"""
Turns a sales CSV into a four-chart visual summary: revenue over time, revenue
by product, unit share by region, and a units-vs-revenue scatter. Handy for
seeing the shape of a dataset at a glance.

Needs pandas and matplotlib:  pip install pandas matplotlib
Run it bare to see it work on built-in sample data, or point it at your own
file:  python dashboard.py sales.csv
"""
import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


def sample_data():
    """Generate a demo sales dataset."""
    import random
    random.seed(42)
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    products = ["Laptop", "Phone", "Tablet", "Monitor"]
    regions = ["North", "South", "East", "West"]
    rows = [
        {
            "month": month, "product": product,
            "region": random.choice(regions),
            "units": random.randint(20, 200),
            "revenue": random.randint(2000, 50000),
        }
        for month in months for product in products
    ]
    return pd.DataFrame(rows)


def build_dashboard(df):
    fig, axes = plt.subplots(2, 2, figsize=(13, 8))
    fig.suptitle("Sales Data Dashboard", fontsize=16, fontweight="bold")

    monthly = df.groupby("month", sort=False)["revenue"].sum()
    axes[0, 0].plot(monthly.index, monthly.values, marker="o", color="#4c72b0")
    axes[0, 0].set_title("Revenue by Month")
    axes[0, 0].set_ylabel("Revenue ($)")

    by_product = df.groupby("product")["revenue"].sum().sort_values()
    axes[0, 1].barh(by_product.index, by_product.values, color="#55a868")
    axes[0, 1].set_title("Revenue by Product")

    by_region = df.groupby("region")["units"].sum()
    axes[1, 0].pie(by_region.values, labels=by_region.index, autopct="%1.0f%%",
                   startangle=90)
    axes[1, 0].set_title("Units Sold by Region")

    axes[1, 1].scatter(df["units"], df["revenue"], alpha=0.6, color="#c44e52")
    axes[1, 1].set_title("Units vs Revenue")
    axes[1, 1].set_xlabel("Units")
    axes[1, 1].set_ylabel("Revenue ($)")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    if len(sys.argv) > 1 and Path(sys.argv[1]).exists():
        df = pd.read_csv(sys.argv[1])
        print(f"Loaded {len(df)} rows from {sys.argv[1]}")
    else:
        df = sample_data()
        print("Using generated sample data (pass a CSV path to use your own).")
    print(df.head())
    build_dashboard(df)
