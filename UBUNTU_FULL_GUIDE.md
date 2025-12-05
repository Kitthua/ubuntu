# Ubuntu Deployment - Complete Guide

## Option 1: Quick Setup (Recommended for Testing)

### 1. Copy Project to Ubuntu
```bash
# From your Windows machine, copy the entire project to Ubuntu
# Or on Ubuntu:
git clone <your-repo-url> ~/ai-server-management
cd ~/ai-server-management
```

### 2. Run Setup Script
```bash
chmod +x setup-ubuntu.sh
./setup-ubuntu.sh
```

### 3. Start the System
```bash
source venv/bin/activate
python3 src/main.py
```

The system will start on `http://localhost:5000`

---

## Option 2: Docker Deployment (Recommended for Production)

### Prerequisites
```bash
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
```

### Deploy
```bash
cd ~/ai-server-management
docker-compose up -d
```

### Verify
```bash
# Check containers
docker ps

# View logs
docker-compose logs -f ai-server-manager

# Test API
curl http://localhost:5000/api/system/status
```

### Access Services
- **API Server**: http://localhost:5000
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

---

## Option 3: Systemd Service (Production Standard)

### 1. Copy Service File
```bash
sudo cp ai-server-manager.service /etc/systemd/system/
sudo systemctl daemon-reload
```

### 2. Enable Service
```bash
sudo systemctl enable ai-server-manager
sudo systemctl start ai-server-manager
```

### 3. Check Status
```bash
sudo systemctl status ai-server-manager
sudo journalctl -u ai-server-manager -f
```

---

## Configuration

Edit `config/settings.config` to customize:

```json
{
  "system": {
    "name": "AI-Enhanced Ubuntu Server Management",
    "version": "1.0.0",
    "enabled": true
  },
  "monitoring": {
    "interval": 10,
    "enabled": true,
    "metrics": ["cpu", "memory", "disk", "network"]
  },
  "compliance": {
    "standards": ["CIS", "GDPR", "HIPAA"],
    "check_interval": 60,
    "enabled": true
  },
  "api": {
    "host": "0.0.0.0",
    "port": 5000,
    "debug": false
  }
}
```

---

## API Testing

### System Status
```bash
curl http://localhost:5000/api/system/status | json_pp
```

Response:
```json
{
  "status": "running",
  "health_score": 85,
  "active_alerts": 2,
  "compliance_status": "passing",
  "uptime": "2:30:45"
}
```

### Get Metrics
```bash
curl http://localhost:5000/api/metrics/performance | json_pp
```

### Get Alerts
```bash
curl http://localhost:5000/api/alerts | json_pp
```

### Get Compliance Status
```bash
curl http://localhost:5000/api/compliance/status | json_pp
```

---

## Monitoring & Logs

### View System Logs
```bash
# Real-time logs
sudo journalctl -u ai-server-manager -f

# Last 100 lines
sudo journalctl -u ai-server-manager -n 100

# By time range
sudo journalctl -u ai-server-manager --since "2 hours ago"
```

### Application Logs
```bash
tail -f logs/app.log
```

### System Metrics
```bash
# Check resource usage
ps aux | grep main.py

# Monitor in real-time
top -p $(pgrep -f main.py)
```

---

## Troubleshooting

### Service won't start
```bash
# Check errors
sudo systemctl status ai-server-manager
sudo journalctl -u ai-server-manager -n 50

# Verify permissions
ls -la /home/ubuntu/ai-server-management/
```

### Port 5000 already in use
```bash
# Find process using port
sudo lsof -i :5000

# Kill process or change port in config
```

### Permission denied
```bash
# Fix ownership
sudo chown -R ubuntu:ubuntu ~/ai-server-management

# Make script executable
chmod +x ~/ai-server-management/src/main.py
```

### Python module not found
```bash
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

---

## Maintenance

### Update System
```bash
cd ~/ai-server-management
git pull
source venv/bin/activate
pip install --upgrade -r requirements.txt
sudo systemctl restart ai-server-manager
```

### Backup Configuration
```bash
sudo cp config/settings.config config/settings.config.backup
```

### View Compliance Reports
```bash
curl http://localhost:5000/api/reports/comprehensive | json_pp > compliance_report.json
```

---

## Security Hardening

### 1. Use UFW Firewall
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 5000/tcp  # API
sudo ufw enable
```

### 2. SSL/TLS Setup
```bash
# Generate self-signed certificate
sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout /etc/ssl/private/api.key \
  -out /etc/ssl/certs/api.crt
```

### 3. API Authentication
Edit `config/settings.config`:
```json
"api": {
  "auth_enabled": true,
  "api_key": "your-secure-api-key-here"
}
```

### 4. Regular Updates
```bash
sudo apt-get update && sudo apt-get upgrade -y
```

---

## Performance Tuning

### Increase Resource Limits
```bash
sudo nano /etc/security/limits.conf

# Add:
ubuntu soft nofile 65536
ubuntu hard nofile 65536
```

### Optimize System
```bash
# Increase file descriptors
ulimit -n 65536

# Adjust network settings
sudo sysctl -w net.core.somaxconn=1024
```

---

## Scaling

### Load Balancing
Use Nginx to distribute traffic:
```nginx
upstream ai_server {
    server localhost:5000;
    server localhost:5001;
}

server {
    listen 80;
    location / {
        proxy_pass http://ai_server;
    }
}
```

### Clustering
Run multiple instances:
```bash
# Instance 1
python3 src/main.py --port 5000

# Instance 2
python3 src/main.py --port 5001

# Instance 3
python3 src/main.py --port 5002
```

---

## Support & Documentation

- **README.md** - Project overview
- **ARCHITECTURE.md** - System design
- **API.md** - API documentation
- **IMPLEMENTATION.md** - Implementation details
- **UBUNTU_DEPLOYMENT.md** - This file

Questions? Check the documentation or review the code!
