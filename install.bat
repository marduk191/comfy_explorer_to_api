@echo off
REM ComfyUI Explorer Extension - Installation Script
REM This script installs the Windows Explorer context menu extension

setlocal enabledelayedexpansion

echo ========================================
echo ComfyUI Explorer Extension - Installer
echo ========================================
echo.

REM Check for admin privileges
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script requires administrator privileges.
    echo Please right-click and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

REM Get the current directory
set "INSTALL_DIR=%~dp0"
set "INSTALL_DIR=%INSTALL_DIR:~0,-1%"

echo Installation directory: %INSTALL_DIR%
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python 3.7 or later from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

echo Python found:
python --version
echo.

REM Get Python executable path
for /f "delims=" %%i in ('where python') do set "PYTHON_PATH=%%i" & goto :found_python
:found_python

REM Get the directory where python.exe is located
for %%i in ("%PYTHON_PATH%") do set "PYTHON_DIR=%%~dpi"
set "PYTHON_DIR=%PYTHON_DIR:~0,-1%"
set "PYTHONW_PATH=%PYTHON_DIR%\pythonw.exe"

REM Check if pythonw.exe exists
if not exist "%PYTHONW_PATH%" (
    echo WARNING: pythonw.exe not found at %PYTHONW_PATH%
    echo Using python.exe instead...
    set "PYTHONW_PATH=%PYTHON_PATH%"
)

echo Python executable: %PYTHONW_PATH%
echo.

REM Install required Python packages
echo Installing required Python packages...
python -m pip install -r "%INSTALL_DIR%\requirements.txt" --quiet
if %errorLevel% neq 0 (
    echo WARNING: Failed to install some packages. The extension may not work correctly.
    echo.
)

REM Create registry entries for context menu
echo.
echo Creating Windows Explorer context menu entries...
echo.

REM Escape backslashes for registry
set "ESCAPED_DIR=%INSTALL_DIR:\=\\%"
set "ESCAPED_PYTHONW=%PYTHONW_PATH:\=\\%"

REM Define supported image extensions
set "EXTENSIONS=.jpg .jpeg .png .gif .bmp .webp .tiff .tif"

REM Create registry file
set "REG_FILE=%TEMP%\comfyui_explorer_install.reg"

echo Windows Registry Editor Version 5.00 > "%REG_FILE%"
echo. >> "%REG_FILE%"

REM Add context menu for each extension
for %%E in (%EXTENSIONS%) do (
    echo Creating entry for %%E files...

    REM Add registry keys
    echo [HKEY_CLASSES_ROOT\SystemFileAssociations\%%E\shell\SendToComfyUI] >> "%REG_FILE%"
    echo @="Send to ComfyUI" >> "%REG_FILE%"
    echo "Icon"="%SystemRoot%\\System32\\imageres.dll,67" >> "%REG_FILE%"
    echo. >> "%REG_FILE%"

    echo [HKEY_CLASSES_ROOT\SystemFileAssociations\%%E\shell\SendToComfyUI\command] >> "%REG_FILE%"
    echo @="\"%ESCAPED_PYTHONW%\" \"%ESCAPED_DIR%\\src\\comfy_sender.py\" \"%%1\"" >> "%REG_FILE%"
    echo. >> "%REG_FILE%"
)

REM Import registry file
echo.
echo Importing registry entries...
regedit /s "%REG_FILE%"

if %errorLevel% equ 0 (
    echo.
    echo ========================================
    echo Installation completed successfully!
    echo ========================================
    echo.
    echo The "Send to ComfyUI" option is now available in the
    echo right-click context menu for image files.
    echo.
    echo Before using:
    echo 1. Add your ComfyUI workflow JSON files to: %INSTALL_DIR%\workflows
    echo 2. Configure server settings in: %INSTALL_DIR%\config.json
    echo 3. Ensure ComfyUI is running
    echo.
) else (
    echo.
    echo ERROR: Failed to import registry entries.
    echo.
)

REM Clean up
del "%REG_FILE%" >nul 2>&1

echo.
pause
