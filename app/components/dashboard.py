"""
Dashboard Component - Overview and Summary
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
from app.utils.database import DatabaseManager
from app.utils.styles import metric_card, status_badge

def render_dashboard():
    """Render main dashboard"""
    st.header("📊 System Overview")

    # Initialize database
    db = DatabaseManager()

    # Get statistics
    stats = db.get_anomaly_stats()
    recent_data = db.get_recent_vitals(limit=100)

    # Metrics row
    cols = st.columns(4)

    with cols[0]:
        metric_card(
            "Total Patients",
            str(len(recent_data['patient_id'].unique()) if not recent_data.empty else "0"),
            "👥",
            "success"
        )

    with cols[1]:
        metric_card(
            "Active Alerts",
            str(stats.get('high_risk', 0)),
            "🚨",
            "danger" if stats.get('high_risk', 0) > 0 else "success"
        )

    with cols[2]:
        metric_card(
            "Anomalies (24h)",
            str(stats.get('anomalies', 0)),
            "⚠️",
            "warning" if stats.get('anomalies', 0) > 5 else "success"
        )

    with cols[3]:
        metric_card(
            "System Status",
            "Operational",
            "✅",
            "success"
        )

    st.divider()

    # Charts row
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Risk Distribution")
        if stats:
            fig = px.pie(
                values=[stats.get('low_risk', 0), stats.get('medium_risk', 0), stats.get('high_risk', 0)],
                names=['Low Risk', 'Medium Risk', 'High Risk'],
                color=['Low Risk', 'Medium Risk', 'High Risk'],
                color_discrete_map={
                    'Low Risk': '#10b981',
                    'Medium Risk': '#f59e0b',
                    'High Risk': '#ef4444'
                }
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Recent Activity")
        if not recent_data.empty:
            recent_data['timestamp'] = pd.to_datetime(recent_data['timestamp'])
            hourly_counts = recent_data.groupby(recent_data['timestamp'].dt.hour).size().reset_index(name='count')

            fig = px.bar(
                hourly_counts,
                x='timestamp',
                y='count',
                labels={'timestamp': 'Hour', 'count': 'Records'},
                color='count',
                color_continuous_scale='Blues'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)

    # Recent alerts table
    st.subheader("🚨 Recent Alerts")
    if not recent_data.empty:
        alerts_df = recent_data[recent_data['is_anomaly'] == True].head(10)
        if not alerts_df.empty:
            alerts_df = alerts_df[['timestamp', 'patient_id', 'severity', 'anomaly_score']]
            alerts_df['status'] = alerts_df['severity'].apply(lambda x: status_badge(x))
            st.write(alerts_df.to_html(escape=False, index=False), unsafe_allow_html=True)
        else:
            st.info("No anomalies detected in recent data")
    else:
        st.info("No data available")
