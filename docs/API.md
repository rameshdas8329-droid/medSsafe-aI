# MedSafe AI API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
Currently, the API does not require authentication. For production, implement API key or OAuth2 authentication.

## Endpoints

### Health Check
```http
GET /api/health
```

**Response:**
```json
{
    "status": "healthy",
    "timestamp": "2024-01-01T12:00:00",
    "service": "MedSafe AI API"
}
```

### Get Vitals
```http
GET /api/vitals?patient_id=PAT-001&limit=100
```

**Parameters:**
- `patient_id` (optional): Filter by patient ID
- `limit` (optional): Number of records (default: 100)

**Response:**
```json
{
    "data": [
        {
            "id": 1,
            "patient_id": "PAT-001",
            "timestamp": "2024-01-01T12:00:00",
            "heart_rate": 75,
            "blood_pressure_sys": 120,
            "blood_pressure_dia": 80,
            "temperature": 36.6,
            "spo2": 98,
            "respiratory_rate": 16,
            "anomaly_score": 0.15,
            "severity": "LOW",
            "is_anomaly": false
        }
    ],
    "count": 1
}
```

### Submit Vitals
```http
POST /api/vitals
Content-Type: application/json
```

**Request Body:**
```json
{
    "patient_id": "PAT-001",
    "heart_rate": 75,
    "bp_sys": 120,
    "bp_dia": 80,
    "temperature": 36.6,
    "spo2": 98,
    "respiratory_rate": 16
}
```

**Response:**
```json
{
    "status": "success",
    "anomaly_detection": {
        "score": 0.15,
        "is_anomaly": false,
        "severity": "LOW"
    }
}
```

### Get Anomaly Statistics
```http
GET /api/anomalies
```

**Response:**
```json
{
    "total": 1000,
    "anomalies": 50,
    "high_risk": 5,
    "medium_risk": 15,
    "low_risk": 30
}
```

### Get Patients
```http
GET /api/patients
```

**Response:**
```json
{
    "patients": ["PAT-001", "PAT-002", "PAT-003"],
    "count": 3
}
```

## Error Responses

### 400 Bad Request
```json
{
    "error": "Missing field: heart_rate"
}
```

### 500 Internal Server Error
```json
{
    "error": "Failed to save vitals"
}
```

## Rate Limiting
Production deployments should implement rate limiting:
- 100 requests per minute per IP
- 1000 requests per hour per API key

## SDK Examples

### Python
```python
import requests

# Submit vitals
response = requests.post('http://localhost:5000/api/vitals', json={
    'patient_id': 'PAT-001',
    'heart_rate': 75,
    'bp_sys': 120,
    'bp_dia': 80,
    'temperature': 36.6,
    'spo2': 98,
    'respiratory_rate': 16
})

print(response.json())
```

### JavaScript
```javascript
// Get recent vitals
fetch('http://localhost:5000/api/vitals?patient_id=PAT-001')
    .then(response => response.json())
    .then(data => console.log(data));
```

### cURL
```bash
# Submit vitals
curl -X POST http://localhost:5000/api/vitals \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "PAT-001",
    "heart_rate": 75,
    "bp_sys": 120,
    "bp_dia": 80,
    "temperature": 36.6,
    "spo2": 98,
    "respiratory_rate": 16
  }'
```
