import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import joblib
import numpy as np

# Page Config
st.set_page_config(page_title="Dynamic AI Retail Analytics Dashboard", layout="wide")

# Helper function for data cleaning
def clean_uploaded_data(df):
    # Try to find date columns
    for col in df.columns:
        if 'date' in col.lower():
            df[col] = pd.to_datetime(df[col], errors='coerce')
    
    # Feature engineering if common columns exist
    date_cols = df.select_dtypes(include=['datetime64']).columns
    if len(date_cols) > 0:
        date_col = date_cols[0]
        df['Year'] = df[date_col].dt.year
        df['Month'] = df[date_col].dt.month
        df['Month_Name'] = df[date_col].dt.month_name()
        df['Quarter'] = df[date_col].dt.quarter
    
    # Try to calculate Profit Margin if Profit and Sales exist
    cols = [c.lower() for c in df.columns]
    if 'profit' in cols and 'sales' in cols:
        p_col = df.columns[cols.index('profit')]
        s_col = df.columns[cols.index('sales')]
        df['Profit_Margin'] = (df[p_col] / df[s_col]) * 100
        
    return df

# Load Data
def load_initial_data():
    base_path = "/Users/rajkumariroselindevi/Downloads/AI-Retail-Analytics"
    path = os.path.join(base_path, "data/cleaned_superstore.csv")
    if os.path.exists(path):
        return pd.read_csv(path)
    return None

# Sidebar Upload
st.sidebar.header("📁 Data Upload")
uploaded_file = st.sidebar.file_uploader("Upload your Retail CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    df = clean_uploaded_data(df)
    st.sidebar.success("File uploaded successfully!")
else:
    df = load_initial_data()
    if df is not None:
        df['Order Date'] = pd.to_datetime(df['Order Date'])
        st.sidebar.info("Using default superstore dataset.")
    else:
        st.error("No dataset found. Please upload a CSV file.")
        st.stop()

# Header
st.title("📊 AI-Powered Retail Sales Analytics")
st.markdown("### Dynamic Portfolio Dashboard (Upload & Analyze)")

# Dynamic Sidebar Filters
st.sidebar.header("🔍 Filter Options")
filter_cols = []
if 'Region' in df.columns: filter_cols.append('Region')
if 'Category' in df.columns: filter_cols.append('Category')
if 'Segment' in df.columns: filter_cols.append('Segment')

filtered_df = df.copy()
for col in filter_cols:
    selected = st.sidebar.multiselect(f"Select {col}", options=df[col].unique(), default=df[col].unique())
    filtered_df = filtered_df[filtered_df[col].isin(selected)]

# KPI Metrics
st.divider()
cols = [c.lower() for c in df.columns]
kpi_cols = st.columns(4)

if 'sales' in cols:
    s_col = df.columns[cols.index('sales')]
    kpi_cols[0].metric("Total Sales", f"${filtered_df[s_col].sum():,.2f}")
if 'profit' in cols:
    p_col = df.columns[cols.index('profit')]
    kpi_cols[1].metric("Total Profit", f"${filtered_df[p_col].sum():,.2f}")
if 'order id' in cols:
    o_col = df.columns[cols.index('order id')]
    kpi_cols[2].metric("Total Orders", f"{filtered_df[o_col].nunique():,}")
if 'discount' in cols:
    d_col = df.columns[cols.index('discount')]
    kpi_cols[3].metric("Avg Discount", f"{filtered_df[d_col].mean():.2%}")

st.divider()

# Layout for charts
c1, c2 = st.columns(2)

with c1:
    st.subheader("Monthly Sales Trend")
    if 'Month_Name' in filtered_df.columns and 'sales' in cols:
        s_col = df.columns[cols.index('sales')]
        monthly_sales = filtered_df.groupby(['Year', 'Month', 'Month_Name'])[s_col].sum().reset_index()
        monthly_sales = monthly_sales.sort_values(['Year', 'Month'])
        fig_sales = px.line(monthly_sales, x='Month_Name', y=s_col, color='Year', markers=True, 
                            title="Sales Trend Over Time")
        st.plotly_chart(fig_sales, use_container_width=True)
    else:
        st.write("Date/Sales columns missing for trend analysis.")

with c2:
    st.subheader("Category Performance")
    if 'Category' in filtered_df.columns and 'sales' in cols:
        s_col = df.columns[cols.index('sales')]
        cat_sales = filtered_df.groupby('Category')[s_col].sum().reset_index()
        fig_cat = px.pie(cat_sales, values=s_col, names='Category', hole=0.4, 
                         color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig_cat, use_container_width=True)
    else:
        st.write("Category column missing for pie chart.")

c3, c4 = st.columns(2)

with c3:
    st.subheader("Regional Analysis")
    if 'Region' in filtered_df.columns and 'sales' in cols and 'profit' in cols:
        s_col = df.columns[cols.index('sales')]
        p_col = df.columns[cols.index('profit')]
        region_perf = filtered_df.groupby('Region')[[s_col, p_col]].sum().reset_index()
        fig_region = px.bar(region_perf, x='Region', y=[s_col, p_col], barmode='group')
        st.plotly_chart(fig_region, use_container_width=True)
    else:
        st.write("Region/Profit columns missing for regional analysis.")

with c4:
    st.subheader("Profit vs Discount")
    if 'discount' in cols and 'profit' in cols:
        d_col = df.columns[cols.index('discount')]
        p_col = df.columns[cols.index('profit')]
        color_col = 'Category' if 'Category' in filtered_df.columns else None
        fig_scatter = px.scatter(filtered_df, x=d_col, y=p_col, color=color_col)
        st.plotly_chart(fig_scatter, use_container_width=True)
    else:
        st.write("Discount/Profit columns missing for scatter plot.")

st.divider()

# Forecasting Section
st.header("🔮 Sales Forecasting (ML)")
if st.button("Generate Forecast for Uploaded Data"):
    if 'sales' in cols and 'Year' in filtered_df.columns:
        s_col = df.columns[cols.index('sales')]
        # Simple dynamic forecasting for any uploaded file
        monthly_hist = df.groupby(['Year', 'Month'])[s_col].sum().reset_index()
        if len(monthly_hist) > 2:
            X = np.arange(len(monthly_hist)).reshape(-1, 1)
            y = monthly_hist[s_col].values
            
            from sklearn.linear_model import LinearRegression
            model = LinearRegression().fit(X, y)
            
            future_idx = np.arange(len(monthly_hist), len(monthly_hist) + 12).reshape(-1, 1)
            forecast_vals = model.predict(future_idx)
            
            fig_forecast = go.Figure()
            fig_forecast.add_trace(go.Scatter(x=np.arange(len(y)), y=y, name='Historical'))
            fig_forecast.add_trace(go.Scatter(x=future_idx.flatten(), y=forecast_vals, name='Forecast', line=dict(dash='dash')))
            fig_forecast.update_layout(title="12-Month Sales Forecast", xaxis_title="Month Index", yaxis_title="Sales")
            st.plotly_chart(fig_forecast, use_container_width=True)
        else:
            st.warning("Not enough data points for forecasting (Need at least 3 months).")
    else:
        st.error("Sales and Date columns are required for forecasting.")

# Data Preview
st.header("📋 Data Preview")
st.dataframe(filtered_df.head(100))

# Footer
st.markdown("---")
st.markdown("Created for [Your Portfolio] | Dynamic AI Retail Suite")
