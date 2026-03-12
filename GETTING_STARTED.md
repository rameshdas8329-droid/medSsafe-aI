# 🚀 Getting Started with MedSafe AI

Welcome to MedSafe AI! This guide will help you get up and running in minutes.

## ⚡ 5-Minute Quick Start

### Step 1: Extract and Navigate
```bash
cd medsafe_ai
```

### Step 2: Run Automated Setup
```bash
# On macOS/Linux:
./quickstart.py --setup

# On Windows:
python quickstart.py --setup
```

This will:
- ✅ Check Python version (3.8+ required)
- ✅ Create virtual environment
- ✅ Install all dependencies
- ✅ Create configuration files
- ✅ Test installation

### Step 3: Start the Application
```bash
./quickstart.py --start
```

Access the dashboard at: **http://localhost:8501**

## 🎓 First Time User Guide

### 1. Explore the Dashboard
- View system overview and statistics
- Check risk distribution
- See recent activity

### 2. Start Real-Time Monitoring
1. Click "🔴 Real-Time Monitor" in sidebar
2. Enter a Patient ID (e.g., `PAT-001`)
3. Click "▶️ Start Monitoring"
4. Watch live vital signs update every 2 seconds!

### 3. Generate Test Data
```bash
python scripts/generate_data.py --patients 5 --days 7
```

### 4. View Analytics
- Navigate to "📈 Analytics"
- Explore trends and distributions
- Check anomaly patterns

## 🐳 Docker Quick Start (Full Stack)

If you have Docker installed:

```bash
# Start all services
docker-compose -f docker/docker-compose.yml up -d

# View logs
docker-compose -f docker/docker-compose.yml logs -f

# Access app
open http://localhost:8501
```

This starts:
- PostgreSQL database
- Apache Kafka
- Zookeeper
- MedSafe AI application

## 📚 Next Steps

### Learn More
- [Architecture](docs/ARCHITECTURE.md) - Understand system design
- [API Documentation](docs/API.md) - Integrate with REST API
- [Deployment Guide](docs/DEPLOYMENT.md) - Deploy to production

### Try These
1. **Adjust Settings**: Change refresh rate and anomaly probability
2. **Test Alerts**: Trigger test alerts in the Alerts panel
3. **API Calls**: Try the Flask API endpoints
4. **Kafka Streaming**: Run producer and consumer scripts

### Common Commands
```bash
# Run tests
./quickstart.py --test

# Generate sample data
python scripts/generate_data.py

# Initialize database
python scripts/init_db.py

# Run migrations
python scripts/migrate.py

# Start Flask API
python api/flask_api.py
```

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 8501 in use | `lsof -i :8501` then `kill -9 <PID>` |
| Import errors | Re-run `./quickstart.py --setup` |
| Database errors | Check `.env` settings or use simulation mode |
| Permission denied | Run `chmod +x quickstart.py` |

## 💡 Tips

- **Simulation Mode**: Works without PostgreSQL/Kafka
- **Anomaly Testing**: Increase "Anomaly Probability" to see alerts
- **Multiple Patients**: Use different Patient IDs to simulate ward
- **Data Persistence**: Connect to PostgreSQL to save history

## 🎯 What's Next?

1. **Customize**: Edit `config/settings.yaml`
2. **Extend**: Add new components in `app/components/`
3. **Integrate**: Use the REST API for external systems
4. **Deploy**: Follow the deployment guide for production

---

**Need Help?** Check the [full documentation](README.md) or [usage guide](docs/USAGE.md)

**Happy Monitoring! 🏥**
