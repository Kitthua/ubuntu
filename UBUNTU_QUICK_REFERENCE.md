# Ubuntu Deployment - Quick Reference

## 🚀 Fastest Path (3 Steps)

### Step 1: Copy to Ubuntu
```bash
# Copy entire project folder to Ubuntu
# E.g., to home directory
```

### Step 2: Run Setup
```bash
cd ai-server-management
chmod +x setup-ubuntu.sh
./setup-ubuntu.sh
```

### Step 3: Start
```bash
source venv/bin/activate
python3 src/main.py
```

**Done!** System runs on http://localhost:5000

---

## 🐳 Docker (Easiest for Production)

```bash
cd ai-server-management
docker-compose up -d
```

Access:
- API: http://localhost:5000
- Grafana: http://localhost:3000
- Prometheus: http://localhost:9090

---

## 🔧 As System Service

```bash
sudo cp ai-server-manager.service /etc/systemd/system/
sudo systemctl enable ai-server-manager
sudo systemctl start ai-server-manager
sudo systemctl status ai-server-manager
```

View logs:
```bash
sudo journalctl -u ai-server-manager -f
```

---

## 📋 Files Included

| File | Purpose |
|------|---------|
| `setup-ubuntu.sh` | Automated Ubuntu setup |
| `Dockerfile` | Docker image definition |
| `docker-compose.yml` | Complete stack (API, Prometheus, Grafana) |
| `ai-server-manager.service` | Systemd service file |
| `UBUNTU_FULL_GUIDE.md` | Complete documentation |
| `config/settings.config` | Configuration file |
| `src/main.py` | Main application |
| `requirements.txt` | Python dependencies |

---

## ✅ Verification

After deployment, test these:

```bash
# Check API
curl http://localhost:5000/api/system/status

# Check service (if using systemd)
sudo systemctl status ai-server-manager

# View logs
sudo journalctl -u ai-server-manager -n 20

# Check resource usage
ps aux | grep main.py
```

---

## 📊 What You Get

✅ Real-time Ubuntu system monitoring
✅ Anomaly detection with live data
✅ Compliance checking (CIS, GDPR, HIPAA)
✅ Alert system with multiple channels
✅ REST API with 8 endpoints
✅ Grafana dashboards (with docker-compose)
✅ Prometheus metrics (with docker-compose)

---

## 🔐 Security Notes

1. Change default API key in config
2. Enable UFW firewall
3. Use HTTPS in production (see UBUNTU_FULL_GUIDE.md)
4. Regular backups of config files

---

## 📞 Need Help?

1. Check **UBUNTU_FULL_GUIDE.md** for detailed troubleshooting
2. Review **README.md** for overview
3. See **API.md** for API documentation
4. Check application logs: `sudo journalctl -u ai-server-manager -f`

---

## 🎯 Next Steps

1. ✅ Copy project to Ubuntu
2. ✅ Run setup script
3. ✅ Start application
4. ✅ Test API endpoints
5. ✅ Configure production settings
6. ✅ Set up monitoring (Grafana/Prometheus)
7. ✅ Enable firewall rules
8. ✅ Regular backups

**System is production-ready!** 🚀
