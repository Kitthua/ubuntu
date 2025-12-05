# Ubuntu Deployment Guide

## Quick Start (5 minutes)

### Step 1: Copy project to Ubuntu
```bash
# On your Ubuntu server
mkdir -p ~/ai-server-management
# Copy all files from Windows to ~/ai-server-management
```

### Step 2: Install Python & Dependencies
```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv
cd ~/ai-server-management
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Run the System
```bash
source venv/bin/activate
python3 src/main.py
```

### Step 4: Test API (in another terminal)
```bash
curl http://localhost:5000/api/system/status
```

---

## What Gets Deployed

✅ Core AI System
- Anomaly Detection
- Predictive Analytics  
- Resource Optimization

✅ Monitoring
- Real Ubuntu system metrics
- Live log aggregation
- Compliance checking

✅ REST API
- 8 endpoints
- Real-time data
- Production-ready

✅ Compliance
- CIS Benchmarks
- GDPR checks
- HIPAA compliance

✅ Alerting
- Email notifications
- SMS alerts
- Webhooks
- Dashboard

---

## Configuration Files

Edit `config/settings.config` to customize:
- Monitoring intervals
- Compliance standards
- AI thresholds
- Notification channels
- Database settings

---

## Production Deployment

### Using Systemd Service
Create `/etc/systemd/system/ai-server-manager.service`:

```ini
[Unit]
Description=AI-Enhanced Ubuntu Server Management System
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/ai-server-management
ExecStart=/home/ubuntu/ai-server-management/venv/bin/python3 src/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl enable ai-server-manager
sudo systemctl start ai-server-manager
sudo systemctl status ai-server-manager
```

### View Logs
```bash
sudo journalctl -u ai-server-manager -f
```

---

## Docker Deployment

### Build Image
```bash
docker build -t ai-server-manager:1.0 .
```

### Run Container
```bash
docker run -d \
  --name ai-server-manager \
  -p 5000:5000 \
  -v /var/log:/var/log \
  ai-server-manager:1.0
```

---

## Testing

### Run Unit Tests
```bash
pytest tests/ -v
```

### Run with Coverage
```bash
pytest tests/ --cov=src --cov-report=html
```

### Manual API Tests
```bash
# System status
curl http://localhost:5000/api/system/status

# Metrics
curl http://localhost:5000/api/metrics/performance

# Alerts
curl http://localhost:5000/api/alerts

# Compliance
curl http://localhost:5000/api/compliance/status
```

---

## Troubleshooting

**Python not found:**
```bash
sudo apt-get install python3 python3-pip
```

**Permission denied:**
```bash
chmod +x src/main.py
```

**Port 5000 already in use:**
Edit `config/settings.config` and change port number

**Dependencies missing:**
```bash
pip install --upgrade -r requirements.txt
```

---

## System Requirements

- Ubuntu 18.04 LTS or newer
- Python 3.8+
- 2GB RAM minimum (4GB recommended)
- 10GB disk space
- Internet connection (for external data sources)

---

## Support & Documentation

See included files:
- `README.md` - Overview
- `ARCHITECTURE.md` - System design
- `API.md` - API documentation
- `IMPLEMENTATION.md` - Full setup guide
