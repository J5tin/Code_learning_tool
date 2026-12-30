CREATE TABLE customers (id INTEGER, name TEXT, city TEXT);
INSERT INTO customers VALUES (1, 'Priya', 'Singapore'), (2, 'Marcus', 'London'), (3, 'Aiko', 'Osaka');
CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, product TEXT, price INTEGER);
INSERT INTO orders VALUES (1, 1, 'Kettle', 40), (2, 1, 'Mug', 12), (3, 2, 'Lamp', 35), (4, 2, 'Desk', 180), (5, 1, 'Teapot', 28);
