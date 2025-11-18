"""
Test script to verify ComfyUI connection and configuration
Run this to diagnose issues with your setup
"""

import sys
import os
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

try:
    from config import ConfigManager
    from comfy_api import ComfyAPIClient
    print("✓ Successfully imported extension modules")
except ImportError as e:
    print(f"✗ Failed to import modules: {e}")
    print("\nTry running: pip install -r requirements.txt")
    sys.exit(1)


def print_section(title):
    """Print a section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")


def test_config():
    """Test configuration loading"""
    print_section("Configuration Test")

    try:
        config = ConfigManager()
        print(f"✓ Configuration loaded successfully")
        print(f"  Server URL: {config.get_server_url()}")
        print(f"  Workflows directory: {config.get_workflows_directory()}")
        print(f"  Supported extensions: {', '.join(config.config.get('supported_extensions', []))}")
        return config
    except Exception as e:
        print(f"✗ Failed to load configuration: {e}")
        return None


def test_workflows(config):
    """Test workflow loading"""
    print_section("Workflows Test")

    workflows = config.get_workflows()

    if not workflows:
        print("⚠ No workflows found")
        print(f"  Add workflow JSON files to: {config.get_workflows_directory()}")
        print("  See WORKFLOW_GUIDE.md for instructions")
        return False
    else:
        print(f"✓ Found {len(workflows)} workflow(s):")
        for wf in workflows:
            print(f"  - {wf['name']}")
            # Try to load it
            data = config.load_workflow(wf['file'])
            if data:
                print(f"    ✓ Valid JSON")
            else:
                print(f"    ✗ Failed to load")
        return True


def test_server_connection(config):
    """Test connection to ComfyUI server"""
    print_section("Server Connection Test")

    server_url = config.get_server_url()
    print(f"Testing connection to: {server_url}")

    client = ComfyAPIClient(server_url)

    if client.is_server_available():
        print(f"✓ ComfyUI server is reachable")

        # Try to get system stats
        stats = client.get_system_stats()
        if stats:
            print(f"  Server is responding correctly")
            if 'system' in stats:
                system = stats['system']
                print(f"  OS: {system.get('os', 'unknown')}")
                print(f"  Python version: {system.get('python_version', 'unknown')}")
        return True
    else:
        print(f"✗ Cannot connect to ComfyUI server")
        print(f"\nTroubleshooting:")
        print(f"  1. Make sure ComfyUI is running")
        print(f"  2. Try opening {server_url} in your browser")
        print(f"  3. Check if the URL in config.json is correct")
        print(f"  4. Check firewall settings")
        return False


def test_dependencies():
    """Test Python dependencies"""
    print_section("Dependencies Test")

    dependencies = {
        'requests': 'requests',
        'PIL': 'Pillow',
        'tkinter': 'tkinter (built-in)'
    }

    all_ok = True

    for module_name, package_name in dependencies.items():
        try:
            __import__(module_name)
            print(f"✓ {package_name} is installed")
        except ImportError:
            print(f"✗ {package_name} is missing")
            if package_name != 'tkinter (built-in)':
                print(f"  Install with: pip install {package_name}")
            all_ok = False

    return all_ok


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("  ComfyUI Explorer Extension - Connection Test")
    print("="*60)

    # Test dependencies
    deps_ok = test_dependencies()

    if not deps_ok:
        print("\n⚠ Please install missing dependencies before continuing")
        print("Run: pip install -r requirements.txt")
        return

    # Test configuration
    config = test_config()
    if not config:
        print("\n✗ Configuration test failed")
        return

    # Test workflows
    workflows_ok = test_workflows(config)

    # Test server connection
    server_ok = test_server_connection(config)

    # Final summary
    print_section("Summary")

    if deps_ok and config and workflows_ok and server_ok:
        print("✓ All tests passed!")
        print("\nYour extension is ready to use.")
        print("Right-click on an image file and select 'Send to ComfyUI'")
    else:
        print("⚠ Some tests failed")
        print("\nPlease fix the issues above before using the extension.")

        if not workflows_ok:
            print("\n⚠ No workflows found - you need at least one workflow to use the extension")

        if not server_ok:
            print("\n⚠ Cannot connect to ComfyUI - make sure it's running")

    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
