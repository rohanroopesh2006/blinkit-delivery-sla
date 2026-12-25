import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import pandas as pd
import numpy as np
from helpers import load_csv, drop_exact_duplicates, ols_report, fmt

data_path = BASE_DIR / "data" / "orders_raw.csv"
output_dir = BASE_DIR / "outputs"
results_path = output_dir / "part_c_results.txt"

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

# # Identify on-time deliveries
# df["on_time"] = (df["delivery_min"] <= 10).astype(int)
# print("On-time orders:", df["on_time"].sum())
# print("On-time delivery percentage:", df["on_time"].mean() * 100)
#
# # Identify strict on-time deliveries
# df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
# print("Strict on-time orders:", df["on_time_strict"].sum())
# print("Strict on-time percentage:", df["on_time_strict"].mean() * 100)

# Identify Fruits and Vegetables orders
df["fruits_veg"] = (
    df["category"] == "Fruits & Vegetables"
).astype(int)
print("Fruits and Vegetables orders:", df["fruits_veg"].sum())

# Identify evening peak orders
df["evening_peak"] = (df["band"] == "Evening").astype(int)
print("Evening peak orders:", df["evening_peak"].sum())

predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
    "riders_per_open_order"
]

correlation_matrix = df[predictors].corr()
print("\nPredictor correlation matrix:")
print(correlation_matrix)

corr_riders_evening_peak = correlation_matrix.loc[
    "riders_per_open_order", "evening_peak"
]
corr_items_distance = correlation_matrix.loc[
    "items" , "distance_km"
]
print("Riders vs evening peak: ", corr_riders_evening_peak)
print("Items vs distance: ", corr_items_distance)

full_model_table, full_model_r2, full_model_n = ols_report(
    df[predictors],
    df["delivery_min"],
)

full_model_coef_evening_peak = full_model_table.loc["evening_peak", "coef"]
full_model_coef_riders = full_model_table.loc["riders_per_open_order", "coef"]

print("\nfull model results: ")
print(full_model_table)
print("Full model R^2: ", full_model_r2)
print("Full model sample size: ", full_model_n)


# Final model (without riders_per_open_order)
final_predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg"
]

final_model_table, final_model_r2, final_model_n = ols_report(
    df[final_predictors],
    df["delivery_min"]
)

print("\nFinal model results:")
print(final_model_table)
print("Final model R²:", final_model_r2)
print("Final model sample size:", final_model_n)

output_dir.mkdir(exist_ok=True)
final_model_table.to_csv(
    output_dir / "part_c_regression.csv",
    index_label="term"
)
print("\nFinal regression table saved.")

# Extract final model coefficients
coef_evening_peak = final_model_table.loc["evening_peak", "coef"]
coef_fruits_veg = final_model_table.loc["fruits_veg", "coef"]
coef_distance_km = final_model_table.loc["distance_km", "coef"]

print("\nCoefficients for proposed fixes:")
print("Evening peak:", coef_evening_peak)
print("Fruits & Vegetables:", coef_fruits_veg)
print("Distance:", coef_distance_km)

# Estimate potential minutes saved over four weeks
evening_peak_savings = coef_evening_peak * 2757
fruits_veg_savings = coef_fruits_veg * 1891
shorter_radius_savings = coef_distance_km * 0.5 * final_model_n

print("\nEstimated minutes saved:")
print("Evening peak capacity:", evening_peak_savings)
print("Fruits & Vegetables picking:", fruits_veg_savings)
print("Shorter delivery radius:", shorter_radius_savings)

# Rank proposed fixes
fix_savings = {
    "evening_peak_capacity": evening_peak_savings,
    "fruits_veg_picking": fruits_veg_savings,
    "shorter_radius_0_5km": shorter_radius_savings
}
ranked_fixes = sorted(
    fix_savings.items(),
    key=lambda item: item[1],
    reverse=True
)
print("\nFix rankings:")

