from pathlib import Path

from core.backup import backup_path
from core.filesystem import create_symlink, path_exists, remove_path
from core.filesystem import remove_symlink
from core.shells import get_current_shell, get_shell_path


def _find_conflicts(source_dir: Path, target_dir: Path) -> list[Path]:
    conflicts = []

    if not source_dir.exists():
        return conflicts

    for item in source_dir.iterdir():
        target = target_dir / item.name

        if path_exists(target):
            conflicts.append(target)

    return conflicts


def _backup_conflicts(conflicts: list[Path], backup_dir: Path) -> None:
    for path in conflicts:
        backup_path(path, backup_dir)


def _remove_conflicts(conflicts: list[Path]) -> None:
    for path in conflicts:
        remove_path(path)


def _create_links(source_dir: Path, target_dir: Path) -> None:
    if not source_dir.exists():
        return

    for item in source_dir.iterdir():
        create_symlink(item, target_dir / item.name)


def switch_shell(name: str) -> None:
    ...

    backup_dir = create_backup_dir()

    config_conflicts = _find_conflicts(
        shell_path / "config",
        Path.home() / ".config",
    )

    local_conflicts = _find_conflicts(
        shell_path / "local",
        Path.home() / ".local" / "share",
    )

    conflicts = config_conflicts + local_conflicts

    _backup_conflicts(conflicts, backup_dir)
    _remove_conflicts(conflicts)

    _create_links(
        shell_path / "config",
        Path.home() / ".config",
    )

    _create_links(
        shell_path / "local",
        Path.home() / ".local" / "share",
    )

    set_current_shell(name)