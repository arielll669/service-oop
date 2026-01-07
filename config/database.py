from pymongo import MongoClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB connection configuration from environment variables
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
DATABASE_NAME = os.getenv('DATABASE_NAME', 'oop')

# Establish connection with MongoDB
client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]

# Access Customers collection
customers_collection = db["Customers"]

def get_database():
    """
    Returns the database instance
    """
    return db

def get_customers_collection():
    """
    Returns the customers collection
    """
    return customers_collection
