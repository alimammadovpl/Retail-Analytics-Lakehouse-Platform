from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def load_config(config_path: str | Path) -> dict[str, Any]:
    path = Path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file) or {}

    required_sections = {"environment", "paths", "tables"}
    missing = required_sections.difference(config)
    if missing:
        raise ValueError(f"Missing config sections: {', '.join(sorted(missing))}")

    return config


def table_path(config: dict[str, Any], layer: str, table_name: str) -> str:
    warehouse = Path(config["paths"]["warehouse"])
    return str(warehouse / layer / table_name)
