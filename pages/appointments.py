import streamlit as st

st.title("📅 Appointment Scheduling")

patient_name = st.text_input("Patient Name")
doctor_name = st.text_input("Doctor Name")
appointment_date = st.date_input("Appointment Date")

if st.button("Book Appointment"):
    st.success("Appointment booked successfully!")