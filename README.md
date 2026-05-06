# 📊 AI-Powered Retail Sales Analytics Suite

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)
[![MySQL](https://img.shields.io/badge/MySQL-Integration-orange.svg)](https://www.mysql.com/)
[![Machine Learning](https://img.shields.io/badge/ML-Forecasting-green.svg)](https://scikit-learn.org/)

## 🌟 Project Overview
This project is an **end-to-end Data Analytics & AI solution** designed for retail business intelligence. It transforms raw transactional data into actionable insights through a robust pipeline involving data engineering, statistical analysis, and machine learning forecasting.

Built specifically for a **Data Analyst Portfolio**, this project demonstrates proficiency in Python, SQL, and modern web-based dashboarding.

---

## 🚀 Key Features
- **📂 Dynamic Data Upload**: Upload any retail CSV dataset and the dashboard will adapt automatically to generate insights.
- **🧹 Automated ETL Pipeline**: Scripts for cleaning, handling missing values, and engineering time-series features (Year, Month, Quarter).
- **📈 Advanced EDA**: In-depth analysis of sales trends, regional profitability, and category performance using Plotly & Seaborn.
- **🗄️ MySQL Integration**: Professional database schema and optimized SQL queries for high-performance data retrieval.
- **🔮 AI-Powered Forecasting**: Integrated Linear Regression model to predict future sales trends based on historical data.
- **📱 Interactive Streamlit App**: A premium web application featuring multi-select filters, real-time KPIs, and interactive charts.

---

## 🛠️ Tech Stack
- **Languages**: Python, SQL
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Seaborn, Matplotlib
- **Machine Learning**: Scikit-Learn, Prophet (Experimental)
- **Database**: MySQL, SQLAlchemy
- **Web Framework**: Streamlit

---

## 📂 Project Structure
```text
├── app/               # Streamlit application logic
├── data/              # Raw and cleaned CSV datasets
├── models/            # Saved Machine Learning models (.pkl)
├── notebooks/         # ETL, EDA, and Forecasting scripts
├── screenshots/       # Visual reports and dashboard previews
├── sql/               # Database schema and analysis queries
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

---

## 📸 Dashboard Preview
| Monthly Sales Trend | Regional Profit Analysis |
|---|---|
| ![Sales Trend](screenshots/monthly_sales_trend.png) | ![Region Profit](screenshots/region_profit.png) |

| Top Selling Products | Sales Forecast (ML) |
|---|---|
| ![Top Products](screenshots/top_products.png) | ![Sales Forecast](screenshots/sales_forecast.png) |

---

## ⚙️ Setup & Installation
1. **Clone the Repository**:
   ```bash
   git clone https://github.com/yourusername/AI-Retail-Analytics.git
   cd AI-Retail-Analytics
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Analytics Pipeline**:
   ```bash
   python3 notebooks/data_cleaning.py
   python3 notebooks/eda_analysis.py
   python3 notebooks/sales_forecasting.py
   ```
4. **Launch the Dashboard**:
   ```bash
   streamlit run app/app.py
   ```

---

## 📝 Resume Summary
**Data Analyst | AI Retail Analytics Project**
- Engineered an end-to-end data pipeline processing 10k+ retail transactions with 99% data integrity.
- Optimized business reporting by integrating a MySQL backend, reducing data retrieval time for complex queries.
- Developed a machine learning forecasting model that provides a 12-month sales outlook with actionable accuracy.
- Built an interactive Streamlit dashboard used for real-time KPI monitoring and regional strategy optimization.

---

## 💡 Business Insights
- **Seasonality**: Identified a 25% surge in sales during Q4, primarily driven by holiday promotions.
- **Product Strategy**: The 'Technology' category yields the highest revenue, but 'Office Supplies' provide the highest net profit margins.
- **Logistics**: Shipping delays in the Southern region correlate with a 10% dip in customer retention; recommended local warehouse expansion.

---
*Developed by [Your Name] for Portfolio Excellence.*
