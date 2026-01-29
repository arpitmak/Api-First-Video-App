from functools import wraps
from flask import request, jsonify, g
import jwt
from utils.tokens import verify_access_token
from db.mongo import get_collection


def _is_blacklisted(jti):
    if not jti:
        return False
    blacklist = get_collection("token_blacklist")
    return blacklist.find_one({"jti": jti}) is not None


def require_auth(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid Authorization header"}), 401
        token = auth_header.split(" ", 1)[1].strip()
        try:
            payload = verify_access_token(token)
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Invalid token"}), 401

        if _is_blacklisted(payload.get("jti")):
            return jsonify({"error": "Token revoked"}), 401

        g.user_id = payload.get("sub")
        g.token_jti = payload.get("jti")
        return fn(*args, **kwargs)

    return wrapper
