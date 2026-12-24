import psycopg2
from getpass import getpass

password = getpass("Enter your CockroachDB SQL password: ")

conn = psycopg2.connect(
    host="ecommerce-cluster-37489.j77.aws-ap-southeast-1.cockroachlabs.cloud",
    port=26257,
    database="ecommerce_db",
    user="Nicholas",
    password=password,
    sslmode="require",
)

cur = conn.cursor()
cur.execute("SELECT COUNT(*) FROM orders")
result = cur.fetchone()

print("CockroachDB connection successful!")
print("Number of records:", result[0])

cur.close()
conn.close()
