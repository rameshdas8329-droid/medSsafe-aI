"""
Analytics Component - Historical Data Analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

from app.utils.database import DatabaseManager

def render_analytics():
    """Render analytics page"""
    st.header("📈 Historical Analytics")

    db = DatabaseManager()

    # Date range selector
    col1, col2, col3 = st.columns(3)
    with col1:
        date_range = st.selectbox(
            "Time Range",
            ["Last 24 Hours", "Last 7 Days", "Last 30 Days", "Custom"]
        )

    with col2:
        patient_filter = st.text_input("Filter by Patient ID (optional)")

    with col3:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()

    # Load data
    df = db.get_recent_vitals(limit=5000)

    if df.empty:
        st.info("No historical data available. Start monitoring to collect data.")
        return

    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Filter by patient if specified
    if patient_filter:
        df = df[df['patient_id'].str.contains(patient_filter, case=False)]

    # Summary statistics
    st.subheader("📊 Summary Statistics")

    cols = st.columns(4)
    with cols[0]:
        st.metric("Total Records", len(df))
    with cols[1]:
        st.metric("Unique Patients", df['patient_id'].nunique())
    with cols[2]:
        anomaly_pct = (df['is_anomaly'].sum() / len(df)) * 100
        st.metric("Anomaly Rate", f"{anomaly_pct:.1f}%")
    with cols[3]:
        high_risk = len(df[df['severity'] == 'HIGH'])
        st.metric("High Risk Events", high_risk, delta_color="inverse")

    st.divider()

    # Visualizations
    tab1, tab2, tab3, tab4 = st.tabs(["Trends", "Distributions", "Correlations", "Anomalies"])

    with tab1:
        render_trends(df)

    with tab2:
        render_distributions(df)

    with tab3:
        render_correlations(df)

    with tab4:
        render_anomaly_analysis(df)

    # Data table
    st.subheader("📋 Detailed Records")
    st.dataframe(
        df.sort_values('timestamp', ascending=False).head(100),
        use_container_width=True,
        hide_index=True
    )

def render_trends(df):
    """Render trend charts"""
    col1, col2 = st.columns(2)

    with col1:
        # Heart rate trend
        fig = px.line(
            df, 
            x='timestamp', 
            y='heart_rate',
            color='patient_id',
            title='Heart Rate Trends',
            labels={'heart_rate': 'Heart Rate (bpm)'}
        )
        fig.add_hline(y=60, line_dash="dash", line_color="green")
        fig.add_hline(y=100, line_dash="dash", line_color="green")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Anomaly score trend
        fig = px.scatter(
            df,
            x='timestamp',
            y='anomaly_score',
            color='severity',
            size='anomaly_score',
            title='Anomaly Score Timeline',
            color_discrete_map={
                'LOW': '#10b981',
                'MEDIUM': '#f59e0b',
                'HIGH': '#ef4444'
            }
        )
        st.plotly_chart(fig, use_container_width=True)

def render_distributions(df):
    """Render distribution charts"""
    col1, col2 = st.columns(2)

    with col1:
        # Severity distribution
        fig = px.pie(
            df,
            names='severity',
            title='Risk Level Distribution',
            color='severity',
            color_discrete_map={
                'LOW': '#10b981',
                'MEDIUM': '#f59e0b',
                'HIGH': '#ef4444'
            }
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Anomaly score distribution
        fig = px.histogram(
            df,
            x='anomaly_score',
            nbins=30,
            title='Anomaly Score Distribution',
            color='severity',
            color_discrete_map={
                'LOW': '#10b981',
                'MEDIUM': '#f59e0b',
                'HIGH': '#ef4444'
            }
        )
        st.plotly_chart(fig, use_container_width=True)

def render_correlations(df):
    """Render correlation analysis"""
    numeric_cols = ['heart_rate', 'blood_pressure_sys', 'blood_pressure_dia', 
                   'temperature', 'spo2', 'respiratory_rate', 'anomaly_score']

    corr = df[numeric_cols].corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        aspect="auto",
        title='Vital Signs Correlation Matrix',
        color_continuous_scale='RdBu_r',
        range_color=[-1, 1]
    )
    st.plotly_chart(fig, use_container_width=True)

    # Scatter plot matrix
    st.subheader("Pairwise Relationships")
    scatter_cols = st.multiselect(
        "Select vitals to compare",
        numeric_cols,
        default=['heart_rate', 'anomaly_score']
    )

    if len(scatter_cols) >= 2:
        fig = px.scatter_matrix(
            df,
            dimensions=scatter_cols[:4],
            color='severity',
            color_discrete_map={
                'LOW': '#10b981',
                'MEDIUM': '#f59e0b',
                'HIGH': '#ef4444'
            }
        )
        st.plotly_chart(fig, use_container_width=True)

def render_anomaly_analysis(df):
    """Render anomaly analysis"""
    anomalies = df[df['is_anomaly'] == True]

    if anomalies.empty:
        st.info("No anomalies detected in the selected time range")
        return

    st.write(f"**Total Anomalies:** {len(anomalies)}")

    col1, col2 = st.columns(2)

    with col1:
        # Anomaly by patient
        patient_anomalies = anomalies.groupby('patient_id').size().reset_index(name='count')
        fig = px.bar(
            patient_anomalies,
            x='patient_id',
            y='count',
            title='Anomalies by Patient',
            color='count',
            color_continuous_scale='Reds'
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Anomaly types (based on which vital was abnormal)
        st.subheader("Common Anomaly Patterns")

        patterns = []
        for _, row in anomalies.iterrows():
            if row['heart_rate'] < 60 or row['heart_rate'] > 100:
                patterns.append('Heart Rate')
            if row['blood_pressure_sys'] > 140 or row['blood_pressure_sys'] < 90:
                patterns.append('Blood Pressure')
            if row['temperature'] > 37.5:
                patterns.append('Temperature')
            if row['spo2'] < 95:
                patterns.append('Low SpO2')

        if patterns:
            pattern_df = pd.Series(patterns).value_counts().reset_index()
            pattern_df.columns = ['Pattern', 'Count']
            fig = px.pie(pattern_df, names='Pattern', values='Count', title='Anomaly Patterns')
            st.plotly_chart(fig, use_container_width=True)
