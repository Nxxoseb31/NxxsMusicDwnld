from dataclasses import dataclass
from enum import Enum


class MediaType(Enum):
    AUDIO = "audio"
    VIDEO = "video"


@dataclass
class FormatProfile:
    label: str
    media_type: MediaType
    ydl_format: str
    postprocessor: dict | None
    extension: str
    lossless: bool
    description: str


AUDIO_PROFILES: dict[str, FormatProfile] = {
    "FLAC (lossless)": FormatProfile(
        label="FLAC (lossless)", media_type=MediaType.AUDIO,
        ydl_format="bestaudio[ext=flac]/bestaudio[acodec=flac]/bestaudio",
        postprocessor={"key": "FFmpegExtractAudio", "preferredcodec": "flac"},
        extension="flac", lossless=True,
        description="Sin pérdida. Mayor tamaño de archivo.",
    ),
    "WAV (lossless)": FormatProfile(
        label="WAV (lossless)", media_type=MediaType.AUDIO,
        ydl_format="bestaudio",
        postprocessor={"key": "FFmpegExtractAudio", "preferredcodec": "wav"},
        extension="wav", lossless=True,
        description="Sin pérdida. Sin compresión, archivos muy grandes.",
    ),
    "MP3 320kbps": FormatProfile(
        label="MP3 320kbps", media_type=MediaType.AUDIO,
        ydl_format="bestaudio[abr>=256]/bestaudio",
        postprocessor={"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "320"},
        extension="mp3", lossless=False,
        description="Alta calidad. Compatible con todo.",
    ),
    "MP3 192kbps": FormatProfile(
        label="MP3 192kbps", media_type=MediaType.AUDIO,
        ydl_format="bestaudio",
        postprocessor={"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"},
        extension="mp3", lossless=False,
        description="Buena calidad. Archivo pequeño.",
    ),
    "AAC / M4A": FormatProfile(
        label="AAC / M4A", media_type=MediaType.AUDIO,
        ydl_format="bestaudio[ext=m4a]/bestaudio",
        postprocessor={"key": "FFmpegExtractAudio", "preferredcodec": "m4a"},
        extension="m4a", lossless=False,
        description="Formato Apple. Alta calidad a menor bitrate.",
    ),
    "OPUS": FormatProfile(
        label="OPUS", media_type=MediaType.AUDIO,
        ydl_format="bestaudio[ext=opus]/bestaudio",
        postprocessor={"key": "FFmpegExtractAudio", "preferredcodec": "opus"},
        extension="opus", lossless=False,
        description="Mejor ratio calidad/tamaño.",
    ),
}

VIDEO_PROFILES: dict[str, FormatProfile] = {
    "4K MKV (sin recodificar)": FormatProfile(
        label="4K MKV (sin recodificar)", media_type=MediaType.VIDEO,
        ydl_format=(
            "bestvideo[height>=2160][vcodec^=av01]+bestaudio/"
            "bestvideo[height>=2160][vcodec^=vp9]+bestaudio/"
            "bestvideo[height>=2160]+bestaudio/bestvideo+bestaudio"
        ),
        postprocessor=None, extension="mkv", lossless=True,
        description="Máxima calidad. Remux sin recodificar.",
    ),
    "1080p MKV (sin recodificar)": FormatProfile(
        label="1080p MKV (sin recodificar)", media_type=MediaType.VIDEO,
        ydl_format=(
            "bestvideo[height<=1080][vcodec^=av01]+bestaudio/"
            "bestvideo[height<=1080][vcodec^=vp9]+bestaudio/"
            "bestvideo[height<=1080]+bestaudio/bestvideo+bestaudio"
        ),
        postprocessor=None, extension="mkv", lossless=False,
        description="Full HD. Remux sin recodificar.",
    ),
    "1080p MP4": FormatProfile(
        label="1080p MP4", media_type=MediaType.VIDEO,
        ydl_format=(
            "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/"
            "bestvideo[height<=1080]+bestaudio/best[height<=1080]"
        ),
        postprocessor=None, extension="mp4", lossless=False,
        description="Full HD compatible con todos los dispositivos.",
    ),
    "720p MP4": FormatProfile(
        label="720p MP4", media_type=MediaType.VIDEO,
        ydl_format=(
            "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/"
            "bestvideo[height<=720]+bestaudio/best[height<=720]"
        ),
        postprocessor=None, extension="mp4", lossless=False,
        description="HD. Archivo más pequeño.",
    ),
    "Audio desde video (FLAC)": FormatProfile(
        label="Audio desde video (FLAC)", media_type=MediaType.VIDEO,
        ydl_format="bestaudio[ext=flac]/bestaudio[acodec=flac]/bestaudio",
        postprocessor={"key": "FFmpegExtractAudio", "preferredcodec": "flac"},
        extension="flac", lossless=True,
        description="Extrae solo el audio en máxima calidad.",
    ),
}

ALL_PROFILES: dict[str, FormatProfile] = {**AUDIO_PROFILES, **VIDEO_PROFILES}
DEFAULT_AUDIO = "FLAC (lossless)"
DEFAULT_VIDEO = "1080p MKV (sin recodificar)"
