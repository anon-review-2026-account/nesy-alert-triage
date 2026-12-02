from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel

from alert_triage.schemas.mining import MiningFilterConfig, MiningSettingSpec


class GroupingConfig(BaseModel):
    """Selects the alert-grouping strategy for preprocessing."""

    mode: str = "fixed_window"
    window_size: int = 2  # seconds; only used by fixed_window modes


def load_yaml_config(path: Path) -> dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_mining_filter_config(path: Path) -> MiningFilterConfig:
    return MiningFilterConfig(**load_yaml_config(path))


def load_mining_settings(path: Path) -> list[MiningSettingSpec]:
    """Load a named mining-setting grid: a YAML file with a top-level
    `settings:` list, each entry a name plus optional contrast/tree overrides
    (see src/alert_triage/configs/screening_mining_settings.yaml)."""
    data = load_yaml_config(path)
    return [MiningSettingSpec(**entry) for entry in data["settings"]]
