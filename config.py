import json
from dataclasses import dataclass
from pathlib import Path

_CONFIG_PATH = Path(__file__).parent / "config.json"
_DEFAULT_CONNECTION_STRING = "mysql://root:root@localhost:3306/aios"


@dataclass(frozen=True)
class AppConfig:
    use_db: bool
    db_connection_string: str


def load_config() -> AppConfig:
    with open(_CONFIG_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return AppConfig(
        use_db=bool(data.get("UseDB", False)),
        db_connection_string=data.get("DbConnectionString", _DEFAULT_CONNECTION_STRING),
    )


config = load_config()
