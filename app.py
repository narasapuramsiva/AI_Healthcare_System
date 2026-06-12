import streamlit as st
import pandas as pd
import numpy as np
import os

# Page Configuration
st.set_page_config(
    page_title="AI Healthcare System",
    page_icon="🏥",
    layout="wide"
)

# Load CSS
if os.path.exists("assets/style.css"):
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

from PIL import Image

try:
    if os.path.exists("assets/hospital_logo.png"):
        logo = Image.open("assets/hospital_logo.png")
        st.image(logo, width=250)
except:
    st.warning("Hospital logo image is invalid.")

try:
    if os.path.exists("assets/banner.jpeg"):
        banner = Image.open("assets/banner.jpeg")
        banner = banner.resize((1500, 400))
        st.image(banner)

except:
    st.warning("Banner image is invalid.")
# Models (Temporary)
disease_model = None
outcome_model = None
resource_model = None

# Title
st.title("🏥 AI-Powered Healthcare Prediction & Resource Management System")
st.markdown("---")

# Sidebar
menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Home",
        "Patient Management",
        "Doctor Management",
        "Appointment Scheduling",
        "Disease Prediction",
        "Patient Outcome Prediction",
        "Resource Prediction",
        "Bed Management",
        "Resource Management",
        "Analytics Dashboard"
    ]
)

# Home
if menu == "Home":

    st.header("Welcome to AI Healthcare System")

    st.write("""
    This platform helps hospitals:
    - Predict diseases using AI
    - Manage patients and doctors
    - Schedule appointments
    - Monitor bed availability
    - Optimize resources
    - Generate healthcare analytics
    """)

# Patient Management
elif menu == "Patient Management":

    st.header("👤 Patient Management")

    name = st.text_input("Patient Name")
    age = st.number_input("Age", 0, 120)
    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    if st.button("Save Patient"):
        st.success(
            f"Patient {name} added successfully!"
        )

# Doctor Management
elif menu == "Doctor Management":

    st.header("🩺 Doctor Management")

    doctor_name = st.text_input(
        "Doctor Name"
    )

    specialization = st.text_input(
        "Specialization"
    )

    if st.button("Add Doctor"):
        st.success(
            f"Doctor {doctor_name} added successfully!"
        )

# Appointment Scheduling
elif menu == "Appointment Scheduling":

    st.header("📅 Appointment Scheduling")

    patient = st.text_input(
        "Patient Name"
    )

    doctor = st.text_input(
        "Doctor Name"
    )

    date = st.date_input(
        "Appointment Date"
    )

    if st.button("Book Appointment"):
        st.success(
            "Appointment booked successfully!"
        )

# Disease Prediction
elif menu == "Disease Prediction":

    st.header("🤖 AI Disease Prediction")

    age = st.number_input(
        "Age",
        1,
        120
    )

    glucose = st.number_input(
        "Glucose Level",
        0
    )

    bmi = st.number_input(
        "BMI",
        0.0
    )

    if st.button("Predict Disease"):

        if glucose > 140 or bmi > 30:
            st.error(
                "⚠️ High Diabetes Risk"
            )

        else:
            st.success(
                "✅ Low Diabetes Risk"
            )

# Patient Outcome Prediction
elif menu == "Patient Outcome Prediction":

    st.header(
        "🏥 Patient Outcome Prediction"
    )

    age = st.number_input(
        "Patient Age",
        1,
        120
    )

    severity = st.slider(
        "Severity Level",
        1,
        5
    )

    if st.button(
        "Predict Recovery Days"
    ):

        days = severity * 3

        st.success(
            f"Estimated Recovery Time: {days} Days"
        )

# Resource Prediction
elif menu == "Resource Prediction":

    st.header(
        "📈 Resource Requirement Prediction"
    )

    patients = st.number_input(
        "Expected Number of Patients",
        min_value=1
    )

    if st.button(
        "Predict Beds Needed"
    ):

        beds = int(
            patients * 0.45
        )

        st.success(
            f"Estimated Beds Required: {beds}"
        )

# Bed Management
elif menu == "Bed Management":

    st.header("🛏️ Bed Management")

    total_beds = 100
    occupied_beds = 65
    available_beds = total_beds - occupied_beds

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Beds",
            total_beds
        )

    with col2:
        st.metric(
            "Occupied Beds",
            occupied_beds
        )

    with col3:
        st.metric(
            "Available Beds",
            available_beds
        )

# Resource Management
elif menu == "Resource Management":

    st.header(
        "⚙️ Resource Management"
    )

    resources = pd.DataFrame({
        "Resource": [
            "Ventilators",
            "Oxygen Units",
            "Wheelchairs",
            "ICU Beds"
        ],
        "Available": [
            15,
            50,
            30,
            10
        ]
    })

    st.dataframe(
        resources,
        use_container_width=True
    )

# Analytics Dashboard
elif menu == "Analytics Dashboard":

    st.header(
        "📊 Analytics Dashboard"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Patients",
            1250
        )

        st.metric(
            "Doctors",
            85
        )

    with col2:
        st.metric(
            "Appointments Today",
            120
        )

        st.metric(
            "Bed Occupancy",
            "65%"
        )

    st.subheader(
        "Patient Statistics"
    )

    chart_data = pd.DataFrame({
        "Patients": [
            100,
            150,
            200,
            180,
            250
        ]
    })

    st.bar_chart(chart_data)