SELECT product, name
FROM orders
INNER JOIN customers
  ON orders.customer_id = customers.id;

SELECT name, COUNT(order_id)
FROM customers
LEFT JOIN orders
  ON orders.customer_id = customers.id
GROUP BY customers.id;

SELECT name, SUM(price)
FROM orders
INNER JOIN customers
  ON orders.customer_id = customers.id
GROUP BY customers.id
ORDER BY SUM(price) DESC;
