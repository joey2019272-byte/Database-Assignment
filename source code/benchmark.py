from pymongo import MongoClient
from getpass import getpass

mongo_uri = getpass("Paste your MongoDB connection string: ")

client = MongoClient(mongo_uri)

db = client["ecommerce_db"]
collection = db["orders"]

print("MongoDB connection successful!")
print("Number of records:", collection.count_documents({}))

client.close()
