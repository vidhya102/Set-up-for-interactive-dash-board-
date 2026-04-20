import time
import streamlit as st
import pandas as pd

# Title
st.title("🚗 BAJA Interactive Dashboard")

# Load data
data = pd.read_csv("data.csv")

# ===== TOP METRICS =====
col1, col2, col3 = st.columns(3)

col1.metric("Speed", data["speed"].iloc[-1])
col2.metric("RPM", data["rpm"].iloc[-1])
col3.metric("Temp", data["temperature"].iloc[-1])

# ===== SIDEBAR CONTROLS =====
st.sidebar.title("Controls")

# 1. Dropdown
option = st.sidebar.selectbox(
    "Select Parameter",
    ["speed", "rpm", "temperature"]
)

# 2. Slider
range_value = st.sidebar.slider(
    "Select Data Range",
    0,
    len(data),
    (0, len(data))
)

# 3. Filter Data (VERY IMPORTANT LINE)
filtered_data = data.iloc[range_value[0]:range_value[1]]

# 4. Input Box
threshold = st.sidebar.number_input(
    "Enter Alert Threshold",
    value=50
)

# ===== GRAPH =====
st.subheader(f"{option.upper()} Graph")
st.line_chart(filtered_data[option])

# ===== ALERT =====
if filtered_data[option].iloc[-1] > threshold:
    st.warning(f"{option.upper()} is above threshold!")

# ===== AUTO REFRESH =====
time.sleep(1)
st.rerun()