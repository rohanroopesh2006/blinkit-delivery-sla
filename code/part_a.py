import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

import pandas as pd
from helpers import load_csv
from helpers import drop_exact_duplicates
from helpers import count_distinct
from helpers import fmt

data_path = project_root / "data" / "orders_raw.csv"

print("Dataset path:", data_path)
print("File exists:", data_path.exists())

df = load_csv(data_path)

print("Dataset shape:", df.shape)
print(df.head())

# count raw rows.
raw_rows = len(df)

# remove exact duplicate rows.
df = drop_exact_duplicates(df)

# count rows after deduplication.
rows_after_dedupe = len(df)

# calculate no.of duplicate rows removed.
duplicate_rows = raw_rows - rows_after_dedupe

# Results
print("Raw rows: ", raw_rows)
print("Rows after dedupe: ", rows_after_dedupe)
print("Duplicate rows removed: ", duplicate_rows)

#Count data-quality defects before the cleaning.
blank_delivery_min = df["delivery_min"].isna().sum()
impossible_delivery = (df["delivery_min"]>90).sum()
impossible_distance = (df["distance_km"]>10).sum()
distinct_cluster_spellings_before = count_distinct(df["cluster"])
distinct_category_spellings_before = count_distinct(df["category"])

# Display defects
print("\n---DATA QUALITY CHECK---")
print("Blank delivery min:", blank_delivery_min)
print("Impossible delivery:", impossible_delivery)
print("Impossible distance:", impossible_distance)
print("Distinct cluster spellings before:", distinct_cluster_spellings_before)
print("Distinct category spellings before:", distinct_category_spellings_before)

# Standardising cluster names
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

# Standardising category names
def standardise_category(value):
    value = value.strip().lower()
    value = value.replace(" and ", " & ")
    return value.title()

# Apply Standardisation
df["cluster"] = df["cluster"].map(standardise_cluster)
df["category"] = df["category"].map(standardise_category)

# Count distinct values after standardisation
distinct_cluster_after = count_distinct(df["cluster"])
distinct_category_after = count_distinct(df["category"])

# Display results
print("\n---STANDARDISATION CHECK---")
print("Distinct cluster after:", distinct_cluster_after)
print("Distinct category after:", distinct_category_after)

# Calculating median using valid values before replacement
median_valid_delivery = df.loc[
    df["delivery_min"]<= 90,
    "delivery_min"
].median()

median_valid_distance = df.loc[
    df["distance_km"]<= 10,
    "distance_km"
].median()

print("\n--- VALID MEDIANS ---")
print("Median valid delivery:", median_valid_delivery)
print("Median valid distance:", median_valid_distance)

# Replacing impossible delivery times with valid median
df.loc[
    df["delivery_min"]> 90,
    "delivery_min"
] = median_valid_delivery

df.loc[
    df["distance_km"]> 10,
    "distance_km"
] = median_valid_distance

#Verifying replacements
print("\n--- REPLACEMENT CHECK ---")
print("Impossible delivery values remaining:", (df["delivery_min"] > 90).sum())
print("Impossible distance values remaining:", (df["distance_km"] > 10).sum())

# Remove rows with missing delivery times
rows_before_dropna = len(df)
df = df.dropna()
rows_clean = len(df)

# Results of removing the missing rows
print("\n---MISSING VALUE CHECk---")
print("Rows before dropping the blank rows:", rows_before_dropna)
print("Rows after dropping the blank rows:", rows_clean)
print("Rows removed:", rows_before_dropna - rows_clean)

### Seven derived columns
#1 - Exact order date
df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()

#2 - Exact order hour
def exact_hour(ts):
    return int(ts[11:13])

df["order_hour"] = df["order_ts"].map(exact_hour)

#3 - assign time bonds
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

df["band"] = df["order_hour"].map(assign_band)

#4 - On-Time delivery indicator(10 mins or less)
df["on_time"] = (df["delivery_min"]<= 10).astype(int)

#5 - Strict On-Time delivery indicator (less than 10 minutes)
df["on_time_strict"] = (df["delivery_min"]< 10).astype(int)

#6 - Fruits and Vegetables indicator
df["fruits_veg"] = (
    df["category"] == "Fruits & Vegetables"
).astype(int)

#7 - Evening peak indicator
df["evening_peak"] = (df["band"] == "Evening").astype(int)

###Calculate Part A

#1 - No. of distinct order dates
distinct_order_dates = count_distinct(df["order_date"])

#2 - no. of orders by city
orders_mumbai = (df["city"] == "Mumbai").sum()
orders_bengaluru = (df["city"] == "Bengaluru").sum()

#3 - On-Time delivery percentages
on_time_pct = df["on_time"].mean()*100
on_time_pct_strict = df["on_time_strict"].mean()*100

#4 - Delivery time statistics
mean_delivery_min = df["delivery_min"].mean()
median_delivery_min = df["delivery_min"].median()

#5 - Special order counts
fruits_veg_orders = df["fruits_veg"].sum()
evening_peak_orders = df["evening_peak"].sum()

### Final Metrics
print("\n--- FINAL PART A METRICS ---")
print("Distinct order dates:", distinct_order_dates)
print("Mumbai orders:", orders_mumbai)
print("Bengaluru orders:", orders_bengaluru)
print("On-time percentage:", on_time_pct)
print("Strict on-time percentage:", on_time_pct_strict)
print("Mean delivery time:", mean_delivery_min)
print("Median delivery time:", median_delivery_min)
print("Fruits & vegetables orders:", fruits_veg_orders)
print("Evening peak orders:", evening_peak_orders)

# All Part A results
results = {
    "raw_rows": raw_rows,
    "duplicate_rows": duplicate_rows,
    "rows_after_dedupe": rows_after_dedupe,
    "blank_delivery_min": blank_delivery_min,
    "impossible_delivery": impossible_delivery,
    "impossible_distance": impossible_distance,
    "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
    "distinct_category_spellings_before": distinct_category_spellings_before,
    "distinct_cluster_after": distinct_cluster_after,
    "distinct_category_after": distinct_category_after,
    "median_valid_delivery": median_valid_delivery,
    "median_valid_distance": median_valid_distance,
    "rows_clean": rows_clean,
    "distinct_order_dates": distinct_order_dates,
    "orders_mumbai": orders_mumbai,
    "orders_bengaluru": orders_bengaluru,
    "on_time_pct": on_time_pct,
    "on_time_pct_strict": on_time_pct_strict,
    "mean_delivery_min": mean_delivery_min,
    "median_delivery_min": median_delivery_min,
    "fruits_veg_orders": fruits_veg_orders,
    "evening_peak_orders": evening_peak_orders
}


# Write results to the output file
if __name__ == "__main__":
    output_path = project_root / "outputs" / "part_a_results.txt"

    with open(output_path, "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("Part A results saved successfully!")

