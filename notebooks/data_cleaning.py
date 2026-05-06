import pandas as pd
import os

def clean_data(input_path, output_path):
    print(f"Loading data from {input_path}...")
    df = pd.read_csv(input_path)
    
    # 1. Remove duplicates
    initial_rows = len(df)
    df.drop_duplicates(inplace=True)
    print(f"Removed {initial_rows - len(df)} duplicate rows.")
    
    # 2. Handle missing values
    # For this dataset, we'll drop rows with critical missing info or fill if appropriate
    # Checking for nulls
    null_counts = df.isnull().sum()
    print("Null counts before cleaning:\n", null_counts)
    df.dropna(inplace=True)
    
    # 3. Convert dates to datetime
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    
    # 4. Feature Engineering
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Month_Name'] = df['Order Date'].dt.month_name()
    df['Quarter'] = df['Order Date'].dt.quarter
    
    # Additional calculation for profit margin
    df['Profit_Margin'] = (df['Profit'] / df['Sales']) * 100
    
    # 5. Save cleaned dataset
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")
    return df

if __name__ == "__main__":
    base_path = "/Users/rajkumariroselindevi/Downloads/AI-Retail-Analytics"
    input_file = os.path.join(base_path, "data/superstore.csv")
    output_file = os.path.join(base_path, "data/cleaned_superstore.csv")
    
    if os.path.exists(input_file):
        clean_data(input_file, output_file)
    else:
        print(f"Error: {input_file} not found.")
