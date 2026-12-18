import pandas as pd
import streamlit as st
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Retail Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Retail Sales Analytics Dashboard")
st.write("Analyze sales, profit, products and regional performance.")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("retail_sales_dataset.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

# Filter dataset
filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# KPI metrics
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{filtered_df['Sales'].sum():,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{filtered_df['Profit'].sum():,.0f}"
)

col3.metric(
    "Total Orders",
    filtered_df["Order_ID"].nunique()
)

col4.metric(
    "Units Sold",
    int(filtered_df["Quantity"].sum())
)

st.divider()

# Sales by region
st.subheader("Sales Analysis")

col1, col2 = st.columns(2)

with col1:
    region_sales = filtered_df.groupby(
        "Region"
    )["Sales"].sum().reset_index()

    fig1 = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        color="Region",
        title="Sales by Region"
    )

    st.plotly_chart(fig1, use_container_width=True)

# Sales by category
with col2:
    category_sales = filtered_df.groupby(
        "Category"
    )["Sales"].sum().reset_index()

    fig2 = px.pie(
        category_sales,
        names="Category",
        values="Sales",
        title="Sales by Category",
        hole=0.4
    )

    st.plotly_chart(fig2, use_container_width=True)

# Monthly sales trend
st.subheader("Monthly Sales Trend")

monthly_sales = (
    filtered_df.set_index("Date")
    .resample("MS")["Sales"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    monthly_sales,
    x="Date",
    y="Sales",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig3, use_container_width=True)

# Top products
st.subheader("Top 10 Products")

top_products = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .nlargest(10)
    .reset_index()
)

fig4 = px.bar(
    top_products,
    x="Sales",
    y="Product",
    orientation="h",
    title="Best Selling Products"
)

st.plotly_chart(fig4, use_container_width=True)

# Dataset display
st.subheader("Sales Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Download button
st.download_button(
    "Download Sales Data",
    filtered_df.to_csv(index=False),
    "sales_data.csv",
    "text/csv"
)


