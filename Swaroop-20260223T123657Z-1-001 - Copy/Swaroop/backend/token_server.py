from fastapi import FastAPI
from livekit import api
import os
from dotenv import load_dotenv
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

print("BASE_DIR:", BASE_DIR)
print("ENV exists:", (BASE_DIR / ".env").exists())
print("KEY:", os.getenv("LIVEKIT_API_KEY"))
print("SECRET:", os.getenv("LIVEKIT_API_SECRET"))

load_dotenv(BASE_DIR / ".env")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,

    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500", "http://127.0.0.1:5500/client/web"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/token")
def get_token(identity: str = "web-user"):
    room_name = "jarvis-room"

    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")

    if not api_key or not api_secret:
        raise RuntimeError("LiveKit API credentials not loaded")

    token = (
        api.AccessToken(api_key, api_secret)
        .with_identity(identity)
        .with_grants(
            api.VideoGrants(
                room_join=True,
                room=room_name
            )
        )
    )

    return {
        "token": token.to_jwt(),
        "room": room_name
    }