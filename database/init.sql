-- MedSafe AI Database Initialization

-- Create tables
CREATE TABLE IF NOT EXISTS patients (
    patient_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100),
    age INTEGER,
    gender VARCHAR(10),
    medical_history TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS patient_vitals (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(50) REFERENCES patients(patient_id),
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
);

CREATE TABLE IF NOT EXISTS anomaly_history (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(50) REFERENCES patients(patient_id),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    vital_type VARCHAR(50),
    value FLOAT,
    severity VARCHAR(20),
    description TEXT,
    acknowledged BOOLEAN DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS alerts (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(50) REFERENCES patients(patient_id),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    alert_type VARCHAR(50),
    severity VARCHAR(20),
    message TEXT,
    acknowledged BOOLEAN DEFAULT FALSE
);

-- Create indexes
CREATE INDEX idx_vitals_patient ON patient_vitals(patient_id);
CREATE INDEX idx_vitals_timestamp ON patient_vitals(timestamp);
CREATE INDEX idx_vitals_anomaly ON patient_vitals(is_anomaly) WHERE is_anomaly = TRUE;
CREATE INDEX idx_anomaly_history_patient ON anomaly_history(patient_id);
CREATE INDEX idx_alerts_patient ON alerts(patient_id);
CREATE INDEX idx_alerts_timestamp ON alerts(timestamp);

-- Insert sample patients
INSERT INTO patients (patient_id, name, age, gender, medical_history) VALUES
('PAT-001', 'John Doe', 45, 'Male', 'Hypertension'),
('PAT-002', 'Jane Smith', 32, 'Female', 'None'),
('PAT-003', 'Bob Johnson', 67, 'Male', 'Diabetes, Heart Disease'),
('PAT-004', 'Alice Brown', 28, 'Female', 'Asthma'),
('PAT-005', 'Charlie Wilson', 55, 'Male', 'None')
ON CONFLICT (patient_id) DO NOTHING;
