import os
import base64
import pickle
import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Smart Soil | Agriculture Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- HERO IMAGE ----------------
def get_hero_image():
    image_path = "hero_soil.png"
    if os.path.exists(image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")
    return ""

hero_image = get_hero_image()
hero_background = (
    f'url("data:image/png;base64,{hero_image}")'
    if hero_image else
    'linear-gradient(120deg, #103b2b, #286348)'
)

# ---------------- DESIGN / CSS ----------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

:root {{
    --forest: #073b29;
    --forest2: #105438;
    --emerald: #087044;
    --pale: #eff7e9;
    --cream: #f4f8ef;
    --ink: #123d2b;
    --muted: #64766b;
}}
html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
}}
.stApp {{
    background: var(--cream);
    color: var(--ink);
}}
.block-container {{
    max-width: 1600px;
    padding: 1rem 2.1rem 1.5rem 2.1rem;
}}
header[data-testid="stHeader"] {{
    background: transparent;
}}
[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #063824 0%, #06402b 72%, #052f20 100%);
    border-right: 1px solid rgba(255,255,255,.08);
}}
[data-testid="stSidebar"] > div:first-child {{
    padding: 1.1rem .85rem 1rem .85rem;
}}
[data-testid="stSidebar"] * {{
    color: #f5fbf4;
}}
[data-testid="stSidebar"] hr {{
    border-color: rgba(220,245,224,.24);
    margin: 1.1rem 0;
}}
.brand {{
    text-align: center;
    padding: 8px 0 12px 0;
}}
.brand-mark {{
    font-size: 48px;
    line-height: 1.1;
}}
.brand-title {{
    color: white;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 30px;
    font-weight: 700;
    line-height: 1.15;
}}
.brand-sub {{
    color: #d2e4d5;
    font-family: Georgia, serif;
    font-size: 14px;
    margin-top: 5px;
}}
[data-testid="stSidebar"] [data-testid="stRadio"] label {{
    padding: 9px 11px;
    border-radius: 11px;
    font-weight: 600;
}}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {{
    background: rgba(255,255,255,.10);
}}
.sidebar-bottom {{
    margin-top: 28px;
    padding: 18px 8px 8px 8px;
    text-align: center;
    border-top: 1px solid rgba(220,245,224,.24);
    color: #e3f1e4;
    font-family: Georgia, serif;
    font-style: italic;
    font-size: 16px;
    line-height: 1.45;
}}
.topline {{
    display: flex;
    justify-content: flex-end;
    align-items: center;
    color: #17442f;
    font-size: 13px;
    font-weight: 700;
    padding: 0 5px 9px 5px;
}}
.hero {{
    min-height: 345px;
    border-radius: 22px;
    overflow: hidden;
    display: flex;
    align-items: center;
    padding: 42px 52px;
    margin: 0 0 24px 0;
    background-image:
      linear-gradient(90deg, rgba(4,48,31,.94) 0%,
      rgba(5,54,34,.80) 40%, rgba(5,54,34,.04) 100%),
      {hero_background};
    background-size: cover;
    background-position: center;
    box-shadow: 0 12px 28px rgba(13,57,35,.13);
}}
.hero-content {{
    max-width: 690px;
}}
.hero-pill {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(17,133,76,.72);
    border: 1px solid rgba(207,241,191,.35);
    color: #f4ffeb;
    border-radius: 30px;
    padding: 8px 15px;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: .8px;
    margin-bottom: 16px;
}}
.hero h1 {{
    color: #fff !important;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: clamp(34px, 3.6vw, 52px);
    font-weight: 800;
    line-height: 1.12;
    letter-spacing: -.6px;
    margin: 0 0 13px 0;
}}
.hero h1 span {{
    color: #d9f3ad;
}}
.hero p {{
    color: #f4f8ee;
    font-size: 16px;
    line-height: 1.55;
    max-width: 540px;
    margin: 0 0 18px 0;
}}
.section-title {{
    display: flex;
    align-items: center;
    gap: 11px;
    color: #10452e;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 27px;
    font-weight: 800;
    margin: 8px 0 3px 0;
}}
.section-subtitle {{
    color: #52665a;
    font-size: 14px;
    margin: 0 0 16px 0;
}}
.method-card {{
    height: 190px;
    background: #fff;
    border: 1px solid #e1eadc;
    border-radius: 17px;
    padding: 17px 16px 14px 16px;
    box-shadow: 0 5px 14px rgba(18,65,39,.07);
    position: relative;
    overflow: hidden;
}}
.method-card:before {{
    content: "";
    position: absolute;
    width: 125px;
    height: 125px;
    right: -38px;
    bottom: -64px;
    border-radius: 50%;
    background: #edf7e9;
}}
.method-icon {{
    width: 58px;
    height: 58px;
    border-radius: 50%;
    background: #e6f3dc;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 29px;
    margin-bottom: 10px;
}}
.method-card h3 {{
    color: #123e2b;
    font-size: 17px;
    font-weight: 800;
    margin: 0 0 6px 0;
}}
.method-card p {{
    color: #5e7065;
    font-size: 12px;
    line-height: 1.45;
    margin: 0;
}}
.stButton > button {{
    background: #075333;
    color: white;
    border: none;
    border-radius: 25px;
    min-height: 39px;
    font-size: 13px;
    font-weight: 700;
    box-shadow: 0 3px 8px rgba(7,83,51,.12);
}}
.stButton > button:hover {{
    background: #0b7547;
    color: white;
    border: none;
}}
.stFormSubmitButton > button {{
    background: #075333;
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 44px;
    font-weight: 700;
}}
.page-banner {{
    background: linear-gradient(120deg, #103b2b, #286348);
    color: white;
    border-radius: 17px;
    padding: 24px 28px;
    margin: 5px 0 20px 0;
}}
.page-banner h1 {{
    color: white !important;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 29px;
    margin: 0 0 5px 0;
}}
.page-banner p {{
    color: #e0eee3;
    margin: 0;
}}
.form-panel {{
    background: white;
    border: 1px solid #e1eadc;
    border-radius: 16px;
    padding: 22px;
}}
.result-panel {{
    background: #e9f4e6;
    border: 1px solid #cfe2c9;
    border-radius: 16px;
    padding: 23px;
    text-align: center;
}}
.result-title {{
    color: #5a765e;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.4px;
}}
.result-crop {{
    color: #10452e;
    font-size: 34px;
    font-weight: 800;
    margin: 8px 0;
}}
div[data-testid="stMetric"] {{
    background: white;
    border: 1px solid #e1eadc;
    border-radius: 12px;
    padding: 13px;
}}
div[data-testid="stFileUploader"] {{
    background: white;
    border: 1px dashed #b7cdb8;
    border-radius: 12px;
    padding: 12px;
}}
footer {{visibility: hidden;}}
@media (max-width: 900px) {{
    .block-container {{padding: .8rem 1rem 1rem 1rem;}}
    .hero {{min-height: 300px; padding: 28px 25px;}}
    .hero h1 {{font-size: 34px;}}
    .method-card {{height: auto; min-height: 175px;}}
}}
</style>
""", unsafe_allow_html=True)


# ---------------- MODEL ----------------
@st.cache_resource
def load_crop_model():
    possible_names = [
        "crop_recommendation_model.pkl",
        "crop_recommendation_model(1).pkl",
        "crop_recommendation_model (1).pkl"
    ]
    for filename in possible_names:
        if os.path.exists(filename):
            with open(filename, "rb") as model_file:
                return pickle.load(model_file)
    return None

try:
    crop_model = load_crop_model()
except Exception as model_error:
    crop_model = None


# ---------------- NAVIGATION ----------------
if "active_page" not in st.session_state:
    st.session_state.active_page = "Home"

def go_to(page_name):
    st.session_state.active_page = page_name

with st.sidebar:
    st.markdown("""
    <div class="brand">
      <div class="brand-mark">🌿</div>
      <div class="brand-title">Smart Soil</div>
      <div class="brand-sub">Agriculture Intelligence</div>
    </div>
    <hr>
    """, unsafe_allow_html=True)

    pages = ["Home", "Soil Values Analysis", "Soil Image Analysis", "Camera Capture"]
    st.radio(
        "Navigation",
        pages,
        key="active_page",
        label_visibility="collapsed"
    )

    st.markdown("""
    <div class="sidebar-bottom">
      🌱<br>Smarter Soil.<br>Better Farming.
    </div>
    """, unsafe_allow_html=True)


# ---------------- HOME PAGE ----------------
if st.session_state.active_page == "Home":
    st.markdown("""
    <div class="topline">🌿 &nbsp; Smart Soil &nbsp; | &nbsp; Agriculture Intelligence &nbsp; ☼</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
      <div class="hero-content">
        <div class="hero-pill">🌱 &nbsp; SMART AGRICULTURE PLATFORM</div>
        <h1>Smart Soil Analysis &<br><span>Crop Recommendation</span></h1>
        <p>Analyze your soil using soil values or a soil image and explore crop recommendations.</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-title">🍃 &nbsp; Explore Our Features</div>
    <div class="section-subtitle">Choose an analysis method to explore your soil information.</div>
    """, unsafe_allow_html=True)

    # Three methods are intentionally displayed together on the home screen.
    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown("""
        <div class="method-card">
          <div class="method-icon">🌱</div>
          <h3>Soil Values Analysis</h3>
          <p>Enter nitrogen, phosphorus, potassium and environmental values to get a crop recommendation.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("Start Analysis  →", key="home_values", use_container_width=True,
                  on_click=go_to, args=("Soil Values Analysis",))

    with col2:
        st.markdown("""
        <div class="method-card">
          <div class="method-icon">🖼️</div>
          <h3>Upload Soil Image</h3>
          <p>Select a soil photo from your device to view it for soil texture analysis.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("Upload Image  →", key="home_image", use_container_width=True,
                  on_click=go_to, args=("Soil Image Analysis",))

    with col3:
        st.markdown("""
        <div class="method-card">
          <div class="method-icon">📸</div>
          <h3>Capture Soil Image</h3>
          <p>Use your device camera to take a live picture of your soil sample.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("Open Camera  →", key="home_camera", use_container_width=True,
                  on_click=go_to, args=("Camera Capture",))


# ---------------- SOIL VALUES ----------------
elif st.session_state.active_page == "Soil Values Analysis":
    st.markdown("""
    <div class="page-banner">
      <h1>🌱 Soil Values Analysis</h1>
      <p>Enter your soil and environmental parameters to receive a crop recommendation.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="form-panel">', unsafe_allow_html=True)
    st.subheader("Soil & Environmental Parameters")

    with st.form("soil_values_form"):
        left, right = st.columns(2)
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
            st.error("Crop model could not be loaded. Check that its .pkl file is in the GitHub repository beside app.py.")
        else:
            try:
                model_input = np.array([[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]])
                prediction = crop_model.predict(model_input)[0]
                st.markdown(f"""
                <div class="result-panel">
                  <div class="result-title">RECOMMENDED CROP</div>
                  <div class="result-crop">🌾 {str(prediction).replace('_', ' ').title()}</div>
                  <div style="color:#5a765e;">Based on the seven soil parameters you entered.</div>
                </div>
                """, unsafe_allow_html=True)
                st.subheader("Your Input Summary")
                st.dataframe(pd.DataFrame({
                    "Parameter": ["Nitrogen (N)", "Phosphorus (P)", "Potassium (K)",
                                  "Temperature (°C)", "Humidity (%)", "Soil pH", "Rainfall (mm)"],
                    "Value": [nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]
                }), use_container_width=True, hide_index=True)
            except Exception as prediction_error:
                st.error(f"Prediction error: {prediction_error}")


# ---------------- SOIL IMAGE UPLOAD ----------------
elif st.session_state.active_page == "Soil Image Analysis":
    st.markdown("""
    <div class="page-banner">
      <h1>🖼️ Upload Soil Image</h1>
      <p>Select a soil photo from your device for soil texture analysis.</p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_image = st.file_uploader("Choose a soil image", type=["jpg", "jpeg", "png"])
    if uploaded_image is not None:
        soil_image = Image.open(uploaded_image).convert("RGB")
        st.image(soil_image, caption="Uploaded Soil Image", use_container_width=True)
        st.success("Image uploaded successfully.")

    st.info("The soil texture classifier still needs to be connected before image predictions can be displayed.")


# ---------------- CAMERA CAPTURE ----------------
elif st.session_state.active_page == "Camera Capture":
    st.markdown("""
    <div class="page-banner">
      <h1>📸 Capture Soil Image</h1>
      <p>Use your device camera to take a picture of your soil sample.</p>
    </div>
    """, unsafe_allow_html=True)

    camera_image = st.camera_input("Take a picture of your soil")
    if camera_image is not None:
        soil_image = Image.open(camera_image).convert("RGB")
        st.image(soil_image, caption="Captured Soil Image", use_container_width=True)
        st.success("Soil image captured successfully.")

    st.info("The soil texture classifier still needs to be connected before image predictions can be displayed.")
