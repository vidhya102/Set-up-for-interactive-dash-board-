import streamlit as st
import pandas as pd

data = pd.read_csv("data.csv")

st.title("📊 Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Speed", data["speed"].iloc[-1])
col2.metric("RPM", data["rpm"].iloc[-1])
col3.metric("Temp", data["temperature"].iloc[-1])