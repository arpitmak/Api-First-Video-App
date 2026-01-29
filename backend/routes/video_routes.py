from flask import Blueprint, jsonify, request, g, Response
import jwt
import requests
from middleware.auth_middleware import require_auth
from utils.tokens import verify_playback_token
from services.video_service import get_video_by_id, resolve_stream_info

bp = Blueprint("video", __name__, url_prefix="/video")


def _stream_response(stream_url):
    upstream = requests.get(stream_url, stream=True, timeout=30)
    def generate():
        for chunk in upstream.iter_content(chunk_size=1024 * 256):
            if chunk:
                yield chunk
    headers = {
        "Content-Type": upstream.headers.get("Content-Type", "application/octet-stream"),
    }
    return Response(generate(), status=upstream.status_code, headers=headers)


@bp.route("/<video_id>/stream", methods=["GET"])
@require_auth
def stream(video_id):
    playback_token = request.args.get("token")
    if not playback_token:
        return jsonify({"error": "Missing playback token"}), 400
    try:
        payload = verify_playback_token(playback_token)
    except jwt.ExpiredSignatureError:
        return jsonify({"error": "Playback token expired"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"error": "Invalid playback token"}), 401

    if payload.get("sub") != str(g.user_id) or payload.get("vid") != str(video_id):
        return jsonify({"error": "Playback token mismatch"}), 403

    video = get_video_by_id(video_id)
    if not video or not video.get("is_active"):
        return jsonify({"error": "Video not found"}), 404

    stream_url = resolve_stream_url(video.get("youtube_id"))
    if not stream_url:
        return jsonify({"error": "Unable to resolve stream"}), 502

    return _stream_response(stream_url)
from flask import Blueprint, jsonify, request, g, Response, stream_with_context
import requests
from middleware.auth_middleware import require_auth
from services.video_service import get_video_by_id, resolve_stream_info
from utils.tokens import verify_playback_token
import jwt

bp = Blueprint("video", __name__, url_prefix="/video")


def _build_proxy_headers(upstream_headers):
    headers = {}
    for key in ["Content-Type", "Content-Length", "Content-Range", "Accept-Ranges"]:
        if key in upstream_headers:
            headers[key] = upstream_headers.get(key)
    return headers


@bp.route("/<video_id>/stream", methods=["GET"])
@require_auth
def stream_video(video_id):
    playback_token = request.args.get("token", "").strip()
    if not playback_token:
        return jsonify({"error": "Missing playback token"}), 400

    try:
        payload = verify_playback_token(playback_token)
    except jwt.ExpiredSignatureError:
        return jsonify({"error": "Playback token expired"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"error": "Invalid playback token"}), 401

    if payload.get("sub") != g.user_id or payload.get("vid") != video_id:
        return jsonify({"error": "Playback token mismatch"}), 403

    video = get_video_by_id(video_id)
    if not video or not video.get("is_active"):
        return jsonify({"error": "Video not found"}), 404

    stream_url, stream_headers = resolve_stream_info(video.get("youtube_id"))
    if not stream_url:
        return jsonify({"error": "Unable to resolve stream"}), 502

    upstream_headers = {}
    if stream_headers:
        upstream_headers.update(stream_headers)
    if request.headers.get("Range"):
        upstream_headers["Range"] = request.headers.get("Range")
    if "User-Agent" not in upstream_headers:
        upstream_headers["User-Agent"] = request.headers.get(
            "User-Agent",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        )

    upstream = requests.get(
        stream_url, headers=upstream_headers, stream=True, timeout=20
    )
    proxy_headers = _build_proxy_headers(upstream.headers)

    return Response(
        stream_with_context(upstream.iter_content(chunk_size=1024 * 64)),
        status=upstream.status_code,
        headers=proxy_headers,
    )
