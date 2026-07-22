from pathlib import Path
import json

from core.config import SHELLS_DIR, CONFIG_FILE


def get_shells() -> list[str]:
    """
    Возвращает список всех установленных оболочек.
    """

    if not SHELLS_DIR.exists():
        return []

    return sorted(
        folder.name
        for folder in SHELLS_DIR.iterdir()
        if folder.is_dir()
    )


def shell_exists(name: str) -> bool:
    """
    Проверяет существование оболочки.
    """

    return (SHELLS_DIR / name).is_dir()


def get_shell_path(name: str) -> Path:
    """
    Возвращает путь к оболочке.
    """

    return SHELLS_DIR / name


def get_current_shell() -> str | None:
    """
    Возвращает активную оболочку.
    """

    if not CONFIG_FILE.exists():
        return None

    with open(CONFIG_FILE, encoding="utf-8") as f:
        return json.load(f).get("current")


def set_current_shell(name: str) -> None:
    """
    Делает оболочку активной.
    """

    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(
            {"current": name},
            f,
            indent=4,
            ensure_ascii=False
        )