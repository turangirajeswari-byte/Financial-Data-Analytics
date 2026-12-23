import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Financial Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Financial Data Analytics Dashboard")
st.subheader("Reliance Industries Stock Market Analysis")

# Load dataset
df = pd.read_csv("financial_data.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(" ","_")
st.write("Available columns:",df.columns.tolist())
st.stop()

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

# Sidebar date filter
st.sidebar.header("Dashboard Filters")

start_date = st.sidebar.date_input(
    "Start Date", df["date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date", df["date"].max().date()
)

filtered_df = df[
    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date)
]

if filtered_df.empty:
    st.warning("No data available for this date range.")
    st.stop()

# KPI cards
col1, col2, col3 = st.columns(3)

col1.metric("Average Stock Price", f"₹{filtered_df['close'].mean():,.2f}")
col2.metric("Highest Stock Price", f"₹{filtered_df['close'].max():,.2f}")
col3.metric("Lowest Stock Price", f"₹{filtered_df['close'].min():,.2f}")

# Stock price chart
st.subheader("Stock Price Trend")

fig1 = px.line(
    filtered_df,
    x="date",
    y="close",
    title="Reliance Stock Price Trend"
)
st.plotly_chart(fig1, use_container_width=True)

# Trading volume
st.subheader("Trading Volume Analysis")

fig2 = px.bar(
    filtered_df,
    x="date",
    y="volume",
    title="Trading Volume"
)
st.plotly_chart(fig2, use_container_width=True)

# Daily returns
st.subheader("Daily Returns Analysis")

fig3 = px.line(
    filtered_df,
    x="date",
    y="daily_return",
    title="Daily Stock Returns"
)
st.plotly_chart(fig3, use_container_width=True)

# Data table
st.subheader("Financial Data")

st.dataframe(filtered_df, use_container_width=True)