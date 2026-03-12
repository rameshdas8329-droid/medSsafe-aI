"""
Patient Vital Signs Simulator
Generates realistic physiological data with optional anomalies
"""

import random
import numpy as np
from collections import deque
from datetime import datetime

class VitalSimulator:
    """Simulate realistic patient vital signs"""

    def __init__(self, patient_profile="normal"):
        self.patient_profile = patient_profile
        self.base_vitals = self._get_profile_baselines()
        self.history = deque(maxlen=100)
        self.trend_direction = {}
        self._init_trends()

    def _get_profile_baselines(self):
        """Get baseline vitals based on patient profile"""
        profiles = {
            "normal": {
                'heart_rate': 75,
                'bp_sys': 120,
                'bp_dia': 80,
                'temperature': 36.6,
                'spo2': 98,
                'respiratory_rate': 16
            },
            "athletic": {
                'heart_rate': 55,
                'bp_sys': 110,
                'bp_dia': 70,
                'temperature': 36.4,
                'spo2': 99,
                'respiratory_rate': 14
            },
            "elderly": {
                'heart_rate': 72,
                'bp_sys': 135,
                'bp_dia': 85,
                'temperature': 36.5,
                'spo2': 96,
                'respiratory_rate': 18
            },
            "critical": {
                'heart_rate': 95,
                'bp_sys': 145,
                'bp_dia': 95,
                'temperature': 37.1,
                'spo2': 94,
                'respiratory_rate': 22
            }
        }
        return profiles.get(self.patient_profile, profiles["normal"])

    def _init_trends(self):
        """Initialize trend directions for realistic variation"""
        for vital in self.base_vitals:
            self.trend_direction[vital] = random.choice([-1, 0, 1])

    def generate_vitals(self, anomaly_probability=0.1, scenario=None):
        """Generate simulated vitals with optional anomalies"""
        vitals = self.base_vitals.copy()

        # Add normal physiological variation
        vitals = self._add_normal_variation(vitals)

        # Add trend-based variation
        vitals = self._add_trend_variation(vitals)

        # Inject anomaly if probability threshold met
        if random.random() < anomaly_probability:
            vitals = self._inject_anomaly(vitals, scenario)

        # Ensure realistic bounds
        vitals = self._apply_bounds(vitals)

        # Add metadata
        vitals['timestamp'] = datetime.now()

        self.history.append(vitals)
        return vitals

    def _add_normal_variation(self, vitals):
        """Add normal physiological variation"""
        variation = {
            'heart_rate': random.gauss(0, 3),
            'bp_sys': random.gauss(0, 5),
            'bp_dia': random.gauss(0, 3),
            'temperature': random.gauss(0, 0.15),
            'spo2': random.gauss(0, 0.5),
            'respiratory_rate': random.gauss(0, 1.5)
        }

        for vital, var in variation.items():
            vitals[vital] += var

        return vitals

    def _add_trend_variation(self, vitals):
        """Add gradual trend-based changes"""
        for vital in vitals:
            if vital in self.trend_direction:
                if random.random() < 0.1:
                    self.trend_direction[vital] = random.choice([-1, 0, 1])
                trend_change = self.trend_direction[vital] * random.uniform(0.1, 0.5)
                vitals[vital] += trend_change

        return vitals

    def _inject_anomaly(self, vitals, scenario=None):
        """Inject realistic anomalies"""
        if scenario:
            return self._apply_scenario(vitals, scenario)

        anomaly_types = [
            'tachycardia', 'bradycardia', 'hypertension', 'hypotension',
            'fever', 'hypoxemia', 'tachypnea', 'combined'
        ]

        anomaly = random.choice(anomaly_types)

        if anomaly == 'tachycardia':
            vitals['heart_rate'] = random.uniform(110, 160)
        elif anomaly == 'bradycardia':
            vitals['heart_rate'] = random.uniform(40, 55)
        elif anomaly == 'hypertension':
            vitals['bp_sys'] = random.uniform(150, 190)
            vitals['bp_dia'] = random.uniform(95, 110)
        elif anomaly == 'hypotension':
            vitals['bp_sys'] = random.uniform(70, 90)
            vitals['bp_dia'] = random.uniform(45, 60)
        elif anomaly == 'fever':
            vitals['temperature'] = random.uniform(38.0, 40.5)
            vitals['heart_rate'] += 10
        elif anomaly == 'hypoxemia':
            vitals['spo2'] = random.uniform(85, 94)
            vitals['respiratory_rate'] += 5
        elif anomaly == 'tachypnea':
            vitals['respiratory_rate'] = random.uniform(24, 35)
        elif anomaly == 'combined':
            vitals['heart_rate'] = random.uniform(120, 150)
            vitals['bp_sys'] = random.uniform(85, 100)
            vitals['temperature'] = random.uniform(38.5, 39.5)
            vitals['spo2'] = random.uniform(90, 95)

        return vitals

    def _apply_scenario(self, vitals, scenario):
        """Apply specific medical scenario"""
        scenarios = {
            'sepsis': {
                'heart_rate': random.uniform(100, 140),
                'temperature': random.uniform(38.5, 40.0),
                'bp_sys': random.uniform(80, 100),
                'respiratory_rate': random.uniform(22, 30)
            },
            'respiratory_distress': {
                'spo2': random.uniform(85, 92),
                'respiratory_rate': random.uniform(28, 40),
                'heart_rate': random.uniform(100, 130)
            },
            'cardiac_event': {
                'heart_rate': random.uniform(40, 50) if random.random() > 0.5 else random.uniform(130, 180),
                'bp_sys': random.uniform(70, 90),
                'bp_dia': random.uniform(40, 60)
            }
        }

        if scenario in scenarios:
            vitals.update(scenarios[scenario])

        return vitals

    def _apply_bounds(self, vitals):
        """Apply realistic physiological bounds"""
        bounds = {
            'heart_rate': (30, 200),
            'bp_sys': (50, 250),
            'bp_dia': (30, 150),
            'temperature': (35.0, 42.0),
            'spo2': (70, 100),
            'respiratory_rate': (8, 50)
        }

        for vital, (min_val, max_val) in bounds.items():
            if vital in vitals:
                vitals[vital] = max(min_val, min(max_val, vitals[vital]))
                vitals[vital] = round(vitals[vital], 1)

        return vitals

    def get_history(self):
        """Get simulation history"""
        return list(self.history)
