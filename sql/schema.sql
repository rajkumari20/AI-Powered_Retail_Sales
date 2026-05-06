-- Create Database
CREATE DATABASE IF NOT EXISTS retail_sales;

USE retail_sales;

-- Create Sales Table
CREATE TABLE IF NOT EXISTS sales (
    row_id INT PRIMARY KEY,
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    customer_name VARCHAR(255),
    segment VARCHAR(50),
    country VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    region VARCHAR(50),
    category VARCHAR(100),
    sub_category VARCHAR(100),
    product_name TEXT,
    sales DECIMAL(15, 2),
    quantity INT,
    discount DECIMAL(5, 2),
    profit DECIMAL(15, 2),
    year INT,
    month INT,
    month_name VARCHAR(20),
    quarter INT,
    profit_margin DECIMAL(10, 4)
);
