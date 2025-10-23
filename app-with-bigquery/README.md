# BigQuery Application Demos

This directory contains two different demonstration projects that interact with Google BigQuery.

- **Flask Web App (`flask-bigquery-app`):** A simple web application with a form to submit product data (SKU, name, price), which is then inserted into a BigQuery table.
- **Console App (`console-bigquery-app`):** A command-line interface (CLI) tool that allows you to insert, delete, and list products in a BigQuery table.

## General Setup (Required for both demos)

Follow these steps to prepare your environment.

### 1. Clone the Repository

```sh
git clone https://github.com/asepulvedar/gcp-bigdata-processing-for-apps.git
cd gcp-bigdata-processing-for-apps/app-with-bigquery
```

### 2. Authenticate with Google Cloud

These applications use Application Default Credentials (ADC). Authenticate your local environment by running:

```sh
gcloud auth application-default login
```

### 3. Configure BigQuery

Before running either application, you need to set up the dataset and table in your Google Cloud project.

#### A. Create the Dataset

Before creating the table, ensure the `bq_demos` dataset exists. If not, create it using the `bq` command-line tool:

```sh
bq mk --dataset your-project-id:bq_demos
```

Create the BigQuery table using the following DDL:

```sql
CREATE TABLE `your_project_id.bq_demos.products` (
    sku STRING,
    name STRING,
    description STRING,
    price FLOAT
);