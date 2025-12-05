@echo off
REM AI-Enhanced Ubuntu Server Management System
REM Master Deployment Script for Windows

color 0A
title AI-Enhanced Ubuntu Server Management System - Deployment

echo.
echo ============================================================================
echo   AI-ENHANCED UBUNTU SERVER MANAGEMENT SYSTEM
echo   Master Deployment Script for Windows
echo ============================================================================
echo.

cd /d "%~dp0"

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    py --version >nul 2>&1
    if errorlevel 1 (
        echo ERROR: Python not found. Installing Python...
        powershell -Command "Start-Process ms-windows-store: -ArgumentList 'ms-python.python.3.13'"
        echo Please install Python from Microsoft Store and run this script again.
        pause
        exit /b 1
    )
)

echo ============================================================================
echo                         DEPLOYMENT OPTIONS
echo ============================================================================
echo.
echo 1. Quick Start (Recommended for testing)
echo    - Creates virtual environment
echo    - Installs dependencies
echo    - Starts system
echo.
echo 2. Docker Deployment (Recommended for production)
echo    - Builds Docker image
echo    - Runs with Grafana and Prometheus
echo    - Production-ready
echo.
echo 3. System Service (Advanced)
echo    - Windows Task Scheduler integration
echo    - Runs as background service
echo    - Auto-restart on failure
echo.
echo 4. PowerShell Demo (Demo only)
echo    - Shows system in action
echo    - No dependencies needed
echo    - For testing purposes only
echo.
echo ============================================================================
set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" goto quick_start
if "%choice%"=="2" goto docker
if "%choice%"=="3" goto service
if "%choice%"=="4" goto powershell_demo
echo Invalid choice
goto end

:quick_start
echo.
echo [1/3] Creating Python virtual environment...
if not exist "venv" (
    python -m venv venv
    if errorlevel 1 (
        py -m venv venv
        if errorlevel 1 (
            echo ERROR: Could not create virtual environment
            pause
            exit /b 1
        )
    )
)
echo OK - Virtual environment ready
echo.

echo [2/3] Installing dependencies...
call venv\Scripts\activate.bat
pip install -q flask numpy 2>nul
echo OK - Dependencies installed
echo.

echo [3/3] Starting AI Server Manager...
echo.
echo ============================================================================
echo System starting... Press Ctrl+C to stop
echo ============================================================================
echo.
python src/main.py
pause
goto end

:docker
echo.
echo [1/2] Building Docker image...
docker build -t ai-server-manager:1.0 .
if errorlevel 1 (
    echo ERROR: Docker build failed
    pause
    exit /b 1
)
echo OK - Docker image built
echo.

echo [2/2] Starting Docker containers...
docker-compose up -d
if errorlevel 1 (
    echo ERROR: Docker Compose failed
    pause
    exit /b 1
)
echo OK - Docker containers started
echo.
echo ============================================================================
echo Deployment Complete!
echo ============================================================================
echo.
echo API Server: http://localhost:5000
echo Grafana:    http://localhost:3000 (admin/admin)
echo Prometheus: http://localhost:9090
echo.
echo To view logs: docker-compose logs -f
echo To stop:      docker-compose down
echo.
pause
goto end

:service
echo.
echo This requires administrator privileges
echo Please run PowerShell as Administrator and execute:
echo.
echo   powershell -Command "Start-Process powershell -ArgumentList '-NoProfile -ExecutionPolicy Bypass -Command \"cd %CD%; python deploy.py\"' -Verb RunAs"
echo.
pause
goto end

:powershell_demo
echo.
echo Starting PowerShell demo (no dependencies)...
echo.
powershell.exe -ExecutionPolicy Bypass -File run_system.ps1
goto end

:end
exit /b 0
