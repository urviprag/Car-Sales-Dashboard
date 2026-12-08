import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("car_sales.csv",delimiter= ',')

st.set_page_config(page_title="Car Color Preferences",layout="wide")

st.write("This page show Car Color Preferences")


# chart of Car Color Preferences
st.subheader("Car Color Preferences")
colour = df.groupby('Color')['Price ($)'].sum()
fig = px.pie(colour,names=colour.index,values=colour.values,hole=0.3)
st.plotly_chart(fig, use_container_width=True)
