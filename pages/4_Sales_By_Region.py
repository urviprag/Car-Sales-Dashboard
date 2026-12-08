import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("car_sales.csv",delimiter= ',')

st.set_page_config(page_title="Sales By Region",layout="wide")


st.write("This page show Total Sales By Region")


#chart of Sales By Region
st.subheader("Sales By Region")
sales_region = df.groupby('Dealer_Region')['Price ($)'].sum().nlargest(10)
fig = px.bar(sales_region,orientation='h',color=sales_region.values,labels={'value': 'Total Sales', 'index': 'Model'},color_continuous_scale='Bluered')
st.plotly_chart(fig, use_container_width=True)

