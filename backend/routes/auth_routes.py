from flask import Blueprint, request, jsonify, g
from services.auth_service import register_user, authenticate_user, get_user_by_id, logout_token
from middleware.auth_middleware import require_auth

bp = Blueprint("auth", __name__, url_prefix="/auth")


def _serialize_user(user):
    created_at = user.get("created_at")
    return {
        "id": str(user.get("_id")),
        "name": user.get("name"),
        "email": user.get("email"),
        "created_at": created_at.isoformat() if created_at else None,
    }


@bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    if not name or not email or not password:
        return jsonify({"error": "Missing required fields"}), 400
    token, err = register_user(name, email, password)
    if err:
        return jsonify({"error": err}), 400
    return jsonify({"token": token}), 201


@bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    password = data.get("password")
    if not email or not password:
        return jsonify({"error": "Missing required fields"}), 400
    token, err = authenticate_user(email, password)
    if err:
        return jsonify({"error": err}), 401
    return jsonify({"token": token}), 200


@bp.route("/me", methods=["GET"])
@require_auth
def me():
    user = get_user_by_id(g.user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(_serialize_user(user)), 200


@bp.route("/logout", methods=["POST"])
@require_auth
def logout():
    logout_token(g.token_jti)
    return jsonify({"message": "Logged out"}), 200
