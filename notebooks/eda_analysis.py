import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

def perform_eda(file_path, output_dir):
    df = pd.read_csv(file_path)
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 1. Monthly Sales Trend
    monthly_sales = df.groupby('Month_Name')['Sales'].sum().reindex([
        'January', 'February', 'March', 'April', 'May', 'June', 
        'July', 'August', 'September', 'October', 'November', 'December'
    ])
    plt.figure(figsize=(12, 6))
    monthly_sales.plot(kind='line', marker='o', color='royalblue')
    plt.title('Monthly Sales Trend')
    plt.ylabel('Sales')
    plt.grid(True)
    plt.savefig(os.path.join(output_dir, 'monthly_sales_trend.png'))
    plt.close()

    # 2. Region-wise Profit
    plt.figure(figsize=(10, 6))
    region_profit = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)
    sns.barplot(x=region_profit.index, y=region_profit.values, palette='viridis')
    plt.title('Profit by Region')
    plt.savefig(os.path.join(output_dir, 'region_profit.png'))
    plt.close()

    # 3. Category-wise Sales (Interactive Plotly - save as HTML)
    cat_sales = df.groupby('Category')['Sales'].sum().reset_index()
    fig = px.pie(cat_sales, values='Sales', names='Category', title='Sales Distribution by Category')
    fig.write_html(os.path.join(output_dir, 'category_sales.html'))

    # 4. Top 10 Selling Products
    top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
    plt.figure(figsize=(12, 8))
    sns.barplot(y=top_products.index, x=top_products.values, palette='magma')
    plt.title('Top 10 Selling Products')
    plt.savefig(os.path.join(output_dir, 'top_products.png'))
    plt.close()

    # 5. Discount vs Profit Analysis
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Discount', y='Profit', alpha=0.5)
    plt.title('Discount vs Profit')
    plt.savefig(os.path.join(output_dir, 'discount_vs_profit.png'))
    plt.close()

    print(f"EDA complete. Visualizations saved to {output_dir}")

if __name__ == "__main__":
    base_path = "/Users/rajkumariroselindevi/Downloads/AI-Retail-Analytics"
    input_file = os.path.join(base_path, "data/cleaned_superstore.csv")
    output_dir = os.path.join(base_path, "screenshots")
    
    if os.path.exists(input_file):
        perform_eda(input_file, output_dir)
    else:
        print(f"Error: {input_file} not found.")
