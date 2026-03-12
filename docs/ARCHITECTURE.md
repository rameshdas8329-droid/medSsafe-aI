# MedSafe AI Architecture

## System Overview

MedSafe AI is a distributed real-time healthcare monitoring system built with modern data streaming and machine learning technologies.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Web Browser │  │  Mobile App  │  │   API Client │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
└─────────┼─────────────────┼─────────────────┼──────────────┘
          │                 │                 │
          └─────────────────┼─────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                    STREAMLIT FRONTEND                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  - Real-time Dashboard                               │  │
│  │  - Interactive Charts (Plotly)                       │  │
│  │  - Alert Management                                  │  │
│  │  - Historical Analytics                              │  │
│  └──────────────────────────────────────────────────────┘  │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                    KAFKA STREAMING LAYER                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Topic: patient_vitals                               │  │
│  │  - Real-time data ingestion                          │  │
│  │  - Multiple consumer groups                          │  │
│  │  - Fault-tolerant message queue                      │  │
│  └──────────────────────────────────────────────────────┘  │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                  PROCESSING LAYER                            │
│  ┌──────────────────┐  ┌──────────────────┐                │
│  │ Anomaly Detector │  │   Data Processor │                │
│  │ (Isolation Forest)│  │                  │                │
│  └────────┬─────────┘  └────────┬─────────┘                │
└───────────┼─────────────────────┼──────────────────────────┘
            │                     │
┌───────────▼─────────────────────▼──────────────────────────┐
│                    STORAGE LAYER                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              PostgreSQL Database                      │  │
│  │  - patient_vitals table                              │  │
│  │  - anomaly_history table                             │  │
│  │  - patients table                                    │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend (Streamlit)
- **Purpose**: User interface for monitoring and analytics
- **Features**: Real-time vitals, Plotly charts, alerts, analytics

### 2. Kafka Streaming
- **Purpose**: Real-time data streaming
- **Topic**: `patient_vitals`

### 3. Anomaly Detection
- **Algorithms**: Isolation Forest + Rule-based fallback
- **Output**: Severity classification (LOW/MEDIUM/HIGH)

### 4. PostgreSQL Database
- **Tables**: patient_vitals, anomaly_history, patients
- **Optimized**: Time-series indexes
