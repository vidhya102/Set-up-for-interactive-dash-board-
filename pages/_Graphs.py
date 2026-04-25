import streamlit as st
import pandas as pd

data = pd.read_csv("data.csv")

st.title("📈 Graph View")

option = st.selectbox("Select Parameter", ["speed", "rpm", "temperature"])

st.line_chart(data[option])