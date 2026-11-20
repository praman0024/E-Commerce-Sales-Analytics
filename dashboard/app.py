
import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# 2. DASHBOARD TITLE
# --------------------------------

st.title("📊 E-Commerce Sales Analytics Dashboard")

st.markdown("""
### Business Performance Report

Analyze sales, profit, orders and product performance
across different regions and categories.
""")

st.divider()

# --------------------------------
# 3. LOAD DATASET
# --------------------------------

@st.cache_data
def load_data():
    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "ecommerce_sales.csv"
    )

    df = pd.read_csv(file_path, encoding="latin1")

    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

    df["Year"] = df["Order Date"].dt.year

    return df


df = load_data()

# --------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("Dashboard Filters")

st.sidebar.markdown("Filter your sales data below.")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

selected_category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

years = sorted(df["Year"].dropna().unique())

selected_year = st.sidebar.selectbox(
    "Select Year",
    options=["All Years"] + [int(year) for year in years]
)

# --------------------------------
# 5. APPLY FILTERS
# --------------------------------

filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Category"].isin(selected_category))
].copy()

if selected_year != "All Years":
    filtered_df = filtered_df[
        filtered_df["Year"] == selected_year
    ]

# --------------------------------
# 6. KPI CARDS
# --------------------------------

st.subheader("📌 Business Overview")

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Sales",
    f"${total_sales:,.2f}"
)

col2.metric(
    "Total Profit",
    f"${total_profit:,.2f}"
)

col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "Total Quantity",
    f"{total_quantity:,}"
)

st.divider()

# --------------------------------
# 7. SALES BY CATEGORY
# --------------------------------

st.subheader("📊 Sales by Category")

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

st.bar_chart(
    category_sales,
    x="Category",
    y="Sales",
    width="stretch"
)

st.divider()

# --------------------------------
# 8. SALES BY REGION
# --------------------------------

st.subheader("🌍 Sales by Region")

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

st.bar_chart(
    region_sales,
    x="Region",
    y="Sales",
    width="stretch"
)

st.divider()

# --------------------------------
# 9. MONTHLY SALES TREND
# --------------------------------

st.subheader("📈 Monthly Sales Trend")

monthly_data = filtered_df.dropna(
    subset=["Order Date"]
).copy()

monthly_data["Year-Month"] = (
    monthly_data["Order Date"]
    .dt.to_period("M")
    .astype(str)
)

monthly_sales = (
    monthly_data.groupby("Year-Month")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Year-Month")
)

st.line_chart(
    monthly_sales,
    x="Year-Month",
    y="Sales",
    width="stretch"
)

st.divider()

# --------------------------------
# 10. TOP 10 PRODUCTS
# --------------------------------

st.subheader("🏆 Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
    .head(10)
)

st.bar_chart(
    top_products,
    x="Product Name",
    y="Sales",
    horizontal=True,
    width="stretch"
)

st.divider()

# --------------------------------
# 11. PROFIT BY SUB-CATEGORY
# --------------------------------

st.subheader("💰 Profit by Sub-Category")

subcategory_profit = (
    filtered_df.groupby("Sub-Category")["Profit"]
    .sum()
    .reset_index()
    .sort_values(by="Profit", ascending=False)
)

st.bar_chart(
    subcategory_profit,
    x="Sub-Category",
    y="Profit",
    horizontal=True,
    width="stretch"
)

st.divider()

# --------------------------------
# 12. DATASET PREVIEW
# --------------------------------

st.subheader("📋 Sales Data Preview")

st.write(
    f"Showing {len(filtered_df):,} filtered records"
)

st.dataframe(
    filtered_df.head(20),
    width="stretch"
)

# --------------------------------
# 13. FOOTER
# --------------------------------

st.divider()

st.caption(
    "E-Commerce Sales Analytics Dashboard | "
    "Built with Python, Pandas and Streamlit"
)
