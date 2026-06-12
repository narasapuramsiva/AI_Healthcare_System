import streamlit as st

st.title("🤖 Disease Prediction")

age = st.number_input("Age", 1, 120)
glucose = st.number_input("Glucose Level", 0)
bmi = st.number_input("BMI", 0.0)

if st.button("Predict Disease"):

    if glucose > 140:
        st.error("⚠️ High Diabetes Risk")
    else:
        st.success("✅ Low Diabetes Risk")