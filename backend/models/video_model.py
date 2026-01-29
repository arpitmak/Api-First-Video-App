from pymongo import ASCENDING
from db.mongo import get_collection


def videos_collection():
    return get_collection("videos")


def ensure_video_indexes():
    videos_collection().create_index([("is_active", ASCENDING)])
