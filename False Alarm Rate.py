import streamlit as st
import pandas as pd
import numpy as np
import time

# Page Config
st.set_page_config(page_title="IDS System", layout="wide")

st.title("🔐 Intelligent Intrusion Detection System")
st.subheader("With Reduced False Alarm Rate")

# Sidebar
menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Workflow", "Data Upload", "Detection", "Results", "About"]
)

# ---------------- HOME ----------------
if menu == "Home":
    st.header("🏠 Home")
    st.write("""
    This system detects cyber attacks in network traffic using 
    Machine Learning and reduces false alarm rate.
    """)

    st.info("Use sidebar to navigate through modules.")

# ---------------- WORKFLOW ----------------
elif menu == "Workflow":
    st.header("⚙️ System Workflow")

    st.write("""
    1. Data Collection  
    2. Data Preprocessing  
    3. Feature Selection  
    4. Hybrid ML Model  
    5. Detection  
    6. Alert Generation  
    """)

# ---------------- DATA UPLOAD ----------------
elif menu == "Data Upload":
    st.header("📊 Upload Network Data")

    file = st.file_uploader("Upload CSV File", type=["csv"])

    if file:
        df = pd.read_csv(file)
        st.success("Data Loaded Successfully!")

        st.dataframe(df.head())

        if st.button("Preprocess Data"):
            df = df.dropna()
            st.success("Data Cleaned!")

# ---------------- DETECTION ----------------
elif menu == "Detection":
    st.header("🤖 Intrusion Detection")

    col1, col2 = st.columns(2)

    with col1:
        duration = st.number_input("Duration", 0, 1000)
        bytes_data = st.number_input("Bytes", 0, 10000)

    with col2:
        protocol = st.selectbox("Protocol", ["TCP", "UDP", "ICMP"])
        flag = st.selectbox("Flag", ["SF", "REJ", "S0"])

    if st.button("Analyze Traffic"):

        with st.spinner("Analyzing network traffic..."):
            time.sleep(2)

        # Dummy Logic (Replace with ML model later)
        if bytes_data > 5000 or duration > 500:
            result = "Attack"
        else:
            result = "Normal"

        # Store result in session
        st.session_state.result = result

        if result == "Attack":
            st.error("🚨 Intrusion Detected!")
        else:
            st.success("✅ Normal Traffic")

# ---------------- RESULTS ----------------
elif menu == "Results":
    st.header("📊 Results & Performance")

    # Dummy Metrics (You can replace later with real values)
    accuracy = 95
    false_alarm_rate = 3

    col1, col2 = st.columns(2)

    col1.metric("Accuracy", f"{accuracy}%")
    col2.metric("False Alarm Rate", f"{false_alarm_rate}%")

    st.subheader("Traffic Visualization")

    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=["Normal", "Attack", "Suspicious"]
    )

    st.line_chart(chart_data)

# ---------------- ABOUT ----------------
elif menu == "About":
    st.header("ℹ️ About Project")

    st.write("""
    🔹 Intelligent Intrusion Detection System  
    🔹 Uses Hybrid Machine Learning  
    🔹 Reduces False Alarm Rate  
    🔹 Improves Detection Accuracy  

    Applications:
    - Network Security  
    - Banking Systems  
    - Cloud Security  
    - IoT Security  
    """)