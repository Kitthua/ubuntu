@echo off
REM ============================================================================
REM Transfer & Deploy to Ubuntu Helper
REM Run this on Windows to prepare and transfer the project to Ubuntu
REM ============================================================================

setlocal enabledelayedexpansion

REM Check if Ubuntu host is provided
if "%~1"=="" (
    echo.
    echo Usage: transfer-to-ubuntu.bat ^<ubuntu-host^> [optional: ssh-user]
    echo.
    echo Examples:
    echo   transfer-to-ubuntu.bat 192.168.1.100
    echo   transfer-to-ubuntu.bat ubuntu-server
    echo   transfer-to-ubuntu.bat ubuntu-vm ubuntu-user
    echo.
    echo This will:
    echo   1. Create a .tar.gz of the project
    echo   2. Transfer it to the Ubuntu host via scp
    echo   3. Extract and run deploy-to-ubuntu.sh on the Ubuntu host
    echo.
    exit /b 1
)

set UBUNTU_HOST=%~1
set UBUNTU_USER=%~2
if "!UBUNTU_USER!"=="" (
    set UBUNTU_USER=ubuntu
)

set PROJECT_NAME=ai-server-manager
set PROJECT_DIR=%~dp0
set ARCHIVE_FILE=%PROJECT_NAME%-deploy.tar.gz

echo.
echo ====================================================================
echo Transfer AI Server Manager to Ubuntu
echo ====================================================================
echo.
echo Ubuntu Host: !UBUNTU_HOST!
echo Ubuntu User: !UBUNTU_USER!
echo Project Dir: !PROJECT_DIR!
echo Archive: !ARCHIVE_FILE!
echo.

REM Create tar.gz (requires WSL, Git Bash, or tar.exe from Windows 10+)
echo Creating archive...
cd /d "%PROJECT_DIR%"

REM Try using native tar (Windows 10+)
where tar >nul 2>&1
if !errorlevel! equ 0 (
    echo Using native tar command...
    tar --exclude=.git --exclude=__pycache__ --exclude=*.pyc -czf "%ARCHIVE_FILE%" .
    if !errorlevel! neq 0 (
        echo Error: tar failed
        exit /b 1
    )
) else (
    echo.
    echo WARNING: tar command not found. Options:
    echo   1. Install Git Bash or WSL2
    echo   2. Manually scp the folder: 
    echo      scp -r . !UBUNTU_USER!@!UBUNTU_HOST!:/tmp/%PROJECT_NAME%/
    echo   3. Use 7-Zip or WinRAR to create a .zip
    echo.
    exit /b 1
)

echo Archive created: !ARCHIVE_FILE!
echo.

REM Transfer via scp
echo Transferring to Ubuntu host...
echo.
scp -r "%ARCHIVE_FILE%" "!UBUNTU_USER!@!UBUNTU_HOST!:/tmp/"
if !errorlevel! neq 0 (
    echo Error: scp transfer failed
    exit /b 1
)

echo.
echo Transfer complete! Now run these commands on the Ubuntu host:
echo.
echo ----
echo ssh %UBUNTU_USER%@!UBUNTU_HOST!
echo cd /tmp
echo tar -xzf %PROJECT_NAME%-deploy.tar.gz
echo cd %PROJECT_NAME%
echo sudo bash deploy-to-ubuntu.sh
echo ----
echo.
echo Or, run as a single command (from Windows):
echo.
echo ssh !UBUNTU_USER!@!UBUNTU_HOST! "cd /tmp ^&^& tar -xzf %PROJECT_NAME%-deploy.tar.gz ^&^& cd %PROJECT_NAME% ^&^& sudo bash deploy-to-ubuntu.sh"
echo.

pause
