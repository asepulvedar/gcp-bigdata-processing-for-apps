# GCP Big Data Processing for Applications

This repository provides examples and use cases for Big Data processing using Google Cloud Platform (GCP) tools and services. It includes practical implementations to demonstrate how to integrate Big Data technologies into real-world applications.

The examples are designed for developers and data engineers looking to build or enhance applications with scalable data processing capabilities on GCP.

## Table of Contents

- [About This Repository](#about-this-repository)
- [Available Demos](#available-demos)
- [Prerequisites](#prerequisites)
- [Getting Started](#getting-started)
- [Contributing](#contributing)
- [License](#license)

## About This Repository

The goal of this repository is to showcase various patterns for application-centric data processing on Google Cloud. A key focus is demonstrating how to programmatically manage services like **Dataproc and BigQuery using their respective APIs (both REST APIs and client libraries)**. The examples are intended to expand with technologies like Apache Spark, Google Cloud Dataflow, and other scalable data processing frameworks.

## Available Demos

### 1. Application-Integrated BigQuery (`app-with-bigquery`)

This directory contains demonstrations of applications that directly interact with Google BigQuery for data insertion and retrieval.

- **Flask Web App:** A simple web application with a form to submit product data, which is then inserted into a BigQuery table.
- **Console App:** A command-line tool to insert, delete, and list products in a BigQuery table.

For detailed setup and usage instructions, please refer to the README in the `app-with-bigquery` directory.

### 2. Dataproc Batch Job Submission (`app-with-dataproc`)

This directory demonstrates how to submit and monitor a serverless PySpark batch job on Dataproc using its REST API.

- **REST API Script:** A Python script that authenticates with Google Cloud, constructs a request, and calls the Dataproc API to run a PySpark job.

## Prerequisites

Before you begin, ensure you have the following installed and configured:

- **Git:** To clone the repository.
- **Google Cloud SDK:** To interact with your GCP account (`gcloud` command-line tool).
- A **Google Cloud Project** with billing enabled.

## Getting Started

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/asepulvedar/gcp-bigdata-processing-for-apps.git
    cd gcp-bigdata-processing-for-apps
    ```

2.  **Navigate to a demo directory:**
    Each project within this repository is self-contained and includes its own detailed `README.md` file with specific setup instructions. For example, to run the BigQuery application demos:
    ```sh
    cd app-with-bigquery/
    ```
    Then, follow the instructions in that directory's `README.md`.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any bugs, improvements, or new feature ideas.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.
