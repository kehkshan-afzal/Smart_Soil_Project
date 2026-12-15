SMART SOIL ANALYSIS & CROP RECOMMENDATION SYSTEM

PROJECT FILES
- app.py: Initial Streamlit frontend
- crop_recommendation_model(1).pkl: Random Forest model file supplied by your group member
- class_names(1).json: Soil texture class names
- config.json: Image model configuration
- metadata.json: Image model metadata
- model.weights.h5: Image model weights
- requirements.txt: Python package dependencies

HOW TO RUN
1. Extract this folder.
2. Open a terminal in the Smart_Soil_Project folder.
3. Install dependencies:
   pip install -r requirements.txt
4. Start the app:
   streamlit run app.py

NOTE
This is the initial frontend. The interface accepts soil values, uploaded images,
and camera images, but it does not yet run model predictions. The model loading,
preprocessing, and prediction functions must be integrated and tested next.
