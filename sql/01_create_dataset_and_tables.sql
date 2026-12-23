
-- Create the BigQuery dataset.
CREATE SCHEMA IF NOT EXISTS `YOUR_PROJECT_ID.retail_dw`
OPTIONS (
  location = 'US',
  description = 'Retail sales data engineering lab'
);

-- Create the destination table before Spark writes to it.
CREATE TABLE IF NOT EXISTS
  `YOUR_PROJECT_ID.retail_dw.raw_orders`
(
  order_id STRING,
  order_date DATE,
  customer_id STRING,
  city STRING,
  category STRING,
  product STRING,
  quantity INT64,
  unit_price NUMERIC,
  payment_method STRING,
  total_amount NUMERIC,
  order_year INT64,
  order_month INT64
)
PARTITION BY order_date
CLUSTER BY city, category
OPTIONS (
  description = 'Cleaned and transformed retail transactions'
);

-- Empty the table before a fresh full batch run.
TRUNCATE TABLE `YOUR_PROJECT_ID.retail_dw.raw_orders`;
