"""
Real-Time Monitoring Component
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime
from collections import deque
import time

from app.utils.database import DatabaseManager
from app.utils.kafka_manager import KafkaManager
from app.utils.anomaly_detector import AnomalyDetector
from app.utils.vital_simulator import VitalSimulator
from app.utils.styles import metric_card, status_badge

def render_monitoring():
    """Render real-time monitoring page"""
    st.header("🔴 Real-Time Patient Monitoring")

    # Initialize components
    db = DatabaseManager()
    kafka = KafkaManager()
    detector = AnomalyDetector()
    simulator = VitalSimulator()

    # Controls
    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])

    with col1:
        patient_id = st.text_input("Patient ID", value="PAT-001", key="monitor_patient")

    with col2:
        if st.button("▶️ Start Monitoring", use_container_width=True):
            st.session_state.monitoring_active = True
            st.session_state.vitals_history = deque(maxlen=50)
            st.success("Monitoring started!")

    with col3:
        if st.button("⏹️ Stop", use_container_width=True):
            st.session_state.monitoring_active = False
            st.warning("Monitoring stopped")

    with col4:
        refresh_rate = st.slider("Refresh (s)", 1, 5, 2, key="refresh_rate")

    # Settings expander
    with st.expander("⚙️ Monitoring Settings"):
        col1, col2 = st.columns(2)
        with col1:
            anomaly_prob = st.slider("Anomaly Probability", 0.0, 1.0, 0.1)
        with col2:
            st.checkbox("Enable Kafka Streaming", value=True, key="use_kafka")

    st.divider()

    # Monitoring display
    if st.session_state.get('monitoring_active', False):
        # Generate vitals
        vitals = simulator.generate_vitals(anomaly_prob)
        vitals['timestamp'] = datetime.now()
        vitals['patient_id'] = patient_id

        # Detect anomalies
        detection = detector.predict(vitals)

        # Store history
        if 'vitals_history' not in st.session_state:
            st.session_state.vitals_history = deque(maxlen=50)
        st.session_state.vitals_history.append(vitals)

        # Save to database
        db.insert_vitals(
            patient_id=patient_id,
            vitals=vitals,
            anomaly_score=detection['score'],
            severity=detection['severity'],
            is_anomaly=detection['is_anomaly']
        )

        # Send to Kafka if enabled
        if st.session_state.get('use_kafka', True):
            kafka.send_vitals(patient_id, vitals)

        # Render metrics
        render_vital_cards(vitals, detection)

        # Render charts
        render_vital_charts(st.session_state.vitals_history)

        # Render alerts
        if detection['is_anomaly']:
            st.markdown(f"""
            <div class="alert-box alert-{detection['severity'].lower()}">
                <strong>⚠️ ANOMALY DETECTED:</strong> {detection['severity']} risk level. 
                Score: {detection['score']:.3f}
            </div>
            """, unsafe_allow_html=True)

        # Auto refresh
        time.sleep(refresh_rate)
        st.rerun()

    else:
        # Show placeholder or last data
        if 'vitals_history' in st.session_state and st.session_state.vitals_history:
            last_vitals = st.session_state.vitals_history[-1]
            detection = AnomalyDetector().predict(last_vitals)
            render_vital_cards(last_vitals, detection)
            render_vital_charts(st.session_state.vitals_history)
        else:
            st.info("👆 Click 'Start Monitoring' to begin real-time vital signs tracking")

def render_vital_cards(vitals, detection):
    """Render vital signs metric cards"""
    cols = st.columns(4)

    metrics = [
        ("❤️ Heart Rate", f"{vitals['heart_rate']:.0f}", "bpm", 60, 100),
        ("🩺 Blood Pressure", f"{vitals['bp_sys']:.0f}/{vitals['bp_dia']:.0f}", "mmHg", 90, 140),
        ("🌡️ Temperature", f"{vitals['temperature']:.1f}", "°C", 36.1, 37.2),
        ("💨 SpO2", f"{vitals['spo2']:.0f}", "%", 95, 100),
    ]

    for col, (label, value, unit, min_val, max_val) in zip(cols, metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color: #64748b; margin: 0; font-size: 0.9rem;">{label}</h4>
                <div style="display: flex; align-items: baseline; gap: 0.5rem; margin-top: 0.5rem;">
                    <span style="font-size: 2.5rem; font-weight: 800; color: #0ea5e9;">{value}</span>
                    <span style="color: #94a3b8; font-size: 1rem;">{unit}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Second row
    cols2 = st.columns(3)
    with cols2[0]:
        st.markdown(f"""
        <div class="metric-card">
            <h4 style="color: #64748b; margin: 0;">🫁 Respiratory Rate</h4>
            <div style="font-size: 2rem; font-weight: 700; color: #0ea5e9;">
                {vitals['respiratory_rate']:.0f} <span style="font-size: 1rem; color: #94a3b8;">rpm</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with cols2[1]:
        color = "#ef4444" if detection['is_anomaly'] else "#10b981"
        st.markdown(f"""
        <div class="metric-card">
            <h4 style="color: #64748b; margin: 0;">🔍 Anomaly Score</h4>
            <div style="font-size: 2rem; font-weight: 700; color: {color};">
                {detection['score']:.3f}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with cols2[2]:
        status_class = f"status-{detection['severity'].lower()}"
        st.markdown(f"""
        <div class="metric-card">
            <h4 style="color: #64748b; margin: 0;">⚠️ Risk Level</h4>
            <div style="margin-top: 0.5rem;">
                <span class="status-badge {status_class}">{detection['severity']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

def render_vital_charts(history):
    """Render vital signs charts"""
    if not history:
        return

    df = pd.DataFrame(list(history))

    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Heart Rate', 'Blood Pressure', 'Temperature', 'SpO2'),
        vertical_spacing=0.15
    )

    # Heart Rate
    fig.add_trace(
        go.Scatter(
            y=df['heart_rate'],
            mode='lines+markers',
            name='Heart Rate',
            line=dict(color='#ef4444', width=3),
            fill='tozeroy'
        ),
        row=1, col=1
    )
    fig.add_hline(y=60, line_dash="dash", line_color="green", row=1, col=1)
    fig.add_hline(y=100, line_dash="dash", line_color="green", row=1, col=1)

    # Blood Pressure
    fig.add_trace(
        go.Scatter(
            y=df['bp_sys'],
            mode='lines+markers',
            name='Systolic',
            line=dict(color='#f59e0b', width=3)
        ),
        row=1, col=2
    )
    fig.add_trace(
        go.Scatter(
            y=df['bp_dia'],
            mode='lines+markers',
            name='Diastolic',
            line=dict(color='#3b82f6', width=3)
        ),
        row=1, col=2
    )

    # Temperature
    fig.add_trace(
        go.Scatter(
            y=df['temperature'],
            mode='lines+markers',
            name='Temperature',
            line=dict(color='#10b981', width=3),
            fill='tozeroy'
        ),
        row=2, col=1
    )

    # SpO2
    fig.add_trace(
        go.Scatter(
            y=df['spo2'],
            mode='lines+markers',
            name='SpO2',
            line=dict(color='#8b5cf6', width=3),
            fill='tozeroy'
        ),
        row=2, col=2
    )

    fig.update_layout(
        height=600,
        showlegend=True,
        template='plotly_white'
    )

    st.plotly_chart(fig, use_container_width=True)
