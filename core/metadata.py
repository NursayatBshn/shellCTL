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


def validate_metadata(data: dict) -> None:
    required = (
        "name",
        "author",
        "version",
        "schema",
        "type",
        "wm",
        "description"
    )

    missing = [k for k in required if k not in data]

    if missing:
        raise MetadataError(
            f"Missing metadata fields: {', '.join(missing)}"
        )

    return all(key in data for key in required)