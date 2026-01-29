from pymongo import MongoClient
import os

_client = None


def get_db():
    global _client
    if _client is None:
        mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
        _client = MongoClient(mongo_uri)
    db_name = os.getenv("MONGO_DB_NAME", "video_app")
    return _client[db_name]


def get_collection(name):
    return get_db()[name]
