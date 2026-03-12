"""
Flask REST API for MedSafe AI
Provides endpoints for external integrations
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
from datetime import datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.utils.database import DatabaseManager
from app.utils.anomaly_detector import AnomalyDetector

app = Flask(__name__)
CORS(app)

db = DatabaseManager()
detector = AnomalyDetector()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'MedSafe AI API'
    })

@app.route('/api/vitals', methods=['GET'])
def get_vitals():
    """Get recent vitals"""
    patient_id = request.args.get('patient_id')
    limit = request.args.get('limit', 100, type=int)

    df = db.get_recent_vitals(patient_id=patient_id, limit=limit)

    if df.empty:
        return jsonify({'data': [], 'count': 0})

    data = df.to_dict('records')

    return jsonify({
        'data': data,
        'count': len(data)
    })

@app.route('/api/vitals', methods=['POST'])
def post_vitals():
    """Submit new vitals"""
    data = request.json

    required_fields = ['patient_id', 'heart_rate', 'bp_sys', 'bp_dia', 
                      'temperature', 'spo2', 'respiratory_rate']

    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing field: {field}'}), 400

    vitals = {
        'heart_rate': data['heart_rate'],
        'bp_sys': data['bp_sys'],
        'bp_dia': data['bp_dia'],
        'temperature': data['temperature'],
        'spo2': data['spo2'],
        'respiratory_rate': data['respiratory_rate']
    }

    detection = detector.predict(vitals)

    success = db.insert_vitals(
        patient_id=data['patient_id'],
        vitals=vitals,
        anomaly_score=detection['score'],
        severity=detection['severity'],
        is_anomaly=detection['is_anomaly']
    )

    if success:
        return jsonify({
            'status': 'success',
            'anomaly_detection': detection
        }), 201
    else:
        return jsonify({'error': 'Failed to save vitals'}), 500

@app.route('/api/anomalies', methods=['GET'])
def get_anomalies():
    """Get anomaly statistics"""
    stats = db.get_anomaly_stats()
    return jsonify(stats)

@app.route('/api/patients', methods=['GET'])
def get_patients():
    """Get list of patients"""
    df = db.get_recent_vitals(limit=1000)

    if df.empty:
        return jsonify({'patients': []})

    patients = df['patient_id'].unique().tolist()

    return jsonify({
        'patients': patients,
        'count': len(patients)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