for rank, (fix, minutes) in enumerate(ranked_fixes, start=1):
    print(f"Rank {rank}: {fix} = {minutes:.2f} minutes")

# Store fix rankings
fix_rank_1 = ranked_fixes[0][0]
minutes_saved_1 = ranked_fixes[0][1]

fix_rank_2 = ranked_fixes[1][0]
minutes_saved_2 = ranked_fixes[1][1]

fix_rank_3 = ranked_fixes[2][0]
minutes_saved_3 = ranked_fixes[2][1]

print("\nRecorded ranking variables:")
print(fix_rank_1, minutes_saved_1)
print(fix_rank_2, minutes_saved_2)
print(fix_rank_3, minutes_saved_3)

def predict_delivery(row):
    prediction = (
        final_model_table.loc["intercept", "coef"]
        + coef_evening_peak * row["evening_peak"]
        + coef_fruits_veg * row["fruits_veg"]
        + coef_distance_km * row["distance_km"]
        + final_model_table.loc["items", "coef"] * row["items"]
    )
    return prediction

# Calculate predicted delivery time
df["predicted_delivery_min"] = df.apply(predict_delivery, axis=1)

# Calculate residuals
df["residual"] = (
    df["delivery_min"] - df["predicted_delivery_min"]
)
print("\nResidual calculation:")
print(df[["delivery_min", "predicted_delivery_min", "residual"]].head())

# Calculate mean residual by cluster
cluster_residuals = (
    df.groupby("cluster")["residual"]
    .mean()
    .reset_index()
)

# Sort from highest to lowest residual
cluster_residuals = cluster_residuals.sort_values(
    by="residual",
    ascending=False
)
print("\nMean residual by cluster:")
print(cluster_residuals)

# Save mean residual by cluster
cluster_residuals.to_csv(
    output_dir / "part_c_residual_by_cluster.csv",
    index=False
)
print("\nCluster residual table saved.")

flagged_clusters = cluster_residuals.loc[
    cluster_residuals["residual"] > 0.5, "cluster"
].sort_values().tolist()

clusters_flagged_residual_gt_0_5 = (
    "; ".join(flagged_clusters) if flagged_clusters else "none"
)

results = {
    "corr_riders_evening_peak": corr_riders_evening_peak,
    "corr_items_distance": corr_items_distance,
    "full_model_r2": full_model_r2,
    "full_model_coef_evening_peak": full_model_coef_evening_peak,
    "full_model_coef_riders": full_model_coef_riders,
    "model_n": len(df),
    "model_r2": final_model_r2,
    "coef_intercept": final_model_table.loc["intercept", "coef"],
    "p_intercept": final_model_table.loc["intercept", "p_value"],
    "coef_items": final_model_table.loc["items", "coef"],
    "p_items": final_model_table.loc["items", "p_value"],
    "coef_distance_km": final_model_table.loc["distance_km", "coef"],
    "p_distance_km": final_model_table.loc["distance_km", "p_value"],
    "coef_evening_peak": final_model_table.loc["evening_peak", "coef"],
    "p_evening_peak": final_model_table.loc["evening_peak", "p_value"],
    "coef_fruits_veg": final_model_table.loc["fruits_veg", "coef"],
    "p_fruits_veg": final_model_table.loc["fruits_veg", "p_value"],
    "fix_rank_1": fix_rank_1,
    "fix_rank_1_minutes_saved": minutes_saved_1,
    "fix_rank_2": fix_rank_2,
    "fix_rank_2_minutes_saved": minutes_saved_2,
    "fix_rank_3": fix_rank_3,
    "fix_rank_3_minutes_saved": minutes_saved_3,
    "clusters_flagged_residual_gt_0_5": clusters_flagged_residual_gt_0_5,
    "top_residual_cluster": cluster_residuals.iloc[0]["cluster"],
    "top_residual_cluster_mean": cluster_residuals.iloc[0]["residual"],

}

with open(results_path, "w", encoding="utf-8") as file:
    for key, value in results.items():
        file.write(f"{key}={value}\n")
