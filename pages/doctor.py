import streamlit as st

st.title("🩺 Doctor Management")

doctor_name = st.text_input("Doctor Name")
specialization = st.text_input("Specialization")
experience = st.number_input("Experience (Years)", 0)

if st.button("Add Doctor"):
    st.success(f"Doctor {doctor_name} added successfully!")