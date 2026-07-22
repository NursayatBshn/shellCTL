from pathlib import Path
import json

BASE = Path.home() / ".local" / "share" / "shellctl"

SHELLS_DIR = BASE / "shells"
BACKUPS_DIR = BASE / "backups"
CONFIG_FILE = BASE / "config.json"


def ensure_dirs():
    BASE.mkdir(parents=True, exist_ok=True)
    SHELLS_DIR.mkdir(exist_ok=True)
    BACKUPS_DIR.mkdir(exist_ok=True)

    if not CONFIG_FILE.exists():
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(
                {"current": None},
                f,
                indent=4,
                ensure_ascii=False
            )