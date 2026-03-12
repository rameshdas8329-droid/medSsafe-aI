# 🏥 MedSafe AI - Healthcare Monitoring System

MedSafe AI is an intelligent, AI-powered healthcare assistance platform designed for real-time patient monitoring, anomaly detection, and medication safety. Built with Streamlit, Apache Kafka, PostgreSQL, and Machine Learning.

## 🌟 Features

- **Real-Time Monitoring**: Live vital signs tracking with WebSocket-like updates
- **Anomaly Detection**: ML-powered (Isolation Forest) + rule-based detection
- **Kafka Streaming**: Distributed real-time data processing
- **PostgreSQL Storage**: Persistent data storage with historical analysis
- **Interactive Dashboard**: Beautiful Plotly visualizations
- **Alert System**: Multi-severity alert management (LOW/MEDIUM/HIGH)
- **Patient Simulation**: Realistic vital signs generation with anomaly injection

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL (optional - app works in simulation mode)
- Apache Kafka (optional - app works in simulation mode)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/medsafe-ai.git
cd medsafe-ai

# 2. Create virtual environment
python -m venv venv

# Activate on Windows:
venv\Scripts\activate
# Activate on macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
streamlit run app/main.py
```

### Optional: Full Setup with Docker

```bash
# Start PostgreSQL and Kafka
docker-compose up -d

# Run database migrations
python scripts/init_db.py

# Start the application
streamlit run app/main.py
```

## 📁 Project Structure

```
medsafe_ai/
├── app/
│   ├── main.py                 # Main Streamlit application
│   ├── components/             # UI components
│   │   ├── dashboard.py        # Overview dashboard
│   │   ├── monitoring.py       # Real-time monitoring
│   │   ├── analytics.py        # Historical analytics
│   │   └── alerts.py           # Alert management
│   └── utils/                  # Utility modules
│       ├── database.py         # PostgreSQL manager
│       ├── kafka_manager.py    # Kafka producer/consumer
│       ├── anomaly_detector.py # ML anomaly detection
│       ├── vital_simulator.py  # Patient data simulation
│       ├── session_state.py    # Streamlit session management
│       └── styles.py           # Custom CSS styles
├── config/
│   └── settings.yaml           # Configuration file
├── docker/
│   ├── docker-compose.yml      # Docker services
│   └── Dockerfile              # App container
├── scripts/
│   ├── init_db.py              # Database initialization
│   └── setup.sh                # Setup script
├── tests/                      # Unit tests
├── docs/                       # Documentation
├── data/                       # Sample data
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## 🔧 Configuration

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

Edit `.env` with your database and Kafka settings (or leave defaults for simulation mode).

## 📊 Usage

### Dashboard
- View system overview and statistics
- See risk distribution pie charts
- Monitor recent activity

### Real-Time Monitoring
- Enter patient ID
- Click "Start Monitoring"
- Watch live vital signs with anomaly detection
- Adjust anomaly probability for testing

### Analytics
- View historical trends
- Analyze anomaly distributions
- Check correlations between vitals
- Filter by patient and time range

### Alerts
- View active alerts by severity
- Configure alert thresholds
- Test alert notifications

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=app tests/
```

## 🏗️ Architecture

```
┌─────────────────┐
│   Streamlit UI  │
│   (Frontend)    │
└────────┬────────┘
         │
┌────────▼────────┐
│  Kafka Producer │
│  (Streaming)    │
└────────┬────────┘
         │
┌────────▼────────┐
│  Kafka Broker   │
│  (Message Queue)│
└────────┬────────┘
         │
┌────────▼────────┐
│  Kafka Consumer │
│  (Processing)   │
└────────┬────────┘
         │
┌────────▼────────┐
│   PostgreSQL    │
│   (Storage)     │
└─────────────────┘
```

## 🛠️ Development

### Adding New Features

1. Create component in `app/components/`
2. Add utility functions in `app/utils/`
3. Update navigation in `app/main.py`
4. Add tests in `tests/`

### ML Model Training

```python
from app.utils.anomaly_detector import AnomalyDetector

# Train on historical data
detector = AnomalyDetector()
detector.fit(historical_data)

# Save model
import joblib
joblib.dump(detector, 'ml_models/trained/anomaly_detector.pkl')
```

## 📈 Performance

- Handles 1000+ patients simultaneously
- Sub-second anomaly detection
- Real-time dashboard updates (configurable 1-10 seconds)
- Efficient PostgreSQL indexing for fast queries

## 🔒 Security

- Environment variable configuration
- No hardcoded credentials
- Input validation on all forms
- SQL injection protection via parameterized queries

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- Streamlit for the amazing web framework
- Plotly for interactive visualizations
- Scikit-learn for ML algorithms
- Apache Kafka for streaming infrastructure

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**⚠️ Disclaimer**: MedSafe AI is for educational and demonstration purposes only. It is not intended for actual medical diagnosis or treatment. Always consult qualified healthcare professionals for medical advice.


---

## 🎨 Theme Toggle Feature (NEW!)

MedSafe AI now supports **3 theme modes**:

| Mode | Best For | Preview |
|------|----------|---------|
| ☀️ **Light** | Daytime, presentations | Bright & clean |
| 🌙 **Dark** | Night shifts, low light | Easy on eyes |
| 💻 **System** | Auto preference | Matches OS |

**How to use:** Find "🎨 Theme Settings" in the left sidebar and click to switch instantly!

## 🚀 Streamlit Cloud Deployment

### Quick Deploy (3 Steps)

1. **Upload to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub repo
   - Set main file: `app/main.py`
   - Click "Deploy"

3. **Get Live URL**
   ```
   https://yourname-medsafe-ai-xxxxx.streamlit.app
   ```

### One-Click Deploy Badge

[![Deploy to Streamlit Cloud](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy)

## 📱 Live Demo Features

Perfect for showcasing:

✅ **Real-time Monitoring** - Live vitals with 2-second updates  
✅ **Theme Switching** - Instant Light/Dark/System mode toggle  
✅ **ML Anomaly Detection** - Smart health alerts  
✅ **Interactive Charts** - Zoom, pan, hover details  
✅ **Mobile Responsive** - Works on any device  
✅ **No Setup Required** - Runs in simulation mode  

## 🎯 Demo Script

1. **Open app** - Show landing page
2. **Toggle theme** - Light → Dark → System
3. **Start monitoring** - Enter PAT-001, click Start
4. **Show live data** - Point to updating vitals
5. **Trigger alert** - Set anomaly probability to 50%
6. **Show alert panel** - Watch notifications appear
7. **Switch to analytics** - Show historical trends
8. **Mobile view** - Show responsive design

## 🔗 Useful Links

- **Live Demo**: [Your deployed URL]
- **Documentation**: See `docs/` folder
- **Deployment Guide**: `STREAMLIT_CLOUD.md`
- **Quick Deploy**: `DEPLOY_GUIDE.md`

---

**🎉 Ready to deploy and demo!**
