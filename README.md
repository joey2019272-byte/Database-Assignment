# Database Assignment: NoSQL and NewSQL Performance Comparison

## 1. Project Overview

This project compares MongoDB (NoSQL) and CockroachDB (NewSQL) using a synthetic e-commerce dataset.

The experiment evaluates the performance of both databases under different workloads and indexing strategies.

The main objective is to investigate how different indexing approaches affect database performance in read-intensive, write-intensive and mixed workloads.


## 2. Dataset Description

The experiment uses a synthetic e-commerce dataset containing 10,000 order records.

The dataset includes the following attributes:

| Attribute | Description |
|---|---|
| order_id | Unique order identifier |
| customer_id | Customer identifier |
| product_id | Product identifier |
| category | Product category |
| quantity | Number of products ordered |
| price | Price per product |
| order_date | Date of the order |
| status | Order status |

The dataset is generated using Python. Synthetic data is used to avoid exposing real customer information.

## 3. Technologies Used

- IDLE(Python)
- MongoDB
- MongoDB Compass
- CockroachDB
- PyMongo
- Psycopg2


## 4. Installation Requirements

Install the required technologies:

pip install pymongo psycopg2-binary psutil


Make sure MongoDB and CockroachDB are running and their connection settings are configured.

## 5. Execution Instructions

Step 1: Open the Project Folder

Open the downloaded project folder using Command Prompt, PowerShell or a Python IDLE.

Locate the source code folder containing the Python scripts.

Step 2: Generate the E-commerce Dataset

Run the dataset generation Python script:

run this file "coode that generated the eccomerce dataset", it is located in the "source code" folder, we run the code in google.colab

The script generates 10,000 synthetic e-commerce order records and saves them as:

ecommerce_orders_10000.csv


Step 3: Run MongoDB Experiments


Execute the Python benchmark script in the `Source_Code` folder to:

1. Connect to MongoDB.
2. Retrieve the required sample data.
3. Execute the benchmark workloads under different indexing strategies.
4. Measure database performance.
5. Record the experimental results in a CSV file.

**Note:** The e-commerce dataset was imported and the required indexes were created manually using MongoDB Compass.

Step 4: Run CockroachDB Experiments


CockroachDB was configured using SQL commands in CockroachDB SQL Shell. The Python benchmark script in the `Source_Code` folder is then executed to:

1. Connect to CockroachDB.
2. Retrieve and use the prepared e-commerce dataset.
3. Execute the benchmark workloads under different indexing strategies.
4. Measure database performance.
5. Record the experimental results in a CSV file.

**Note:** The database table and required indexes were created using SQL commands. Screenshots of the CockroachDB setup are provided in the `Figure` folder.

Step 5: Compare Experimental Results


Compare the experimental results of MongoDB and CockroachDB under different workloads and indexing strategies.

Evaluate their performance based on:
1. Throughput (operations per second).
2. Average response time (milliseconds).
3. Total execution time (seconds).

Use the generated `benchmark_results.csv` file to analyse the performance differences between the two databases.


## 6. Experimental Results

The `source code` folder which file `run_benchmark.py`  contains the experimental outputs collected from the database benchmarks.
These results are used to compare the performance of MongoDB and CockroachDB under different indexing strategies and workloads.

The `source code` folder which file `create_charts.py` contains the graphs and visualisations used to compare database performance.


## 7. Screenshots and Visualisations

Screenshots of actual Python execution, database operations, benchmark outputs and experimental results are provided in the repository.

These screenshots demonstrate the execution process and support the findings presented in the final assignment report.

## 8. Reproducibility

## Reproducibility

Both MongoDB and CockroachDB use the same synthetic e-commerce dataset and comparable experimental workloads to ensure a fair performance comparison.

The Python source code, required libraries and execution instructions are provided to allow users to repeat the experiments and generate results for further comparison.



