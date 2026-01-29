# API-First Video App

Backend (Flask + MongoDB) with a thin React Native client. The backend owns
all business logic, security, and YouTube stream resolution. The mobile app
only calls APIs, stores JWTs securely, and renders UI.

## Tech Stack

Backend:
- Flask
- MongoDB (pymongo)
- JWT auth
- bcrypt
- yt-dlp

Mobile:
- React Native (Expo)
- Axios
- Secure storage for JWT

## Project Structure

Backend:
- `backend/routes/` HTTP endpoints only
- `backend/services/` business logic
- `backend/middleware/` JWT auth guard
- `backend/utils/` tokens, logging
- `backend/models/` Mongo helpers
- `backend/seeds/` seed scripts

Mobile:
- `mobile/src/api/` API helpers
- `mobile/src/screens/` app screens
- `mobile/src/storage/` secure token storage
- `mobile/src/navigation/` navigation

## Backend Setup

1) Install dependencies:
```
python -m pip install -r backend/requirements.txt
```

2) Start MongoDB (local default):
- `mongodb://localhost:27017`
- DB name: `video_app`

3) Seed videos:
```
python backend/seeds/seed_videos.py
```

4) Start backend:
```
python backend/app.py
```

Health check:
```
http://localhost:5000/health
```

## Mobile Setup

1) Install deps:
```
cd mobile
npm install
```

2) Set API base URL:
Edit `mobile/src/config/env.js`:
```
export const API_BASE_URL = "http://<YOUR_PC_IP>:5000";
```

3) Start Expo:
```
npx expo start
```

Scan QR with Expo Go on your phone (same network) or use `--tunnel` for
different networks.

## API Endpoints

Auth:
- `POST /auth/signup`
- `POST /auth/login`
- `GET /auth/me`
- `POST /auth/logout`

Dashboard:
- `GET /dashboard` (JWT required, returns 2 active videos + playback tokens)

Playback:
- `GET /video/<id>/stream?token=...` (JWT + playback token required)

## Notes on YouTube Playback

The backend proxies the stream and never exposes YouTube URLs to the client.
Some videos may require cookies or may be unavailable by region.

Optional env vars:
- `YTDLP_COOKIES_PATH` path to a cookies.txt file
- `YTDLP_COOKIES_FROM_BROWSER` e.g. `chrome` or `edge`
- `YTDLP_PO_TOKEN` optional PO token if required

Example (PowerShell):
```
$env:YTDLP_COOKIES_PATH="C:\Users\Arpit\cookies.txt"
python backend/app.py
```

## Environment Variables

Backend defaults (optional):
- `MONGO_URI` (default `mongodb://localhost:27017`)
- `MONGO_DB_NAME` (default `video_app`)
- `JWT_SECRET` (default `dev-secret`)
- `ACCESS_TOKEN_MINUTES` (default `60`)
- `PLAYBACK_TOKEN_MINUTES` (default `5`)

## Security Notes

- JWT required for all protected endpoints.
- Logout uses token blacklist.
- Playback tokens are short-lived and tied to user + video.
