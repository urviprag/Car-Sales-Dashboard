import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("car_sales.csv",delimiter= ',')

st.set_page_config(page_title="Car Sales Overview",layout="wide")


st.write("This page show Total sale of cars By Top Model")


#chart of Top Selling Models
st.subheader("Top Selling Models")
top_models = df.groupby('Model')['Price ($)'].sum().nlargest(10)
fig = px.bar(top_models,orientation='h',color=top_models.values,labels={'value': 'Total Sales', 'index': 'Model'},color_continuous_scale='Bluered')
st.plotly_chart(fig, use_container_width=True)

