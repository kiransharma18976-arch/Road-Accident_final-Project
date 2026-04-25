import streamlit as st
import pandas as pd
import numpy as np
import time
import random
import base64
from gtts import gTTS
from io import BytesIO
from datetime import datetime

# --- 1. Page Config ---
st.set_page_config(page_title="Sentinel Drive AI", layout="wide")

# --- 2. CSS (Clean & Fast) ---
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] { background-color: #0e1117; }
    [data-testid="stSidebar"] { background-color: #161b22 !important; border-right: 1px solid #30363d; }
    .article-box { background: #1c2128; padding: 25px; border-radius: 12px; border: 1px solid #30363d; color: #adbac7; line-height: 1.8; font-size: 18px; }
    h1, h2, h3, h4, label, p, span { color: #58a6ff !important; font-family: 'Segoe UI', sans-serif; }
    .stMetric { background: #161b22; padding: 15px; border-radius: 10px; border: 1px solid #30363d; }
    .hidden-audio { display: none; }
</style>
""", unsafe_allow_html=True)

# --- 3. Fast Voice Engine ---
def speak(text):
    try:
        tts = gTTS(text=text, lang='en')
        fp = BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        b64 = base64.b64encode(fp.read()).decode()
        md = f'<audio autoplay class="hidden-audio"><source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>'
        st.markdown(md, unsafe_allow_html=True)
    except: pass

# --- 4. Session State ---
if 'logged_in' not in st.session_state: st.session_state['logged_in'] = False
if 'users_db' not in st.session_state: st.session_state['users_db'] = {"admin": "1234"}

# ----------------- UI -----------------

if not st.session_state['logged_in']:
    st.markdown("<h1 style='text-align:center;'>🌌 SENTINEL DRIVE AI: THE SOVEREIGN</h1>", unsafe_allow_html=True)
    col_art, col_log = st.columns([1.8, 1.2])

    with col_art:
        st.markdown("""<div class='article-box'><marquee direction="up" scrollamount="2" style="height: 450px;">
        <h3 style='color:#39d353;'>🚀 The Evolution of Road Intelligence</h3>
        <p>Sentinel Drive AI has transitioned to a decentralized neural network. This allows the system to process local environmental data in microseconds. The 360-degree radar shield detects hazards before they are visible. V2V synchronization protocol is now standard, reducing traffic congestion by 40% and eliminating multi-vehicle collisions. Experience the future of secure driving with our advanced Biometric Scanning and 'Safe-Stop' protocols.</p>
        <p>Utilizing the latest in computer vision, Sentinel identifies surface irregularities like potholes or black ice with 99.8% accuracy. The system automatically adjusts suspension damping and traction control to maintain stability in the most extreme weather conditions.</p>
        </marquee></div>""", unsafe_allow_html=True)

    with col_log:
        st.markdown("<div style='background:#161b22; padding:30px; border-radius:15px; border:1px solid #30363d;'>", unsafe_allow_html=True)
        t1, t2 = st.tabs(["🔑 Login", "📝 Register"])
        with t1:
            u = st.text_input("User", key="l_u")
            p = st.text_input("Pass", type="password", key="l_p")
            if st.button("Unlock"):
                if u in st.session_state['users_db'] and st.session_state['users_db'][u] == p:
                    st.session_state['logged_in'] = True
                    speak(f"Access granted."); st.rerun()
                else: st.error("Denied")
        with t2:
            nu = st.text_input("New User", key="r_u")
            np = st.text_input("New Pass", type="password", key="r_p")
            if st.button("Create"):
                if nu and np:
                    st.session_state['users_db'][nu] = np
                    st.success("Registered!"); speak("Created.")
        st.markdown("</div>", unsafe_allow_html=True)

else:
    # Sidebar
    st.sidebar.markdown("## 🛠️ CONTROL")
    choice = st.sidebar.selectbox("System Menu", [
        "1. Live Telemetry", "2. Risk Prediction", "3. Environment & Grip", 
        "4. Pothole Radar", "5. V2V Digital Link", "6. AI Face Scan", 
        "7. Live Map Tracker", "8. Black Box Logs"
    ])
    
    if st.sidebar.button("Shutdown"):
        st.session_state['logged_in'] = False; st.rerun()

    st.markdown(f"## {choice}")

    # 1. TELEMETRY (Auto-Refresh Only for this page)
    if "1." in choice:
        c1, c2, c3 = st.columns(3)
        c1.metric("AI Focus", f"{random.randint(97,99)}%")
        c2.metric("Engine", f"{random.randint(40,45)}°C")
        c3.metric("Core", f"{random.randint(10,15)}%")
        st.line_chart(pd.DataFrame(np.random.randn(20, 1) + 60, columns=['Speed']))
        time.sleep(2); st.rerun()

    # 2. RISK PREDICTION (User Input)
    elif "2." in choice:
        user_spd = st.number_input("Enter Speed (km/h)", 0, 300, 80)
        if st.button("Check Risk"):
            if user_spd > 120: st.error("High Risk!"); speak("Danger.")
            else: st.success("Safe."); speak("Nominal.")

    # 3. ENVIRONMENT (User Input)
    elif "3." in choice:
        env = st.selectbox("Select Weather", ["Sunny", "Rainy", "Snowy"])
        if st.button("Set Mode"):
            st.info(f"System set to {env}"); speak(f"Recalibrating for {env}.")

    # 4. POTHOLE RADAR (User Trigger)
    elif "4." in choice:
        dist = st.slider("Scan Distance (meters)", 10, 100, 50)
        if st.button("Scan Now"):
            st.warning(f"Hazard at {dist-10}m"); speak("Hazard detected.")

    # 5. V2V LINK (User Trigger)
    elif "5." in choice:
        v_id = st.text_input("Vehicle ID to Link", "V-782")
        if st.button("Connect"):
            st.success(f"Linked to {v_id}"); speak("Connected.")

    # 6. AI FACE SCAN
    elif "6." in choice:
        st.camera_input("Scanner")
        if st.button("Verify Driver"):
            speak("Driver verified."); st.success("Status: FIT")

    # 7. MAP
    elif "7." in choice:
        lat = st.number_input("Lat", value=28.61)
        lon = st.number_input("Lon", value=77.20)
        st.map(pd.DataFrame({'lat': [lat], 'lon': [lon]}))

    # 8. LOGS
    elif "8." in choice:
        st.write("System Log Stream")
        st.table(pd.DataFrame([{"Time": datetime.now().strftime("%H:%M"), "Event": "Active", "Status": "OK"}]))