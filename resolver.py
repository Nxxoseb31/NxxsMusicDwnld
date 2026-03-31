import re
from enum import Enum
from dataclasses import dataclass

class InputSource(Enum):
    SPOTIFY_TRACK = "spotify_track"
    SPOTIFY_PLAYLIST = "spotify_playlist"
    SEARCH = "search"

@dataclass
class ResolvedInput:
    source: InputSource
    raw: str

def resolve_input(text):
    if "spotify.com/playlist" in text:
        return ResolvedInput(InputSource.SPOTIFY_PLAYLIST, text)
    if "spotify.com/track" in text:
        return ResolvedInput(InputSource.SPOTIFY_TRACK, text)
    return ResolvedInput(InputSource.SEARCH, text)