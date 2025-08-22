import streamlit as st
import pandas as pd
import os

st.title("📌 Smart Attendance System")

if st.button("Show Attendance Records"):
    if os.path.exists("attendance/attendance.csv"):
        df = pd.read_csv("attendance/attendance.csv")
        st.dataframe(df)
    else:
        st.warning("No attendance records found!")
