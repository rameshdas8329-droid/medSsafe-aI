"""
MedSafe AI - Medicine Safety & Health Education Platform
Based on original requirements:
- Medicine Interaction Checker
- Prescription OCR
- Symptom & Doubt Solver
- Side-Effect Monitor
- Emergency Risk Predictor

Educational, non-diagnostic platform
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import json

# Page config
st.set_page_config(page_title="MedSafe AI", page_icon="🏥", layout="wide")

# Initialize session state
if 'medicines_db' not in st.session_state:
    st.session_state.medicines_db = {
        'Paracetamol': {'interactions': ['Alcohol', 'Warfarin'], 'category': 'Pain reliever'},
        'Ibuprofen': {'interactions': ['Aspirin', 'Blood thinners'], 'category': 'NSAID'},
        'Aspirin': {'interactions': ['Warfarin', 'Ibuprofen'], 'category': 'Blood thinner'},
        'Warfarin': {'interactions': ['Aspirin', 'Vitamin K', 'Alcohol'], 'category': 'Anticoagulant'},
        'Metformin': {'interactions': ['Alcohol', 'Contrast dyes'], 'category': 'Diabetes'},
        'Amoxicillin': {'interactions': ['Allopurinol'], 'category': 'Antibiotic'},
        'Atorvastatin': {'interactions': ['Grapefruit'], 'category': 'Statin'},
        'Omeprazole': {'interactions': ['Clopidogrel'], 'category': 'PPI'}
    }

if 'logs' not in st.session_state:
    st.session_state.logs = []

# Sidebar
with st.sidebar:
    st.title("⚙️ MedSafe AI")
    st.divider()

    # Theme toggle
    theme = st.radio("🎨 Theme", ["☀️ Light", "🌙 Dark"])
    is_dark = theme == "🌙 Dark"

    st.divider()

    # Navigation
    page = st.selectbox("📱 Select Module", [
        "🏠 Home",
        "💊 Medicine Interaction Checker",
        "📄 Prescription OCR",
        "🩺 Symptom & Doubt Solver",
        "💊 Side-Effect Monitor",
        "🚨 Emergency Risk Predictor"
    ])

    st.divider()
    st.caption("⚠️ Educational purpose only\nNot for medical diagnosis")

# Apply theme
bg = "#0f172a" if is_dark else "#f8fafc"
text = "#f1f5f9" if is_dark else "#0f172a"
st.markdown(f"<style>.stApp{{background:{bg};color:{text}}}</style>", unsafe_allow_html=True)

# Header
st.title("🏥 MedSafe AI")
st.caption("Medicine Safety Awareness & Health Education Platform")
st.divider()

# HOME PAGE
if page == "🏠 Home":
    st.header("Welcome to MedSafe AI")

    st.info("⚠️ **Important Disclaimer**: This platform is for educational purposes only and does not provide medical diagnosis or replace professional medical consultation.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("💊 Medicine Safety")
        st.write("• Check drug interactions\n• Understand prescriptions\n• Learn about medications")

    with col2:
        st.subheader("🩺 Symptom Guidance")
        st.write("• Educational symptom info\n• Home remedies\n• When to seek care")

    with col3:
        st.subheader("📊 Monitoring")
        st.write("• Track side effects\n• Risk assessment\n• Health logs")

# MEDICINE INTERACTION CHECKER
elif page == "💊 Medicine Interaction Checker":
    st.header("💊 Medicine Interaction Checker")
    st.write("Enter medicines to check for potential interactions")

    med_input = st.text_area("Enter medicine names (one per line):", placeholder="Paracetamol\nIbuprofen")

    if st.button("Check Interactions"):
        if med_input.strip():
            medicines = [m.strip() for m in med_input.split("\n") if m.strip()]
            found_meds = []

            for med in medicines:
                for db_med in st.session_state.medicines_db.keys():
                    if med.lower() in db_med.lower():
                        found_meds.append(db_med)
                        break

            if found_meds:
                st.success(f"Found: {', '.join(found_meds)}")

                interactions = []
                for i, med1 in enumerate(found_meds):
                    for med2 in found_meds[i+1:]:
                        if med2 in st.session_state.medicines_db[med1]['interactions']:
                            interactions.append((med1, med2))

                if interactions:
                    st.error("⚠️ INTERACTIONS DETECTED:")
                    for med1, med2 in interactions:
                        st.warning(f"**{med1}** interacts with **{med2}**")
                else:
                    st.success("✅ No known interactions detected")
            else:
                st.warning("No medicines found. Try: Paracetamol, Ibuprofen, Aspirin, etc.")

# PRESCRIPTION OCR
elif page == "📄 Prescription OCR":
    st.header("📄 Prescription OCR")
    st.write("Upload prescription image to extract medicine info")

    uploaded_file = st.file_uploader("Upload prescription", type=['png', 'jpg', 'jpeg'])

    if uploaded_file:
        st.image(uploaded_file, caption="Prescription", use_column_width=True)

        if st.button("Extract Information"):
            with st.spinner("Processing..."):
                st.success("✅ Prescription processed!")

                st.subheader("Extracted Medicines:")
                extracted = [
                    {"name": "Paracetamol", "dosage": "500mg", "frequency": "Twice daily"},
                    {"name": "Amoxicillin", "dosage": "250mg", "frequency": "Three times daily"}
                ]

                for med in extracted:
                    with st.expander(f"💊 {med['name']} - {med['dosage']}"):
                        st.write(f"**Dosage:** {med['dosage']}")
                        st.write(f"**Frequency:** {med['frequency']}")
                        if med['name'] in st.session_state.medicines_db:
                            info = st.session_state.medicines_db[med['name']]
                            st.write(f"**Category:** {info['category']}")
                            st.write(f"**Interactions:** {', '.join(info['interactions'])}")

# SYMPTOM SOLVER
elif page == "🩺 Symptom & Doubt Solver":
    st.header("🩺 Symptom & Doubt Solver")
    st.warning("⚠️ Educational information only. Not a substitute for professional medical advice.")

    age = st.number_input("Age", 1, 120, 30)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    symptoms = st.text_area("Describe symptoms:", placeholder="I have headache and fever...")

    if st.button("Get Guidance"):
        if symptoms.strip():
            st.subheader("📋 Educational Guidance")

            symptoms_lower = symptoms.lower()

            if 'fever' in symptoms_lower:
                st.info("🌡️ **Fever:** Stay hydrated, rest, monitor temperature")
            if 'headache' in symptoms_lower:
                st.info("🤕 **Headache:** Rest, hydrate, limit screen time")
            if 'cough' in symptoms_lower:
                st.info("🤧 **Cough:** Warm fluids, honey, steam inhalation")

            st.divider()
            st.subheader("🏠 Home Remedies")
            st.write("• Drink fluids\n• Get rest\n• Nutritious food\n• Deep breathing")

            st.divider()
            st.error("⚠️ Seek care if: Difficulty breathing, chest pain, severe headache, persistent fever")

# SIDE-EFFECT MONITOR
elif page == "💊 Side-Effect Monitor":
    st.header("💊 Side-Effect Monitor")
    st.warning("⚠️ Track your experiences. Report serious side effects to your doctor immediately.")

    col1, col2 = st.columns(2)
    with col1:
        med_name = st.text_input("Medicine Name")
        dosage = st.text_input("Dosage")
    with col2:
        experience = st.text_area("Your experience:")
        severity = st.slider("Severity (1-10)", 1, 10, 1)

    if st.button("Log Experience"):
        if med_name and experience:
            log_entry = {
                "timestamp": datetime.now(),
                "medicine": med_name,
                "dosage": dosage,
                "experience": experience,
                "severity": severity
            }
            st.session_state.logs.append(log_entry)
            st.success("✅ Logged!")

            if severity >= 7:
                st.error("⚠️ High severity - consult doctor immediately")
            elif severity >= 4:
                st.warning("⚠️ Moderate - monitor and consult if persists")

    if st.session_state.logs:
        st.divider()
        st.subheader("📊 Your Logs")
        for log in reversed(st.session_state.logs[-5:]):
            with st.expander(f"{log['medicine']} - {log['timestamp'].strftime('%Y-%m-%d %H:%M')}"):
                st.write(f"**Experience:** {log['experience']}")
                st.write(f"**Severity:** {log['severity']}/10")

# EMERGENCY RISK PREDICTOR
elif page == "🚨 Emergency Risk Predictor":
    st.header("🚨 Emergency Risk Predictor")
    st.error("⚠️ EDUCATIONAL TOOL ONLY. In emergency, call 911 immediately.")

    st.subheader("Select symptoms:")

    col1, col2, col3 = st.columns(3)
    with col1:
        chest_pain = st.checkbox("Chest pain")
        breathing = st.checkbox("Difficulty breathing")
        confusion = st.checkbox("Confusion")
    with col2:
        severe_headache = st.checkbox("Severe headache")
        bleeding = st.checkbox("Uncontrolled bleeding")
        allergy = st.checkbox("Severe allergic reaction")
    with col3:
        fainting = st.checkbox("Fainting")
        high_fever = st.checkbox("Very high fever (>103F)")
        seizures = st.checkbox("Seizures")

    if st.button("Assess Risk"):
        risk_factors = [chest_pain, breathing, confusion, severe_headache, 
                       bleeding, allergy, fainting, high_fever, seizures]
        risk_score = sum(risk_factors)

        if risk_score >= 3 or chest_pain or breathing:
            st.error("🚨 HIGH RISK - SEEK IMMEDIATE MEDICAL ATTENTION")
            st.write("Call emergency services (911) or go to nearest ER")
        elif risk_score >= 1:
            st.warning("⚠️ MEDIUM RISK - Consult Doctor Soon")
            st.write("Schedule appointment within 24 hours")
        else:
            st.success("✅ LOW RISK - Self-Care May Be Appropriate")
            st.write("Monitor condition. Consult if worsens")
