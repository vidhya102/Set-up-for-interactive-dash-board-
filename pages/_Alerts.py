import streamlit as st
import pandas as pd

data = pd.read_csv("data.csv")

st.title("⚠️ Alerts")

option = st.selectbox("Select Parameter", ["speed", "rpm", "temperature"])
threshold = st.number_input("Enter Threshold", value=50)

if data[option].iloc[-1] > threshold:
    st.error(f"{option.upper()} is above threshold!")
else:
    st.success("All values are normal")