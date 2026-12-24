from pymongo import MongoClient

mongo_uri = input("Enter your MongoDB connection string: ")

client = MongoClient(mongo_uri)

db = client["ecommerce_db"]

db["orders"].aggregate([
    {"$out": "orders_benchmark"}
])

print("Benchmark collection created!")
print("Records:", db["orders_benchmark"].count_documents({}))

client.close()
