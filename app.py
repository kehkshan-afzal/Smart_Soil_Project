import os
import pickle
import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Smart Soil | Agriculture Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- THEME --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --forest: #103b2b;
    --forest-dark: #092f22;
    --green: #26764b;
    --lime: #d8f4a4;
    --cream: #f5f8f1;
    --muted: #68796e;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: var(--cream);
    color: #20382b;
}
.block-container {
    max-width: 1450px;
    padding: 1.35rem 2rem 3rem 2rem;
}
header[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d3828 0%, #123f2d 72%, #0a3022 100%);
    border-right: 1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}
[data-testid="stSidebar"] * {
    color: #f6fbf5;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 12px;
    padding: 10px 12px;
    font-weight: 600;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255,255,255,.09);
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,.2);
}
.sidebar-brand {
    padding: 10px 8px 24px 8px;
}
.sidebar-brand .logo {
    font-size: 35px;
    line-height: 1.2;
}
.sidebar-brand .name {
    font-size: 27px;
    line-height: 1.1;
    font-weight: 800;
    letter-spacing: -.8px;
}
.sidebar-brand .sub {
    color: #c6dfc9;
    font-size: 12px;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-top: 7px;
}
.sidebar-footer {
    margin-top: 55px;
    padding: 22px 8px;
    border-top: 1px solid rgba(255,255,255,.18);
    color: #d8ead9;
    font-family: Georgia, serif;
    font-style: italic;
    text-align: center;
    line-height: 1.5;
}
.topbar {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 10px;
    color: #214b35;
    font-size: 13px;
    font-weight: 700;
    padding: 0 5px 13px 5px;
}
.hero {
    position: relative;
    min-height: 385px;
    border-radius: 22px;
    overflow: hidden;
    display: flex;
    align-items: center;
    padding: 48px 54px;
    margin: 3px 0 28px 0;
    background:
      linear-gradient(90deg, rgba(5,48,31,.96) 0%,
      rgba(8,55,34,.83) 39%, rgba(8,55,34,.20) 100%),
      url("https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=2000&q=90");
    background-size: cover;
    background-position: center;
    box-shadow: 0 14px 35px rgba(17,61,39,.13);
}
.hero-content {
    position: relative;
    z-index: 1;
    max-width: 690px;
}
.hero-pill {
    display: inline-block;
    color: #f1f8eb;
    background: rgba(255,255,255,.10);
    border: 1px solid rgba(220,245,204,.35);
    border-radius: 30px;
    padding: 8px 15px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 18px;
}
.hero h1 {
    color: #fff !important;
    font-size: clamp(34px, 4vw, 54px);
    line-height: 1.12;
    font-weight: 800;
    letter-spacing: -1.2px;
    margin: 0 0 15px 0;
}
.hero h1 span {
    color: var(--lime);
}
.hero p {
    color: #f1f6ee;
    font-size: 17px;
    line-height: 1.55;
    max-width: 560px;
    margin: 0 0 22px 0;
}
.section-heading {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #123e2b;
    font-size: 25px;
    font-weight: 800;
    margin: 22px 0 15px 2px;
}
.section-heading .leaf {
    font-size: 28px;
}
.feature-card {
    position: relative;
    min-height: 180px;
    background: #fff;
    border: 1px solid #e2eae0;
    border-radius: 18px;
    padding: 24px 23px;
    box-shadow: 0 5px 16px rgba(21,60,37,.055);
    overflow: hidden;
}
.feature-card:after {
    content: "✧";
    position: absolute;
    right: 18px;
    bottom: -26px;
    color: #e7f2e4;
    font-size: 100px;
}
.feature-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 70px;
    height: 70px;
    border-radius: 50%;
    background: #e8f5dc;
    font-size: 34px;
    margin-bottom: 13px;
}
.feature-card h3 {
    color: #123e2b;
    font-size: 20px;
    font-weight: 800;
    margin: 0 0 8px 0;
}
.feature-card p {
    color: #68796e;
    font-size: 14px;
    line-height: 1.55;
    min-height: 45px;
    margin: 0;
}
.step-card {
    display: flex;
    align-items: center;
    gap: 15px;
    min-height: 94px;
    padding: 17px;
    background: #fff;
    border: 1px solid #e2eae0;
    border-radius: 16px;
    box-shadow: 0 4px 14px rgba(21,60,37,.045);
}
.step-number {
    flex: 0 0 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    background: #10442e;
    color: white;
    font-size: 19px;
    font-weight: 800;
}
.step-card strong {
    color: #183b2a;
    font-size: 15px;
}
.step-card small {
    color: #68796e;
    font-size: 12px;
}
.page-intro {
    background: linear-gradient(120deg, #103b2b, #286348);
    color: white;
    padding: 28px 32px;
    border-radius: 18px;
    margin: 6px 0 22px 0;
}
.page-intro h1 {
    color: white !important;
    font-size: 30px;
    margin: 0 0 7px 0;
}
.page-intro p {
    color: #e0eee3;
    margin: 0;
}
.form-card {
    background: #fff;
    border: 1px solid #e2eae0;
    border-radius: 17px;
    padding: 25px;
    box-shadow: 0 5px 16px rgba(21,60,37,.045);
}
.result-card {
    background: #eaf4e8;
    border: 1px solid #cfe2ca;
    border-radius: 17px;
    padding: 26px;
    text-align: center;
}
.result-kicker {
    color: #55745d;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
}
.result-crop {
    color: #12452e;
    font-size: 37px;
    font-weight: 800;
    margin: 8px 0;
}
.stButton > button, .stFormSubmitButton > button {
    background: #17613d;
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
    min-height: 43px;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: #0c432b;
    color: white;
    border: 0;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e2eae0;
    border-radius: 13px;
    padding: 14px;
}
div[data-testid="stFileUploader"] {
    background: #fbfcf9;
    border: 1px dashed #b7cbb9;
    border-radius: 13px;
    padding: 12px;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
}
.stTabs [data-baseweb="tab"] {
    background: #eaf1e8;
    border-radius: 9px 9px 0 0;
    padding: 10px 18px;
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# -------------------- MODEL --------------------
@st.cache_resource
def load_crop_model():
    model_path = "crop_recommendation_model.pkl"
    if not os.path.exists(model_path):
        return None
    with open(model_path, "rb") as f:
        return pickle.load(f)

try:
    crop_model = load_crop_model()
except Exception:
    crop_model = None


# -------------------- NAVIGATION --------------------
if "page" not in st.session_state:
    st.session_state.page = "Home"

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
      <div class="logo">🌱</div>
      <div class="name">Smart Soil</div>
      <div class="sub">Agriculture Intelligence</div>
    </div>
    <hr>
    """, unsafe_allow_html=True)

    page_options = [
        "Home",
        "Soil Values Analysis",
        "Soil Image Analysis",
        "About Project"
    ]
    selected = st.radio(
        "Navigation",
        page_options,
        index=page_options.index(st.session_state.page),
        label_visibility="collapsed"
    )
    st.session_state.page = selected

    st.markdown("""
    <div class="sidebar-footer">
      🌱<br>
      Smarter Soil.<br>Better Farming.
    </div>
    """, unsafe_allow_html=True)


# -------------------- HOME --------------------
if st.session_state.page == "Home":
    st.markdown("""
    <div class="topbar">🌿 &nbsp; Smart Soil &nbsp; | &nbsp; Agriculture Intelligence</div>
    <div class="hero">
      <div class="hero-content">
        <div class="hero-pill">🌿 &nbsp; SMART AGRICULTURE PLATFORM</div>
        <h1>Smart Soil Analysis &<br><span>Crop Recommendation</span></h1>
        <p>Analyze your soil using soil values or a soil image and explore crop recommendations.</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-heading"><span class="leaf">🌿</span> Explore Our Features</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="large")
    with c1:
        st.markdown("""
        <div class="feature-card">
          <div class="feature-icon">🧪</div>
          <h3>Soil Values Analysis</h3>
          <p>Enter nitrogen, phosphorus, potassium and environmental parameters to get a crop recommendation.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Analyze Soil  →", key="go_values", use_container_width=True):
            st.session_state.page = "Soil Values Analysis"
            st.rerun()

    with c2:
        st.markdown("""
        <div class="feature-card">
          <div class="feature-icon">📷</div>
          <h3>Soil Image Analysis</h3>
          <p>Upload a soil image or capture one using your camera for soil texture analysis.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Analyze Image  →", key="go_image", use_container_width=True):
            st.session_state.page = "Soil Image Analysis"
            st.rerun()

    st.markdown('<div class="section-heading"><span class="leaf">🌱</span> How It Works</div>', unsafe_allow_html=True)
    s1, s2, s3 = st.columns(3, gap="medium")
    for col, num, title, desc in [
        (s1, "01", "Choose Method", "Select numerical or image analysis."),
        (s2, "02", "Provide Information", "Enter soil values or upload an image."),
        (s3, "03", "View Results", "Explore your available analysis results.")
    ]:
        with col:
            st.markdown(f"""
            <div class="step-card">
              <div class="step-number">{num}</div>
              <div><strong>{title}</strong><br><small>{desc}</small></div>
            </div>
            """, unsafe_allow_html=True)


# -------------------- NUMERIC ANALYSIS --------------------
elif st.session_state.page == "Soil Values Analysis":
    st.markdown("""
    <div class="page-intro">
      <h1>🌿 Soil Values Analysis</h1>
      <p>Enter the soil and environmental parameters to receive a crop recommendation.</p>
    </div>
    """, unsafe_allow_html=True)

    with st.container():
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        st.subheader("Soil & Environmental Parameters")

        with st.form("soil_form"):
            left, right = st.columns(2, gap="large")
            with left:
                nitrogen = st.number_input("Nitrogen (N)", min_value=0.0, value=90.0)
                phosphorus = st.number_input("Phosphorus (P)", min_value=0.0, value=42.0)
                potassium = st.number_input("Potassium (K)", min_value=0.0, value=43.0)
                temperature = st.number_input("Temperature (°C)", value=20.8)
            with right:
                humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=82.0)
                ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
                rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=202.0)

            submitted = st.form_submit_button("Get Crop Recommendation  →", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if submitted:
        if crop_model is None:
            st.error("Crop model file not found. Check that crop_recommendation_model.pkl is in the same GitHub repository as app.py.")
        else:
            try:
                values = np.array([[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]])
                prediction = crop_model.predict(values)[0]
                st.markdown(f"""
                <div class="result-card">
                  <div class="result-kicker">RECOMMENDED CROP</div>
                  <div class="result-crop">🌱 {str(prediction).replace('_', ' ').title()}</div>
                  <div style="color:#55745d;">Recommendation based on the seven soil parameters entered.</div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("### Soil Analysis Summary")
                summary = pd.DataFrame({
                    "Parameter": ["Nitrogen (N)", "Phosphorus (P)", "Potassium (K)", "Temperature (°C)", "Humidity (%)", "Soil pH", "Rainfall (mm)"],
                    "Value": [nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]
                })
                st.dataframe(summary, use_container_width=True, hide_index=True)
            except Exception as e:
                st.error(f"Prediction could not be completed: {e}")


# -------------------- IMAGE ANALYSIS --------------------
elif st.session_state.page == "Soil Image Analysis":
    st.markdown("""
    <div class="page-intro">
      <h1>📷 Soil Image Analysis</h1>
      <p>Upload a soil photo or capture a new image using your device camera.</p>
    </div>
    """, unsafe_allow_html=True)

    upload_tab, camera_tab = st.tabs(["📁 Upload Image", "📸 Capture Image"])
    with upload_tab:
        uploaded = st.file_uploader("Choose a soil image", type=["jpg", "jpeg", "png"])
        if uploaded:
            img = Image.open(uploaded).convert("RGB")
            st.image(img, caption="Uploaded Soil Image", use_container_width=True)
            st.success("Image uploaded successfully.")
    with camera_tab:
        captured = st.camera_input("Take a picture of your soil")
        if captured:
            img = Image.open(captured).convert("RGB")
            st.image(img, caption="Captured Soil Image", use_container_width=True)
            st.success("Image captured successfully.")

    st.info("Soil texture prediction will appear here once the image classification model is connected and tested.")


# -------------------- ABOUT --------------------
elif st.session_state.page == "About Project":
    st.markdown("""
    <div class="page-intro">
      <h1>🌱 About Smart Soil</h1>
      <p>Technology for smarter and more informed agricultural decisions.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Project Overview")
    st.write(
        "Smart Soil Analysis & Crop Recommendation System combines numerical soil "
        "analysis for crop recommendation with an image-based soil texture analysis feature."
    )

    st.markdown("### Technologies Used")
    a, b, c = st.columns(3)
    for col, title, detail in [
        (a, "Python", "Application development"),
        (b, "Machine Learning", "Crop recommendation and soil image classification"),
        (c, "Streamlit", "Interactive web application")
    ]:
        with col:
            st.markdown(f"""
            <div class="feature-card">
              <div class="feature-icon">🌿</div>
              <h3>{title}</h3>
              <p>{detail}</p>
            </div>
            """, unsafe_allow_html=True)
