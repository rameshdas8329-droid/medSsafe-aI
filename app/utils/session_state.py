"""
Session State Management
"""

import streamlit as st
from collections import deque

def init_session_state():
    """Initialize all session state variables"""

    # Database settings
    if 'db_host' not in st.session_state:
        st.session_state.db_host = 'localhost'
    if 'db_port' not in st.session_state:
        st.session_state.db_port = 5432
    if 'db_name' not in st.session_state:
        st.session_state.db_name = 'medsafe_db'
    if 'db_user' not in st.session_state:
        st.session_state.db_user = 'medsafe_user'
    if 'db_password' not in st.session_state:
        st.session_state.db_password = 'medsafe_pass'

    # Kafka settings
    if 'kafka_servers' not in st.session_state:
        st.session_state.kafka_servers = 'localhost:9092'
    if 'kafka_topic' not in st.session_state:
        st.session_state.kafka_topic = 'patient_vitals'
    if 'kafka_group' not in st.session_state:
        st.session_state.kafka_group = 'medsafe_group'

    # Monitoring state
    if 'monitoring_active' not in st.session_state:
        st.session_state.monitoring_active = False
    if 'vitals_history' not in st.session_state:
        st.session_state.vitals_history = deque(maxlen=50)
    if 'alerts' not in st.session_state:
        st.session_state.alerts = deque(maxlen=20)

    # UI state
    if 'selected_patient' not in st.session_state:
        st.session_state.selected_patient = 'PAT-001'
    if 'refresh_rate' not in st.session_state:
        st.session_state.refresh_rate = 2
    if 'anomaly_probability' not in st.session_state:
        st.session_state.anomaly_probability = 0.1
