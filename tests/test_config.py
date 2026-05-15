from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from dpcr_ids.config import deep_merge
from dpcr_ids.config import load_config
from dpcr_ids.exceptions import ConfigurationError


class ConfigTests(unittest.TestCase):
    def test_load_json_compatible_yaml(self) -> None:
        config = load_config(Path("configs/research_pipeline.yaml"))
        self.assertEqual(config["experiment_name"], "dpcr_ids_research_v1")
        self.assertEqual(config["splits"]["train"], 0.7)

    def test_deep_merge(self) -> None:
        merged = deep_merge({"a": {"b": 1, "c": 2}}, {"a": {"c": 3}, "d": 4})
        self.assertEqual(merged, {"a": {"b": 1, "c": 3}, "d": 4})

    def test_config_detects_typo_keys(self) -> None:
        """Test that config validation detects typo keys in top-level config."""
        invalid_config = {
            "experiment_name": "test",
            "artifacts_dir": "artifacts",
            "seed": 42,
            "splits": {"train": 0.7, "val": 0.15, "test": 0.15},
            "can": {},
            "ethernet": {},
            "fusion": {},
            "training": {},
            "routing": {},
            "invalid_typo_key": "should_fail",  # This is a typo
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.json"
            config_path.write_text(json.dumps(invalid_config))
            with self.assertRaises(ConfigurationError) as ctx:
                load_config(config_path)
            self.assertIn("unknown", str(ctx.exception).lower())
            self.assertIn("invalid_typo_key", str(ctx.exception))

    def test_config_detects_typo_in_can_section(self) -> None:
        """Test that config validation detects typos in 'can' section."""
        invalid_config = {
            "experiment_name": "test",
            "artifacts_dir": "artifacts",
            "seed": 42,
            "splits": {"train": 0.7, "val": 0.15, "test": 0.15},
            "can": {
                "dataset_root": "datasets/test",
                "window_size": 100,
                "stride": 50,
                "feature_names": ["f1"],
                "files": ["test.csv"],
                "typo_window_size": 100,  # Typo
            },
            "ethernet": {},
            "fusion": {},
            "training": {},
            "routing": {},
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.json"
            config_path.write_text(json.dumps(invalid_config))
            with self.assertRaises(ConfigurationError) as ctx:
                load_config(config_path)
            self.assertIn("unknown", str(ctx.exception).lower())
            self.assertIn("typo_window_size", str(ctx.exception))

    def test_config_detects_missing_can_keys(self) -> None:
        """Test that config validation detects missing required keys in 'can'."""
        invalid_config = {
            "experiment_name": "test",
            "artifacts_dir": "artifacts",
            "seed": 42,
            "splits": {"train": 0.7, "val": 0.15, "test": 0.15},
            "can": {
                "dataset_root": "datasets/test",
                # Missing window_size, stride, feature_names, files
            },
            "ethernet": {},
            "fusion": {},
            "training": {},
            "routing": {},
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.json"
            config_path.write_text(json.dumps(invalid_config))
            with self.assertRaises(ConfigurationError) as ctx:
                load_config(config_path)
            self.assertIn("missing", str(ctx.exception).lower())

    def test_config_requires_all_top_level_keys(self) -> None:
        """Test that config validation requires all top-level keys."""
        invalid_config = {
            "experiment_name": "test",
            "artifacts_dir": "artifacts",
            # Missing seed, splits, can, ethernet, fusion, training, routing
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.json"
            config_path.write_text(json.dumps(invalid_config))
            with self.assertRaises(ConfigurationError) as ctx:
                load_config(config_path)
            self.assertIn("missing", str(ctx.exception).lower())


if __name__ == "__main__":
    unittest.main()
