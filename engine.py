import threading
import yt_dlp
from app.metadata.manager import MetadataManager
from app.metadata.providers.spotify_scraper import (
    fetch_spotify_playlist,
    fetch_spotify_track
)
from app.resolver import resolve_input, InputSource
import app.config as config

class DownloadEngine:

    def __init__(self):
        self.meta = MetadataManager()
        self.sem = threading.Semaphore(config.get("CONCURRENT_DOWNLOADS"))

    def start(self, text):
        threading.Thread(target=self._run, args=(text,), daemon=True).start()

    def _run(self, text):
        with self.sem:
            resolved = resolve_input(text)

            if resolved.source == InputSource.SPOTIFY_PLAYLIST:
                tracks = fetch_spotify_playlist(text)
                for t in tracks:
                    self._download(t.search_query())

            elif resolved.source == InputSource.SPOTIFY_TRACK:
                meta = fetch_spotify_track(text)
                if meta:
                    self._download(meta.search_query())

            else:
                meta = self.meta.resolve(text)
                self._download(meta.search_query())

    def _download(self, query):
        with yt_dlp.YoutubeDL({
            "format": "bestaudio",
            "quiet": False
        }) as ydl:
            ydl.download([query])