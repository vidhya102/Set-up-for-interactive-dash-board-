# ✅ Imports FIRST
import streamlit as st
import pandas as pd
import os

# ✅ Title
st.title("🚗 BAJA Dashboard")
st.markdown("### Real-time Vehicle Monitoring")

# ✅ CSS (ONLY ONCE)
st.markdown("""
<style>
.metric-card {
    background: linear-gradient(135deg, #1f1f1f, #2c2c2c);
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 0px 15px rgba(255,75,75,0.4);
    color: white;
}
.metric-card:hover {
    transform: scale(1.05);
    transition: 0.3s;
}
</style>
""", unsafe_allow_html=True)

# ✅ Load data
base_dir = os.path.dirname(os.path.dirname(__file__))
data = pd.read_csv(os.path.join(base_dir, "data.csv"))

filtered_data = data

# ✅ Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        🚗
        <h2>{filtered_data['speed'].iloc[-1]}</h2>
        <p>Speed</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        ⚙️
        <h2>{filtered_data['rpm'].iloc[-1]}</h2>
        <p>RPM</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        🌡️
        <h2>{filtered_data['temperature'].iloc[-1]}</h2>
        <p>Temperature</p>
    </div>
    """, unsafe_allow_html=True)