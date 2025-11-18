# ComfyUI Explorer Extension

A Windows File Explorer extension that allows you to right-click on images and send them directly to ComfyUI workflows with automatic seed generation.

## Features

- **Right-click integration**: Send images to ComfyUI directly from Windows File Explorer
- **Multiple workflow support**: Choose from multiple workflows via a GUI dialog
- **Automatic seed generation**: Generates a random seed for each workflow execution (since ComfyUI backend doesn't do this automatically)
- **Wide image format support**: Supports all image types that ComfyUI accepts (JPG, PNG, GIF, BMP, WebP, TIFF)
- **User-friendly GUI**: Simple workflow selection dialog
- **Configurable**: Easy configuration via JSON file

## Supported Image Formats

- `.jpg` / `.jpeg`
- `.png`
- `.gif`
- `.bmp`
- `.webp`
- `.tiff` / `.tif`

## Requirements

- Windows 7 or later
- Python 3.7 or later
- ComfyUI installed and running
- Administrator privileges (for installation only)

## Installation

1. **Install Python** (if not already installed):
   - Download from [python.org](https://www.python.org/downloads/)
   - **Important**: Check "Add Python to PATH" during installation

2. **Download or clone this repository**:
   ```bash
   git clone https://github.com/yourusername/comfy_explorer_to_api.git
   cd comfy_explorer_to_api
   ```

3. **Run the installer**:
   - Right-click on `install.bat`
   - Select "Run as administrator"
   - Follow the prompts

The installer will:
- Install required Python packages
- Add "Send to ComfyUI" to the context menu for image files
- Create the default configuration file

## Configuration

### Server Settings

Edit `config.json` to configure your ComfyUI server:

```json
{
  "comfyui_server": "http://127.0.0.1:8188",
  "workflows_directory": "workflows",
  "supported_extensions": [
    ".jpg", ".jpeg", ".png", ".gif",
    ".bmp", ".webp", ".tiff", ".tif"
  ]
}
```

- `comfyui_server`: URL of your ComfyUI server (default: `http://127.0.0.1:8188`)
- `workflows_directory`: Directory containing workflow JSON files
- `supported_extensions`: List of supported image file extensions

### Adding Workflows

1. **Export a workflow from ComfyUI**:
   - In ComfyUI, click "Save (API Format)" to save your workflow as JSON
   - This saves the workflow in the API format needed by this extension

2. **Add the workflow file**:
   - Copy the JSON file to the `workflows` directory
   - The filename (without `.json`) will be displayed as the workflow name
   - Example: `upscale_2x.json` → "Upscale 2x" in the menu

3. **Workflow Requirements**:
   - Must contain a `LoadImage` node (will be automatically updated with your image)
   - Seed values in sampler nodes will be automatically randomized
   - Supported sampler types: `KSampler`, `KSamplerAdvanced`, `SamplerCustom`

## Usage

1. **Start ComfyUI**:
   ```bash
   python main.py
   ```
   Make sure ComfyUI is running before sending images.

2. **Send an image**:
   - Right-click on any supported image file in Windows Explorer
   - Select "Send to ComfyUI" from the context menu
   - Choose a workflow from the dialog
   - Click "Send to ComfyUI"

3. **Check ComfyUI**:
   - The workflow will be queued in ComfyUI
   - Monitor progress in the ComfyUI interface
   - Results will be saved according to your workflow's SaveImage nodes

## How It Works

1. **Image Upload**: The selected image is uploaded to ComfyUI's input directory
2. **Workflow Preparation**: The workflow JSON is modified to:
   - Replace the LoadImage node's image with your uploaded file
   - Generate and inject a random seed (0 to 2^32-1) into all sampler nodes
3. **Queue Execution**: The modified workflow is sent to ComfyUI's API for processing
4. **Confirmation**: A success dialog shows the prompt ID for tracking

## Workflow Examples

### Example 1: Simple Upscale Workflow

Create a file `workflows/simple_upscale.json`:

```json
{
  "3": {
    "inputs": {
      "seed": 0,
      "steps": 20,
      "cfg": 8,
      "sampler_name": "euler",
      "scheduler": "normal",
      "denoise": 0.5,
      "model": ["4", 0],
      "positive": ["6", 0],
      "negative": ["7", 0],
      "latent_image": ["11", 0]
    },
    "class_type": "KSampler"
  },
  "4": {
    "inputs": {
      "ckpt_name": "sd_xl_base_1.0.safetensors"
    },
    "class_type": "CheckpointLoaderSimple"
  },
  "10": {
    "inputs": {
      "image": "placeholder.png",
      "upload": "image"
    },
    "class_type": "LoadImage"
  },
  "11": {
    "inputs": {
      "pixels": ["10", 0],
      "vae": ["4", 2]
    },
    "class_type": "VAEEncode"
  }
}
```

### Example 2: Creating Custom Workflows

1. Build your workflow in ComfyUI's web interface
2. Click "Save (API Format)" button
3. Save the JSON file
4. Copy to the `workflows` directory
5. The extension will automatically:
   - Find and update LoadImage nodes with your selected image
   - Generate random seeds for all sampler nodes

## Troubleshooting

### "Cannot connect to ComfyUI server"

- Verify ComfyUI is running
- Check the server URL in `config.json`
- Try accessing the URL in a web browser (you should see the ComfyUI interface)
- Check firewall settings if using a remote server

### "No workflows found"

- Ensure workflow JSON files are in the `workflows` directory
- Verify JSON files are valid (use a JSON validator)
- Check file permissions

### "Failed to send image"

- Check ComfyUI console for errors
- Verify the workflow JSON is in API format (not the UI format)
- Ensure all referenced models/checkpoints exist in ComfyUI
- Check that the workflow contains a LoadImage node

### Context menu doesn't appear

- Verify installation completed successfully
- Try restarting Windows Explorer (Task Manager → Restart "Windows Explorer")
- Re-run `install.bat` as administrator
- Check that Python is in your PATH

### Image not loading in workflow

- Ensure the workflow has a LoadImage node
- Check ComfyUI's input directory permissions
- Verify the image file is not corrupted

## Uninstallation

1. Right-click on `uninstall.bat`
2. Select "Run as administrator"
3. Follow the prompts

This removes the context menu entries but keeps the extension files. You can manually delete the installation directory if desired.

## Advanced Configuration

### Using a Remote ComfyUI Server

Edit `config.json`:

```json
{
  "comfyui_server": "http://192.168.1.100:8188"
}
```

### Custom Workflow Directory

Edit `config.json`:

```json
{
  "workflows_directory": "C:\\Users\\YourName\\ComfyUI\\my_workflows"
}
```

### Adding Custom Image Formats

Edit `config.json`:

```json
{
  "supported_extensions": [
    ".jpg", ".jpeg", ".png", ".gif",
    ".bmp", ".webp", ".tiff", ".tif",
    ".svg", ".ico"
  ]
}
```

Note: ComfyUI must also support these formats.

## Development

### Project Structure

```
comfy_explorer_to_api/
├── src/
│   ├── comfy_sender.py       # Main entry point
│   ├── comfy_api.py          # ComfyUI API client
│   ├── workflow_selector.py  # GUI for workflow selection
│   └── config.py             # Configuration management
├── workflows/
│   └── example_upscale.json  # Example workflow
├── config.json               # Configuration file
├── install.bat               # Installation script
├── uninstall.bat             # Uninstallation script
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

### API Client (`comfy_api.py`)

The `ComfyAPIClient` class handles:
- Image upload to ComfyUI server
- Workflow modification (image injection and seed generation)
- Prompt queuing
- Server availability checking

### Seed Generation

Random seeds are generated using Python's `random.randint(0, 2**32 - 1)` and automatically injected into all sampler nodes in the workflow. This ensures different results each time, which ComfyUI's backend doesn't do automatically.

## License

MIT License - feel free to modify and distribute.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Acknowledgments

- Built for [ComfyUI](https://github.com/comfyanonymous/ComfyUI)
- Uses the ComfyUI API for workflow execution

## Support

For issues and questions:
- Check the Troubleshooting section above
- Review ComfyUI documentation
- Open an issue on GitHub

## Changelog

### Version 1.0.0 (Initial Release)
- Right-click context menu integration
- Multiple workflow support
- Automatic seed generation
- Support for all ComfyUI-compatible image formats
- GUI workflow selector
- Configurable server settings
