import streamlit as st
import pandas as pd
import json
from pathlib import Path

st.set_page_config(
    page_title="Customer Persona Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Segmentation & AI Persona Dashboard")
st.write("Analyze customers and explore their customer personas.")

# File locations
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
st.header("📈 Dashboard Overview")

col1, col2, col3 = st.columns(3)

total_customers = int(df["Customer_Count"].sum())
total_segments = len(df)
total_revenue = df["Total_Revenue"].sum()

col1.metric("Total Customers", total_customers)
col2.metric("Customer Segments", total_segments)
col3.metric("Total Revenue", f"₹{total_revenue:,.2f}")

# Segment summary
st.header("👥 Customer Segment Summary")
st.dataframe(df, use_container_width=True)

# Charts
st.header("📊 Customer Analysis")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Customers by Segment")
    st.bar_chart(
        df.set_index("Segment")["Customer_Count"]
    )

with chart_col2:
    st.subheader("Revenue by Segment")
    st.bar_chart(
        df.set_index("Segment")["Total_Revenue"]
    )

# Persona details
st.header("🤖 Customer Personas")

for persona in personas:

    st.divider()

    st.subheader(
        f"👤 {persona.get('persona_name', persona.get('segment', 'Customer'))}"
    )

    st.write(f"**Segment:** {persona.get('segment', 'N/A')}")

    st.write(
        f"**Description:** {persona.get('description', 'N/A')}"
    )

    st.write(
        f"**Marketing Strategy:** {persona.get('marketing_strategy', 'N/A')}"
    )

    st.write(
        f"**Customer Count:** {persona.get('customer_count', 0)}"
    )

    st.write(
        f"**Total Revenue:** ₹{persona.get('total_revenue', 0):,.2f}"
    )

    # Campaign offers
    st.markdown("### 🎁 Campaign Offers")

    offers = persona.get("campaign_offers", [])

    if offers:
        for offer in offers:
            st.write(f"✅ {offer}")
    else:
        st.warning("No campaign offers available.")

    # Promotional SMS
    st.markdown("### 📩 Promotional SMS")

    sms = persona.get("promotional_sms", "")

    if sms:
        st.info(sms)
        st.caption(f"Character count: {len(sms)} / 160")

        if len(sms) <= 160:
            st.success("SMS is within the 160-character limit.")
        else:
            st.warning("SMS exceeds the 160-character limit.")
    else:
        st.warning("Promotional SMS not found.")

st.success("Dashboard loaded successfully!")