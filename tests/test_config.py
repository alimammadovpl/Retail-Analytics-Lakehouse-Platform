from pathlib import Path

from utils.config import load_config, table_path


def test_load_local_config() -> None:
    config = load_config("configs/local.yaml")

    assert config["environment"] == "local"
    assert "raw_orders_csv" in config["paths"]
    assert config["tables"]["fact_orders"] == "fact_orders"


def test_table_path_builds_layered_delta_path() -> None:
    config = {
        "paths": {"warehouse": "data/warehouse"},
        "tables": {},
        "environment": "test",
    }

    assert table_path(config, "gold", "fact_orders") == str(Path("data/warehouse") / "gold" / "fact_orders")
