# Workflow Guide

This guide explains how to create, export, and use workflows with the ComfyUI Explorer Extension.

## Table of Contents

- [Understanding Workflows](#understanding-workflows)
- [Exporting Workflows from ComfyUI](#exporting-workflows-from-comfyui)
- [Workflow Requirements](#workflow-requirements)
- [How the Extension Modifies Workflows](#how-the-extension-modifies-workflows)
- [Example Workflows](#example-workflows)
- [Troubleshooting](#troubleshooting)

## Understanding Workflows

ComfyUI workflows are node-based processing pipelines saved in JSON format. The Explorer Extension uses the **API format** of these workflows, which contains all the necessary information to execute the workflow programmatically.

### Two Workflow Formats

ComfyUI has two save formats:

1. **UI Format** (`.json`): Contains node positions, UI state, and visual layout
2. **API Format** (`.json`): Contains only the execution graph and parameters

**The Explorer Extension requires API format workflows.**

## Exporting Workflows from ComfyUI

### Step 1: Create Your Workflow

1. Open ComfyUI in your browser (usually `http://127.0.0.1:8188`)
2. Build your workflow using nodes:
   - Add a **LoadImage** node (this will be automatically updated with your selected image)
   - Add processing nodes (samplers, upscalers, etc.)
   - Add a **SaveImage** node to save the output
   - Configure all parameters as desired

### Step 2: Export in API Format

1. Click the **gear icon** (⚙️) or menu button
2. Select **"Save (API Format)"**
3. Save the file with a descriptive name (e.g., `upscale_2x.json`)

**Important**: Do NOT use "Save" or "Save As" - these save in UI format, which won't work!

### Step 3: Add to Extension

1. Copy the exported JSON file to the `workflows` directory
2. The filename (without `.json`) becomes the workflow name in the menu
3. Use underscores or hyphens for spaces: `my_workflow.json` → "My Workflow"

## Workflow Requirements

For the extension to work properly, your workflow must have:

### Required Nodes

- **LoadImage**: At least one LoadImage node
  - The extension will automatically update this with your selected image
  - The placeholder image name doesn't matter

### Optional but Recommended Nodes

- **Sampler nodes** (KSampler, KSamplerAdvanced, etc.):
  - The extension automatically generates random seeds for these
  - Your seed values will be overwritten each time

- **SaveImage**: To save the processed result
  - Configure the filename prefix as desired
  - Results appear in ComfyUI's output directory

### Supported Sampler Types

The extension automatically randomizes seeds for these node types:
- `KSampler`
- `KSamplerAdvanced`
- `SamplerCustom`
- Any node with a `seed` input parameter

## How the Extension Modifies Workflows

When you send an image, the extension automatically modifies the workflow JSON:

### 1. Image Injection

```json
// Before (your exported workflow)
"10": {
  "inputs": {
    "image": "placeholder.png",
    "upload": "image"
  },
  "class_type": "LoadImage"
}

// After (modified by extension)
"10": {
  "inputs": {
    "image": "your_selected_image.jpg",  // <- Updated
    "upload": "image"
  },
  "class_type": "LoadImage"
}
```

### 2. Seed Randomization

```json
// Before (your exported workflow)
"3": {
  "inputs": {
    "seed": 0,  // or any value
    "steps": 20,
    // ... other parameters
  },
  "class_type": "KSampler"
}

// After (modified by extension)
"3": {
  "inputs": {
    "seed": 1847562934,  // <- Random value (0 to 2^32-1)
    "steps": 20,
    // ... other parameters unchanged
  },
  "class_type": "KSampler"
}
```

All sampler nodes in the workflow get the **same random seed** for consistency.

## Example Workflows

### Example 1: Image to Image Enhancement

This workflow enhances an image using Stable Diffusion:

```json
{
  "3": {
    "inputs": {
      "seed": 0,
      "steps": 20,
      "cfg": 7.0,
      "sampler_name": "euler",
      "scheduler": "normal",
      "denoise": 0.3,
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
  "6": {
    "inputs": {
      "text": "high quality, detailed, sharp",
      "clip": ["4", 1]
    },
    "class_type": "CLIPTextEncode"
  },
  "7": {
    "inputs": {
      "text": "blurry, low quality, artifacts",
      "clip": ["4", 1]
    },
    "class_type": "CLIPTextEncode"
  },
  "8": {
    "inputs": {
      "samples": ["3", 0],
      "vae": ["4", 2]
    },
    "class_type": "VAEDecode"
  },
  "9": {
    "inputs": {
      "filename_prefix": "enhanced_",
      "images": ["8", 0]
    },
    "class_type": "SaveImage"
  },
  "10": {
    "inputs": {
      "image": "input.png",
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

Save this as `workflows/enhance_image.json`

### Example 2: Simple Upscale

A basic workflow that upscales an image:

```json
{
  "1": {
    "inputs": {
      "image": "input.png",
      "upload": "image"
    },
    "class_type": "LoadImage"
  },
  "2": {
    "inputs": {
      "upscale_method": "nearest-exact",
      "width": 2048,
      "height": 2048,
      "crop": "disabled",
      "image": ["1", 0]
    },
    "class_type": "ImageScale"
  },
  "3": {
    "inputs": {
      "filename_prefix": "upscaled_",
      "images": ["2", 0]
    },
    "class_type": "SaveImage"
  }
}
```

Save this as `workflows/simple_upscale.json`

### Example 3: Background Removal

Workflow using a background removal model:

```json
{
  "1": {
    "inputs": {
      "image": "input.png",
      "upload": "image"
    },
    "class_type": "LoadImage"
  },
  "2": {
    "inputs": {
      "model_name": "RMBG-1.4"
    },
    "class_type": "RemoveBackgroundModelLoader"
  },
  "3": {
    "inputs": {
      "image": ["1", 0],
      "model": ["2", 0]
    },
    "class_type": "RemoveBackground"
  },
  "4": {
    "inputs": {
      "filename_prefix": "no_bg_",
      "images": ["3", 0]
    },
    "class_type": "SaveImage"
  }
}
```

Save this as `workflows/remove_background.json`

Note: Requires ComfyUI background removal nodes to be installed.

## Troubleshooting

### "Failed to load workflow file"

**Cause**: Invalid JSON syntax or wrong format

**Solution**:
1. Verify you exported in API format (not UI format)
2. Validate JSON syntax using a tool like [JSONLint](https://jsonlint.com/)
3. Re-export the workflow from ComfyUI

### "Failed to send image to ComfyUI"

**Cause**: Workflow references missing models or nodes

**Solution**:
1. Check ComfyUI console for specific errors
2. Verify all models referenced in the workflow exist:
   - Checkpoints (`.safetensors`, `.ckpt`)
   - LoRAs
   - VAEs
3. Ensure all custom nodes are installed

### Image Doesn't Appear in Workflow

**Cause**: No LoadImage node or incorrect node structure

**Solution**:
1. Verify your workflow has a LoadImage node
2. The LoadImage node should have this structure:
   ```json
   {
     "inputs": {
       "image": "any_filename.png",
       "upload": "image"
     },
     "class_type": "LoadImage"
   }
   ```

### Results Are Always the Same

**Cause**: Workflow doesn't have sampler nodes with seed parameters

**Solution**:
- If your workflow is deterministic (no randomness), this is expected
- For variation, add a sampler node or other randomization
- The extension only randomizes seed parameters in sampler nodes

### Workflow Works in ComfyUI but Not with Extension

**Possible causes**:

1. **Wrong export format**: Re-export using "Save (API Format)"
2. **Hardcoded image references**: Make sure LoadImage uses a variable, not hardcoded path
3. **Interactive nodes**: Some nodes requiring user input won't work via API

## Advanced Tips

### Multiple LoadImage Nodes

If your workflow has multiple LoadImage nodes, the extension will update ALL of them with the same image. If you need different images, you'll need to modify the workflow or use a single LoadImage node with image processing nodes to create variations.

### Preserving Some Seeds

If you want some samplers to use fixed seeds and others to be random:
- Use different node types
- Or modify the extension's `comfy_api.py` to skip certain nodes

### Dynamic Parameters

To make workflows more flexible, consider:
- Using different workflows for different purposes
- Creating parameter presets as separate workflow files
- Organizing workflows in subdirectories (requires config change)

### Batch Processing

To process multiple images:
1. Select first image → Right-click → Send to ComfyUI
2. Wait for completion or queue next image
3. Each image gets a unique random seed automatically

## Best Practices

1. **Name workflows clearly**: Use descriptive names like `photo_enhance_subtle.json`
2. **Test in ComfyUI first**: Always test workflows manually before using with extension
3. **Document parameters**: Add comments in a separate text file for complex workflows
4. **Keep it simple**: Simpler workflows are more reliable and faster
5. **Use appropriate denoise**: For img2img, denoise 0.3-0.5 usually works well
6. **Save output**: Always include a SaveImage node so you can find results

## Need Help?

- Review the main [README.md](README.md)
- Check ComfyUI documentation
- Test workflows manually in ComfyUI first
- Validate JSON syntax
- Check ComfyUI console for errors
