#!/bin/bash

# AI-Enhanced Ubuntu Server Management System
# Automated Setup Script for Ubuntu

set -e

echo ""
echo "======================================================================"
echo "  AI-ENHANCED UBUNTU SERVER MANAGEMENT SYSTEM"
echo "  Ubuntu Deployment Script"
echo "======================================================================"
echo ""

# Check if running on Ubuntu
if ! command -v lsb_release &> /dev/null; then
    echo "❌ This script requires Ubuntu/Debian"
    exit 1
fi

UBUNTU_VERSION=$(lsb_release -rs)
echo "✓ Ubuntu $UBUNTU_VERSION detected"
echo ""

# Step 1: Update system
echo "[1/6] Updating system packages..."
sudo apt-get update
sudo apt-get upgrade -y
echo "✓ System updated"
echo ""

# Step 2: Install Python
echo "[2/6] Installing Python 3 and dependencies..."
sudo apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    curl \
    wget \
    git \
    build-essential
echo "✓ Python and tools installed"
echo ""

# Step 3: Clone or navigate to project
echo "[3/6] Setting up project directory..."
PROJECT_DIR="${HOME}/ai-server-management"

if [ ! -d "$PROJECT_DIR" ]; then
    echo "  Creating $PROJECT_DIR..."
    mkdir -p "$PROJECT_DIR"
    echo "  ℹ Please copy project files to $PROJECT_DIR"
    echo "  Then run this script again."
    exit 0
fi

cd "$PROJECT_DIR"
echo "✓ Project directory: $PROJECT_DIR"
echo ""

# Step 4: Create virtual environment
echo "[4/6] Creating Python virtual environment..."
if [ ! -d "$PROJECT_DIR/venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Step 5: Install Python packages
echo "[5/6] Installing Python dependencies..."
source venv/bin/activate
pip install --upgrade pip setuptools
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo "✓ Dependencies installed"
else
    echo "⚠ requirements.txt not found, skipping pip install"
fi
echo ""

# Step 6: Start the system
echo "[6/6] Starting AI Server Manager..."
echo ""
echo "======================================================================"
echo "  SYSTEM READY FOR DEPLOYMENT"
echo "======================================================================"
echo ""
echo "To start the system manually:"
echo "  cd $PROJECT_DIR"
echo "  source venv/bin/activate"
echo "  python3 src/main.py"
echo ""
echo "To run as a service:"
echo "  sudo cp systemd/ai-server-manager.service /etc/systemd/system/"
echo "  sudo systemctl daemon-reload"
echo "  sudo systemctl enable ai-server-manager"
echo "  sudo systemctl start ai-server-manager"
echo ""
echo "To test the API:"
echo "  curl http://localhost:5000/api/system/status"
echo ""
echo "======================================================================"
echo ""
