'''
W8D1_LAB_Evaluation_Dashboard
- Week 8 / Day 1
- Student: Andreas Papachristophorou
- Course: AI Consulting & Integration 2026-07
- Date: 2026-08-25
'''

from pathlib import Path
import pandas as pd

# 1. Define clear file locations
input_file = Path("data/hotels.csv")
output_file = Path("data/hotel_bookings_clean.csv")

# 2. Load the original file
df = pd.read_csv(input_file)

# 3. Inspect the data before changing anything
print("\n--- DATA SHAPE: rows, columns ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isna().sum().sort_values(ascending=False))

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- KEY CATEGORY VALUES ---")
for column in ["hotel", "market_segment", "distribution_channel", "deposit_type", "customer_type"]:
    print(f"\n{column}:")
    print(df[column].value_counts(dropna=False))

print("\n--- ADR SUMMARY ---")
print(df["adr"].describe())

# 4. Create a separate working copy
clean_df = df.copy()

# 5. Convert reservation_status_date from text to an actual date
clean_df["reservation_status_date"] = pd.to_datetime(
    clean_df["reservation_status_date"],
    errors="coerce"
)

# 6. Handle missing values
clean_df["children"] = clean_df["children"].fillna(0)

clean_df["country"] = clean_df["country"].fillna("Unknown")
clean_df["agent"] = clean_df["agent"].fillna(0)
clean_df["company"] = clean_df["company"].fillna(0)

# 7. Create dashboard-friendly fields
clean_df["total_guests"] = (
    clean_df["adults"]
    + clean_df["children"]
    + clean_df["babies"]
)

clean_df["total_nights"] = (
    clean_df["stays_in_weekend_nights"]
    + clean_df["stays_in_week_nights"]
)

clean_df["cancellation_status"] = clean_df["is_canceled"].map(
    {0: "Not canceled", 1: "Canceled"}
)

clean_df["adr_band"] = pd.cut(
    clean_df["adr"],
    bins=[-1, 50, 100, 150, 200, float("inf")],
    labels=["0-50", "51-100", "101-150", "151-200", "201+"]
)

# 8. Remove invalid records for this dashboard
starting_rows = len(clean_df)

clean_df = clean_df[clean_df["total_guests"] > 0]
clean_df = clean_df[clean_df["adr"] >= 0]

# 9. Standardize small category issues
clean_df["meal"] = clean_df["meal"].replace({"Undefined": "SC"})
clean_df["market_segment"] = clean_df["market_segment"].replace(
    {"Undefined": "Unknown"}
)
clean_df["distribution_channel"] = clean_df["distribution_channel"].replace(
    {"Undefined": "Unknown"}
)

# 10. Save the clean dataset
clean_df.to_csv(output_file, index=False)

# 11. Confirm the final result
print("\n--- CLEANING SUMMARY ---")
print(f"Rows before cleaning: {starting_rows:,}")
print(f"Rows after cleaning:  {len(clean_df):,}")
print(f"Rows removed:         {starting_rows - len(clean_df):,}")

print("\n--- REMAINING MISSING VALUES ---")
print(clean_df.isna().sum().sort_values(ascending=False).head(10))

print("\n--- CLEAN ADR SUMMARY ---")
print(clean_df["adr"].describe())

print(f"\nSaved clean file to: {output_file}")