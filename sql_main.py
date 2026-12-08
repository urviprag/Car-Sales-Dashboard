import streamlit as st
import pandas as pd
import plotly.express as px
import mysql.connector

# Database connection function
def connect_to_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="your_user",
            password="your_password",
            database="your_database"
        )
        return conn
    except Exception as e:
        st.error(f"Error connecting to MySQL database: {e}")
        return None

st.set_page_config(page_title="Car Sales Analysis", page_icon="??", layout="wide")

st.title("?? Car Sales Analysis Dashboard")

# Fetch data from MySQL
conn = connect_to_db()
if conn:
    query = "SELECT * FROM car_sales"  
    df = pd.read_sql(query, conn)
    conn.close()
else:
    st.stop()

# Main page content
st.subheader("Welcome to the Car Sales Dashboard")
st.write("This dashboard provides a detailed analysis of car sales trends from 2022 to 2023. It explores key metrics such as total sales, top manufacturers, top dealers and sales distribution by car type, color, and region.")

# Expander for raw data preview
with st.expander("?? Dataset Preview (Click to Expand)"):
    st.write("Sample of the dataset:", df.head())

# Sidebar controls
st.sidebar.header("?? Analysis Controls")
selected_column = st.sidebar.selectbox(
    "?? Select Column for Analysis",
    df.columns,
    index=3  # Default to a numerical column
)

# Main visualization section
st.subheader(f"?? Analysis of {selected_column}")

# Descriptive statistics
with st.expander("?? Descriptive Statistics"):
    st.write(df[selected_column].describe())

# Create two columns for visualizations
col1, col2 = st.columns(2)

with col1:
    # Line plot (time series)
    st.write("?? Trend Over Time")
    if df[selected_column].dtype in ['int64', 'float64']:
        fig = px.line(df, x='sale_date', y=selected_column)  # Replace with your date column
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Line plot requires numerical data")

with col2:
    # Histogram
    st.write("?? Distribution Analysis")
    fig = px.histogram(df, x=selected_column)
    st.plotly_chart(fig, use_container_width=True)

# Box plot in full width
st.write("?? Outlier Detection")
if df[selected_column].dtype in ['int64', 'float64']:
    fig = px.box(df, y=selected_column)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("Box plot requires numerical data")
