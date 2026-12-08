import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("car_sales.csv",delimiter= ',')

st.set_page_config(page_title="Top Car Dealers Names",layout="wide")

st.write("This page show Total Dealers of cars")


# chart of top car dealers
st.subheader("Top Car dealers")
top_dealer = df.groupby('Dealer_Name')['Price ($)'].sum()
fig = px.pie(top_dealer,names=top_dealer.index,values=top_dealer.values,hole=0.3)
st.plotly_chart(fig, use_container_width=True)
