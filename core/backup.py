from datetime import datetime
from pathlib import Path
import shutil

from core.config import BACKUPS_DIR
from core.filesystem import ensure_parent


def create_backup_dir() -> Path:
    backup_dir = BACKUPS_DIR / datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_dir.mkdir(parents=True, exist_ok=True)
    return backup_dir


def backup_path(source: Path, backup_dir: Path) -> Path:
    destination = backup_dir / source.name

    ensure_parent(destination)

    if source.is_symlink():
        destination.symlink_to(source.resolve())

    elif source.is_dir():
        shutil.copytree(source, destination)

    else:
        shutil.copy2(source, destination)

    return destination