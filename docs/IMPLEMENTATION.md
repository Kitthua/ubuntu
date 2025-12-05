# Implementation Guide

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Ubuntu Server 20.04 or later
- pip (Python package manager)
- Git
- 2GB RAM minimum, 4GB recommended

### Initial Setup

1. **Clone/Extract the project**
   ```bash
   cd ai-server-management
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup configuration**
   ```bash
   mkdir -p logs data
   # Configuration is in config/settings.config
   ```

5. **Run the system**
   ```bash
   python src/main.py
   ```

## Development Workflow

### Project Structure Best Practices

```
ai-server-management/
├── src/
│   ├── __init__.py              # Package initialization
│   ├── main.py                  # Entry point
│   ├── ai_models/
│   │   ├── __init__.py          # Models exports
│   │   └── models.py            # Model implementations
│   ├── data_collection/
│   │   ├── __init__.py
│   │   └── collectors.py        # Collector implementations
│   ├── compliance/
│   │   ├── __init__.py
│   │   └── standards.py         # Compliance rules
│   ├── communication/
│   │   ├── __init__.py
│   │   └── channels.py          # Communication handlers
│   └── api/
│       ├── __init__.py
│       └── endpoints.py         # API endpoints
├── config/
│   └── settings.config          # System configuration
├── tests/
│   ├── __init__.py
│   └── test_*.py                # Test files
├── docs/
│   ├── ARCHITECTURE.md          # Architecture documentation
│   ├── IMPLEMENTATION.md        # This file
│   ├── API.md                   # API documentation
│   └── REFERENCES.md            # Research references
├── logs/                         # Log directory (created at runtime)
├── data/                         # Data directory (created at runtime)
├── requirements.txt             # Python dependencies
└── README.md                    # Main documentation
```

## Adding New Components

### Adding a New AI Model

1. **Create the model class** in `src/ai_models/models.py`:
   ```python
   class MyCustomModel(BaseAIModel):
       def __init__(self):
           super().__init__("MyCustomModel")
       
       def train(self, data, labels=None):
           # Implementation
           pass
       
       def predict(self, data):
           # Implementation
           pass
       
       def evaluate(self, test_data, test_labels):
           # Implementation
           pass
   ```

2. **Register the model** in `AIServerManager`:
   ```python
   self.components['my_model'] = MyCustomModel()
   ```

3. **Add tests** in `tests/test_system.py`:
   ```python
   def test_my_custom_model(self):
       model = MyCustomModel()
       # Test logic
   ```

### Adding a New Compliance Standard

1. **Create standard class** in `src/compliance/__init__.py`:
   ```python
   class MyStandard(ComplianceStandard):
       def __init__(self):
           super().__init__("MyStandard", "version")
           self._define_rules()
       
       def check_compliance(self, system_data):
           violations = []
           # Implement checks
           return violations
   ```

2. **Register in ComplianceEngine**:
   ```python
   self.standards['my_standard'] = MyStandard()
   ```

### Adding a New API Endpoint

1. **Create endpoint class** in `src/api/__init__.py`:
   ```python
   class MyEndpoint(APIEndpoint):
       def __init__(self):
           super().__init__("/api/my/endpoint", "GET")
       
       def handle(self, request_data=None):
           # Implementation
           return response
   ```

2. **Register in RestAPI**:
   ```python
   self.endpoints['GET /api/my/endpoint'] = MyEndpoint()
   ```

## Testing Strategy

### Unit Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_system.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

### Test Structure

```python
class TestMyComponent:
    @pytest.fixture
    def setup(self):
        # Setup code
        yield resource
        # Teardown code
    
    def test_feature(self, setup):
        # Test logic
        assert result == expected
    
    @pytest.mark.parametrize("input,expected", [
        ("input1", "expected1"),
        ("input2", "expected2")
    ])
    def test_multiple(self, input, expected):
        assert function(input) == expected
```

## Deployment Guide

### Development Deployment

```bash
# Install in development mode
pip install -e .

# Run with debug logging
export LOGLEVEL=DEBUG
python src/main.py
```

### Production Deployment

1. **Create systemd service** `/etc/systemd/system/ai-server-manager.service`:
   ```ini
   [Unit]
   Description=AI-Enhanced Ubuntu Server Management
   After=network.target
   
   [Service]
   Type=simple
   User=ubuntu
   WorkingDirectory=/opt/ai-server-manager
   ExecStart=/opt/ai-server-manager/venv/bin/python src/main.py
   Restart=always
   RestartSec=10
   
   [Install]
   WantedBy=multi-user.target
   ```

2. **Enable and start service**:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable ai-server-manager
   sudo systemctl start ai-server-manager
   ```

