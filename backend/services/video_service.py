from bson import ObjectId
from models.video_model import videos_collection, ensure_video_indexes
from utils.tokens import create_playback_token
from utils.logger import get_logger
import os
import yt_dlp

logger = get_logger("video_service")


def get_dashboard_videos(user_id, limit=2):
    ensure_video_indexes()
    cursor = videos_collection().find({"is_active": True}).limit(limit)
    results = []
    for video in cursor:
        playback_token = create_playback_token(user_id, video.get("_id"))
        results.append(
            {
                "id": str(video.get("_id")),
                "title": video.get("title"),
                "description": video.get("description"),
                "thumbnail_url": video.get("thumbnail_url"),
                "playback_token": playback_token,
            }
        )
    return results


def get_video_by_id(video_id):
    try:
        oid = ObjectId(video_id)
    except Exception:
        return None
    return videos_collection().find_one({"_id": oid})


def _pick_best_format(formats):
    if not formats:
        return None
    valid = [
        f
        for f in formats
        if f.get("vcodec") != "none" and f.get("acodec") != "none" and f.get("url")
    ]
    if not valid:
        valid = [f for f in formats if f.get("url")]
    valid.sort(key=lambda f: f.get("tbr") or 0, reverse=True)
    return valid[0] if valid else None


def resolve_stream_info(youtube_id):
    cookies_path = os.getenv("YTDLP_COOKIES_PATH")
    cookies_from_browser = os.getenv("YTDLP_COOKIES_FROM_BROWSER")
    po_token = os.getenv("YTDLP_PO_TOKEN")
    ydl_opts = {
        "quiet": True,
        "skip_download": True,
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "noplaylist": True,
        "geo_bypass": True,
        "http_headers": {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        },
        "extractor_args": {
            "youtube": {
                "player_client": ["web", "web_embedded", "tv"],
                "formats": "missing_pot",
            }
        },
    }
    if cookies_path:
        ydl_opts["cookiefile"] = cookies_path
    if cookies_from_browser:
        parts = [p for p in cookies_from_browser.split(":") if p]
        ydl_opts["cookiesfrombrowser"] = tuple(parts[:4])
    if po_token:
        ydl_opts["extractor_args"]["youtube"]["po_token"] = po_token
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(
                f"https://www.youtube.com/watch?v={youtube_id}", download=False
            )
        except Exception:
            logger.exception("yt-dlp failed for youtube_id=%s", youtube_id)
            return None, {}
        if info.get("url"):
            return info.get("url"), info.get("http_headers") or {}
        fmt = _pick_best_format(info.get("formats"))
        if fmt:
            return fmt.get("url"), fmt.get("http_headers") or {}
    logger.error("Failed to resolve stream URL for youtube_id=%s", youtube_id)
    return None, {}
