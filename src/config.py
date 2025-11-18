"""
Configuration Management
Handles loading and saving configuration for workflows and server settings
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional


class ConfigManager:
    """Manages configuration for ComfyUI Explorer Extension"""

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize configuration manager

        Args:
            config_path: Path to config file (default: config.json in script directory)
        """
        if config_path is None:
            # Get the directory where the script is located
            script_dir = Path(__file__).parent.parent
            config_path = script_dir / "config.json"

        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """
        Load configuration from file

        Returns:
            Configuration dictionary
        """
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading config: {e}")
                return self._get_default_config()
        else:
            # Create default config if it doesn't exist
            default_config = self._get_default_config()
            self.save_config(default_config)
            return default_config

    def _get_default_config(self) -> Dict[str, Any]:
        """
        Get default configuration

        Returns:
            Default configuration dictionary
        """
        return {
            "comfyui_server": "http://127.0.0.1:8188",
            "workflows_directory": "workflows",
            "supported_extensions": [
                ".jpg", ".jpeg", ".png", ".gif",
                ".bmp", ".webp", ".tiff", ".tif"
            ],
            "workflows": []
        }

    def save_config(self, config: Optional[Dict[str, Any]] = None) -> bool:
        """
        Save configuration to file

        Args:
            config: Configuration to save (uses self.config if None)

        Returns:
            True if successful, False otherwise
        """
        if config is None:
            config = self.config

        try:
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2)
            self.config = config
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False

    def get_server_url(self) -> str:
        """Get ComfyUI server URL"""
        return self.config.get("comfyui_server", "http://127.0.0.1:8188")

    def set_server_url(self, url: str) -> bool:
        """
        Set ComfyUI server URL

        Args:
            url: Server URL

        Returns:
            True if successful, False otherwise
        """
        self.config["comfyui_server"] = url
        return self.save_config()

    def get_workflows_directory(self) -> Path:
        """
        Get workflows directory path

        Returns:
            Path to workflows directory
        """
        workflows_dir = self.config.get("workflows_directory", "workflows")
        if not Path(workflows_dir).is_absolute():
            # Make it relative to config file location
            workflows_dir = self.config_path.parent / workflows_dir
        return Path(workflows_dir)

    def get_workflows(self) -> List[Dict[str, str]]:
        """
        Get list of available workflows

        Returns:
            List of workflow dictionaries with 'name' and 'file' keys
        """
        workflows = []
        workflows_dir = self.get_workflows_directory()

        if not workflows_dir.exists():
            workflows_dir.mkdir(parents=True, exist_ok=True)
            return []

        # Scan for workflow files
        for file_path in workflows_dir.glob("*.json"):
            workflow_name = file_path.stem
            workflows.append({
                "name": workflow_name.replace('_', ' ').title(),
                "file": str(file_path)
            })

        # Sort by name
        workflows.sort(key=lambda x: x['name'])

        return workflows

    def load_workflow(self, workflow_file: str) -> Optional[Dict[str, Any]]:
        """
        Load a workflow from file

        Args:
            workflow_file: Path to workflow file

        Returns:
            Workflow dictionary or None if failed
        """
        try:
            with open(workflow_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading workflow: {e}")
            return None

    def is_supported_image(self, file_path: str) -> bool:
        """
        Check if file is a supported image type

        Args:
            file_path: Path to file

        Returns:
            True if supported, False otherwise
        """
        ext = Path(file_path).suffix.lower()
        supported = self.config.get("supported_extensions", [])
        return ext in supported

    def add_workflow(self, name: str, workflow_data: Dict[str, Any]) -> bool:
        """
        Add a new workflow

        Args:
            name: Workflow name
            workflow_data: Workflow JSON data

        Returns:
            True if successful, False otherwise
        """
        try:
            workflows_dir = self.get_workflows_directory()
            workflows_dir.mkdir(parents=True, exist_ok=True)

            # Sanitize filename
            safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
            safe_name = safe_name.replace(' ', '_')

            file_path = workflows_dir / f"{safe_name}.json"

            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(workflow_data, f, indent=2)

            return True
        except Exception as e:
            print(f"Error adding workflow: {e}")
            return False
