import streamlit as st
import pandas as pd

st.title("🚗 Autonomous BAJA Dashboard")

# Load data
data = pd.read_csv("data.csv")

st.subheader("Raw Data")
st.write(data)

# Sidebar control
st.sidebar.title("⚙️ Controls")

selected = st.sidebar.selectbox(
    "Select Parameter",
    ["speed", "rpm", "temperature"]
)

# Show selected graph
st.subheader(f"{selected.upper()} Graph")
st.line_chart(data[selected])
st.metric("Speed", data["speed"].iloc[-1])
st.metric("RPM", data["rpm"].iloc[-1])
st.metric("Temp", data["temperature"].iloc[-1])