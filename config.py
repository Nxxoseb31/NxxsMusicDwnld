import json
from pathlib import Path

CONFIG_PATH = Path.home() / ".mediadown" / "config.json"

_DEFAULTS = {
    "OUTPUT_DIR": str(Path.home() / "Music" / "MediaDown"),
    "CONCURRENT_DOWNLOADS": 5,
    "RATE_LIMIT_DELAY": 3,
    "MAX_RETRIES": 3,
}

def load():
    if CONFIG_PATH.exists():
        try:
            with open(CONFIG_PATH, encoding="utf-8") as f:
                return {**_DEFAULTS, **json.load(f)}
        except:
            pass
    return dict(_DEFAULTS)

_cfg = load()

def get(key):
    return _cfg.get(key)

def reload():
    global _cfg
    _cfg = load()