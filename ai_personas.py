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
st.write("Analyze customers and explore their AI-generated personas.")

DATA_FOLDER = Path("data")

# Load customer segments
segment_file = DATA_FOLDER / "segment_summary.csv"
persona_file = DATA_FOLDER / "persona_results.json"

if not segment_file.exists():
    st.error("segment_summary.csv not found!")
    st.stop()

if not persona_file.exists():
    st.error("persona_results.json not found!")
    st.stop()

df = pd.read_csv(segment_file)

with open(persona_file, "r", encoding="utf-8") as file:
    personas = json.load(file)

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", int(df["Customer_Count"].sum()))
col2.metric("Customer Segments", len(df))
col3.metric("Total Revenue", f"₹{df['Total_Revenue'].sum():,.0f}")

st.divider()

# Segment summary
st.subheader("Customer Segment Analysis")
st.dataframe(df, use_container_width=True)

# Charts
st.subheader("Customer Distribution")

st.bar_chart(
    df.set_index("Segment")["Customer_Count"]
)

st.subheader("Revenue by Segment")

st.bar_chart(
    df.set_index("Segment")["Total_Revenue"]
)

# AI Personas
st.divider()
st.header("🤖 AI Customer Personas")

for persona in personas:
    with st.expander(str(persona.get("segment", "Customer Persona"))):
        st.write("**Description:**")
        st.write(persona.get("description", "Not available"))

        st.write("**Marketing Strategy:**")
        st.write(persona.get("marketing_strategy", "Not available"))

        st.write("**Customer Count:**")
        st.write(persona.get("customer_count", "Not available"))

st.success("Dashboard loaded successfully!")