
import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
from PIL import Image

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Smart Soil | Crop Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= PROFESSIONAL DESIGN =================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F8F5;
    color: #253A30;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #12352B;
}

[data-testid="stSidebar"] * {
    color: #F5F8F5 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #426052;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    font-size: 15px;
}

/* BRAND */
.brand-name {
    color: white;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -0.7px;
}

.brand-caption {
    color: #B9D3C3;
    font-size: 11px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* HERO */
.hero {
    min-height: 390px;
    padding: 55px 48px;
    border-radius: 22px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    background:
        linear-gradient(
            90deg,
            rgba(18,53,43,0.94) 0%,
            rgba(18,53,43,0.78) 48%,
            rgba(18,53,43,0.16) 100%
        ),
        url("https://images.unsplash.com/photo-1416879595882-3373a0480b5b?auto=format&fit=crop&w=1800&q=85");
    background-size: cover;
    background-position: center;
    margin-bottom: 34px;
    box-shadow: 0 12px 30px rgba(18,53,43,0.12);
}

.hero-tag {
    color: #D5E9D9;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    color: #FFFFFF;
    font-size: clamp(32px, 4vw, 48px);
    font-weight: 800;
    line-height: 1.15;
    max-width: 700px;
    margin: 17px 0;
}

.hero p {
    color: #EDF4EE;
    font-size: 16px;
    line-height: 1.7;
    max-width: 580px;
}

/* HEADINGS */
.section-title {
    color: #12352B;
    font-size: 27px;
    font-weight: 800;
    margin-top: 24px;
    margin-bottom: 5px;
}

.section-caption {
    color: #718078;
    font-size: 14px;
    margin-bottom: 22px;
}

/* CARDS */
.feature-card {
    background: #FFFFFF;
    border: 1px solid #E4EBE4;
    border-radius: 17px;
    padding: 25px;
    min-height: 185px;
    box-shadow: 0 5px 18px rgba(18,53,43,0.045);
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 12px;
}

.feature-card h3 {
    color: #174B36;
    font-size: 19px;
    font-weight: 700;
}

.feature-card p {
    color: #718078;
    font-size: 14px;
    line-height: 1.65;
}

/* FORM PANEL */
.panel {
    background: #FFFFFF;
    border: 1px solid #E3EAE3;
    border-radius: 17px;
    padding: 25px;
    margin-bottom: 20px;
}

/* BUTTONS */
.stButton > button,
.stFormSubmitButton > button {
    background: #26764E;
    color: white;
    border: none;
    border-radius: 9px;
    min-height: 44px;
    font-weight: 700;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #174B36;
    color: white;
    border: none;
}

/* METRICS */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E3EAE3;
    border-radius: 13px;
    padding: 17px;
}

/* RESULT */
.result-panel {
    background: #EAF3EB;
    border: 1px solid #D0E2D2;
    border-radius: 17px;
    padding: 28px;
    text-align: center;
}

.result-label {
    color: #53745D;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.result-crop {
    color: #174B36;
    font-size: 36px;
    font-weight: 800;
    margin: 10px 0;
}

