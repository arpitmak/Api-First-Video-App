from datetime import datetime, timezone
import bcrypt
from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from models.user_model import users_collection, ensure_user_indexes
from utils.tokens import create_access_token


def _token_blacklist_collection():
    return users_collection().database["token_blacklist"]


def _ensure_blacklist_indexes():
    _token_blacklist_collection().create_index("jti", unique=True)


def register_user(name, email, password):
    ensure_user_indexes()
    password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    doc = {
        "name": name,
        "email": email.lower().strip(),
        "password_hash": password_hash.decode("utf-8"),
        "created_at": datetime.now(timezone.utc),
    }
    try:
        result = users_collection().insert_one(doc)
    except DuplicateKeyError:
        return None, "Email already registered"
    token = create_access_token(result.inserted_id)
    return token, None


def authenticate_user(email, password):
    user = users_collection().find_one({"email": email.lower().strip()})
    if not user:
        return None, "Invalid credentials"
    stored_hash = user.get("password_hash", "").encode("utf-8")
    if not bcrypt.checkpw(password.encode("utf-8"), stored_hash):
        return None, "Invalid credentials"
    token = create_access_token(user.get("_id"))
    return token, None


def get_user_by_id(user_id):
    try:
        oid = ObjectId(user_id)
    except Exception:
        return None
    return users_collection().find_one({"_id": oid})


def logout_token(jti):
    if not jti:
        return False
    _ensure_blacklist_indexes()
    blacklist = _token_blacklist_collection()
    blacklist.update_one(
        {"jti": jti},
        {"$setOnInsert": {"jti": jti, "revoked_at": datetime.now(timezone.utc)}},
        upsert=True,
    )
    return True
