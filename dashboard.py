import streamlit as st
import pandas as pd
import joblib
import os
from datetime import datetime
from utils import process_user_input, AIRPORT_ID_MAP, AIRLINE_TE_MAP

# --- Configuration ---
st.set_page_config(
    page_title="Flight Delay Predictor",
    page_icon="✈️",
    layout="centered"
)

# --- Load Model ---
@st.cache_resource
def load_model():
    model_path = "Flight_Model.joblib"
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None

model = load_model()

# --- Custom Styling ---
def local_css(file_name):
    if os.path.exists(file_name):
        with open(file_name) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")

# --- UI Header ---
st.title("✈️ Flight Delay Intelligence")
st.markdown("Predict flight disruptions")

# --- Tabs ---
tab_predict, = st.tabs(["Predictions"])

with tab_predict:
    st.header("Predict Flight Delay")
    
    with st.container():
        col1, col2 = st.columns(2)
        
        with col1:
            date_input = st.date_input("Date of Flight", datetime.today())
            origin_input = st.selectbox("Origin Airport", options=list(AIRPORT_ID_MAP.keys()))
            dep_time_input = st.time_input("Departure Time", datetime.strptime("08:00", "%H:%M"))
            
        with col2:
            airline_input = st.selectbox("Airline", options=list(AIRLINE_TE_MAP.keys()))
            dest_input = st.selectbox("Destination Airport", options=list(AIRPORT_ID_MAP.keys()), index=1)
            arr_time_input = st.time_input("Arrival Time", datetime.strptime("11:30", "%H:%M"))

        distance_input = st.number_input("Flight Distance (miles)", min_value=50, max_value=10000, value=1000, step=50)

        predict_btn = st.button("Analyze Risk")

    if predict_btn:
        if model:
            try:
                input_df = process_user_input(
                    date_input, dep_time_input, arr_time_input,
                    airline_input, origin_input, dest_input, distance_input
                )
                
                # Make Prediction
                prediction = model.predict(input_df)[0]
                
                # Display Result
                st.divider()
                st.subheader("Prediction Result")
                
                col_res1, col_res2 = st.columns([1, 2])
                
                with col_res1:
                    st.metric(label="Predicted Delay", value=f"{prediction:.1f} min")
                
                with col_res2:
                    if prediction < 15:
                        st.success("🟢 Low Risk: Flight likely on time.")
                    elif prediction < 30:
                        st.warning("🟡 Moderate Risk: Expect minor delays.")
                    else:
                        st.error("🔴 High Risk: Significant delay expected.")
                        
                with st.expander("View Processed Features (Debug)"):
                    st.dataframe(input_df)
                    
            except Exception as e:
                st.error(f"Error during processing: {e}")
        else:
            st.error("Model not loaded. Cannot predict.")