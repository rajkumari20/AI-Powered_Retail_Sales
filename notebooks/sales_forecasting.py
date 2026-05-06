import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import os
import joblib

def forecast_sales_lr(input_path, model_path, plot_path):
    print("Preparing data for linear regression forecasting...")
    df = pd.read_csv(input_path)
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    
    # Aggregate sales by month
    monthly_sales = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()
    monthly_sales['Month_Ordinal'] = np.arange(len(monthly_sales))
    
    X = monthly_sales[['Month_Ordinal']].values
    y = monthly_sales['Sales'].values
    
    # Train Linear Regression model
    print("Training Linear Regression model...")
    model = LinearRegression()
    model.fit(X, y)
    
    # Save model
    if not os.path.exists(os.path.dirname(model_path)):
        os.makedirs(os.path.dirname(model_path))
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")
    
    # Forecast next 12 months
    future_months = np.arange(len(monthly_sales), len(monthly_sales) + 12).reshape(-1, 1)
    forecast = model.predict(future_months)
    
    # Plot forecast
    plt.figure(figsize=(12, 6))
    plt.plot(monthly_sales['Month_Ordinal'], y, label='Historical Sales', marker='o')
    plt.plot(future_months, forecast, label='Forecasted Sales', linestyle='--', marker='s', color='orange')
    plt.title("Sales Forecast (Linear Regression)")
    plt.xlabel("Month Index")
    plt.ylabel("Sales")
    plt.legend()
    plt.grid(True)
    plt.savefig(plot_path)
    print(f"Forecast plot saved to {plot_path}")
    
    return model, forecast

if __name__ == "__main__":
    base_path = "/Users/rajkumariroselindevi/Downloads/AI-Retail-Analytics"
    input_file = os.path.join(base_path, "data/cleaned_superstore.csv")
    model_file = os.path.join(base_path, "models/sales_forecast_model.pkl")
    plot_file = os.path.join(base_path, "screenshots/sales_forecast.png")
    
    if os.path.exists(input_file):
        forecast_sales_lr(input_file, model_file, plot_file)
    else:
        print(f"Error: {input_file} not found.")
