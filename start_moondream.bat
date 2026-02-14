@echo off
TITLE Moondream Station (Backend)
COLOR 0A
cd /d "%~dp0"

echo ==========================================
echo STARTING MOONDREAM STATION (BACKEND)
echo ==========================================
echo.
echo Model: Moondream 2 (Public)
echo Port:  2021
echo CWD:   %CD%
echo.
echo NOTE: Do NOT close this window. Minimize it.
echo.

IF NOT EXIST "venv\Scripts\python.exe" (
    echo ERROR: Python venv not found at %CD%\venv\Scripts\python.exe
    pause
    exit /b 1
)

IF NOT EXIST "custom_manifest.json" (
    echo ERROR: Manifest file not found at %CD%\custom_manifest.json
    pause
    exit /b 1
)

"venv\Scripts\python.exe" -m moondream_station.cli --manifest custom_manifest.json

echo.
echo Moondream Station has stopped unexpectedly.
pause
