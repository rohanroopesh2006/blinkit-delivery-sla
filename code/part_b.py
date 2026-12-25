import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

import pandas as pd
data_path = project_root / "data" / "orders_raw.csv"
output_dir = project_root / "outputs"

from helpers import load_csv, drop_exact_duplicates, fmt, welch_test

def standardise_cluster(value):
    value = value.strip().lower()

    mapping = {
        "andheri": "Andheri",
        "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala",
        "kormangala": "Koramangala",
        "whitefield": "Whitefield",
        "white field": "Whitefield",
        "hsr": "HSR Layout",
        "hsr layout": "HSR Layout",
    }

    return mapping.get(value, value)


def standardise_category(value):
    value = value.strip().lower()
    value = value.replace(" and ", " & ")
    return value.title()

# Assign time bands
def assign_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    elif 19 <= hour <= 22:
        return "Evening"
    else:
        return "Other"


if __name__ == "__main__":
    output_dir.mkdir(exist_ok=True)
    df = load_csv(data_path)
    df = drop_exact_duplicates(df)

    print("Raw dataset shape:", df.shape)

    #Standardise cluster and category names.
    df["cluster"] = df["cluster"].map(standardise_cluster)
    df["category"] = df["category"].map(standardise_category)

    # Calculate valid medians
    median_valid_delivery = df.loc[
        df["delivery_min"] <= 90, "delivery_min"
    ].median()

    median_valid_distance = df.loc[
        df["distance_km"] <= 10, "distance_km"
    ].median()
    print("Valid delivery median:", median_valid_delivery)
    print("Valid distance median:", median_valid_distance)

    # Replace impossible delivery and distance values
    df.loc[df["delivery_min"] > 90, "delivery_min"] = median_valid_delivery

    df.loc[df["distance_km"] > 10, "distance_km"] = median_valid_distance
    print("Impossible delivery values remaining:",
          (df["delivery_min"] > 90).sum())

    print("Impossible distance values remaining:",
          (df["distance_km"] > 10).sum())

    # Remove rows containing missing values
    df = df.dropna()
    print("Shape after removing missing values:", df.shape)

    # Extract order date
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.date
    print("Distinct order dates:", df["order_date"].nunique())

    # Extract order hour
    df["order_hour"] = pd.to_datetime(df["order_ts"]).dt.hour
    print("Earliest order hour:", df["order_hour"].min())
    print("Latest order hour:", df["order_hour"].max())

    # Time bands
    df["band"] = df["order_hour"].map(assign_band)
    print(df["band"].value_counts())

    # Identify on-time deliveries
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    print("On-time orders:", df["on_time"].sum())
    print("On-time delivery percentage:", df["on_time"].mean() * 100)

    # Identify strict on-time deliveries
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    print("Strict on-time orders:", df["on_time_strict"].sum())
    print("Strict on-time percentage:", df["on_time_strict"].mean() * 100)

    # Identify Fruits and Vegetables orders
    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)
    print("Fruits and Vegetables orders:", df["fruits_veg"].sum())

    # Identify evening peak orders
    df["evening_peak"] = (df["band"] == "Evening").astype(int)
    print("Evening peak orders:", df["evening_peak"].sum())

    # Create combined cluster and time-band cell
    df["cell"] = df["cluster"] + " | " + df["band"]
    print("Number of distinct cells:", df["cell"].nunique())
    print("\nCell distribution:")
    print(df["cell"].value_counts())

    cell_table = df.groupby("cell").agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time", "mean"),
        mean_delivery_min=("delivery_min", "mean")
    )
    cell_table["on_time_pct"] = cell_table["on_time_pct"] * 100
    print("\nCell-level performance:")
    print(cell_table)

    # Sort cells by on-time percentage (worst first)
    cell_table = cell_table.sort_values(
        by="on_time_pct",
        ascending=True
    )
    print("\nSorted cell-level performance:")
    print(cell_table)

    # Keep cells with at least 150 orders
    cell_table = cell_table[cell_table["orders"] >= 150]
    print("\nCells with at least 150 orders:", len(cell_table))

    # Save cell-level performance table
    cell_table = cell_table.reset_index()
    cell_table.to_csv(
        output_dir / "part_b_cell_table.csv",
        index=False,
        float_format="%.4f"
    )
    print("\nCell-level table saved.")

    # ==========================================
    # BAND-LEVEL PERFORMANCE TABLE
    # ==========================================

    band_table = df.groupby("band").agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time", "mean"),
        mean_delivery_min=("delivery_min", "mean")
    )
    band_table["on_time_pct"] = band_table["on_time_pct"] * 100
    band_table = band_table.sort_values(
        by="on_time_pct",
        ascending=True
    )
    print("\nBand-level performance:")
    print(band_table)

    # Save band-level performance table
    band_table = band_table.reset_index()

    band_table.to_csv(
        output_dir / "part_b_band_table.csv",
        index=False,
        float_format="%.4f"
    )
    print("Band-level table saved.")

    # ==========================================
    # CATEGORY-LEVEL PERFORMANCE TABLE
    # ==========================================

    category_table = df.groupby("category").agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time", "mean"),
        mean_delivery_min=("delivery_min", "mean")
    )
    category_table["on_time_pct"] = category_table["on_time_pct"] * 100
    category_table = category_table.sort_values(
        by="on_time_pct",
        ascending=True
    )
    print("\nCategory-level performance:")
    print(category_table)

    # Save category-level performance table
    category_table = category_table.reset_index()
    category_table.to_csv(
        output_dir / "part_b_category_table.csv",
        index=False,
        float_format="%.4f"
    )
    print("Category-level table saved.")

    # ==========================================
    # CLUSTER-LEVEL PERFORMANCE TABLE
    # ==========================================

    cluster_table = df.groupby("cluster").agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time", "mean"),
        mean_delivery_min=("delivery_min", "mean")
    )
    cluster_table["on_time_pct"] = cluster_table["on_time_pct"] * 100

    cluster_table = cluster_table.sort_values(
        by="on_time_pct",
        ascending=True
    )
    print("\nCluster-level performance:")
    print(cluster_table)

    # Save cluster-level performance table
    cluster_table = cluster_table.reset_index()

    cluster_table.to_csv(
        output_dir / "part_b_cluster_table.csv",
        index=False,
        float_format="%.4f"
    )
    print("Cluster-level table saved.")

    # ==========================================
    # IDENTIFY TOP 3 BOTTLENECK CELLS
    # ==========================================

    bottleneck_cells = cell_table.head(3)["cell"].tolist()
    print("\nTop 3 bottleneck cells:")
    print(bottleneck_cells)

    # Identify orders belonging to bottleneck cells
    bottleneck_mask = df["cell"].isin(bottleneck_cells)
    bottleneck_orders = int(bottleneck_mask.sum())
    print("\nTotal bottleneck orders:", bottleneck_orders)

    # ==========================================
    # TEST 1: PREPARE WELCH'S T-TEST GROUPS
    # ==========================================

    a1 = df.loc[~bottleneck_mask, "delivery_min"]
    b1 = df.loc[bottleneck_mask, "delivery_min"]

    print("\nTest 1 group sizes:")
    print("Group A (other orders):", len(a1))
    print("Group B (bottleneck orders):", len(b1))

    # Perform Welch's t-test
    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p_one_tail = welch_test(a1, b1)
    test1_reject_h0 = "yes" if test1_p_one_tail < 0.05 else "no"

    print("\nTest 1: Bottleneck vs Other Orders")
    print("Mean A:", test1_mean_a)
    print("Mean B:", test1_mean_b)
    print("T-statistic:", test1_t)
    print("Degrees of freedom:", test1_df)
    print("One-tailed p-value:", test1_p_one_tail)
    print("Reject H0:", test1_reject_h0)

    # ==========================================
    # TEST 2: THANE VS POWAI
    # ==========================================

    a2 = df.loc[df["cluster"] == "Thane", "delivery_min"]
    b2 = df.loc[df["cluster"] == "Powai", "delivery_min"]

    print("\nTest 2 group sizes:")
    print("Thane orders:", len(a2))
    print("Powai orders:", len(b2))

    # Perform Welch's t-test
    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p_one_tail = welch_test(a2, b2)

    test2_reject_h0 = "yes" if test2_p_one_tail < 0.05 else "no"

    print("\nTest 2: Thane vs Powai")
    print("Mean A:", test2_mean_a)
    print("Mean B:", test2_mean_b)
    print("T-statistic:", test2_t)
    print("Degrees of freedom:", test2_df)
    print("One-tailed p-value:", test2_p_one_tail)
    print("Reject H0:", test2_reject_h0)

    # ==========================================
    # PART B: FINAL RESULTS
    # ==========================================
    fourth_lowest_cell = cell_table.iloc[3]
    lowest_band = band_table.iloc[0]
    lowest_category = category_table.iloc[0]
    lowest_cluster = cluster_table.iloc[0]

    results = {
        "cells_with_150_or_more": len(cell_table),

        "bottleneck_1": cell_table.iloc[0]["cell"],
        "bottleneck_1_on_time_pct": cell_table.iloc[0]["on_time_pct"],

        "bottleneck_2": cell_table.iloc[1]["cell"],
        "bottleneck_2_on_time_pct": cell_table.iloc[1]["on_time_pct"],

        "bottleneck_3": cell_table.iloc[2]["cell"],
        "bottleneck_3_on_time_pct": cell_table.iloc[2]["on_time_pct"],

        "fourth_lowest_cell": fourth_lowest_cell["cell"],
        "fourth_lowest_on_time_pct": fourth_lowest_cell["on_time_pct"],

        "lowest_band": lowest_band["band"],
        "lowest_band_on_time_pct": lowest_band["on_time_pct"],

        "lowest_category": lowest_category["category"],
        "lowest_category_on_time_pct": lowest_category["on_time_pct"],

        "lowest_cluster": lowest_cluster["cluster"],
        "lowest_cluster_on_time_pct": lowest_cluster["on_time_pct"],

        "bottleneck_orders": bottleneck_orders,

        "test1_mean_a": test1_mean_a,
        "test1_mean_b": test1_mean_b,
        "test1_t": test1_t,
        "test1_df": test1_df,
        "test1_p_one_tail": test1_p_one_tail,
        "test1_reject_h0": test1_reject_h0,

        "test2_mean_a": test2_mean_a,
        "test2_mean_b": test2_mean_b,
        "test2_t": test2_t,
        "test2_df": test2_df,
        "test2_p_one_tail": test2_p_one_tail,
        "test2_reject_h0": test2_reject_h0
    }
    # Save Part B results to a text file
    results_path = output_dir / "part_b_results.txt"
    with open(results_path, "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key}: {fmt(value)}\n")
    print("\nPart B results saved.")





