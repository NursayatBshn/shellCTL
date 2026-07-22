from pathlib import Path
import shutil


def ensure_parent(path: Path) -> None:
    """Создает родительские директории для path."""
    path.parent.mkdir(parents=True, exist_ok=True)


def path_exists(path: Path) -> bool:
    """Возвращает True, если существует файл, папка или символическая ссылка."""
    return path.exists() or path.is_symlink()


def remove_path(path: Path) -> None:
    """Удаляет файл, директорию или символическую ссылку."""

    if not path_exists(path):
        return

    if path.is_symlink() or path.is_file():
        path.unlink()
        return

    if path.is_dir():
        shutil.rmtree(path)


def create_symlink(source: Path, destination: Path) -> None:
    """Создает символическую ссылку."""

    ensure_parent(destination)
    destination.symlink_to(source.resolve())

def remove_symlink(path: Path) -> None:
    """Удаляет символическую ссылку."""

    if path.is_symlink():
        path.unlink()