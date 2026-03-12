"""
PostgreSQL Database Manager
"""

import psycopg2
import pandas as pd
from psycopg2.extras import RealDictCursor
from datetime import datetime, timedelta
import streamlit as st

class DatabaseManager:
    """PostgreSQL Database Manager for MedSafe AI"""

    def __init__(self):
        self.conn_params = {
            'host': st.session_state.get('db_host', 'localhost'),
            'database': st.session_state.get('db_name', 'medsafe_db'),
            'user': st.session_state.get('db_user', 'medsafe_user'),
            'password': st.session_state.get('db_password', 'medsafe_pass'),
            'port': st.session_state.get('db_port', 5432)
        }
        self.init_database()

    def get_connection(self):
        """Create database connection"""
        try:
            return psycopg2.connect(**self.conn_params)
        except Exception as e:
            return None

    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        if not conn:
            return

        try:
            with conn.cursor() as cur:
                # Patient vitals table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS patient_vitals (
                        id SERIAL PRIMARY KEY,
                        patient_id VARCHAR(50) NOT NULL,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        heart_rate FLOAT,
                        blood_pressure_sys FLOAT,
                        blood_pressure_dia FLOAT,
                        temperature FLOAT,
                        spo2 FLOAT,
                        respiratory_rate FLOAT,
                        anomaly_score FLOAT,
                        severity VARCHAR(20),
                        is_anomaly BOOLEAN DEFAULT FALSE
                    )
                """)

                # Anomaly history table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS anomaly_history (
                        id SERIAL PRIMARY KEY,
                        patient_id VARCHAR(50) NOT NULL,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        vital_type VARCHAR(50),
                        value FLOAT,
                        severity VARCHAR(20),
                        description TEXT
                    )
                """)

                # Patients table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS patients (
                        patient_id VARCHAR(50) PRIMARY KEY,
                        name VARCHAR(100),
                        age INTEGER,
                        gender VARCHAR(10),
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)

                # Create indexes
                cur.execute("""
                    CREATE INDEX IF NOT EXISTS idx_vitals_patient 
                    ON patient_vitals(patient_id)
                """)
                cur.execute("""
                    CREATE INDEX IF NOT EXISTS idx_vitals_timestamp 
                    ON patient_vitals(timestamp)
                """)

                conn.commit()
        except Exception as e:
            print(f"Database initialization error: {e}")
        finally:
            conn.close()

    def insert_vitals(self, patient_id, vitals, anomaly_score, severity, is_anomaly):
        """Insert vital signs data"""
        conn = self.get_connection()
        if not conn:
            return False

        try:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO patient_vitals 
                    (patient_id, heart_rate, blood_pressure_sys, blood_pressure_dia, 
                     temperature, spo2, respiratory_rate, anomaly_score, severity, is_anomaly)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    patient_id, vitals['heart_rate'], vitals['bp_sys'], vitals['bp_dia'],
                    vitals['temperature'], vitals['spo2'], vitals['respiratory_rate'],
                    anomaly_score, severity, is_anomaly
                ))
                conn.commit()
                return True
        except Exception as e:
            print(f"Insert error: {e}")
            return False
        finally:
            conn.close()

    def get_recent_vitals(self, patient_id=None, limit=100):
        """Get recent vitals data"""
        conn = self.get_connection()
        if not conn:
            return pd.DataFrame()

        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                if patient_id:
                    cur.execute("""
                        SELECT * FROM patient_vitals 
                        WHERE patient_id = %s 
                        ORDER BY timestamp DESC LIMIT %s
                    """, (patient_id, limit))
                else:
                    cur.execute("""
                        SELECT * FROM patient_vitals 
                        ORDER BY timestamp DESC LIMIT %s
                    """, (limit,))

                rows = cur.fetchall()
                return pd.DataFrame(rows)
        except Exception as e:
            print(f"Query error: {e}")
            return pd.DataFrame()
        finally:
            conn.close()

    def get_anomaly_stats(self):
        """Get anomaly statistics"""
        conn = self.get_connection()
        if not conn:
            return {}

        try:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT 
                        COUNT(*) as total,
                        SUM(CASE WHEN is_anomaly THEN 1 ELSE 0 END) as anomalies,
                        SUM(CASE WHEN severity = 'HIGH' THEN 1 ELSE 0 END) as high_risk,
                        SUM(CASE WHEN severity = 'MEDIUM' THEN 1 ELSE 0 END) as medium_risk,
                        SUM(CASE WHEN severity = 'LOW' THEN 1 ELSE 0 END) as low_risk
                    FROM patient_vitals
                    WHERE timestamp > NOW() - INTERVAL '24 hours'
                """)
                row = cur.fetchone()
                return {
                    'total': row[0] or 0,
                    'anomalies': row[1] or 0,
                    'high_risk': row[2] or 0,
                    'medium_risk': row[3] or 0,
                    'low_risk': row[4] or 0
                }
        except Exception as e:
            return {}
        finally:
            conn.close()
