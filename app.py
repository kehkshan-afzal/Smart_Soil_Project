import streamlit as st

st.set_page_config(
    page_title="Smart Soil Analysis",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 Smart Soil Analysis & Crop Recommendation System")
st.write(
    "Analyze your soil using soil values or a soil image "
    "and explore crop recommendations."
)
st.info(
    "This is the initial frontend interface. Model prediction integration "
    "will be added after the backend prediction functions are available."
)

st.divider()
st.subheader("Choose Your Analysis Method")

option = st.radio(
    "Select an option:",
    ["Enter Soil Values", "Upload Soil Image", "Capture Soil Image"],
    horizontal=True,
)

st.divider()

if option == "Enter Soil Values":
    st.subheader("Enter Soil Information")
    col1, col2 = st.columns(2)

    with col1:
        n = st.number_input("Nitrogen (N)", min_value=0.0, value=90.0)
        p = st.number_input("Phosphorus (P)", min_value=0.0, value=42.0)
        k = st.number_input("Potassium (K)", min_value=0.0, value=43.0)
        temperature = st.number_input("Temperature (°C)", value=20.8)

    with col2:
        humidity = st.number_input(
            "Humidity (%)", min_value=0.0, max_value=100.0, value=82.0
        )
        ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=202.0)

    if st.button("Submit Soil Values", type="primary"):
        values = [n, p, k, temperature, humidity, ph, rainfall]
        st.success("Soil values captured successfully.")
        st.write("Input order (N, P, K, temperature, humidity, ph, rainfall):")
        st.code(str(values))
        st.caption("The crop prediction will appear here after model integration.")

elif option == "Upload Soil Image":
    st.subheader("Upload Soil Image")
    uploaded_image = st.file_uploader(
        "Choose a soil image", type=["jpg", "jpeg", "png"]
    )
    if uploaded_image is not None:
        st.image(uploaded_image, caption="Uploaded Soil Image", use_container_width=True)
        if st.button("Submit Soil Image", type="primary"):
            st.success("Soil image received successfully.")
            st.caption("Soil texture prediction will appear here after model integration.")

else:
    st.subheader("Capture Soil Image Using Camera")
    camera_image = st.camera_input("Take a picture of your soil")
    if camera_image is not None:
        if st.button("Submit Captured Image", type="primary"):
            st.success("Camera image received successfully.")
            st.caption("Soil texture prediction will appear here after model integration.")

st.divider()
st.caption("Smart Soil Analysis & Crop Recommendation System")
