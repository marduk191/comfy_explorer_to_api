@echo off
REM ComfyUI Explorer Extension - Uninstallation Script
REM This script removes the Windows Explorer context menu extension

setlocal enabledelayedexpansion

echo ==========================================
echo ComfyUI Explorer Extension - Uninstaller
echo ==========================================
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

echo Removing Windows Explorer context menu entries...
echo.

REM Define supported image extensions
set "EXTENSIONS=.jpg .jpeg .png .gif .bmp .webp .tiff .tif"

REM Create registry file for deletion
set "REG_FILE=%TEMP%\comfyui_explorer_uninstall.reg"

echo Windows Registry Editor Version 5.00 > "%REG_FILE%"
echo. >> "%REG_FILE%"

REM Remove context menu for each extension
for %%E in (%EXTENSIONS%) do (
    echo Removing entry for %%E files...

    echo [-HKEY_CLASSES_ROOT\SystemFileAssociations\%%E\shell\SendToComfyUI] >> "%REG_FILE%"
    echo. >> "%REG_FILE%"
)

REM Import registry file
echo.
echo Removing registry entries...
regedit /s "%REG_FILE%"

if %errorLevel% equ 0 (
    echo.
    echo ==========================================
    echo Uninstallation completed successfully!
    echo ==========================================
    echo.
    echo The "Send to ComfyUI" context menu has been removed.
    echo.
    echo Note: This does not delete the extension files.
    echo You can manually delete the installation directory if desired.
    echo.
) else (
    echo.
    echo ERROR: Failed to remove registry entries.
    echo.
)

REM Clean up
del "%REG_FILE%" >nul 2>&1

echo.
pause
