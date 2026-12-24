import psycopg2
from getpass import getpass

password = getpass("Enter your CockroachDB SQL password: ")

conn = psycopg2.connect(
    host="ecommerce-cluster-37489.j77.aws-ap-southeast-1.cockroachlabs.cloud",
    port=26257,
    database="ecommerce_db",
    user="Nicholas",
    password=password,
    sslmode="require"
)

cur = conn.cursor()

cur.execute("""
DROP TABLE IF EXISTS orders_benchmark;

CREATE TABLE orders_benchmark (
    order_id INT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    category STRING,
    quantity INT,
    price DECIMAL(10,2),
    order_date DATE,
    status STRING
);

INSERT INTO orders_benchmark
SELECT * FROM orders;
""")

conn.commit()

cur.execute("SELECT COUNT(*) FROM orders_benchmark")
print("Benchmark table created!")
print("Records:", cur.fetchone()[0])

cur.close()
conn.close()
