import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Seismic Visualization", layout="wide")

st.title("📊 Seismic Data Visualization App")
st.markdown("""
### Welcome to the Seismic Visualization Application

This app allows you to visualize and analyze seismic data in SEG-Y format.

**Features:**
- Load and display SEG-Y files
- Interactive seismic section visualization
- Trace analysis
- Statistical information
""")

# Tambahkan sidebar
with st.sidebar:
    st.header("Controls")
    st.write("Upload your SEG-Y file to get started")
    
    # Simulate some data for testing
    if st.button("Generate Test Plot"):
        fig, ax = plt.subplots(figsize=(10, 6))
        x = np.linspace(0, 10, 100)
        y = np.sin(x)
        ax.plot(x, y)
        ax.set_xlabel("Trace")
        ax.set_ylabel("Amplitude")
        ax.set_title("Test Seismic Trace")
        st.pyplot(fig)

st.success("✅ Application is running correctly!")
st.info("To use full features, make sure you have the complete project files.")
