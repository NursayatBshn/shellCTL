from pathlib import Path
import json


def load_metadata(shell_path: Path) -> dict:
    metadata = shell_path / "metadata.json"

    if not metadata.exists():
        raise FileNotFoundError(
            f"{shell_path.name}: metadata.json not found"
        )

    with open(metadata, encoding="utf-8") as f:
        return json.load(f)


def validate_metadata(data: dict) -> bool:
    required = (
        "name",
        "author",
        "version",
        "schema",
        "type",
        "wm",
        "description"
    )

    return all(key in data for key in required)