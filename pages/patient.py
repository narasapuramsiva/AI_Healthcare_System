import streamlit as st

st.title("👤 Patient Management")

name = st.text_input("Patient Name")
age = st.number_input("Age", 0, 120)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
weight = st.number_input("Weight (kg)", 1.0)
height = st.number_input("Height (cm)", 1.0)

if st.button("Save Patient"):
    st.success(f"Patient {name} saved successfully!")