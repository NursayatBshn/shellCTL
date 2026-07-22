from pathlib import Path
import shutil


def ensure_parent(path: Path) -> None:
    """Создает родительские директории, если они отсутствуют."""
    path.parent.mkdir(parents=True, exist_ok=True)


def create_symlink(source: Path, destination: Path) -> None:
    """Создает символическую ссылку."""
    ensure_parent(destination)
    destination.symlink_to(source)


def remove_path(path: Path) -> None:
    """Удаляет файл, директорию или символическую ссылку."""
    if not path.exists() and not path.is_symlink():
        return

    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)