# gcp-retail-batch-etl

# Retail Sales Batch ETL on Google Cloud

## Project overview

This project implements a batch ETL pipeline using:

- Google Cloud Storage
- Google Cloud Dataproc
- Apache Spark / PySpark
- BigQuery
- GitHub and VS Code

## Architecture

CSV in Cloud Storage
→ Dataproc PySpark
→ Clean and transform
→ BigQuery raw_orders
→ BigQuery SQL
→ BigQuery daily_sales

## Source data

The sample dataset contains retail transactions with:

- Order ID
- Order date
- Customer ID
- City
- Category
- Product
- Quantity
- Unit price
- Payment method

## ETL operations

1. Read CSV data.
2. Convert data types.
3. Remove invalid records.
4. Remove duplicate order IDs.
5. Calculate total amount.
6. Derive order year and month.
7. Write directly to BigQuery.

## BigQuery tables

### raw_orders

Cleaned and transformed transaction-level records.

### daily_sales

Daily aggregated sales by date, city and category.

## Execution

See the project instructions for the complete Google Cloud setup,
Dataproc execution and BigQuery validation steps.
