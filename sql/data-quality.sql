-- Rule 1: Every order belongs to a customer that exists.
SELECT o.*
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE o.customer_id IS NULL
   OR c.id IS NULL;

-- Rule 2: No two customers share an email address.
SELECT email, COUNT(*) AS duplicate_count
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3: Every order item has a quantity of at least 1.
SELECT *
FROM order_items
WHERE quantity IS NULL
   OR quantity < 1;

-- Rule 4: No product has negative stock.
SELECT *
FROM products
WHERE stock IS NULL
   OR stock < 0;

-- Rule 5: Every order has at least one item.
SELECT o.*
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
WHERE oi.order_id IS NULL;


-- Stretch Rule: Order total equals sum of (quantity * unit_price) across its items.
SELECT o.id AS order_id,
       o.total AS recorded_total,
       COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS calculated_total
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id, o.total
HAVING ROUND(o.total, 2) IS NOT ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0), 2);