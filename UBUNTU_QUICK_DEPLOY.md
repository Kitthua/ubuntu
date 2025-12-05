# Quick Ubuntu Deployment Guide

## Option 1: Automated Transfer & Deploy (Recommended)

### Prerequisites
- Ubuntu host (20.04 LTS or later) with SSH access
- Windows machine with `tar`, `scp`, and `ssh` (part of Windows 10+ or Git Bash)

### Steps

1. **Open PowerShell or Command Prompt** on Windows at the project folder:
   ```bash
   cd "C:\Users\shadrack\hossptal\ecormmerce hospital\frontend\ubuntu server\ai-server-management"
   ```

2. **Run the transfer script** (replace `ubuntu-host` with your actual Ubuntu IP or hostname):
   ```bash
   transfer-to-ubuntu.bat ubuntu-host ubuntu
   ```
   - Replace `ubuntu-host` with your Ubuntu machine's IP (e.g., `192.168.1.100`) or hostname
   - Replace `ubuntu` with your SSH username if different

   Example:
   ```bash
   transfer-to-ubuntu.bat 192.168.1.50 ubuntu
   ```

3. **Follow the prompts.** The script will:
   - Create a compressed archive (`ai-server-manager-deploy.tar.gz`)
   - Transfer it to the Ubuntu host via `scp`
   - Show you the final command to run on Ubuntu

4. **On the Ubuntu host**, run the command shown in the output:
   ```bash
   ssh ubuntu@192.168.1.50
   cd /tmp
   tar -xzf ai-server-manager-deploy.tar.gz
   cd ai-server-manager
   sudo bash deploy-to-ubuntu.sh
   ```

5. **Wait for completion.** The script will:
   - Install all system packages
   - Create Python virtual environment
   - Install dependencies
   - Configure systemd service
   - Start the service automatically
   - Show you the status and logs

---

## Option 2: Manual Transfer (if transfer script fails)

### Via Git Clone (Recommended if you have Git on both machines)
```bash
# On Ubuntu
cd /tmp
git clone <your-git-repo-url> ai-server-manager
cd ai-server-manager
sudo bash deploy-to-ubuntu.sh
```

### Via SCP (File transfer)
```bash
# On Windows PowerShell
$UBUNTU_HOST = "192.168.1.50"
$UBUNTU_USER = "ubuntu"
$PROJECT_PATH = "C:\Users\shadrack\hossptal\ecormmerce hospital\frontend\ubuntu server\ai-server-management"

scp -r "$PROJECT_PATH\*" "${UBUNTU_USER}@${UBUNTU_HOST}:/tmp/ai-server-manager/"
```

```bash
# On Ubuntu
ssh ubuntu@192.168.1.50
cd /tmp/ai-server-manager
sudo bash deploy-to-ubuntu.sh
```

### Via USB/External Drive (No SSH)
1. Copy entire project folder to external drive
2. Connect to Ubuntu machine
3. Mount the drive and copy the project:
   ```bash
   sudo cp -r /mnt/usb/ai-server-manager /opt/
   cd /opt/ai-server-manager
   sudo bash deploy-to-ubuntu.sh
   ```

---

## Option 3: Manual Step-by-Step Setup

If you prefer full control, run these commands on Ubuntu:

```bash
# 1. Update and install packages
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git curl build-essential

# 2. Create project directory
sudo mkdir -p /opt/ai-server-manager
cd /opt/ai-server-manager

# 3. (Skip if already transferred) Clone or copy files here

# 4. Create Python venv
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# 5. Create service user
sudo useradd --system --no-create-home --shell /usr/sbin/nologin aiserver
sudo chown -R aiserver:aiserver /opt/ai-server-manager

# 6. Install systemd service
sudo cp ai-server-manager.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl start ai-server-manager
sudo systemctl enable ai-server-manager

# 7. Check status
sudo systemctl status ai-server-manager
sudo journalctl -u ai-server-manager -f
```

---

## Verification

### Check Service Status
```bash
sudo systemctl status ai-server-manager
```

### View Live Logs
```bash
sudo journalctl -u ai-server-manager -f
```

### Test API Endpoints
```bash
# Status endpoint
curl http://localhost:8000/status

# Metrics endpoint
curl http://localhost:8000/metrics

# Alerts endpoint
curl http://localhost:8000/alerts
```

### Run Tests
```bash
cd /opt/ai-server-manager
source venv/bin/activate
pytest tests/ -v
```

---

## Troubleshooting

### Service won't start
```bash
# Check detailed logs
sudo journalctl -u ai-server-manager -n 100

# Check if port is in use
sudo lsof -i :8000

# Restart service
sudo systemctl restart ai-server-manager
```

### Python module not found
```bash
# Activate venv and reinstall
source /opt/ai-server-manager/venv/bin/activate
pip install -r requirements.txt
```

### Permission denied errors
```bash
# Fix ownership
sudo chown -R aiserver:aiserver /opt/ai-server-manager
chmod -R 755 /opt/ai-server-manager
```

### Can't connect from external machine
```bash
# Check firewall
sudo ufw allow 8000/tcp
sudo ufw enable

# Check if service is listening on all interfaces
sudo netstat -tlnp | grep 8000
```

---

## Post-Deployment

### Configure for Production
1. Edit `/opt/ai-server-manager/config/settings.config`:
   - Set appropriate log level
   - Configure ports and bind address
   - Add any API keys or credentials

2. Set up log rotation:
   ```bash
   sudo nano /etc/logrotate.d/ai-server-manager
   ```
   Add:
   ```
   /var/log/ai-server-manager/*.log {
       daily
       rotate 7
       compress
       delaycompress
       missingok
       notifempty
   }
   ```

3. (Optional) Set up Prometheus/Grafana monitoring:
   ```bash
   cd /opt/ai-server-manager
   sudo docker-compose up -d
   ```

### Backup Configuration
```bash
# Backup the config and models
sudo tar -czf /backup/ai-server-manager-backup-$(date +%Y%m%d).tar.gz \
    /opt/ai-server-manager/config \
    /opt/ai-server-manager/models
```

---

## Quick Commands Reference

```bash
# Start/Stop/Restart service
sudo systemctl start ai-server-manager
sudo systemctl stop ai-server-manager
sudo systemctl restart ai-server-manager

# Check if running
sudo systemctl is-active ai-server-manager

# View logs
sudo journalctl -u ai-server-manager -f          # Live
sudo journalctl -u ai-server-manager -n 50       # Last 50 lines

# View service file
sudo systemctl cat ai-server-manager

# Edit service (if needed)
sudo systemctl edit --full ai-server-manager
sudo systemctl daemon-reload
```

---

## Need Help?

Check the logs first:
```bash
sudo journalctl -u ai-server-manager -n 200 --no-pager
```

Or check the README:
```bash
cat /opt/ai-server-manager/README.md
```
