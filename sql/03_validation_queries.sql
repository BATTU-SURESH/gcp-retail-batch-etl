
-- 1. Check the processed transaction count.
SELECT COUNT(*) AS total_clean_orders
FROM `YOUR_PROJECT_ID.retail_dw.raw_orders`;

-- 2. Check for duplicate order IDs.
SELECT
  order_id,
  COUNT(*) AS duplicate_count
FROM `YOUR_PROJECT_ID.retail_dw.raw_orders`
GROUP BY order_id
HAVING COUNT(*) > 1;

-- 3. Check for invalid quantities or prices.
SELECT COUNT(*) AS invalid_records
FROM `YOUR_PROJECT_ID.retail_dw.raw_orders`
WHERE quantity <= 0
   OR unit_price <= 0
   OR order_date IS NULL;

-- 4. Check total revenue.
SELECT
  SUM(total_amount) AS total_revenue
FROM `YOUR_PROJECT_ID.retail_dw.raw_orders`;

-- 5. Check the daily sales summary.
SELECT *
FROM `YOUR_PROJECT_ID.retail_dw.daily_sales`
ORDER BY order_date, city, category
LIMIT 100;

-- 6. Compare transaction and summary totals.
SELECT
  (SELECT COUNT(*)
   FROM `YOUR_PROJECT_ID.retail_dw.raw_orders`) AS transaction_count,
  (SELECT SUM(total_orders)
   FROM `YOUR_PROJECT_ID.retail_dw.daily_sales`) AS summary_order_count,
  (SELECT SUM(total_amount)
   FROM `YOUR_PROJECT_ID.retail_dw.raw_orders`) AS transaction_revenue,
  (SELECT SUM(total_revenue)
   FROM `YOUR_PROJECT_ID.retail_dw.daily_sales`) AS summary_revenue;
