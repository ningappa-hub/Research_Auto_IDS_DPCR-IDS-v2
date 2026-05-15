"""Configuration loading with a PyYAML-free fallback."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from dpcr_ids.exceptions import ConfigurationError

# Define the expected configuration schema for validation
_REQUIRED_CONFIG_KEYS = {
    "experiment_name": str,
    "artifacts_dir": str,
    "seed": int,
    "splits": dict,
    "can": dict,
    "ethernet": dict,
    "fusion": dict,
    "training": dict,
    "routing": dict,
}

_REQUIRED_CAN_KEYS = {
    "dataset_root": str,
    "window_size": int,
    "stride": int,
    "feature_names": list,
    "files": list,
}

_REQUIRED_ETHERNET_KEYS = {
    "primary_dataset_root": str,
    "smoke_dataset_root": str,
    "payload_bytes": int,
    "frame_height": int,
    "frame_width": int,
    "label_csv_glob": str,
}


def _expand_env_vars(text: str) -> str:
    return os.path.expandvars(text)


def _detect_typos(config: dict[str, Any], expected_keys: dict[str, Any], key_path: str = "") -> list[str]:
    """Detect unknown keys (potential typos) in config."""
    typos = []
    for key in config.keys():
        if key not in expected_keys:
            full_key = f"{key_path}.{key}" if key_path else key
            typos.append(full_key)
    return typos


def _validate_config_schema(config: dict[str, Any]) -> None:
    """Validate config structure and detect typos."""
    # Check top-level keys
    typos = _detect_typos(config, _REQUIRED_CONFIG_KEYS)
    if typos:
        raise ConfigurationError(
            f"Unknown config keys detected (typos?): {', '.join(typos)}. "
            f"Valid keys are: {', '.join(_REQUIRED_CONFIG_KEYS.keys())}"
        )

    # Check required top-level keys
    missing = [key for key in _REQUIRED_CONFIG_KEYS if key not in config]
    if missing:
        raise ConfigurationError(f"Missing required config keys: {', '.join(missing)}")

    # Validate CAN section
    if "can" in config and isinstance(config["can"], dict):
        can_typos = _detect_typos(config["can"], _REQUIRED_CAN_KEYS, "can")
        if can_typos:
            raise ConfigurationError(
                f"Unknown keys in 'can' section: {', '.join(can_typos)}. "
                f"Valid keys are: {', '.join(_REQUIRED_CAN_KEYS.keys())}"
            )
        can_missing = [key for key in _REQUIRED_CAN_KEYS if key not in config["can"]]
        if can_missing:
            raise ConfigurationError(f"Missing required 'can' config keys: {', '.join(can_missing)}")

    # Validate Ethernet section
    if "ethernet" in config and isinstance(config["ethernet"], dict):
        eth_typos = _detect_typos(config["ethernet"], _REQUIRED_ETHERNET_KEYS, "ethernet")
        if eth_typos:
            raise ConfigurationError(
                f"Unknown keys in 'ethernet' section: {', '.join(eth_typos)}. "
                f"Valid keys are: {', '.join(_REQUIRED_ETHERNET_KEYS.keys())}"
            )
        eth_missing = [key for key in _REQUIRED_ETHERNET_KEYS if key not in config["ethernet"]]
        if eth_missing:
            raise ConfigurationError(f"Missing required 'ethernet' config keys: {', '.join(eth_missing)}")


def load_config(path: str | Path) -> dict[str, Any]:
    config_path = Path(path)
    if not config_path.exists():
        raise ConfigurationError(f"Config file does not exist: {config_path}")

    raw_text = _expand_env_vars(config_path.read_text(encoding="utf-8-sig"))
    if not raw_text.strip():
        raise ConfigurationError(f"Config file is empty: {config_path}")

    try:
        import yaml  # type: ignore
    except ModuleNotFoundError:
        try:
            data = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise ConfigurationError(
                "PyYAML is not installed and the config is not JSON-compatible YAML."
            ) from exc
    else:
        data = yaml.safe_load(raw_text)

    if not isinstance(data, dict):
        raise ConfigurationError(f"Expected a mapping at top-level config: {config_path}")
    
    # Validate schema after loading
    _validate_config_schema(data)
    
    return data


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def require_keys(config: dict[str, Any], keys: list[str]) -> None:
    missing = [key for key in keys if key not in config]
    if missing:
        raise ConfigurationError(f"Missing required config keys: {', '.join(missing)}")