h1, h2, h3 {
    color: #12352B;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ================= LOAD CROP MODEL =================
@st.cache_resource
def load_crop_model():
    model_path = "crop_recommendation_model.pkl"

    if not os.path.exists(model_path):
        return None

    with open(model_path, "rb") as file:
        return pickle.load(file)


try:
    crop_model = load_crop_model()
except Exception:
    crop_model = None


# ================= SIDEBAR =================
with st.sidebar:

    st.markdown(
        '<div class="brand-name">🌱 Smart Soil</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-caption">Agriculture Intelligence</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### Navigation")

    page = st.radio(
        "Select Page",
        [
            "Home",
            "Soil Values Analysis",
            "Soil Image Analysis",
            "About Project"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown(
        "<p style='color:#B9D3C3;font-size:12px;'>"
        "SMARTER SOIL. BETTER FARMING."
        "</p>",
        unsafe_allow_html=True
    )


# ================= HOME PAGE =================
if page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">SMART AGRICULTURE PLATFORM</div>
        <h1>Smart Soil Analysis &<br>Crop Recommendation</h1>
        <p>
        Analyze your soil using soil values or a soil image
        and explore crop recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Explore Our Features</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">'
        'Choose an analysis method to explore your soil information.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🌿</div>
            <h3>Soil Values Analysis</h3>
            <p>
            Enter nitrogen, phosphorus, potassium and
            environmental parameters to receive a suitable
            crop recommendation.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Soil Analysis", key="home_values",
                     use_container_width=True):
            st.session_state["navigation"] = "Soil Values Analysis"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📷</div>
            <h3>Soil Image Analysis</h3>
            <p>
            Upload a soil image or capture a picture
            using your camera for soil texture analysis.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Image Analysis", key="home_image",
                     use_container_width=True):
            st.session_state["navigation"] = "Soil Image Analysis"
            st.rerun()

    st.markdown(
        '<div class="section-title">How It Works</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    steps = [
        ("01", "Choose Method", "Select numerical or image analysis."),
        ("02", "Provide Information", "Enter soil values or upload an image."),
        ("03", "Explore Results", "View the available analysis results.")
    ]

    for column, (number, heading, description) in zip(
        [a, b, c], steps
    ):
        with column:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{number}</div>
                <h3>{heading}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)


# ================= SOIL VALUES PAGE =================
elif page == "Soil Values Analysis":

    st.title("🌿 Soil Values Analysis")

    st.markdown(
        '<div class="section-caption">'
        'Provide your soil and environmental parameters below.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    st.subheader("Soil & Environmental Parameters")

    with st.form("soil_form"):

        left, right = st.columns(2)

        with left:
            nitrogen = st.number_input(
                "Nitrogen (N)", min_value=0.0, value=90.0
            )
            phosphorus = st.number_input(
                "Phosphorus (P)", min_value=0.0, value=42.0
            )
            potassium = st.number_input(
                "Potassium (K)", min_value=0.0, value=43.0
            )
            temperature = st.number_input(
                "Temperature (°C)", value=20.8
            )

        with right:
            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=82.0
            )
            ph = st.number_input(
                "Soil pH",
                min_value=0.0,
                max_value=14.0,
                value=6.5
            )
            rainfall = st.number_input(
                "Rainfall (mm)", min_value=0.0, value=202.0
            )

        submitted = st.form_submit_button(
            "Analyze Soil →",
            use_container_width=True
        )

    st.markdown('</div>', unsafe_allow_html=True)

    if submitted:

        if crop_model is None:
            st.error(
                "Crop model could not be loaded. "
                "Please check the model filename in your GitHub repository."
            )

        else:
            try:
                input_data = np.array([[
                    nitrogen,
                    phosphorus,
                    potassium,
                    temperature,
                    humidity,
                    ph,
                    rainfall
                ]])

                prediction = crop_model.predict(input_data)[0]

                st.markdown("""
                <div class="result-panel">
                    <div class="result-label">
                    YOUR CROP RECOMMENDATION
                    </div>
                """, unsafe_allow_html=True)

                st.markdown(
                    f'<div class="result-crop">🌱 {str(prediction).capitalize()}</div>',
                    unsafe_allow_html=True
                )

                st.markdown(
                    '<div style="color:#53745D;">'
                    'Based on your entered soil parameters.'
                    '</div></div>',
                    unsafe_allow_html=True
                )

                st.write("")
                st.subheader("Soil Analysis Summary")

                result_df = pd.DataFrame({
                    "Parameter": [
                        "Nitrogen (N)",
                        "Phosphorus (P)",
                        "Potassium (K)",
                        "Temperature (°C)",
                        "Humidity (%)",
                        "Soil pH",
                        "Rainfall (mm)"
                    ],
                    "Value": [
                        nitrogen,
                        phosphorus,
                        potassium,
                        temperature,
                        humidity,
                        ph,
                        rainfall
                    ]
                })

                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )

            except Exception as error:
                st.error(f"Prediction error: {error}")


# ================= SOIL IMAGE PAGE =================
elif page == "Soil Image Analysis":

    st.title("📷 Soil Image Analysis")

    st.markdown(
        '<div class="section-caption">'
        'Upload a soil image or capture a new picture using your camera.'
        '</div>',
        unsafe_allow_html=True
    )

    upload_tab, camera_tab = st.tabs(
        ["📁 Upload Image", "📸 Camera Capture"]
    )

    with upload_tab:

        uploaded = st.file_uploader(
            "Choose your soil image",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded is not None:

            image = Image.open(uploaded).convert("RGB")

            st.image(
                image,
                caption="Uploaded Soil Image",
                use_container_width=True
            )

            st.success("Image uploaded successfully.")

    with camera_tab:

        captured = st.camera_input("Capture Soil Image")

        if captured is not None:

            image = Image.open(captured).convert("RGB")

            st.image(
                image,
                caption="Captured Soil Image",
                use_container_width=True
            )

            st.success("Image captured successfully.")


# ================= ABOUT PAGE =================
elif page == "About Project":

    st.title("About Smart Soil")

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">OUR PROJECT</div>
        <h1>Technology for<br>Smarter Agriculture</h1>
        <p>
        Smart Soil Analysis & Crop Recommendation System
        combines soil information and machine learning
        features to support informed farming decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Project Overview</div>',
        unsafe_allow_html=True
    )

    st.write("""
    This application provides numerical soil analysis
    for crop recommendation and an image-based feature
    for soil texture analysis.
    """)

    st.markdown(
        '<div class="section-title">Technologies Used</div>',
        unsafe_allow_html=True
    )

    t1, t2, t3 = st.columns(3)

    technologies = [
        (t1, "Python", "Application development"),
        (t2, "Machine Learning", "Crop recommendation"),
        (t3, "Streamlit", "Interactive web application")
    ]

    for column, name, description in technologies:
        with column:
            st.markdown(f"""
            <div class="feature-card">
                <h3>{name}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)
