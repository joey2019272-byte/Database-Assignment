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


### Step 3: Generate the Dataset

Locate the dataset generation Python file inside the `source code` folder.

Run the script to generate the synthetic e-commerce dataset if it has not already been generated.

### Step 4: Run MongoDB Experiments

Execute the MongoDB Python scripts in the `source code` folder to:

1. Connect to MongoDB.
2. Import the e-commerce dataset.
3. Create the required indexes.
4. Execute the benchmark workloads.
5. Record the performance results.

### Step 5: Run CockroachDB Experiments

Execute the CockroachDB Python scripts in the `source code` folder to:

1. Connect to CockroachDB.
2. Create the required database tables.
3. Import the same e-commerce dataset.
4. Create the required indexes.
5. Execute the benchmark workloads.
6. Record the performance results.

### Step 6: Compare Experimental Results

Compare the performance of MongoDB and CockroachDB under different workloads and indexing strategies.

## 7. Experimental Results

The `result` folder contains the experimental outputs collected from the database benchmarks.

The `figure` folder contains the graphs and visualisations used to compare database performance.

The evaluation considers performance measurements such as:

- Throughput
- Response time
- CPU usage
- Memory usage
- Storage usage

Only metrics actually collected in the experiments are included in the final results.

## 8. Screenshots and Visualisations

Screenshots of actual Python execution, database operations, benchmark outputs and experimental results are provided in the repository.

These screenshots demonstrate the execution process and support the findings presented in the final assignment report.

## 9. Reproducibility

Both MongoDB and CockroachDB use the same synthetic e-commerce dataset and comparable experimental workloads.

The Python source code and execution instructions are provided to allow the experiments to be reproduced.

Database credentials and sensitive connection information should be configured locally and must not be uploaded to the public repository.

## 10. References

Research papers and supporting materials are available in the `Ref` folder.
