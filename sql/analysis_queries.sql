-- Total Sales and Total Profit
SELECT SUM(sales) AS total_sales, SUM(profit) AS total_profit FROM sales;

-- Monthly Revenue Trend
SELECT year, month_name, SUM(sales) AS monthly_revenue
FROM sales
GROUP BY year, month, month_name
ORDER BY year, month;

-- Top 10 Products by Sales
SELECT product_name, SUM(sales) AS total_sales
FROM sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;

-- Region-wise Profitability
SELECT region, SUM(profit) AS total_profit, AVG(profit_margin) AS avg_margin
FROM sales
GROUP BY region
ORDER BY total_profit DESC;

-- Category-wise Performance
SELECT category, SUM(sales) AS total_sales, SUM(profit) AS total_profit
FROM sales
GROUP BY category;

-- Profitability by Segment
SELECT segment, SUM(sales) AS total_sales, SUM(profit) AS total_profit, (SUM(profit)/SUM(sales))*100 AS profit_margin
FROM sales
GROUP BY segment;
