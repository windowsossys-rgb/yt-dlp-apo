from fastapi import FastAPI
from yt_dlp import YoutubeDL

app = FastAPI()

@app.get("/")
def home():
    return {
        "name": "yt-dlp API",
        "online": True
    }
