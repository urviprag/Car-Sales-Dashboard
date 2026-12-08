import streamlit as st
import pandas as pd
#import plotly.express as px

st.set_page_config(page_title="Car Sales Analysis",page_icon="🚗",layout="wide")

st.title("🚗 Car Sales Analysis Dashboard")

df = pd.read_csv("car_sales.csv",delimiter= ',')



st.subheader("Welcome to the Car Sales Dashboard")
st.write("This dashboard provides a detailed analysis of car sales trends from 2022 to 2023. It explores key metrics such as total sales, top manufatures,top dealers and sales distribution by car type, color, and region.")
st.subheader("Dataset Preview")
st.write(df.head())
