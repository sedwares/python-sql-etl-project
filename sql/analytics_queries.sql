-- Total revenue by product
SELECT product, SUM(total_revenue) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;

-- Daily revenue
SELECT order_date, SUM(total_revenue) AS daily_revenue
FROM sales
GROUP BY order_date
ORDER BY order_date;
