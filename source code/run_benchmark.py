import time
import random
import csv
from pymongo import MongoClient
import psycopg2
from getpass import getpass

# Connect to MongoDB
mongo_uri = input("Enter MongoDB connection string: ")
mongo_client = MongoClient(mongo_uri)
mongo_collection = mongo_client["ecommerce_db"]["orders_benchmark"]

# Connect to CockroachDB
cockroach_password = getpass("Enter CockroachDB SQL password: ")

sql_conn = psycopg2.connect(
    host="ecommerce-cluster-37489.j77.aws-ap-southeast-1.cockroachlabs.cloud",
    port=26257,
    database="ecommerce_db",
    user="Nicholas",
    password=cockroach_password,
    sslmode="require"
)

sql_cursor = sql_conn.cursor()

# Get sample values from the same dataset
samples = list(
    mongo_collection.find(
        {},
        {"customer_id": 1, "category": 1, "_id": 0}
    ).limit(500)
)

customer_ids = list(set(x["customer_id"] for x in samples))
categories = list(set(x["category"] for x in samples))

# Create the same test operations for both databases

def make_workload(read_ratio, seed=42):
    rng = random.Random(seed)

    read_count = int(20 * read_ratio)
    write_count = 20 - read_count

    operations = []

    for i in range(read_count):
        if rng.random() < 0.5:
            operations.append(
                ("customer", rng.choice(customer_ids))
            )
        else:
            operations.append(
                ("category", rng.choice(categories))
            )

    for i in range(write_count):
        operations.append(
            ("write", rng.choice(customer_ids),
             rng.choice(categories))
        )

    rng.shuffle(operations)
    return operations



# Configure MongoDB indexes
def set_mongo_indexes(enabled):
    for name in ["customer_id_bench", "category_bench"]:
        try:
            mongo_collection.drop_index(name)
        except Exception:
            pass

    if enabled:
        mongo_collection.create_index(
            [("customer_id", 1)],
            name="customer_id_bench"
        )
        mongo_collection.create_index(
            [("category", 1)],
            name="category_bench"
        )


# Configure CockroachDB indexes
def set_sql_indexes(enabled):
    sql_cursor.execute(
        "DROP INDEX IF EXISTS orders_benchmark@idx_customer_bench"
    )
    sql_cursor.execute(
        "DROP INDEX IF EXISTS orders_benchmark@idx_category_bench"
    )

    if enabled:
        sql_cursor.execute("""
            CREATE INDEX idx_customer_bench
            ON orders_benchmark (customer_id)
        """)
        sql_cursor.execute("""
            CREATE INDEX idx_category_bench
            ON orders_benchmark (category)
        """)

    sql_conn.commit()


# Run MongoDB test
def test_mongo(strategy, workload, operations, indexes):
    

    next_id = mongo_collection.find_one(
        sort=[("order_id", -1)]
    )["order_id"] + 1

    write_count = 0
    latencies = []

    start = time.perf_counter()

    for operation in operations:
        op_start = time.perf_counter()

        if operation[0] == "customer":
            mongo_collection.find_one(
                {"customer_id": operation[1]}
            )

        elif operation[0] == "category":
            mongo_collection.find_one(
                {"category": operation[1]}
            )

        else:
            write_count += 1
            mongo_collection.insert_one({
                "order_id": next_id + write_count - 1,
                "customer_id": operation[1],
                "product_id": 9999,
                "category": operation[2],
                "quantity": 1,
                "price": 10.00,
                "order_date": "2026-12-20",
                "status": "Benchmark"
            })

        latencies.append(
            (time.perf_counter() - op_start) * 1000
        )

    elapsed = time.perf_counter() - start

    # Remove test records after measurement
    if write_count:
        mongo_collection.delete_many({
            "order_id": {
                "$gte": next_id,
                "$lt": next_id + write_count
            }
        })

    return {
        "database": "MongoDB",
        "strategy": strategy,
        "workload": workload,
        "operations": len(operations),
        "read_ops": len(operations) - write_count,
        "write_ops": write_count,
        "throughput_ops_sec": len(operations) / elapsed,
        "avg_response_ms": sum(latencies) / len(latencies),
        "total_time_sec": elapsed
    }


# Run CockroachDB test
def test_sql(strategy, workload, operations, indexes):
    

    sql_cursor.execute(
        "SELECT MAX(order_id) FROM orders_benchmark"
    )
    next_id = sql_cursor.fetchone()[0] + 1

    write_count = 0
    latencies = []

    start = time.perf_counter()

    for operation in operations:
        op_start = time.perf_counter()

        if operation[0] == "customer":
            sql_cursor.execute(
                "SELECT order_id FROM orders_benchmark "
                "WHERE customer_id = %s LIMIT 1",
                (operation[1],)
            )
            sql_cursor.fetchone()

        elif operation[0] == "category":
            sql_cursor.execute(
                "SELECT order_id FROM orders_benchmark "
                "WHERE category = %s LIMIT 1",
                (operation[1],)
            )
            sql_cursor.fetchone()

        else:
            write_count += 1
            sql_cursor.execute("""
                INSERT INTO orders_benchmark
                (order_id, customer_id, product_id, category,
                 quantity, price, order_date, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                next_id + write_count - 1,
                operation[1],
                9999,
                operation[2],
                1,
                10.00,
                "2026-12-20",
                "Benchmark"
            ))
            sql_conn.commit()

        latencies.append(
            (time.perf_counter() - op_start) * 1000
        )

   
    elapsed = time.perf_counter() - start

    # Remove test records after measurement
    if write_count:
        sql_cursor.execute("""
            DELETE FROM orders_benchmark
            WHERE order_id >= %s AND order_id < %s
        """, (next_id, next_id + write_count))
        sql_conn.commit()

    return {
        "database": "CockroachDB",
        "strategy": strategy,
        "workload": workload,
        "operations": len(operations),
        "read_ops": len(operations) - write_count,
        "write_ops": write_count,
        "throughput_ops_sec": len(operations) / elapsed,
        "avg_response_ms": sum(latencies) / len(latencies),
        "total_time_sec": elapsed
    }


# Define indexing strategies and workloads
strategies = ["Baseline", "Static", "Workload-aware"]

workloads = {
    "Read-intensive": 0.90,
    "Write-intensive": 0.10,
    "Mixed": 0.50
}

results = []

for strategy in strategies:
    for workload, read_ratio in workloads.items():
        if strategy == "Baseline":
            indexes = False
        elif strategy == "Static":
            indexes = True
        else:
            indexes = workload != "Write-intensive"
        # Configure indexes once before the 3 repetitions
        set_mongo_indexes(indexes)
        set_sql_indexes(indexes)

        for repeat in range(1, 3):
            operations = make_workload(
                read_ratio, seed=42 + repeat
            )

            print(
                "Testing:", strategy,
                "-", workload,
                "- Run", repeat
            )

            mongo_result = test_mongo(
                strategy, workload, operations, indexes
            )
            mongo_result["repeat"] = repeat
            results.append(mongo_result)

            sql_result = test_sql(
                strategy, workload, operations, indexes
            )
            sql_result["repeat"] = repeat
            results.append(sql_result)
# Save results
with open("benchmark_results.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

mongo_client.close()
sql_cursor.close()
sql_conn.close()

print("\nAll benchmark tests completed!")
print("Results saved in benchmark_results.csv")
