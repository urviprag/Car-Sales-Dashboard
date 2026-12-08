# Car Sales Analysis Dashboard

An interactive multipage Streamlit dashboard analysing car sales data from 2022–2023.

**Live app:** _add your Streamlit Cloud link here once deployed_

## What it shows

- **Overview** — headline figures: total sales value, cars sold, average price, number of dealers
- **Top Models** — models ranked by total sales value
- **Top Dealers** — the highest-selling dealers, with their share of the total
- **Top Manufacturers** — market share, with smaller manufacturers grouped
- **Sales by Region** — where sales are concentrated
- **Colour Preferences** — sales by car colour, switchable between value and volume

## Built with

Python · Streamlit · pandas · Plotly

## Running locally

```bash
pip install -r requirements.txt
streamlit run Main.py
```

The app expects `car_sales.csv` in the project root.
