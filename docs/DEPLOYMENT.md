# MedSafe AI Deployment Guide

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Production Deployment](#production-deployment)
4. [Cloud Deployment](#cloud-deployment)

## Local Development

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git

### Step-by-Step Setup

```bash
# 1. Clone repository
git clone <repository-url>
cd medsafe_ai

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Configure environment
cp .env.example .env
# Edit .env with your settings

# 6. Run application
streamlit run app/main.py
```

Access the application at `http://localhost:8501`

## Docker Deployment

### Quick Start with Docker Compose

```bash
# Start all services
docker-compose -f docker/docker-compose.yml up -d

# View logs
docker-compose -f docker/docker-compose.yml logs -f

# Stop services
docker-compose -f docker/docker-compose.yml down
```

### Services Included
- **PostgreSQL**: Database on port 5432
- **Kafka**: Message broker on port 9092
- **Zookeeper**: Kafka dependency on port 2181
- **MedSafe AI**: Streamlit app on port 8501

### Building Custom Image

```bash
# Build image
docker build -t medsafe-ai:latest -f docker/Dockerfile .

# Run container
docker run -p 8501:8501 \
  -e DB_HOST=host.docker.internal \
  -e KAFKA_BOOTSTRAP_SERVERS=host.docker.internal:9092 \
  medsafe-ai:latest
```

## Production Deployment

### Environment Variables

Create a `.env` file:

```bash
# Database
DB_HOST=your-db-host
DB_PORT=5432
DB_NAME=medsafe_db
DB_USER=medsafe_user
DB_PASSWORD=your-secure-password

# Kafka
KAFKA_BOOTSTRAP_SERVERS=kafka1:9092,kafka2:9092
KAFKA_TOPIC=patient_vitals

# Security
SECRET_KEY=your-secret-key-here
DEBUG=false
LOG_LEVEL=WARNING
```

### Database Setup

```bash
# Run migrations
python scripts/init_db.py

# Verify connection
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -c "SELECT version();"
```

### Process Management

Using systemd:

```ini
# /etc/systemd/system/medsafe-ai.service
[Unit]
Description=MedSafe AI Healthcare Monitoring
After=network.target

[Service]
Type=simple
User=medsafe
WorkingDirectory=/opt/medsafe-ai
Environment=PATH=/opt/medsafe-ai/venv/bin
ExecStart=/opt/medsafe-ai/venv/bin/streamlit run app/main.py --server.port=8501
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable service:
```bash
sudo systemctl enable medsafe-ai
sudo systemctl start medsafe-ai
sudo systemctl status medsafe-ai
```

### Reverse Proxy (Nginx)

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Cloud Deployment

### AWS Deployment

#### Using ECS (Elastic Container Service)

```bash
# 1. Create ECR repository
aws ecr create-repository --repository-name medsafe-ai

# 2. Build and push image
aws ecr get-login-password | docker login --username AWS --password-stdin <account>.dkr.ecr.<region>.amazonaws.com
docker build -t medsafe-ai .
docker tag medsafe-ai:latest <account>.dkr.ecr.<region>.amazonaws.com/medsafe-ai:latest
docker push <account>.dkr.ecr.<region>.amazonaws.com/medsafe-ai:latest

# 3. Create ECS task definition and service
```

#### Using EC2

```bash
# Launch EC2 instance (t3.medium recommended)
# Security group: Allow ports 22, 80, 443, 8501

# Connect and setup
ssh -i key.pem ubuntu@your-ec2-ip
sudo apt update && sudo apt upgrade -y
sudo apt install docker.io docker-compose -y
sudo usermod -aG docker ubuntu

# Clone and deploy
git clone <repository-url>
cd medsafe-ai
docker-compose -f docker/docker-compose.yml up -d
```

### Google Cloud Platform

#### Using Cloud Run

```bash
# Build and push to GCR
gcloud builds submit --tag gcr.io/your-project/medsafe-ai

# Deploy to Cloud Run
gcloud run deploy medsafe-ai \
  --image gcr.io/your-project/medsafe-ai \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Azure Deployment

#### Using Container Instances

```bash
# Create resource group
az group create --name medsafe-rg --location eastus

# Create container
az container create \
  --resource-group medsafe-rg \
  --name medsafe-ai \
  --image medsafe-ai:latest \
  --ports 8501 \
  --ip-address Public
```

## Monitoring & Logging

### Application Logs

```bash
# View Streamlit logs
tail -f logs/streamlit.log

# View with journalctl
sudo journalctl -u medsafe-ai -f
```

### Health Checks

```bash
# Application health
curl http://localhost:8501/_stcore/health

# API health
curl http://localhost:5000/api/health
```

### Database Monitoring

```sql
-- Active connections
SELECT count(*) FROM pg_stat_activity;

-- Table sizes
SELECT relname, pg_size_pretty(pg_total_relation_size(relid))
FROM pg_catalog.pg_statio_user_tables;

-- Slow queries
SELECT query, mean_time, calls
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;
```

## Backup & Recovery

### Database Backup

```bash
# Automated backup script
#!/bin/bash
BACKUP_DIR="/backups/medsafe"
DATE=$(date +%Y%m%d_%H%M%S)

pg_dump -h $DB_HOST -U $DB_USER $DB_NAME > $BACKUP_DIR/backup_$DATE.sql

# Keep only last 7 days
find $BACKUP_DIR -name "backup_*.sql" -mtime +7 -delete
```

### Restore from Backup

```bash
psql -h $DB_HOST -U $DB_USER -d $DB_NAME < backup_20240101_120000.sql
```

## Security Checklist

- [ ] Change default passwords
- [ ] Enable SSL/TLS
- [ ] Configure firewall rules
- [ ] Set up VPN for database access
- [ ] Enable audit logging
- [ ] Regular security updates
- [ ] Database encryption at rest
- [ ] Secure Kafka configuration

## Troubleshooting

### Common Issues

**Port Already in Use:**
```bash
# Find process using port 8501
lsof -i :8501
# Kill process
kill -9 <PID>
```

**Database Connection Failed:**
```bash
# Test connection
psql -h localhost -U medsafe_user -d medsafe_db
# Check PostgreSQL status
sudo systemctl status postgresql
```

**Kafka Connection Issues:**
```bash
# Test Kafka connectivity
docker exec medsafe-kafka kafka-broker-api-versions --bootstrap-server localhost:9092
# Restart Kafka
docker-compose -f docker/docker-compose.yml restart kafka
```

## Performance Tuning

### Database Optimization

```sql
-- Add indexes for common queries
CREATE INDEX CONCURRENTLY idx_vitals_patient_time 
ON patient_vitals(patient_id, timestamp DESC);

-- Partition large tables
CREATE TABLE patient_vitals_y2024m01 PARTITION OF patient_vitals
FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');
```

### Streamlit Configuration

```toml
# .streamlit/config.toml
[server]
maxUploadSize = 200
maxMessageSize = 200
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false

[theme]
base = "light"
```

## Support

For deployment support:
- GitHub Issues: [repository-url]/issues
- Documentation: [repository-url]/docs
- Email: support@medsafe-ai.com
