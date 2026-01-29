from flask import Blueprint, jsonify, g
from middleware.auth_middleware import require_auth
from services.video_service import get_dashboard_videos

bp = Blueprint("dashboard", __name__)


@bp.route("/dashboard", methods=["GET"])
@require_auth
def dashboard():
    videos = get_dashboard_videos(g.user_id, limit=2)
    return jsonify({"videos": videos}), 200
from flask import Blueprint, jsonify, g
from middleware.auth_middleware import require_auth
from services.video_service import get_dashboard_videos

bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")


@bp.route("", methods=["GET"])
@require_auth
def dashboard():
    videos = get_dashboard_videos(g.user_id, limit=2)
    return jsonify({"videos": videos}), 200
