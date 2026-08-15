import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Sales Insights Dashboard", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / 'data' / 'cleaned_sales_data.csv'

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH, parse_dates=['Date'])
    return df

df = load_data()

st.title("📊 Sales Insights Dashboard")
st.markdown("Interactive dashboard for exploring sales performance.")

# Sidebar filters
st.sidebar.header("Filters")
regions = st.sidebar.multiselect(
    "Select Regions",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)
products = st.sidebar.multiselect(
    "Select Products",
    options=df['Product'].unique(),
    default=df['Product'].unique()
)
min_date, max_date = df['Date'].min(), df['Date'].max()
date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date.date(), max_date.date()),
    min_value=min_date.date(),
    max_value=max_date.date()
)

# Apply filters
filtered = df[
    (df['Region'].isin(regions)) &
    (df['Product'].isin(products)) &
    (df['Date'] >= pd.to_datetime(date_range[0])) &
    (df['Date'] <= pd.to_datetime(date_range[1]))
].copy()

if filtered.empty:
    st.warning("No data matches filters. Please adjust filters.")
else:
    filtered['Month'] = filtered['Date'].dt.to_period('M').astype(str)

    # KPIs
    total_sales = filtered['Sales'].sum()
    total_profit = filtered['Profit'].sum()
    profit_margin = (total_profit / total_sales * 100) if total_sales else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Sales", f"${total_sales:,.0f}")
    col2.metric("Total Profit", f"${total_profit:,.0f}")
    col3.metric("Profit Margin", f"{profit_margin:.1f}%")
    col4.metric("Transactions", f"{len(filtered):,}")

    st.divider()

    # Monthly sales trend
    st.subheader("📈 Monthly Sales Trend")
    monthly = filtered.groupby('Month')['Sales'].sum().reset_index()
    fig = px.line(monthly, x='Month', y='Sales', markers=True, title='Monthly Sales')
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🏆 Sales by Region")
        region_sales = filtered.groupby('Region')['Sales'].sum().reset_index()
        fig = px.bar(region_sales, x='Region', y='Sales', color='Region', title='Sales by Region')
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.subheader("💰 Profit by Product")
        product_profit = filtered.groupby('Product')['Profit'].sum().reset_index()
        fig = px.bar(product_profit, x='Product', y='Profit', color='Product', title='Profit by Product')
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("🔍 Sales vs Profit")
    fig = px.scatter(
        filtered, x='Sales', y='Profit', color='Product',
        size='Quantity', hover_data=['Region', 'Date'],
        title='Sales vs Profit Relationship'
    )
    st.plotly_chart(fig, use_container_width=True)