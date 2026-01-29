from datetime import datetime, timezone
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from models.video_model import videos_collection, ensure_video_indexes


def seed_videos():
    ensure_video_indexes()
    now = datetime.now(timezone.utc)
    seed_docs = [
        {
            "title": "Ocean Calm",
            "description": "Gentle waves for deep focus.",
            "youtube_id": "aqz-KE-bpKQ",
            "thumbnail_url": "https://placehold.co/600x340?text=Ocean+Calm",
            "is_active": True,
            "created_at": now,
        },
        {
            "title": "City Lights",
            "description": "Night drive through a glowing city.",
            "youtube_id": "YE7VzlLtp-4",
            "thumbnail_url": "https://placehold.co/600x340?text=City+Lights",
            "is_active": True,
            "created_at": now,
        },
        {
            "title": "Mountain Air",
            "description": "Slow sunrise over mountain peaks.",
            "youtube_id": "kJQP7kiw5Fk",
            "thumbnail_url": "https://placehold.co/600x340?text=Mountain+Air",
            "is_active": False,
            "created_at": now,
        },
    ]

    videos_collection().delete_many(
        {"youtube_id": {"$in": ["9bZkp7q19f0", "dQw4w9WgXcQ"]}}
    )

    for doc in seed_docs:
        update_doc = dict(doc)
        update_doc.pop("created_at", None)
        videos_collection().update_one(
            {"title": doc["title"]},
            {"$set": update_doc, "$setOnInsert": {"created_at": doc["created_at"]}},
            upsert=True,
        )


if __name__ == "__main__":
    seed_videos()
