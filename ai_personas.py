import pandas as pd
import json
from pathlib import Path

DATA_FOLDER = Path("data")
SUMMARY_FILE = DATA_FOLDER / "segment_summary.csv"
OUTPUT_FILE = DATA_FOLDER / "persona_results.json"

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
            "Special 15% comeback discount",
            "Limited-time free delivery"
        ],
        "promotional_sms": "We miss you! Come back today and enjoy 15% off your next order."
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
        raise FileNotFoundError(f"File not found: {SUMMARY_FILE}")

    df = pd.read_csv(SUMMARY_FILE)

    results = []

    for _, row in df.iterrows():

        segment = str(row["Segment"])

        if segment not in PERSONAS:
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

    print("Personas generated successfully!")
    print("Total personas generated:", len(results))


if __name__ == "__main__":
    generate_personas()