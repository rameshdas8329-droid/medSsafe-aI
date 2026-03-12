"""
ML-Based Anomaly Detection
Uses Isolation Forest and Rule-based fallback
"""

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from collections import deque

class AnomalyDetector:
    """ML-based Anomaly Detection using Isolation Forest"""

    def __init__(self):
        self.isolation_forest = IsolationForest(
            contamination=0.1,
            random_state=42,
            n_estimators=100
        )
        self.scaler = StandardScaler()
        self.is_fitted = False
        self.training_data = deque(maxlen=1000)

        # Clinical reference ranges
        self.vital_ranges = {
            'heart_rate': (60, 100),
            'bp_sys': (90, 140),
            'bp_dia': (60, 90),
            'temperature': (36.1, 37.2),
            'spo2': (95, 100),
            'respiratory_rate': (12, 20)
        }

    def fit(self, data):
        """Train anomaly detection models"""
        if len(data) < 10:
            return False

        features = self._extract_features(data)
        self.scaler.fit(features)
        scaled = self.scaler.transform(features)
        self.isolation_forest.fit(scaled)
        self.is_fitted = True
        return True

    def predict(self, vitals):
        """Predict anomaly score and severity"""
        # Add to training data
        self.training_data.append(vitals)

        # Try ML prediction if we have enough data
        if len(self.training_data) >= 50:
            self.fit(list(self.training_data))

        if self.is_fitted:
            return self._ml_predict(vitals)
        else:
            return self._rule_based_detection(vitals)

    def _ml_predict(self, vitals):
        """ML-based prediction"""
        features = np.array([[
            vitals['heart_rate'],
            vitals['bp_sys'],
            vitals['bp_dia'],
            vitals['temperature'],
            vitals['spo2'],
            vitals['respiratory_rate']
        ]])

        scaled = self.scaler.transform(features)
        score = -self.isolation_forest.score_samples(scaled)[0]
        prediction = self.isolation_forest.predict(scaled)[0]

        is_anomaly = prediction == -1
        severity = self._classify_severity(vitals, score, is_anomaly)

        return {
            'score': float(score),
            'is_anomaly': is_anomaly,
            'severity': severity
        }

    def _rule_based_detection(self, vitals):
        """Fallback rule-based anomaly detection"""
        violations = 0
        severity_score = 0
        critical_violations = 0

        for vital, (min_val, max_val) in self.vital_ranges.items():
            value = vitals.get(vital, 0)
            if value < min_val or value > max_val:
                violations += 1
                deviation = abs(value - (min_val + max_val) / 2)
                severity_score += min(deviation / 10, 10)

                # Check for critical values
                if vital == 'heart_rate' and (value < 40 or value > 150):
                    critical_violations += 1
                elif vital == 'bp_sys' and (value > 180 or value < 70):
                    critical_violations += 1
                elif vital == 'spo2' and value < 90:
                    critical_violations += 1
                elif vital == 'temperature' and (value > 39.5 or value < 35):
                    critical_violations += 1

        is_anomaly = violations >= 2 or critical_violations >= 1
        score = min(severity_score / 10, 1.0)

        # Classify severity
        if critical_violations >= 1 or violations >= 3:
            severity = 'HIGH'
        elif violations >= 2 or score > 0.5:
            severity = 'MEDIUM'
        elif violations >= 1:
            severity = 'LOW'
        else:
            severity = 'LOW'

        return {
            'score': score,
            'is_anomaly': is_anomaly,
            'severity': severity
        }

    def _extract_features(self, data):
        """Extract features from vitals data"""
        return np.array([[
            d['heart_rate'],
            d['bp_sys'],
            d['bp_dia'],
            d['temperature'],
            d['spo2'],
            d['respiratory_rate']
        ] for d in data])

    def _classify_severity(self, vitals, score, is_anomaly):
        """Classify severity level"""
        if not is_anomaly:
            return 'LOW'

        # Check critical thresholds
        critical_checks = [
            vitals['heart_rate'] < 40 or vitals['heart_rate'] > 150,
            vitals['bp_sys'] > 180 or vitals['bp_sys'] < 70,
            vitals['spo2'] < 90,
            vitals['temperature'] > 39.5 or vitals['temperature'] < 35
        ]

        if any(critical_checks) or score > 0.7:
            return 'HIGH'
        elif score > 0.4:
            return 'MEDIUM'
        else:
            return 'LOW'
