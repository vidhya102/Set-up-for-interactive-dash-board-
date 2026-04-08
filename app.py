import streamlit as st
import pandas as pd

st.title("🚗 BAJA Dashboard")

# Load data
data = pd.read_csv("data.csv")

# ===== TOP VALUES =====
st.subheader("Live Values")

col1, col2, col3 = st.columns(3)

col1.metric("Speed", data["speed"].iloc[-1])
col2.metric("RPM", data["rpm"].iloc[-1])
col3.metric("Temp", data["temperature"].iloc[-1])

# ===== GRAPHS =====
st.subheader("Graphs")

st.line_chart(data["speed"])
st.line_chart(data["rpm"])
st.line_chart(data["temperature"])

# ===== TABLE =====
st.subheader("Data Table")
st.write(data)