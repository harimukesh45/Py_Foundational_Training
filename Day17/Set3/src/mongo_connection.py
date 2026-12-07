from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from src.retry import retry

def get_connection():
    client = MongoClient('mongodb://127.0.0.1:27017/', serverSelectionTimeoutMS=3000, socketTimeoutMS=5000)
    try:
        retry(lambda: client.admin.command('ping'), ConnectionFailure, 'MongoDB connection')
        return client
    except Exception:
        client.close()
        raise
