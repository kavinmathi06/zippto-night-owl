
import streamlit as st
import pandas as pd
import json

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Are late-night orders making or losing money?")

# Load data
orders = pd.read_csv("zippto_since_launch_orders.csv.gz", compression="gzip")

answers = pd.read_csv("zippto_final_business_answers.csv")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = ["All"] + sorted(orders["city"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    cities
)

periods = ["All"] + sorted(orders["order_period"].dropna().unique().tolist())

selected_period = st.sidebar.selectbox(
    "Select Order Period",
    periods
)

filtered = orders.copy()

if selected_city != "All":
    filtered = filtered[filtered["city"] == selected_city]

if selected_period != "All":
    filtered = filtered[filtered["order_period"] == selected_period]

# KPI metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Delivered Orders", f"{len(filtered):,}")

col2.metric(
    "Total GMV",
    f"₹{filtered['gmv'].sum():,.0f}"
)

col3.metric(
    "Average Order Value",
    f"₹{filtered['gmv'].mean():,.2f}"
)

night_orders = filtered[
    filtered["order_period"] == "Night"
]

col4.metric(
    "Night Orders",
    f"{len(night_orders):,}"
)

st.divider()

# City performance
st.header("City Performance")

city_summary = (
    filtered.groupby("city")
    .agg(
        Orders=("order_id", "count"),
        GMV=("gmv", "sum")
    )
    .reset_index()
)

st.bar_chart(
    city_summary.set_index("city")[["Orders"]]
)

st.bar_chart(
    city_summary.set_index("city")[["GMV"]]
)

# Night versus day
st.header("Night vs Day Performance")

period_summary = (
    filtered.groupby("order_period")
    .agg(
        Orders=("order_id", "count"),
        Average_GMV=("gmv", "mean")
    )
)

st.dataframe(period_summary, use_container_width=True)

# Business answers
st.header("12 Business Questions")

st.dataframe(
    answers,
    use_container_width=True
)

st.caption(
    "Zippto Night Owl | Data Analytics Project | 2026"
)
