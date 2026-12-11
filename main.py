import os
import tempfile
import shutil

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
from yt_dlp import YoutubeDL

app = FastAPI()

@app.get("/")
def home():
    return {"name": "yt-dlp API", "online": True}

@app.get("/download")
def download(id: str):
    import re

    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", id):
        raise HTTPException(400, "Invalid video ID")

    folder = tempfile.mkdtemp()
    path = os.path.join(folder, "video.mp4")

    options = {
        "format": "best[ext=mp4][height<=720]",
        "outtmpl": path,
        "noplaylist": True,
        "max_filesize": 50000000,
        "socket_timeout": 30,
        "quiet": True
    }

    try:
        with YoutubeDL(options) as ydl:
            ydl.download([
                f"https://www.youtube.com/watch?v={id}"
            ])

        if not os.path.isfile(path):
            raise RuntimeError("Download unavailable")

        return FileResponse(
            path,
            media_type="video/mp4",
            filename=f"{id}.mp4",
            background=BackgroundTask(shutil.rmtree, folder)
        )

    except Exception:
        shutil.rmtree(folder, ignore_errors=True)
        raise HTTPException(502, "Video download failed")
