import pandas as pd
import json
from pathlib import Path

# Automatically locate project files
PROJECT_FOLDER = Path(__file__).resolve().parent

if (PROJECT_FOLDER / "data" / "segment_summary.csv").exists():
    DATA_FOLDER = PROJECT_FOLDER / "data"
else:
    DATA_FOLDER = PROJECT_FOLDER

SUMMARY_FILE = DATA_FOLDER / "segment_summary.csv"
OUTPUT_FILE = DATA_FOLDER / "persona_results.json"


# Customer persona details
PERSONAS = {
    "Champions": {
        "description": "High-value customers who purchase frequently.",
        "marketing_strategy": "Reward loyalty and offer premium products.",
        "campaign_offers": [
            "Exclusive 20% loyalty discount",
            "Early access to new products"
        ],
        "promotional_sms": "Thank you for being a valued customer! Enjoy 20% off your next order."
    },

    "Loyal": {
        "description": "Regular customers with consistent purchasing habits.",
        "marketing_strategy": "Provide loyalty rewards and exclusive offers.",
        "campaign_offers": [
            "Get 10% off your next purchase",
            "Free delivery on your next order"
        ],
        "promotional_sms": "We appreciate your loyalty! Enjoy 10% off your next purchase."
    },

    "At Risk": {
        "description": "Customers who may be losing interest.",
        "marketing_strategy": "Send personalized offers and re-engagement campaigns.",
        "campaign_offers": [
            "Special 50% comeback discount",
            "Limited-time free delivery"
        ],
        "promotional_sms": "We miss you! Come back today and enjoy 50% off your next order."
    },

    "Lost": {
        "description": "Inactive customers who have stopped purchasing.",
        "marketing_strategy": "Use win-back campaigns and special discounts.",
        "campaign_offers": [
            "Welcome-back 20% discount",
            "Special return customer offer"
        ],
        "promotional_sms": "It's been a while! Return today and enjoy a special 20% discount."
    }
}


def generate_personas():

    if not SUMMARY_FILE.exists():
        raise FileNotFoundError(
            f"segment_summary.csv not found at: {SUMMARY_FILE}"
        )

    df = pd.read_csv(SUMMARY_FILE)

    required_columns = ["Segment", "Customer_Count", "Total_Revenue"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column in CSV: {column}")

    results = []

    for _, row in df.iterrows():

        segment = str(row["Segment"]).strip()

        if segment not in PERSONAS:
            print(f"Skipping unknown segment: {segment}")
            continue

        persona = PERSONAS[segment].copy()

        persona["segment"] = segment
        persona["persona_name"] = segment
        persona["customer_count"] = int(row["Customer_Count"])
        persona["total_revenue"] = float(row["Total_Revenue"])

        results.append(persona)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print("--------------------------------")
    print("Personas generated successfully!")
    print("Total personas generated:", len(results))
    print("Saved file:", OUTPUT_FILE)
    print("--------------------------------")


if __name__ == "__main__":
    generate_personas()