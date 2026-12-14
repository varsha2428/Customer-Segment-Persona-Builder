import pandas as pd
from pathlib import Path

# 1. Load customer dataset
file_path = "data/customer_purchases.csv"

df = pd.read_csv(file_path)

# 2. Validate required columns
required_columns = [
    "customer_id",
    "city_tier",
    "last_purchase_date",
    "orders_12m",
    "spend_12m",
    "top_category"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

if df.empty:
    raise ValueError("Dataset is empty!")

# 3. Convert purchase date
df["last_purchase_date"] = pd.to_datetime(
    df["last_purchase_date"], errors="coerce"
)

if df["last_purchase_date"].isna().any():
    raise ValueError("Invalid purchase dates found!")

# 4. Calculate RFM values
today = pd.Timestamp.today().normalize()

df["Recency"] = (
    today - df["last_purchase_date"].dt.normalize()
).dt.days

df["Frequency"] = df["orders_12m"]
df["Monetary"] = df["spend_12m"]

# 5. Calculate RFM scores (1 to 5)
# Recency: lower days = better score
df["R_Score"] = pd.qcut(
    df["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

# Frequency: more orders = better score
df["F_Score"] = pd.qcut(
    df["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Monetary: more spending = better score
df["M_Score"] = pd.qcut(
    df["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# 6. Assign customer segments using fixed rules
def assign_segment(row):

    r = row["R_Score"]
    f = row["F_Score"]
    m = row["M_Score"]

    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"

    elif (r >= 3 and f >= 4) or (r >= 4 and f >= 3):
        return "Loyal"

    elif r <= 2 and (f >= 3 or m >= 4):
        return "At Risk"

    else:
        return "Lost"


df["Segment"] = df.apply(assign_segment, axis=1)

# 7. Calculate segment-level statistics
summary = df.groupby("Segment").agg(
    Customer_Count=("customer_id", "count"),
    Average_Spend=("Monetary", "mean"),
    Total_Revenue=("Monetary", "sum"),
    Average_Orders=("Frequency", "mean"),
    Average_Recency=("Recency", "mean")
).reset_index()

# 8. Save results
Path("data").mkdir(exist_ok=True)

df.to_csv("data/customer_segments.csv", index=False)
summary.to_csv("data/segment_summary.csv", index=False)

# 9. Display results
print("\nRFM ANALYSIS COMPLETED!")
print("\nCUSTOMER SEGMENTS:")
print(summary.to_string(index=False))

print("\nTotal customers:", len(df))
print("Segmented customer file saved!")
print("Segment summary saved!")