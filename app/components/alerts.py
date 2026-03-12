"""
Alerts Component - Alert Management and Notifications
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from collections import deque

from app.utils.database import DatabaseManager
from app.utils.styles import status_badge

def render_alerts_panel():
    """Render alerts management page"""
    st.header("🚨 Alert Management")

    db = DatabaseManager()

    # Alert filters
    col1, col2, col3 = st.columns(3)

    with col1:
        severity_filter = st.multiselect(
            "Severity Filter",
            ["HIGH", "MEDIUM", "LOW"],
            default=["HIGH", "MEDIUM"]
        )

    with col2:
        time_filter = st.selectbox(
            "Time Range",
            ["Last Hour", "Last 4 Hours", "Last 24 Hours", "Last 7 Days"]
        )

    with col3:
        if st.button("🔔 Test Alert", use_container_width=True):
            st.session_state.test_alert = {
                'timestamp': datetime.now(),
                'severity': 'HIGH',
                'message': 'Test alert triggered successfully!'
            }
            st.success("Test alert sent!")

    # Load alerts
    df = db.get_recent_vitals(limit=1000)

    if not df.empty:
        df['timestamp'] = pd.to_datetime(df['timestamp'])

        # Apply filters
        if severity_filter:
            df = df[df['severity'].isin(severity_filter)]

        alerts_df = df[df['is_anomaly'] == True].sort_values('timestamp', ascending=False)

        # Alert statistics
        st.subheader("📊 Alert Statistics")

        cols = st.columns(4)
        with cols[0]:
            st.metric("Total Alerts", len(alerts_df))
        with cols[1]:
            high_count = len(alerts_df[alerts_df['severity'] == 'HIGH'])
            st.metric("Critical", high_count, delta_color="inverse")
        with cols[2]:
            medium_count = len(alerts_df[alerts_df['severity'] == 'MEDIUM'])
            st.metric("Warning", medium_count)
        with cols[3]:
            if not alerts_df.empty:
                latest = alerts_df.iloc[0]['timestamp']
                st.metric("Latest Alert", latest.strftime("%H:%M:%S"))

        st.divider()

        # Active alerts
        st.subheader("🔔 Active Alerts")

        if not alerts_df.empty:
            for _, alert in alerts_df.head(20).iterrows():
                render_alert_card(alert)
        else:
            st.info("No active alerts matching the selected filters")
    else:
        st.info("No alert data available")

    # Alert configuration
    st.divider()
    st.subheader("⚙️ Alert Configuration")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Threshold Settings")

        thresholds = {
            "Heart Rate Min": st.number_input("Heart Rate Min", 40, 100, 60),
            "Heart Rate Max": st.number_input("Heart Rate Max", 60, 200, 100),
            "BP Systolic Max": st.number_input("BP Systolic Max", 120, 220, 140),
            "Temperature Max": st.number_input("Temperature Max", 37.0, 42.0, 37.5),
            "SpO2 Min": st.number_input("SpO2 Min", 80, 100, 95),
        }

    with col2:
        st.markdown("#### Notification Settings")

        st.checkbox("Enable Dashboard Notifications", value=True)
        st.checkbox("Enable Sound Alerts", value=True)
        st.checkbox("Auto-refresh on Alert", value=True)

        st.markdown("#### Escalation Rules")
        st.write("- HIGH severity: Immediate notification")
        st.write("- MEDIUM severity: Batch every 5 minutes")
        st.write("- LOW severity: Hourly digest")

def render_alert_card(alert):
    """Render individual alert card"""
    severity = alert['severity']

    if severity == 'HIGH':
        alert_class = 'alert-danger'
        icon = '🔴'
    elif severity == 'MEDIUM':
        alert_class = 'alert-warning'
        icon = '🟡'
    else:
        alert_class = 'alert-success'
        icon = '🟢'

    timestamp = alert['timestamp'].strftime('%Y-%m-%d %H:%M:%S')

    st.markdown(f"""
    <div class="alert-box {alert_class}">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <strong>{icon} {severity} RISK</strong> | 
                Patient: {alert['patient_id']} | 
                Time: {timestamp}
            </div>
            <div>
                Score: {alert['anomaly_score']:.3f}
            </div>
        </div>
        <div style="margin-top: 0.5rem; font-size: 0.9rem;">
            Vitals: HR {alert['heart_rate']:.0f} bpm, 
            BP {alert['blood_pressure_sys']:.0f}/{alert['blood_pressure_dia']:.0f}, 
            Temp {alert['temperature']:.1f}°C, 
            SpO2 {alert['spo2']:.0f}%
        </div>
    </div>
    """, unsafe_allow_html=True)
