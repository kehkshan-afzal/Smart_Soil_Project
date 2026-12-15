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

    upload_col, camera_col = st.columns(2, gap="large")
    with upload_col:
        st.subheader("Upload an Image")
        uploaded_image = st.file_uploader("Choose a soil image", type=["jpg", "jpeg", "png"])
        if uploaded_image is not None:
            soil_image = Image.open(uploaded_image).convert("RGB")
            st.image(soil_image, caption="Uploaded Soil Image", use_container_width=True)
            st.success("Image uploaded successfully.")
    with camera_col:
        st.subheader("Capture with Camera")
        camera_image = st.camera_input("Take a picture of your soil")
        if camera_image is not None:
            captured_soil = Image.open(camera_image).convert("RGB")
            st.image(captured_soil, caption="Captured Soil Image", use_container_width=True)
            st.success("Soil image captured successfully.")

    st.info("The soil texture classifier still needs to be connected before image predictions can be displayed.")


# ---------------- ABOUT PROJECT ----------------
elif st.session_state.active_page == "About Project":
    st.markdown("""
    <div class="page-banner">
      <h1>🌿 About Smart Soil</h1>
      <p>A machine-learning based platform designed to support smarter agricultural decisions.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="form-panel">
      <h3>Project Overview</h3>
      <p>Smart Soil helps users explore crop recommendations by entering soil nutrient values
      and environmental conditions. The platform also provides options to upload or capture
      a soil image for soil texture analysis.</p>
      <h3>Crop Recommendation</h3>
      <p>The crop recommendation feature uses a trained machine learning model. It takes
      Nitrogen, Phosphorus, Potassium, temperature, humidity, pH and rainfall as input.</p>
      <h3>Project Objectives</h3>
      <ul>
        <li>Make soil information easier to explore.</li>
        <li>Provide crop recommendations from soil and environmental values.</li>
        <li>Offer a simple interface for uploading or capturing soil images.</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)
