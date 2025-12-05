#!/bin/bash
################################################################################
# Ubuntu Deployment Script
# One-command deploy: transfers project, installs deps, sets up systemd, starts
# 
# Usage on Ubuntu:
#   bash deploy-to-ubuntu.sh
#
# This script assumes:
#  - You've copied the project files to the Ubuntu machine (or run from cloned repo)
#  - You have sudo access
#  - Ubuntu 20.04 LTS or later
################################################################################

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Configuration
PROJECT_DIR="/opt/ai-server-manager"
SERVICE_USER="aiserver"
SERVICE_NAME="ai-server-manager"
PYTHON_BIN="python3"
VENV_DIR="${PROJECT_DIR}/venv"

echo -e "${GREEN}=== AI Server Manager Ubuntu Deployment ===${NC}\n"

# Step 1: Ensure root or sudo
if [[ $EUID -ne 0 ]]; then
   echo -e "${RED}This script must be run as root (or with sudo).${NC}"
   echo "Usage: sudo bash deploy-to-ubuntu.sh"
   exit 1
fi

# Step 2: System packages
echo -e "${YELLOW}[Step 1/6] Installing system packages...${NC}"
apt update
apt install -y \
    python3 \
    python3-venv \
    python3-pip \
    git \
    curl \
    wget \
    build-essential \
    systemd

echo -e "${GREEN}✓ System packages installed${NC}\n"

# Step 3: Create project directory and set permissions
echo -e "${YELLOW}[Step 2/6] Setting up project directory...${NC}"
mkdir -p "${PROJECT_DIR}"

# If this script is being run from within the project folder (e.g., git clone),
# copy files to the target location
if [ -f "src/main.py" ] && [ "$(pwd)" != "${PROJECT_DIR}" ]; then
    echo "  Copying project files to ${PROJECT_DIR}..."
    cp -r ./* "${PROJECT_DIR}/" 2>/dev/null || true
    cp -r ./.git "${PROJECT_DIR}/" 2>/dev/null || true
fi

echo -e "${GREEN}✓ Project directory ready at ${PROJECT_DIR}${NC}\n"

# Step 4: Create service user
echo -e "${YELLOW}[Step 3/6] Creating service user...${NC}"
if ! id "${SERVICE_USER}" &>/dev/null; then
    useradd --system --no-create-home --shell /usr/sbin/nologin "${SERVICE_USER}"
    echo "  Service user '${SERVICE_USER}' created"
else
    echo "  Service user '${SERVICE_USER}' already exists"
fi

# Set ownership
chown -R "${SERVICE_USER}:${SERVICE_USER}" "${PROJECT_DIR}"
chmod -R 755 "${PROJECT_DIR}"
chmod -R 755 "${PROJECT_DIR}/src"
chmod +x "${PROJECT_DIR}/setup-ubuntu.sh" 2>/dev/null || true

echo -e "${GREEN}✓ Service user configured${NC}\n"

# Step 5: Create Python venv and install dependencies
echo -e "${YELLOW}[Step 4/6] Creating Python virtual environment...${NC}"
cd "${PROJECT_DIR}"

if [ ! -d "${VENV_DIR}" ]; then
    ${PYTHON_BIN} -m venv "${VENV_DIR}"
    echo "  Virtual environment created"
else
    echo "  Virtual environment already exists"
fi

# Activate venv and upgrade pip
source "${VENV_DIR}/bin/activate"
pip install --upgrade pip setuptools wheel

# Install dependencies if requirements.txt exists
if [ -f "${PROJECT_DIR}/requirements.txt" ]; then
    echo "  Installing Python dependencies..."
    pip install -r "${PROJECT_DIR}/requirements.txt"
else
    echo "  requirements.txt not found; installing minimal dependencies..."
    pip install numpy pandas psutil
fi

deactivate

echo -e "${GREEN}✓ Python environment ready${NC}\n"

# Step 6: Configure and install systemd service
echo -e "${YELLOW}[Step 5/6] Configuring systemd service...${NC}"

# Create systemd unit file
cat > "/etc/systemd/system/${SERVICE_NAME}.service" << 'EOF'
[Unit]
Description=AI Server Manager - Ubuntu Server Management System
Documentation=https://github.com/your-org/ai-server-manager
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=aiserver
Group=aiserver
WorkingDirectory=/opt/ai-server-manager
Environment="PYTHONUNBUFFERED=1"
ExecStart=/opt/ai-server-manager/venv/bin/python /opt/ai-server-manager/src/main.py
Restart=on-failure
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=ai-server-manager

# Security hardening
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/opt/ai-server-manager /var/log

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
echo "  Systemd service installed"

echo -e "${GREEN}✓ Systemd service configured${NC}\n"

# Step 7: Start the service
echo -e "${YELLOW}[Step 6/6] Starting AI Server Manager service...${NC}"
systemctl start "${SERVICE_NAME}"
sleep 2

if systemctl is-active --quiet "${SERVICE_NAME}"; then
    echo -e "${GREEN}✓ Service started successfully${NC}\n"
else
    echo -e "${RED}✗ Service failed to start. Check logs:${NC}"
    echo "  sudo journalctl -u ${SERVICE_NAME} -n 50"
    exit 1
fi

# Enable service on boot
systemctl enable "${SERVICE_NAME}"
echo "  Service enabled for boot"

# Step 8: Verification
echo -e "${GREEN}=== Deployment Complete ===${NC}\n"
echo "Service Status:"
systemctl status "${SERVICE_NAME}" --no-pager | head -10

echo ""
echo "Recent Logs:"
journalctl -u "${SERVICE_NAME}" -n 20 --no-pager

echo ""
echo -e "${GREEN}Quick Commands:${NC}"
echo "  View logs:        sudo journalctl -u ${SERVICE_NAME} -f"
echo "  Check status:     sudo systemctl status ${SERVICE_NAME}"
echo "  Stop service:     sudo systemctl stop ${SERVICE_NAME}"
echo "  Start service:    sudo systemctl start ${SERVICE_NAME}"
echo "  Restart service:  sudo systemctl restart ${SERVICE_NAME}"

# Try to test API if port is known (example: 8000)
echo ""
echo -e "${YELLOW}Testing API endpoints (if accessible):${NC}"
sleep 2
if curl -s http://localhost:8000/status &>/dev/null; then
    echo -e "${GREEN}✓ Status endpoint reachable${NC}"
    curl -s http://localhost:8000/status | head -c 100
    echo ""
else
    echo "  Note: API may take a moment to start. Check with:"
    echo "    curl http://localhost:8000/status"
fi

echo ""
echo -e "${GREEN}Deployment finished! The AI Server Manager is now running on Ubuntu.${NC}"
exit 0
