# Contributing to ComfyUI Explorer Extension

Thank you for your interest in contributing! This document provides guidelines and information for contributors.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:

1. **Clear title**: Briefly describe the problem
2. **Description**: Detailed explanation of the issue
3. **Steps to reproduce**: How to replicate the bug
4. **Expected behavior**: What should happen
5. **Actual behavior**: What actually happens
6. **Environment**:
   - Windows version
   - Python version
   - ComfyUI version
   - Extension version
7. **Logs/Screenshots**: Any relevant error messages or screenshots

### Suggesting Enhancements

For feature requests:

1. **Check existing issues**: Make sure it hasn't been suggested
2. **Clear use case**: Explain why this feature would be useful
3. **Proposed solution**: If you have ideas on implementation
4. **Alternatives considered**: Other approaches you've thought about

### Pull Requests

We welcome pull requests! Here's the process:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/your-feature-name`
3. **Make your changes**:
   - Follow the code style (see below)
   - Add tests if applicable
   - Update documentation
4. **Test thoroughly**:
   - Run the test_connection.py script
   - Test with multiple workflows
   - Test on a clean Windows installation if possible
5. **Commit with clear messages**: See commit guidelines below
6. **Push to your fork**: `git push origin feature/your-feature-name`
7. **Open a pull request**: Describe your changes clearly

## Development Setup

### Prerequisites

- Windows development machine
- Python 3.7 or later
- ComfyUI installed for testing
- Git

### Setting Up Development Environment

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/comfy_explorer_to_api.git
cd comfy_explorer_to_api

# Install dependencies
pip install -r requirements.txt

# Install in development mode (optional)
# This allows testing without reinstalling
```

### Project Structure

```
comfy_explorer_to_api/
├── src/                    # Source code
│   ├── comfy_sender.py    # Main entry point
│   ├── comfy_api.py       # API client
│   ├── workflow_selector.py  # GUI
│   └── config.py          # Configuration
├── workflows/             # Example workflows
├── config.json           # Default configuration
├── install.bat           # Installer
├── uninstall.bat         # Uninstaller
└── test_connection.py    # Test script
```

## Code Style

### Python

- **PEP 8**: Follow Python's style guide
- **Type hints**: Use type hints where possible
- **Docstrings**: Document all functions and classes
- **Comments**: Explain complex logic

Example:

```python
def process_image(image_path: str, workflow_id: int) -> Optional[Dict[str, Any]]:
    """
    Process an image with the specified workflow

    Args:
        image_path: Path to the image file
        workflow_id: ID of the workflow to use

    Returns:
        Result dictionary or None if failed
    """
    # Implementation
    pass
```

### Documentation

- **Markdown**: Use proper markdown formatting
- **Clear headers**: Organize content logically
- **Examples**: Provide code examples where helpful
- **Links**: Link to related documentation

## Testing

### Manual Testing Checklist

Before submitting a PR, test:

- [ ] Installation on clean Windows system
- [ ] Multiple image formats (JPG, PNG, GIF, etc.)
- [ ] Multiple workflows
- [ ] Error handling (wrong server URL, missing workflows, etc.)
- [ ] Uninstallation
- [ ] Context menu appears for all supported file types
- [ ] Seed randomization works
- [ ] Image upload works
- [ ] Workflow selection dialog works

### Test Script

Run the connection test:

```bash
python test_connection.py
```

This validates:
- Configuration loading
- Workflow discovery
- Server connectivity
- Dependencies

## Commit Guidelines

### Commit Message Format

```
<type>: <subject>

<body>

<footer>
```

### Types

- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, etc.)
- **refactor**: Code refactoring
- **test**: Adding tests
- **chore**: Maintenance tasks

### Examples

```
feat: Add support for WebP images

- Updated supported extensions list
- Added WebP MIME type
- Updated documentation

Closes #123
```

```
fix: Handle empty workflows directory

Previously crashed when workflows directory was empty.
Now shows user-friendly error message.

Fixes #456
```

## Areas for Contribution

Here are some areas where contributions would be especially welcome:

### Features

- [ ] Support for batch processing multiple images
- [ ] GUI for managing workflows
- [ ] Workflow preview/thumbnail
- [ ] Progress tracking for long-running workflows
- [ ] Support for custom nodes
- [ ] MacOS/Linux support (different implementation needed)
- [ ] Drag-and-drop interface
- [ ] Workflow parameter customization dialog

### Improvements

- [ ] Better error messages
- [ ] Logging system
- [ ] Performance optimizations
- [ ] Better workflow validation
- [ ] Automatic server discovery
- [ ] Settings GUI
- [ ] Icon for context menu

### Documentation

- [ ] Video tutorials
- [ ] More workflow examples
- [ ] Troubleshooting guide expansion
- [ ] Translation to other languages

### Testing

- [ ] Automated tests
- [ ] Integration tests
- [ ] Compatibility testing with different ComfyUI versions

## Code Review Process

1. **Automated checks**: Code must pass any automated checks
2. **Manual review**: Maintainer reviews the code
3. **Feedback**: Address any requested changes
4. **Approval**: Once approved, PR will be merged
5. **Release**: Changes included in next release

## Questions?

- **General questions**: Open a GitHub issue
- **Security issues**: Email maintainers directly (see README)
- **Discussion**: Use GitHub Discussions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be:
- Listed in the README
- Mentioned in release notes
- Credited in commit history

Thank you for contributing to ComfyUI Explorer Extension!
