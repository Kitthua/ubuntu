# 🚀 DEPLOYMENT GUIDE - Choose Your Method

## 🎯 Quick Summary

Your **AI-Enhanced Ubuntu Server Management System** can be deployed using the method that best fits your needs:

| Method | Best For | Complexity | Time |
|--------|----------|-----------|------|
| **PowerShell Demo** | Testing | ⭐ | 1 min |
| **Quick Start (venv)** | Development | ⭐⭐ | 5 min |
| **Docker** | Production | ⭐⭐⭐ | 15 min |
| **Linux/Ubuntu** | Enterprise | ⭐⭐⭐ | 10 min |
| **System Service** | Always-on | ⭐⭐⭐ | 15 min |

---

## 🟢 RECOMMENDED: Docker (Production-Ready)

**Best for production deployments with full monitoring stack**

### Quick Start
```bash
docker-compose up -d
```

### What You Get
- ✅ API Server (port 5000)
- ✅ Grafana Dashboards (port 3000)
- ✅ Prometheus Metrics (port 9090)
- ✅ Auto-restart on failure
- ✅ Full logging

### Access
- **API**: http://localhost:5000/api/system/status
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

### Manage
```bash
# View logs
docker-compose logs -f

# Stop
docker-compose down

# Restart
docker-compose restart
```

---

## 🔵 QUICK TEST: PowerShell Demo

**Best for quick testing - no dependencies needed**

### Start
```powershell
powershell.exe -ExecutionPolicy Bypass -File run_system.ps1
```

### What You See
- Real-time system monitoring
- Health score simulation
- Alert generation
- Compliance checking
- All 8 API endpoints listed

### Stop
Press `Ctrl+C`

---

## 🟠 DEVELOPMENT: Quick Start (venv)

**Best for development and testing**

### Windows
```batch
DEPLOY.bat
# Choose option 1
```

### Linux/macOS
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 src/main.py
```

---

## 🟣 UBUNTU SERVER: Full Deployment

**Best for Ubuntu production servers**

### Option A: Automated Setup
```bash
chmod +x setup-ubuntu.sh
./setup-ubuntu.sh
```

### Option B: Manual Steps
```bash
# 1. Install dependencies
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv

# 2. Create environment
python3 -m venv venv
source venv/bin/activate

# 3. Install packages
pip install -r requirements.txt

# 4. Run
python3 src/main.py
```

### Option C: As System Service
```bash
# Copy service file
sudo cp ai-server-manager.service /etc/systemd/system/

# Enable and start
sudo systemctl enable ai-server-manager
sudo systemctl start ai-server-manager

# Check status
sudo systemctl status ai-server-manager
```

---

## 📋 Master Deployment Script (Recommended)

**Auto-detects your environment and deploys optimally**

### Windows
```batch
python deploy.py
# Or: python deploy.py --auto
```

### Linux/macOS/Docker
```bash
python3 deploy.py
# Or: python3 deploy.py --auto
```

### Features
- ✅ Auto-detects OS (Windows/Linux/macOS/Docker)
- ✅ Interactive menu
- ✅ One-command deployment
- ✅ Systemd integration (Linux)
- ✅ Docker support
- ✅ Error handling

---

## 🎯 Decision Tree

**What should I use?**

### I want to test quickly
→ Use **PowerShell Demo** (no setup needed)

### I'm developing/testing locally
→ Use **Quick Start (venv)**

### I need production-ready with monitoring
→ Use **Docker Deployment**

### I'm deploying to Ubuntu Server
→ Use **Linux/Ubuntu Full Deployment**

### I want auto-detection
→ Use **Master Deployment Script** (`deploy.py`)

### I need 24/7 monitoring
→ Use **System Service** (Systemd on Linux)

---

## ✅ Deployment Checklist

After deployment, verify:

```bash
# Check system status
curl http://localhost:5000/api/system/status

# Check metrics
curl http://localhost:5000/api/metrics/performance

# Check alerts
curl http://localhost:5000/api/alerts

# Check compliance
curl http://localhost:5000/api/compliance/status
```

---

## 🔧 Common Issues & Solutions

### Port Already in Use
```bash
# Find process
lsof -i :5000

# Change port in config/settings.config
```

### Python Not Found
```bash
# Windows: Install from Microsoft Store
powershell -Command "Start-Process ms-windows-store: -ArgumentList 'ms-python.python.3.13'"

# Ubuntu
sudo apt-get install python3 python3-pip

# macOS
brew install python3
```

### Permission Denied
```bash
chmod +x setup-ubuntu.sh
chmod +x src/main.py
```

### Docker Not Installed
```bash
# Windows: Download Docker Desktop
# https://www.docker.com/products/docker-desktop

# Ubuntu
sudo apt-get install docker.io docker-compose
```

---

## 📞 Support

| Issue | Solution |
|-------|----------|
| Won't start | Check logs: `journalctl -u ai-server-manager -f` |
| API not responding | Check: `curl http://localhost:5000/api/system/status` |
| High CPU usage | Check configuration in `config/settings.config` |
| Memory leak | Restart service: `systemctl restart ai-server-manager` |

---

## 🎓 Next Steps

1. **Choose deployment method** (see decision tree above)
2. **Run deployment** script or manual commands
3. **Verify** system is running with curl tests
4. **Configure** in `config/settings.config`
5. **Monitor** via API or Grafana
6. **Integrate** with your infrastructure

---

## 📦 Files Included

- `deploy.py` - Master deployment script
- `DEPLOY.bat` - Windows deployment menu
- `setup-ubuntu.sh` - Ubuntu automated setup
- `ai-server-manager.service` - Systemd service
- `Dockerfile` - Docker image
- `docker-compose.yml` - Full stack with monitoring
- `run_system.ps1` - PowerShell demo
- `requirements.txt` - Python dependencies

---

**Choose your deployment method above and get started!** 🚀
