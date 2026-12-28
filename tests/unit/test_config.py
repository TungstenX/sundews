import json
import tempfile
from pathlib import Path
from sundews.config import ConfigManager


def test_config_manager_defaults():
    cm = ConfigManager()
    assert cm.get("app_name") == "sundews"
    assert cm.get("stream_throttle_delay_seconds") is not None
    assert cm.get("non_existent_key", "fallback") == "fallback"


def test_config_manager_custom_file():
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({"custom_key": "custom_val", "stream_throttle_delay_seconds": 0.5}, f)
        temp_path = f.name

    try:
        cm = ConfigManager(temp_path)
        assert cm.get("custom_key") == "custom_val"
        assert cm.get("stream_throttle_delay_seconds") == 0.5
    finally:
        Path(temp_path).unlink(missing_ok=True)
