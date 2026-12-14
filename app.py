import streamlit as st
import pandas as pd
import json
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Customer Persona Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Customer Segmentation & AI Persona Dashboard")
st.write("Analyze customers and explore their marketing personas.")

DATA_FOLDER = Path("data")
segment_file = DATA_FOLDER / "segment_summary.csv"
persona_file = DATA_FOLDER / "persona_results.json"

# Check files
if not segment_file.exists():
    st.error("segment_summary.csv not found!")
    st.stop()

if not persona_file.exists():
    st.error("persona_results.json not found!")
    st.stop()

# Load data
df = pd.read_csv(segment_file)

with open(persona_file, "r", encoding="utf-8") as file:
    personas = json.load(file)

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Customers",
    int(df["Customer_Count"].sum())
)

col2.metric(
    "Customer Segments",
    len(df)
)

col3.metric(
    "Total Revenue",
    f"₹{df['Total_Revenue'].sum():,.0f}"
)

st.divider()

# Segment analysis
st.subheader("Customer Segment Analysis")
st.dataframe(df, use_container_width=True)

# Customer distribution chart
st.subheader("Customer Distribution")
st.bar_chart(
    df.set_index("Segment")["Customer_Count"]
)

# Revenue chart
st.subheader("Revenue by Segment")
st.bar_chart(
    df.set_index("Segment")["Total_Revenue"]
)

# Marketing personas
st.divider()
st.header("🤖 Customer Marketing Personas")

for persona in personas:

    persona_name = persona.get(
        "persona_name",
        persona.get("segment", "Customer Persona")
    )

    with st.expander(str(persona_name)):

        st.write(
            "**Segment:**",
            persona.get("segment", persona_name)
        )

        st.write(
            "**Customer Count:**",
            persona.get("customer_count", 0)
        )

        st.write("**Description:**")
        st.write(
            persona.get("description", "Not available")
        )

        st.write("**Marketing Strategy:**")
        st.write(
            persona.get("marketing_strategy", "Not available")
        )

        st.write("**Campaign Offers:**")

        offers = persona.get("campaign_offers", [])

        for offer in offers:
            st.write("🎁", offer)

        st.write("**Promotional SMS:**")

        sms = persona.get("promotional_sms", "")

        st.code(sms)

        st.caption(
            f"SMS characters: {len(sms)}/160"
        )

        if len(sms) > 160:
            st.warning("SMS exceeds 160 characters!")

st.divider()

st.success("Dashboard loaded successfully!")