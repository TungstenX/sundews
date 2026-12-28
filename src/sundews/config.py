import json
from pathlib import Path
from typing import Any, Dict, Optional


class ConfigManager:
    """Configuration Manager for loading and querying configuration settings."""

    def __init__(self, config_path: Optional[str] = None):
        self._config: Dict[str, Any] = {}
        self._config_path = self._resolve_config_path(config_path)
        self.load()

    def _resolve_config_path(self, custom_path: Optional[str]) -> Path:
        if custom_path:
            return Path(custom_path)

        # Default paths to check
        project_root = Path(__file__).resolve().parent.parent.parent
        possible_paths = [
            project_root / "config" / "config.json",
            Path.cwd() / "config" / "config.json",
            Path.cwd() / "config.json",
        ]

        for p in possible_paths:
            if p.exists():
                return p

        return project_root / "config" / "config.json"

    def load(self) -> bool:
        if self._config_path.exists():
            try:
                with open(self._config_path, "r", encoding="utf-8") as f:
                    self._config = json.load(f)
                return True
            except Exception as e:
                print(f"[ConfigManager] Warning: Error loading {self._config_path}: {e}")
        return False

    def get(self, key: str, default: Any = None) -> Any:
        """Return the configuration value for the given key, or default if missing."""
        return self._config.get(key, default)

    @property
    def config_path(self) -> Path:
        return self._config_path
