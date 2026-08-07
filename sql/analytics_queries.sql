-- Total Revenue

SELECT
    SUM(total_amount) AS total_revenue
FROM fact_sales;


-- Revenue by Product

SELECT
    product,
    SUM(quantity) AS units_sold,
    SUM(total_amount) AS revenue
FROM fact_sales
GROUP BY product
ORDER BY revenue DESC;


-- Daily Revenue Trend

SELECT
    order_date,
    SUM(total_amount) AS daily_revenue
FROM fact_sales
GROUP BY order_date
ORDER BY order_date;


-- Average Order Value

SELECT
    AVG(total_amount) AS average_order_value
FROM fact_sales;


-- Top Selling Products

SELECT
    product,
    SUM(quantity) AS total_units
FROM fact_sales
GROUP BY product
ORDER BY total_units DESC;