-- DDL to create the products table in BigQuery
-- Replace `your-project-id`, `your-dataset-id`, and `your-table-id`
-- with your actual Google Cloud project, dataset, and table names.

CREATE OR REPLACE TABLE `bq_demos.products` (
    sku STRING OPTIONS(description="The unique stock-keeping unit for the product"),
    name STRING OPTIONS(description="The name of the product"),
    price FLOAT64 OPTIONS(description="The price of the product")
);