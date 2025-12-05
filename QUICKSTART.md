# Quick Start Guide

## 🚀 5-Minute Setup

### Prerequisites
- Python 3.8 or higher
- pip installed
- Ubuntu/Linux environment (or Windows with WSL)

### Step 1: Navigate to Project
```bash
cd "c:\Users\shadrack\hossptal\ecormmerce hospital\frontend\ubuntu server\ai-server-management"
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the System
```bash
python src/main.py
```

### Step 5: Test the API (in another terminal)
```bash
# Windows
curl http://localhost:5000/api/system/status

# Linux/Mac  
curl http://localhost:5000/api/system/status
```

---

## 📁 What You Get

```
✅ AI Models
   - Anomaly Detection
   - Predictive Analytics
   - Resource Optimization

✅ Data Collection
   - System Metrics
   - Log Aggregation
   - Compliance Data

✅ Compliance Management
   - CIS Checks
   - GDPR Validation
   - HIPAA Compliance

✅ Alerting System
   - Email/SMS
   - Webhooks
   - Dashboard

✅ REST API
   - 8 endpoints
   - Comprehensive documentation
   - Production-ready
```

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| **README.md** | Project overview & features |
| **ARCHITECTURE.md** | System design & diagrams |
| **IMPLEMENTATION.md** | Setup & deployment guide |
| **API.md** | API endpoints & examples |
| **REFERENCES.md** | Research papers & resources |
| **PROJECT_MANIFEST.md** | Complete file listing |
| **IMPLEMENTATION_SUMMARY.md** | Feature summary |

---

## 🔧 Common Commands

```bash
# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src

# Check code quality
flake8 src/
pylint src/

# Format code
black src/

# Type checking
mypy src/
```

---

## 📊 API Endpoints

```bash
# System Status
curl http://localhost:5000/api/system/status

# Performance Metrics
curl http://localhost:5000/api/metrics/performance

# Compliance Status
curl http://localhost:5000/api/compliance/status

# Active Alerts
curl http://localhost:5000/api/alerts

# Trigger Live Patching
curl -X POST http://localhost:5000/api/maintenance/livepatch \
  -H "Content-Type: application/json" \
  -d '{"patch_type":"security"}'

# Bulk Install Packages
curl -X POST http://localhost:5000/api/software/bulk-install \
  -H "Content-Type: application/json" \
  -d '{"packages":["nginx","postgresql"]}'
```

---

## 🎯 Next Steps

1. **Explore the Code**
   - Check `src/main.py` for entry point
   - Review AI models in `src/ai_models/`
   - Examine API in `src/api/`

2. **Read Documentation**
   - Start with README.md
   - Review ARCHITECTURE.md
   - Check API.md for endpoints

3. **Run Tests**
   - Execute: `pytest tests/ -v`
   - Check: `pytest tests/ --cov=src`

4. **Customize Configuration**
   - Edit: `config/settings.config`
   - Adjust monitoring intervals
   - Configure compliance standards

5. **Deploy**
   - Follow IMPLEMENTATION.md
   - Choose deployment method
   - Monitor operation

---

## ❓ Troubleshooting

### Issue: Module not found
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
python src/main.py
```

### Issue: Port already in use
```bash
# Change port in config/settings.config
# Or kill existing process:
lsof -i :5000
kill -9 <PID>
```

### Issue: Permission denied
```bash
chmod 755 logs/
chmod 755 data/
```

---

## 📞 Support

- **Documentation**: See `docs/` folder
- **Examples**: Check `docs/API.md`
- **Architecture**: Review `docs/ARCHITECTURE.md`
- **Troubleshooting**: See `docs/IMPLEMENTATION.md`

---

## ✨ Features Overview

### Real-Time Monitoring
- CPU, Memory, Disk, Network metrics
- System logs aggregation
- Performance tracking

### AI-Driven Intelligence
- Anomaly detection
- Predictive forecasting
- Resource optimization

### Compliance
- CIS Benchmark validation
- GDPR compliance
- HIPAA requirements

### Automation
- Live patching
- Bulk installation
- Automated remediation

### Alerting
- Multi-channel (Email, SMS, Webhooks)
- Alert rules engine
- Acknowledgment tracking

---

## 🎓 Learning Path

1. **Basics** (15 min)
   - Read README.md
   - Run Quick Start

2. **Architecture** (30 min)
   - Study ARCHITECTURE.md
   - Review diagrams

3. **Implementation** (1 hour)
   - Set up environment
   - Run tests
   - Explore code

4. **Advanced** (2-3 hours)
   - Review IMPLEMENTATION.md
   - Study AI models
   - Customize configuration

5. **Deployment** (1-2 hours)
   - Follow deployment guide
   - Set up systemd service
   - Configure monitoring

---

**Total Setup Time**: ~5 minutes  
**Total Learning Time**: ~4 hours  
**Status**: ✅ Ready to Use

Good luck! 🚀
