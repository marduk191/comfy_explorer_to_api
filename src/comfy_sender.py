"""
ComfyUI Image Sender
Main script for sending images from Windows Explorer to ComfyUI
"""

import sys
import os
from pathlib import Path
from tkinter import messagebox
import tkinter as tk

# Add src directory to path
script_dir = Path(__file__).parent
sys.path.insert(0, str(script_dir))

from config import ConfigManager
from comfy_api import ComfyAPIClient
from workflow_selector import select_workflow


def show_error(title: str, message: str):
    """
    Show error message dialog

    Args:
        title: Error title
        message: Error message
    """
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror(title, message)
    root.destroy()


def show_info(title: str, message: str):
    """
    Show info message dialog

    Args:
        title: Info title
        message: Info message
    """
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo(title, message)
    root.destroy()


def show_success(title: str, message: str):
    """
    Show success message dialog

    Args:
        title: Success title
        message: Success message
    """
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo(title, message)
    root.destroy()


def main():
    """Main entry point"""
    # Check if image path was provided
    if len(sys.argv) < 2:
        show_error(
            "Error",
            "No image file specified.\n\n"
            "This script should be called from Windows Explorer context menu."
        )
        sys.exit(1)

    image_path = sys.argv[1]

    # Validate image file exists
    if not os.path.exists(image_path):
        show_error(
            "Error",
            f"Image file not found:\n{image_path}"
        )
        sys.exit(1)

    # Load configuration
    try:
        config_manager = ConfigManager()
    except Exception as e:
        show_error(
            "Configuration Error",
            f"Failed to load configuration:\n{str(e)}"
        )
        sys.exit(1)

    # Check if image type is supported
    if not config_manager.is_supported_image(image_path):
        show_error(
            "Unsupported File Type",
            f"The selected file type is not supported.\n\n"
            f"File: {Path(image_path).name}\n\n"
            f"Supported types: {', '.join(config_manager.config.get('supported_extensions', []))}"
        )
        sys.exit(1)

    # Get available workflows
    workflows = config_manager.get_workflows()

    if not workflows:
        show_error(
            "No Workflows Found",
            f"No workflow files found in:\n{config_manager.get_workflows_directory()}\n\n"
            "Please add workflow JSON files to the workflows directory."
        )
        sys.exit(1)

    # Show workflow selection dialog
    selected_workflow = select_workflow(workflows, image_path)

    if not selected_workflow:
        # User cancelled
        sys.exit(0)

    # Load workflow data
    workflow_data = config_manager.load_workflow(selected_workflow['file'])

    if not workflow_data:
        show_error(
            "Workflow Error",
            f"Failed to load workflow file:\n{selected_workflow['file']}"
        )
        sys.exit(1)

    # Initialize ComfyUI API client
    server_url = config_manager.get_server_url()
    api_client = ComfyAPIClient(server_url)

    # Check if server is available
    if not api_client.is_server_available():
        show_error(
            "Connection Error",
            f"Cannot connect to ComfyUI server at:\n{server_url}\n\n"
            "Please ensure ComfyUI is running and the server URL is correct in config.json"
        )
        sys.exit(1)

    # Send image to ComfyUI
    try:
        result = api_client.queue_prompt(workflow_data, image_path)

        if result:
            prompt_id = result.get('prompt_id', 'unknown')
            show_success(
                "Success",
                f"Image sent to ComfyUI successfully!\n\n"
                f"Workflow: {selected_workflow['name']}\n"
                f"Image: {Path(image_path).name}\n"
                f"Prompt ID: {prompt_id}\n\n"
                f"Check ComfyUI for processing status."
            )
            sys.exit(0)
        else:
            show_error(
                "Send Failed",
                f"Failed to send image to ComfyUI.\n\n"
                f"Workflow: {selected_workflow['name']}\n"
                f"Server: {server_url}\n\n"
                "Check the console for more details."
            )
            sys.exit(1)

    except Exception as e:
        show_error(
            "Error",
            f"An error occurred while sending the image:\n\n{str(e)}"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
