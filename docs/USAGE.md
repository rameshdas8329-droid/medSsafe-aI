# MedSafe AI Usage Guide

## Quick Start

```bash
# Start application
streamlit run app/main.py
```

Access at: http://localhost:8501

## Features

### Dashboard
- System statistics overview
- Risk distribution charts
- Recent activity timeline

### Real-Time Monitoring
1. Enter Patient ID
2. Click "Start Monitoring"
3. Watch live updates every 2 seconds

### Analytics
- Historical trends
- Anomaly distributions
- Correlation analysis

### Alerts
- View by severity
- Configure thresholds
- Test notifications

## API Usage

```bash
# Health check
curl http://localhost:5000/api/health

# Get vitals
curl http://localhost:5000/api/vitals?patient_id=PAT-001

# Submit vitals
curl -X POST http://localhost:5000/api/vitals \
  -H "Content-Type: application/json" \
  -d '{"patient_id": "PAT-001", "heart_rate": 75, ...}'
```
