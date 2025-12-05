# API Documentation

## Overview

The AI-Enhanced Ubuntu Server Management System provides a comprehensive REST API for system administration, monitoring, and compliance management.

## Base URL

```
http://localhost:5000/api
```

## Authentication

Currently, the API supports API key authentication (can be enabled in configuration).

## Endpoints

### System Status

**GET** `/system/status`

Get current system status and health information.

**Response:**
```json
{
  "status": "healthy",
  "uptime": 86400,
  "version": "1.0.0",
  "timestamp": "2023-12-03T10:30:00Z"
}
```

---

### Performance Metrics

**GET** `/metrics/performance`

Get real-time system performance metrics.

**Response:**
```json
{
  "cpu_usage": 45.2,
  "memory_usage": 62.5,
  "disk_usage": 38.1,
  "network_io": {
    "sent": 1024,
    "received": 2048
  },
  "timestamp": "2023-12-03T10:30:00Z"
}
```

---

### Active Alerts

**GET** `/alerts`

Get list of active system alerts.

**Query Parameters:**
- `level` (optional): Filter by level (critical, high, medium, low)
- `limit` (optional): Maximum number of alerts to return (default: 50)

**Response:**
```json
{
  "active_alerts": 2,
  "critical": 1,
  "high": 1,
  "medium": 0,
  "low": 0,
  "alerts": [
    {
      "id": "ALT-001",
      "level": "critical",
      "title": "Critical CPU Usage",
      "message": "CPU usage exceeds 95%",
      "source": "system",
      "timestamp": "2023-12-03T10:25:00Z"
    }
  ]
}
```

---

### Compliance Status

**GET** `/compliance/status`

Get comprehensive compliance status across all standards.

**Response:**
```json
{
  "overall_status": "compliant",
  "cis": {
    "violations": 0,
    "status": "compliant"
  },
  "gdpr": {
    "violations": 0,
    "status": "compliant"
  },
  "hipaa": {
    "violations": 0,
    "status": "compliant"
  },
  "timestamp": "2023-12-03T10:30:00Z"
}
```

---

### System Configuration

**POST** `/admin/configuration`

Update system configuration settings.

**Request Body:**
```json
{
  "monitoring": {
    "interval": 300
  },
  "compliance": {
    "check_interval": 3600
  }
}
```

**Response:**
```json
{
  "status": "updated",
  "changes": {
    "monitoring": {
      "interval": 300
    }
  },
  "timestamp": "2023-12-03T10:30:00Z"
}
```

---

### Live Patching

**POST** `/maintenance/livepatch`

Trigger live patching of the system.

**Request Body:**
```json
{
  "patch_type": "security",
  "scheduled": false,
  "force": false
}
```

**Response:**
```json
{
  "status": "initiated",
  "patch_id": "LP-001",
  "expected_duration": 300,
  "timestamp": "2023-12-03T10:30:00Z"
}
```

---

### Bulk Software Installation

**POST** `/software/bulk-install`

Install multiple software packages simultaneously.

**Request Body:**
```json
{
  "packages": [
    "nginx",
    "postgresql",
    "redis-server"
  ],
  "scheduled": true,
  "start_time": "2023-12-03T02:00:00Z",
  "force": false
}
```

**Response:**
```json
{
  "status": "processing",
  "installation_id": "INST-001",
  "packages": 3,
  "estimated_time": 600,
  "timestamp": "2023-12-03T10:30:00Z"
}
```

---

### Comprehensive Report

**GET** `/reports/comprehensive`

Generate comprehensive system report.

**Query Parameters:**
- `period` (optional): Report period (last_24_hours, last_7_days, last_30_days)
- `format` (optional): Response format (json, pdf)

**Response:**
```json
{
  "report_type": "comprehensive",
  "period": "last_24_hours",
  "sections": {
    "summary": {},
    "performance": {},
    "compliance": {},
    "alerts": {},
    "recommendations": []
  },
  "generated_at": "2023-12-03T10:30:00Z"
}
```

---

## Error Responses

All endpoints return error responses in the following format:

**Response:**
```json
{
  "error": "Error description",
  "status": "error",
  "timestamp": "2023-12-03T10:30:00Z"
}
```

### Error Codes

- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `500` - Internal Server Error
- `503` - Service Unavailable

---

## Rate Limiting

API requests are rate-limited to 1000 requests per hour per client.

---

## Webhooks

Configure webhooks for real-time alerts:

**POST** `/webhooks/configure`

```json
{
  "url": "https://your-server.com/webhook",
  "events": ["critical_alert", "compliance_violation", "patch_applied"]
}
```

---

## SDK Examples

### Python

```python
import requests

BASE_URL = "http://localhost:5000/api"

# Get system status
response = requests.get(f"{BASE_URL}/system/status")
print(response.json())

# Get performance metrics
response = requests.get(f"{BASE_URL}/metrics/performance")
print(response.json())

# Trigger live patching
response = requests.post(
    f"{BASE_URL}/maintenance/livepatch",
    json={"patch_type": "security"}
)
print(response.json())
```

### JavaScript/Node.js

```javascript
const baseURL = "http://localhost:5000/api";

// Get system status
fetch(`${baseURL}/system/status`)
  .then(response => response.json())
  .then(data => console.log(data));

// Bulk install packages
fetch(`${baseURL}/software/bulk-install`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    packages: ["nginx", "postgresql"],
    scheduled: false
  })
})
  .then(response => response.json())
  .then(data => console.log(data));
```

### cURL

```bash
# Get system status
curl http://localhost:5000/api/system/status

# Get compliance status
curl http://localhost:5000/api/compliance/status

# Trigger live patching
curl -X POST http://localhost:5000/api/maintenance/livepatch \
  -H "Content-Type: application/json" \
  -d '{"patch_type": "security"}'

# Bulk install packages
curl -X POST http://localhost:5000/api/software/bulk-install \
  -H "Content-Type: application/json" \
  -d '{"packages": ["nginx", "postgresql"]}'
```

---

## Support

For API support and documentation updates, refer to the main README.md file.