3. **Monitor service**:
   ```bash
   sudo systemctl status ai-server-manager
   sudo journalctl -u ai-server-manager -f
   ```

### Docker Deployment

1. **Create Dockerfile**:
   ```dockerfile
   FROM python:3.9-slim-bullseye
   
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   
   COPY src ./src
   COPY config ./config
   
   EXPOSE 5000
   CMD ["python", "src/main.py"]
   ```

2. **Build image**:
   ```bash
   docker build -t ai-server-manager:latest .
   ```

3. **Run container**:
   ```bash
   docker run -d \
     -p 5000:5000 \
     -v /var/log:/app/logs \
     -v /etc/ai-manager:/app/config \
     --name ai-server-manager \
     ai-server-manager:latest
   ```

## Configuration Management

### Environment Variables

```bash
# Override configuration with environment variables
export AI_LOG_LEVEL=DEBUG
export AI_MONITORING_INTERVAL=300
export AI_API_PORT=5000
```

### Configuration Hierarchy

1. Default values in code
2. Values in `config/settings.config`
3. Environment variable overrides
4. Runtime configuration via API

## Logging Setup

### Configure Logging Levels

```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Usage
logger.debug("Debug message")
logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")
logger.critical("Critical message")
```

### Log Rotation

```bash
# Install logrotate
sudo apt-get install logrotate

# Create /etc/logrotate.d/ai-server-manager:
/opt/ai-server-manager/logs/*.log {
    daily
    rotate 30
    compress
    delaycompress
    notifempty
    create 0644 ubuntu ubuntu
}
```

## Troubleshooting

### Common Issues

**Issue**: Module not found error
```bash
# Solution: Ensure PYTHONPATH includes src directory
export PYTHONPATH="${PYTHONPATH}:/path/to/ai-server-management/src"
```

**Issue**: Permission denied on log directory
```bash
# Solution: Fix permissions
chmod 755 logs/
chmod 666 logs/*
```

**Issue**: Port already in use
```bash
# Solution: Change port in config or find existing process
lsof -i :5000
kill -9 <PID>
```

## Performance Optimization

### Memory Usage

- Implement data cleanup routines
- Use generators for large datasets
- Limit history buffers with `max_items` parameters

### CPU Usage

- Adjust collection intervals
- Disable unused collectors
- Use batch processing for analysis

### Network Usage

- Compress alert payloads
- Batch log entries
- Implement sampling for high-frequency metrics

## Maintenance Tasks

### Regular Maintenance

```bash
# Clean old logs (weekly)
find logs/ -type f -mtime +30 -delete

# Backup database (daily)
cp data/system.db data/system.db.backup

# Check system health (daily)
systemctl status ai-server-manager
```

### Updates and Upgrades

```bash
# Pull latest changes
git pull origin main

# Update dependencies
pip install --upgrade -r requirements.txt

# Run tests
pytest tests/ -v

# Restart service
sudo systemctl restart ai-server-manager
```

## Integration with Existing Tools

### Integration with Juju

```python
# Use Juju charms for deployment
from juju import Model

async def deploy_with_juju():
    model = Model()
    await model.connect()
    await model.deploy('ai-server-manager')
```

### Integration with Livepatch

```python
# Trigger live patching via command
import subprocess

def apply_livepatch():
    result = subprocess.run(['sudo', 'livepatch', 'apply', '/path/to/patch'],
                          capture_output=True)
    return result.returncode == 0
```

### Integration with Monitoring Tools

```python
# Export metrics to Prometheus
from prometheus_client import start_http_server, Counter

requests_total = Counter('requests_total', 'Total requests')

# In your request handler
requests_total.inc()
```

## Support and Debugging

### Enable Debug Mode

```python
# In config/settings.config
{
  "system": {
    "log_level": "DEBUG"
  }
}
```

### Collect Debug Information

```bash
# System information
uname -a
lsb_release -a

# Python version
python3 --version

# Installed packages
pip list

# Service status
systemctl status ai-server-manager
journalctl -u ai-server-manager -n 100
```

## Next Steps

1. Review ARCHITECTURE.md for system design
2. Examine API.md for endpoint documentation
3. Check REFERENCES.md for research papers and resources
4. Explore example scripts in docs/examples/
5. Run unit tests to verify installation
