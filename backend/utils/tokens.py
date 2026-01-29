import os
import jwt
import uuid
from datetime import datetime, timedelta, timezone

ACCESS_TOKEN_MINUTES = int(os.getenv("ACCESS_TOKEN_MINUTES", "60"))
PLAYBACK_TOKEN_MINUTES = int(os.getenv("PLAYBACK_TOKEN_MINUTES", "5"))
JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret")
JWT_ALG = os.getenv("JWT_ALG", "HS256")


def _utcnow():
    return datetime.now(timezone.utc)


def create_access_token(user_id):
    now = _utcnow()
    payload = {
        "sub": str(user_id),
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=ACCESS_TOKEN_MINUTES)).timestamp()),
        "jti": str(uuid.uuid4()),
        "type": "access",
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)


def create_playback_token(user_id, video_id):
    now = _utcnow()
    payload = {
        "sub": str(user_id),
        "vid": str(video_id),
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=PLAYBACK_TOKEN_MINUTES)).timestamp()),
        "type": "playback",
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)


def decode_token(token):
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])


def verify_access_token(token):
    payload = decode_token(token)
    if payload.get("type") != "access":
        raise jwt.InvalidTokenError("Invalid token type")
    return payload


def verify_playback_token(token):
    payload = decode_token(token)
    if payload.get("type") != "playback":
        raise jwt.InvalidTokenError("Invalid token type")
    return payload
