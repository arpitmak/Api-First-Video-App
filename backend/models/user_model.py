from pymongo import ASCENDING
from db.mongo import get_collection


def users_collection():
    return get_collection("users")


def ensure_user_indexes():
    users_collection().create_index([("email", ASCENDING)], unique=True)
