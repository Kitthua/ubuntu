@echo off
REM AI-Enhanced Ubuntu Server Management System
REM Startup script for Windows

echo.
echo ============================================================
echo  AI-ENHANCED UBUNTU SERVER MANAGEMENT SYSTEM
echo  Starting System...
echo ============================================================
echo.

cd /d "%~dp0"

REM Check if venv exists
if not exist "venv" (
    echo [1/3] Creating Python virtual environment...
    py -m venv venv
    if errorlevel 1 (
        echo ERROR: Could not create virtual environment
        exit /b 1
    )
    echo ✓ Virtual environment created
    echo.
)

REM Activate venv
echo [2/3] Activating environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Could not activate environment
    exit /b 1
)
echo ✓ Environment activated
echo.

REM Install dependencies
echo [3/3] Installing dependencies...
pip install -q flask numpy 2>nul
echo ✓ Dependencies installed
echo.

REM Run the system
echo ============================================================
echo System Starting...
echo ============================================================
echo.

python run.py

pause
