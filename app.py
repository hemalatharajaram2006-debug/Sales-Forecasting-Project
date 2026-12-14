import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Sales Forecasting Dashboard",
    layout="wide"
)

st.title("Sales Forecasting Dashboard")
st.write("Welcome to Sales Forecasting Project")

df = pd.read_csv("cleaned_sales_dataset.csv")
forecast = pd.read_csv("sales_forecast_results.csv")

st.subheader("Sales Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Total Sales", f"{df['Sales'].sum():,.2f}")
c2.metric("Total Profit", f"{df['Profit'].sum():,.2f}")
c3.metric("Total Orders", df["Order_ID"].nunique())

st.subheader("Sales by Category")
st.bar_chart(df.groupby("Category")["Sales"].sum())

st.subheader("Sales by Region")
st.bar_chart(df.groupby("Region")["Sales"].sum())

st.subheader("Future Sales Forecast")
st.dataframe(forecast)

if "Forecast_Sales" in forecast.columns:
    st.line_chart(forecast.set_index("Month")["Forecast_Sales"])
