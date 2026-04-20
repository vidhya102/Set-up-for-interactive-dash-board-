import time
import streamlit as st
import pandas as pd
if "data_index" not in st.session_state:
    st.session_state.data_index = 0


# Title
st.title("🚗 BAJA Interactive Dashboard")

# Load data
data = pd.read_csv("data.csv")

# Simulate live data (increment index)
st.session_state.data_index += 1
if st.session_state.data_index >= len(data):
    st.session_state.data_index = 0

live_data = data.iloc[:st.session_state.data_index+1]

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Speed", live_data["speed"].iloc[-1])
col2.metric("RPM", live_data["rpm"].iloc[-1])
col3.metric("Temp", live_data["temperature"].iloc[-1])
# Sidebar
st.sidebar.title("Controls")

option = st.sidebar.selectbox(
    "Select Parameter",
    ["speed", "rpm", "temperature"]
)

range_value = st.sidebar.slider(
    "Select Data Range",
    0,
    len(data),
    (0, len(data))
)

filtered_data = live_data.iloc[range_value[0]:range_value[1]]

threshold = st.sidebar.number_input(
    "Enter Alert Threshold",
    value=50
)

# Graph
st.subheader(f"{option.upper()} Graph")
st.line_chart(filtered_data[option])

# Alert
if filtered_data[option].iloc[-1] > threshold:
    st.warning(f"{option.upper()} is above threshold!")

# Refresh
time.sleep(1)
st.rerun()
