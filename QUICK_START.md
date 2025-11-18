# Quick Start Guide

Get up and running with ComfyUI Explorer Extension in 5 minutes!

## Prerequisites

- ✅ Windows 7 or later
- ✅ Python 3.7+ installed (with "Add to PATH" checked)
- ✅ ComfyUI installed and running

## Installation (5 Steps)

### 1. Download the Extension

```bash
git clone https://github.com/yourusername/comfy_explorer_to_api.git
cd comfy_explorer_to_api
```

Or download and extract the ZIP file.

### 2. Run Installer as Administrator

- Right-click `install.bat`
- Select **"Run as administrator"**
- Wait for installation to complete

### 3. Add a Workflow

1. Open ComfyUI (`http://127.0.0.1:8188`)
2. Create or load a workflow
3. Click **gear icon → "Save (API Format)"**
4. Save to the `workflows` folder in this directory

### 4. Start ComfyUI

```bash
python main.py
```

Make sure ComfyUI is running before sending images!

### 5. Test It!

1. Find any image file (JPG, PNG, etc.)
2. Right-click the image
3. Select **"Send to ComfyUI"**
4. Choose your workflow
5. Click **"Send to ComfyUI"**

Done! Check ComfyUI for the processing result.

## First-Time Setup

### Configure Server (If Needed)

Edit `config.json` if ComfyUI runs on a different address:

```json
{
  "comfyui_server": "http://127.0.0.1:8188"
}
```

### Test Connection

The extension automatically checks if ComfyUI is reachable. If you get a connection error:

1. Verify ComfyUI is running
2. Open `http://127.0.0.1:8188` in your browser
3. Check firewall settings
4. Update `config.json` with the correct URL

## Using the Extension

### Basic Workflow

```
1. Right-click image
   ↓
2. Click "Send to ComfyUI"
   ↓
3. Select workflow from list
   ↓
4. Click "Send to ComfyUI"
   ↓
5. Check ComfyUI for result
```

### Tips

- **Multiple images**: Process them one at a time by repeating steps 1-4
- **Different workflows**: Create multiple workflow files for different purposes
- **Random results**: Each send generates a new random seed automatically
- **Tracking**: Note the Prompt ID from the success dialog to track your job

## Supported Image Types

✅ JPG/JPEG
✅ PNG
✅ GIF
✅ BMP
✅ WebP
✅ TIFF/TIF

## Common Issues

### "No workflows found"

**Fix**: Add at least one workflow JSON file to the `workflows` folder.

### "Cannot connect to ComfyUI server"

**Fix**: Start ComfyUI with `python main.py` in your ComfyUI directory.

### Context menu doesn't show

**Fix**:
1. Re-run `install.bat` as administrator
2. Restart Windows Explorer (Task Manager → Windows Explorer → Restart)

### "Failed to send image"

**Fix**:
1. Verify workflow is in API format (not UI format)
2. Check that referenced models exist in ComfyUI
3. Review ComfyUI console for errors

## Next Steps

- 📖 Read [WORKFLOW_GUIDE.md](WORKFLOW_GUIDE.md) for workflow creation tips
- ⚙️ Customize `config.json` for your setup
- 🎨 Add more workflows to the `workflows` folder
- 📚 Review [README.md](README.md) for complete documentation

## Quick Reference

### File Locations

- **Workflows**: `workflows/*.json`
- **Configuration**: `config.json`
- **Main script**: `src/comfy_sender.py`

### Commands

- **Install**: `install.bat` (as admin)
- **Uninstall**: `uninstall.bat` (as admin)
- **Test workflow selector**: `python src/workflow_selector.py`

### Configuration

Edit `config.json`:

```json
{
  "comfyui_server": "http://127.0.0.1:8188",
  "workflows_directory": "workflows",
  "supported_extensions": [".jpg", ".jpeg", ".png", ...]
}
```

## Getting Help

1. Check [Troubleshooting](README.md#troubleshooting) section
2. Review [Workflow Guide](WORKFLOW_GUIDE.md)
3. Test workflow manually in ComfyUI first
4. Open an issue on GitHub

## Uninstallation

1. Right-click `uninstall.bat`
2. Select "Run as administrator"
3. Optionally delete the installation folder

---

**Need more details?** See the complete [README.md](README.md)
