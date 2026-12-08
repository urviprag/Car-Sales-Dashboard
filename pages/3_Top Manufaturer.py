import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("car_sales.csv",delimiter= ',')

st.set_page_config(page_title="Top Selling Car By Manufacture",layout="wide")


st.write("This page show Top Manufacture")


# chart of top selling car By Manufacture
st.subheader("Market Share by Manufacturer")
mfg_share = df.groupby('Company')['Price ($)'].sum()
fig = px.pie(mfg_share,names=mfg_share.index,values=mfg_share.values,hole=0.3)
st.plotly_chart(fig, use_container_width=True)

