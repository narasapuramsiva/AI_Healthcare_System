import streamlit as st
import pandas as pd

st.title("⚙️ Resource Management")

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

st.dataframe(resources)

st.subheader("Bed Status")

total_beds = 100
occupied_beds = 65
available_beds = total_beds - occupied_beds

st.metric("Total Beds", total_beds)
st.metric("Occupied Beds", occupied_beds)
st.metric("Available Beds", available_beds)