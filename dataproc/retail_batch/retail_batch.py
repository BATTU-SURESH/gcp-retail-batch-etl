
import argparse

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType
)


def main():

    # STEP 1: Read arguments

    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--project", required=True)
    parser.add_argument("--dataset", required=True)

    args = parser.parse_args()

    # STEP 2: Create Spark session

    spark = SparkSession.builder \
        .appName("RetailSalesBatchPipeline") \
        .getOrCreate()

    # STEP 3: Define source schema

    schema = StructType([
        StructField("order_id", StringType(), True),
        StructField("order_date", StringType(), True),
        StructField("customer_id", StringType(), True),
        StructField("city", StringType(), True),
        StructField("category", StringType(), True),
        StructField("product", StringType(), True),
        StructField("quantity", StringType(), True),
        StructField("unit_price", StringType(), True),
        StructField("payment_method", StringType(), True)
    ])

    # STEP 4: Read CSV and create ONE DataFrame

    df = spark.read \
        .option("header", "true") \
        .schema(schema) \
        .csv(args.input)

    print("Initial record count:", df.count())

    df.show(10)

    # STEP 5: Data type conversion

    df = df \
        .withColumn(
            "order_date",
            F.to_date("order_date", "yyyy-MM-dd")
        ) \
        .withColumn(
            "quantity",
            F.col("quantity").cast("integer")
        ) \
        .withColumn(
            "unit_price",
            F.col("unit_price").cast("decimal(12,2)")
        )

    # STEP 6: Data cleaning

    df = df.dropna(
        subset=[
            "order_id",
            "order_date",
            "customer_id",
            "quantity",
            "unit_price"
        ]
    )

    df = df.filter(
        (F.trim(F.col("order_id")) != "") &
        (F.trim(F.col("customer_id")) != "") &
        (F.col("quantity") > 0) &
        (F.col("unit_price") > 0)
    )

    # STEP 7: Remove duplicate orders

    df = df.dropDuplicates(["order_id"])

    print("Record count after cleaning:", df.count())

    # STEP 8: Data transformation

    df = df.withColumn(
        "total_amount",
        F.col("quantity") * F.col("unit_price")
    )

    df = df.withColumn(
        "order_year",
        F.year("order_date")
    )

    df = df.withColumn(
        "order_month",
        F.month("order_date")
    )

    # STEP 9: City and category-wise aggregation

    df = df.groupBy(
        "order_date",
        "city",
        "category",
        "order_year",
        "order_month"
    ).agg(
        F.count("*").alias("total_orders"),
        F.sum("quantity").alias("total_units"),
        F.sum("total_amount").alias("total_revenue")
    )

    print("Final aggregated record count:", df.count())

    df.show(20, truncate=False)

    # STEP 10: Direct DataFrame to BigQuery

    target_table = (
        f"{args.project}.{args.dataset}.raw_orders"
    )

    df.write \
        .format("bigquery") \
        .option("writeMethod", "direct") \
        .mode("overwrite") \
        .save(target_table)

    print("Successfully loaded data into:", target_table)

    spark.stop()


if __name__ == "__main__":
    main()
