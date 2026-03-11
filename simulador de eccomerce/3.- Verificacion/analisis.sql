SELECT country,
SUM(total_amount) revenue
FROM orders
GROUP BY country
ORDER BY revenue DESC;