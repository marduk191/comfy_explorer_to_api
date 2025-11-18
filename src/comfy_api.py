"""
ComfyUI API Client
Handles communication with ComfyUI backend API
"""

import json
import requests
import random
import base64
from pathlib import Path
from typing import Dict, Any, Optional
import io
from PIL import Image


class ComfyAPIClient:
    """Client for interacting with ComfyUI API"""

    def __init__(self, server_url: str = "http://127.0.0.1:8188"):
        """
        Initialize ComfyUI API client

        Args:
            server_url: URL of ComfyUI server (default: http://127.0.0.1:8188)
        """
        self.server_url = server_url.rstrip('/')

    def upload_image(self, image_path: str, subfolder: str = "", overwrite: bool = True) -> Optional[Dict[str, Any]]:
        """
        Upload an image to ComfyUI server

        Args:
            image_path: Path to the image file
            subfolder: Subfolder in ComfyUI input directory
            overwrite: Whether to overwrite existing file

        Returns:
            Response from server or None if failed
        """
        try:
            with open(image_path, 'rb') as f:
                files = {
                    'image': (Path(image_path).name, f, self._get_mime_type(image_path))
                }
                data = {
                    'subfolder': subfolder,
                    'overwrite': str(overwrite).lower()
                }

                response = requests.post(
                    f"{self.server_url}/upload/image",
                    files=files,
                    data=data,
                    timeout=30
                )

                if response.status_code == 200:
                    return response.json()
                else:
                    print(f"Upload failed with status {response.status_code}: {response.text}")
                    return None

        except Exception as e:
            print(f"Error uploading image: {e}")
            return None

    def queue_prompt(self, workflow: Dict[str, Any], image_path: str) -> Optional[Dict[str, Any]]:
        """
        Queue a prompt/workflow with the uploaded image

        Args:
            workflow: ComfyUI workflow JSON
            image_path: Path to the image file

        Returns:
            Response from server or None if failed
        """
        try:
            # First upload the image
            upload_result = self.upload_image(image_path)
            if not upload_result:
                return None

            uploaded_filename = upload_result.get('name')
            if not uploaded_filename:
                print("No filename in upload response")
                return None

            # Modify workflow to use uploaded image and random seed
            modified_workflow = self._prepare_workflow(workflow, uploaded_filename)

            # Queue the prompt
            prompt_data = {
                "prompt": modified_workflow,
                "client_id": self._generate_client_id()
            }

            response = requests.post(
                f"{self.server_url}/prompt",
                json=prompt_data,
                timeout=30
            )

            if response.status_code == 200:
                return response.json()
            else:
                print(f"Queue failed with status {response.status_code}: {response.text}")
                return None

        except Exception as e:
            print(f"Error queuing prompt: {e}")
            return None

    def _prepare_workflow(self, workflow: Dict[str, Any], image_filename: str) -> Dict[str, Any]:
        """
        Prepare workflow by injecting image filename and random seed

        Args:
            workflow: Original workflow JSON
            image_filename: Name of uploaded image

        Returns:
            Modified workflow
        """
        modified = json.loads(json.dumps(workflow))  # Deep copy

        # Generate random seed
        random_seed = random.randint(0, 2**32 - 1)

        # Search for nodes and update them
        for node_id, node_data in modified.items():
            if not isinstance(node_data, dict):
                continue

            class_type = node_data.get('class_type', '')
            inputs = node_data.get('inputs', {})

            # Update LoadImage nodes
            if class_type == 'LoadImage':
                inputs['image'] = image_filename

            # Update seed in KSampler and similar nodes
            elif class_type in ['KSampler', 'KSamplerAdvanced', 'SamplerCustom']:
                if 'seed' in inputs:
                    inputs['seed'] = random_seed

            # Handle other sampler types
            elif 'seed' in inputs:
                inputs['seed'] = random_seed

        return modified

    def _generate_client_id(self) -> str:
        """Generate a random client ID"""
        return f"explorer_extension_{random.randint(100000, 999999)}"

    def _get_mime_type(self, file_path: str) -> str:
        """
        Get MIME type for image file

        Args:
            file_path: Path to image file

        Returns:
            MIME type string
        """
        ext = Path(file_path).suffix.lower()
        mime_types = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.bmp': 'image/bmp',
            '.webp': 'image/webp',
            '.tiff': 'image/tiff',
            '.tif': 'image/tiff',
        }
        return mime_types.get(ext, 'application/octet-stream')

    def get_system_stats(self) -> Optional[Dict[str, Any]]:
        """
        Get system stats from ComfyUI server

        Returns:
            System stats or None if failed
        """
        try:
            response = requests.get(f"{self.server_url}/system_stats", timeout=5)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error getting system stats: {e}")
            return None

    def is_server_available(self) -> bool:
        """
        Check if ComfyUI server is available

        Returns:
            True if server is reachable, False otherwise
        """
        try:
            response = requests.get(f"{self.server_url}/system_stats", timeout=3)
            return response.status_code == 200
        except:
            return False
