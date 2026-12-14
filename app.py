import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="VirtualWorks Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Interactive Sales Dashboard")
st.subheader("VirtualWorks Data Analytics Internship - Task 5")

# Load dataset
df = pd.read_csv("store_sales_india.csv")

# Convert date
df["order_date"] = pd.to_datetime(df["order_date"])

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["region"].unique(),
    default=df["region"].unique()
)

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(df["order_date"].min().date(),
           df["order_date"].max().date())
)

filtered_df = df[df["region"].isin(regions)]

if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df["order_date"].dt.date >= date_range[0]) &
        (filtered_df["order_date"].dt.date <= date_range[1])
    ]

# KPIs
total_sales = filtered_df["sales_inr"].sum()
total_profit = filtered_df["profit_inr"].sum()
total_orders = filtered_df["order_id"].nunique()
total_customers = filtered_df["customer_id"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")

# Sales trend
st.subheader("📈 Sales Trend Over Time")

sales_trend = filtered_df.groupby(
    filtered_df["order_date"].dt.to_period("M")
)["sales_inr"].sum().reset_index()

sales_trend["order_date"] = sales_trend["order_date"].astype(str)

fig1 = px.line(
    sales_trend,
    x="order_date",
    y="sales_inr",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# Category chart
st.subheader("📦 Sales by Category")

category_sales = filtered_df.groupby(
    "category"
)["sales_inr"].sum().reset_index()

fig2 = px.bar(
    category_sales,
    x="category",
    y="sales_inr",
    color="category",
    title="Sales by Product Category"
)

st.plotly_chart(fig2, use_container_width=True)

# Regional chart
st.subheader("🌍 Sales by Region")

region_sales = filtered_df.groupby(
    "region"
)["sales_inr"].sum().reset_index()

fig3 = px.bar(
    region_sales,
    x="region",
    y="sales_inr",
    color="region",
    title="Regional Sales Comparison"
)

st.plotly_chart(fig3, use_container_width=True)

# Profit chart
st.subheader("💰 Profit by Category")

category_profit = filtered_df.groupby(
    "category"
)["profit_inr"].sum().reset_index()

fig4 = px.bar(
    category_profit,
    x="category",
    y="profit_inr",
    color="category",
    title="Profit Analysis by Category"
)

st.plotly_chart(fig4, use_container_width=True)

st.success("Dashboard created successfully!")
