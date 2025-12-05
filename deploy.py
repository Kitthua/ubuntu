#!/usr/bin/env python3
"""
AI-Enhanced Ubuntu Server Management System
Universal Deployment Script - Works on Windows, macOS, Linux, Docker
Auto-detects environment and deploys optimally
"""

import os
import sys
import platform
import subprocess
import json
import shutil
from pathlib import Path
from datetime import datetime

# ============================================================================
# CONFIGURATION
# ============================================================================

SYSTEM_NAME = "AI-Enhanced Ubuntu Server Management System"
VERSION = "1.0.0"
PROJECT_DIR = Path(__file__).parent
VENV_DIR = PROJECT_DIR / "venv"
PYTHON_CMD = "python3" if platform.system() != "Windows" else "python"
PIP_CMD = "pip3" if platform.system() != "Windows" else "pip"

# ============================================================================
# UTILITIES
# ============================================================================

def log(message, level="INFO"):
    """Log message with timestamp"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    colors = {
        "INFO": "\033[94m",     # Blue
        "SUCCESS": "\033[92m",  # Green
        "WARNING": "\033[93m",  # Yellow
        "ERROR": "\033[91m",    # Red
    }
    reset = "\033[0m"
    
    if platform.system() == "Windows":
        print(f"[{timestamp}] {level}: {message}")
    else:
        color = colors.get(level, "")
        print(f"{color}[{timestamp}] {level}: {message}{reset}")

def run_command(cmd, shell=False, capture=False):
    """Run command and return result"""
    try:
        if capture:
            result = subprocess.run(cmd, shell=shell, capture_output=True, text=True)
            return result.returncode == 0, result.stdout.strip()
        else:
            result = subprocess.run(cmd, shell=shell)
            return result.returncode == 0
    except Exception as e:
        log(f"Command failed: {e}", "ERROR")
        return False

def check_python():
    """Check if Python is available"""
    success, version = run_command([PYTHON_CMD, "--version"], capture=True)
    if success:
        log(f"Python found: {version}", "SUCCESS")
        return True
    log("Python not found", "ERROR")
    return False

def check_docker():
    """Check if Docker is available"""
    success, _ = run_command(["docker", "--version"], capture=True)
    return success

def detect_environment():
    """Detect deployment environment"""
    is_docker = Path("/.dockerenv").exists() or Path("/run/.dockerenv").exists()
    has_docker = check_docker()
    system = platform.system()
    
    log(f"OS: {system}", "INFO")
    log(f"Docker available: {has_docker}", "INFO")
    log(f"Running in Docker: {is_docker}", "INFO")
    
    if is_docker:
        return "docker-container"
    elif system == "Linux":
        return "linux"
    elif system == "Darwin":
        return "macos"
    elif system == "Windows":
        return "windows"
    else:
        return "unknown"

# ============================================================================
# DEPLOYMENT STRATEGIES
# ============================================================================

def deploy_linux():
    """Deploy on Linux/Ubuntu"""
    log("=== DEPLOYING ON LINUX/UBUNTU ===", "INFO")
    
    # Step 1: Update system
    log("Step 1: Updating system packages...", "INFO")
    run_command(["sudo", "apt-get", "update"], shell=False)
    run_command(["sudo", "apt-get", "upgrade", "-y"], shell=False)
    
    # Step 2: Install dependencies
    log("Step 2: Installing Python and dependencies...", "INFO")
    packages = ["python3", "python3-pip", "python3-venv", "curl", "wget"]
    run_command(["sudo", "apt-get", "install", "-y"] + packages, shell=False)
    
    # Step 3: Create venv
    log("Step 3: Creating Python virtual environment...", "INFO")
    if not VENV_DIR.exists():
        run_command([PYTHON_CMD, "-m", "venv", str(VENV_DIR)], shell=False)
    
    # Step 4: Install Python packages
    log("Step 4: Installing Python packages...", "INFO")
    venv_python = str(VENV_DIR / "bin" / "python3")
    venv_pip = str(VENV_DIR / "bin" / "pip3")
    
    run_command([venv_pip, "install", "--upgrade", "pip"], shell=False)
    req_file = PROJECT_DIR / "requirements.txt"
    if req_file.exists():
        run_command([venv_pip, "install", "-r", str(req_file)], shell=False)
    
    # Step 5: Setup systemd service
    log("Step 5: Setting up systemd service...", "INFO")
    service_file = PROJECT_DIR / "ai-server-manager.service"
    if service_file.exists():
        run_command(["sudo", "cp", str(service_file), "/etc/systemd/system/"], shell=False)
        run_command(["sudo", "systemctl", "daemon-reload"], shell=False)
        run_command(["sudo", "systemctl", "enable", "ai-server-manager"], shell=False)
    
    log("=== LINUX DEPLOYMENT COMPLETE ===", "SUCCESS")
    log("To start: sudo systemctl start ai-server-manager", "INFO")
    log("To check: sudo systemctl status ai-server-manager", "INFO")
    log("To view logs: sudo journalctl -u ai-server-manager -f", "INFO")

def deploy_windows():
    """Deploy on Windows"""
    log("=== DEPLOYING ON WINDOWS ===", "INFO")
    
    # Step 1: Create venv
    log("Step 1: Creating Python virtual environment...", "INFO")
    if not VENV_DIR.exists():
        run_command([PYTHON_CMD, "-m", "venv", str(VENV_DIR)], shell=False)
    
    # Step 2: Activate and install packages
    log("Step 2: Installing Python packages...", "INFO")
    venv_python = str(VENV_DIR / "Scripts" / "python.exe")
    venv_pip = str(VENV_DIR / "Scripts" / "pip.exe")
    
    run_command([venv_pip, "install", "--upgrade", "pip"], shell=False)
    req_file = PROJECT_DIR / "requirements.txt"
    if req_file.exists():
        run_command([venv_pip, "install", "-r", str(req_file)], shell=False)
    
    log("=== WINDOWS DEPLOYMENT COMPLETE ===", "SUCCESS")
    log("To start: Run PowerShell as Administrator", "INFO")
    log("Then execute: run_system.ps1", "INFO")

def deploy_macos():
    """Deploy on macOS"""
    log("=== DEPLOYING ON MACOS ===", "INFO")
    
    # Similar to Linux but use brew
    log("Step 1: Installing Python with Homebrew...", "INFO")
    run_command(["brew", "install", "python3"], shell=False)
    
    # Step 2: Create venv
    log("Step 2: Creating Python virtual environment...", "INFO")
    if not VENV_DIR.exists():
        run_command([PYTHON_CMD, "-m", "venv", str(VENV_DIR)], shell=False)
    
    # Step 3: Install packages
    log("Step 3: Installing Python packages...", "INFO")
    venv_python = str(VENV_DIR / "bin" / "python3")
    venv_pip = str(VENV_DIR / "bin" / "pip3")
    
    run_command([venv_pip, "install", "--upgrade", "pip"], shell=False)
    req_file = PROJECT_DIR / "requirements.txt"
    if req_file.exists():
        run_command([venv_pip, "install", "-r", str(req_file)], shell=False)
    
    log("=== MACOS DEPLOYMENT COMPLETE ===", "SUCCESS")
    log("To start: source venv/bin/activate && python3 src/main.py", "INFO")

def deploy_docker():
    """Deploy using Docker"""
    log("=== DEPLOYING WITH DOCKER ===", "INFO")
    
    if not check_docker():
        log("Docker not installed", "ERROR")
        return
    
    # Build image
    log("Step 1: Building Docker image...", "INFO")
    run_command(["docker", "build", "-t", "ai-server-manager:1.0", "."], shell=False)
    
    # Start with docker-compose
    compose_file = PROJECT_DIR / "docker-compose.yml"
    if compose_file.exists():
        log("Step 2: Starting with docker-compose...", "INFO")
        run_command(["docker-compose", "up", "-d"], shell=False)
    else:
        log("Step 2: Starting Docker container...", "INFO")
        run_command([
            "docker", "run", "-d",
            "--name", "ai-server-manager",
            "-p", "5000:5000",
            "ai-server-manager:1.0"
        ], shell=False)
    
    log("=== DOCKER DEPLOYMENT COMPLETE ===", "SUCCESS")
    log("API available at: http://localhost:5000", "INFO")
    log("Grafana at: http://localhost:3000 (admin/admin)", "INFO")
    log("Prometheus at: http://localhost:9090", "INFO")
    log("To view logs: docker logs -f ai-server-manager", "INFO")

def deploy_standalone():
    """Deploy as standalone (simple venv)"""
    log("=== STANDALONE DEPLOYMENT ===", "INFO")
    
    # Create venv
    log("Creating virtual environment...", "INFO")
    if not VENV_DIR.exists():
        run_command([PYTHON_CMD, "-m", "venv", str(VENV_DIR)], shell=False)
    
    # Install packages
    log("Installing dependencies...", "INFO")
    if platform.system() == "Windows":
        venv_pip = str(VENV_DIR / "Scripts" / "pip.exe")
    else:
        venv_pip = str(VENV_DIR / "bin" / "pip3")
    
    run_command([venv_pip, "install", "--upgrade", "pip"], shell=False)
    req_file = PROJECT_DIR / "requirements.txt"
    if req_file.exists():
        run_command([venv_pip, "install", "-r", str(req_file)], shell=False)
    
    log("=== STANDALONE DEPLOYMENT COMPLETE ===", "SUCCESS")
    if platform.system() == "Windows":
        log("To start: .\\venv\\Scripts\\python.exe src/main.py", "INFO")
    else:
        log("To start: source venv/bin/activate && python3 src/main.py", "INFO")

# ============================================================================
# INTERACTIVE MENU
# ============================================================================

def show_menu():
    """Show deployment options"""
    print("\n" + "="*70)
    print(f"  {SYSTEM_NAME}")
    print(f"  Version {VERSION}")
    print("="*70 + "\n")
    
    print("Select deployment method:")
    print("\n1. Auto-detect (Recommended)")
    print("2. Linux/Ubuntu (Systemd)")
    print("3. Windows (PowerShell)")
    print("4. macOS (Homebrew)")
    print("5. Docker (Container)")
    print("6. Standalone (Simple venv)")
    print("0. Exit")
    print("\n" + "="*70)
    
    choice = input("\nEnter choice (0-6): ").strip()
    return choice

def main():
    """Main entry point"""
    os.chdir(PROJECT_DIR)
    
    print("\n" + "="*70)
    print(f"  {SYSTEM_NAME}")
    print(f"  Universal Deployment Script")
    print(f"  Version {VERSION}")
    print("="*70 + "\n")
    
    # Auto-detect or ask
    if len(sys.argv) > 1 and sys.argv[1] == "--auto":
        env = detect_environment()
        log(f"Auto-detected environment: {env}", "INFO")
        
        if env == "linux":
            deploy_linux()
        elif env == "windows":
            deploy_windows()
        elif env == "macos":
            deploy_macos()
        elif env == "docker-container":
            log("Already in Docker container", "INFO")
        else:
            deploy_standalone()
    else:
        # Show menu
        while True:
            choice = show_menu()
            
            if choice == "1":
                env = detect_environment()
                if env == "linux":
                    deploy_linux()
                elif env == "windows":
                    deploy_windows()
                elif env == "macos":
                    deploy_macos()
                elif env == "docker-container":
                    log("Already in Docker container", "INFO")
                else:
                    deploy_standalone()
                break
            elif choice == "2":
                deploy_linux()
                break
            elif choice == "3":
                deploy_windows()
                break
            elif choice == "4":
                deploy_macos()
                break
            elif choice == "5":
                deploy_docker()
                break
            elif choice == "6":
                deploy_standalone()
                break
            elif choice == "0":
                log("Exiting", "INFO")
                sys.exit(0)
            else:
                log("Invalid choice", "ERROR")

if __name__ == "__main__":
    main()
