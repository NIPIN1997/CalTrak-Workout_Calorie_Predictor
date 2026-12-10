import streamlit as st
import os
import joblib
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="CalTrak",
    layout="wide"
)


@st.cache_resource
def load_assets():
    current_dir = os.path.dirname((os.path.abspath(__file__)))
    model_path = os.path.join(current_dir, '..', 'model', 'model.pkl')
    scaler_path = os.path.join(current_dir, '..', 'model', 'scaler.pkl')
    model_columns_path = os.path.join(current_dir, '..', 'model', 'model_columns.pkl')
    if not os.path.exists(model_path):
        st.error(f"Model file not found at {model_path}")
        st.stop()
    if not os.path.exists(scaler_path):
        st.error(f"Scaler file not found at {scaler_path}")
        st.stop()
    if not os.path.exists(model_columns_path):
        st.error(f"Model columns file not found at {model_columns_path}")
        st.stop()
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    model_columns = joblib.load(model_columns_path)
    return model, scaler, model_columns


model, scaler, model_columns = load_assets()

st.title(
    "CalTrak",
    text_alignment="center"
)
st.subheader(
    "Machine Learning Web Application for Predicting Calories Burned During a Workout Session",
    text_alignment="center"
)
left_space, central_container, right_space = st.columns([1, 2, 1])
with central_container:
    with st.container(border=True):
        left_div, space, right_div = st.columns([2, 1, 2])
        with left_div:
            age = st.number_input(
                "Age",
                min_value=10,
                max_value=120,
                step=1,
                value=25
            )
            weight = st.number_input(
                "Weight (kg)",
                min_value=20.0,
                max_value=250.0,
                step=0.1,
                value=70.0
            )
            max_bpm = st.number_input(
                "Maximum heart rate during workout session",
                min_value=60,
                max_value=230,
                step=1,
                value=160
            )
            rest_bpm = st.number_input(
                "Resting heart rate",
                min_value=30,
                max_value=150,
                step=1,
                value=68
            )
            workout_type = st.selectbox(
                "Workout type",
                options=['Cardio', 'HIIT', 'Strength', 'Yoga'],
            )
            water_intake = st.number_input(
                "Water intake during workout session (liters)",
                min_value=0.0,
                max_value=10.0,
                step=0.1,
                value=0.5
            )
        with right_div:
            gender = st.radio(
                "Gender",
                options=["Male", "Female"],
                horizontal=True
            )
            height = st.number_input(
                "Height (m)",
                min_value=0.50,
                max_value=2.50,
                step=0.01,
                value=1.70
            )
            avg_bpm = st.number_input(
                "Average heart rate during workout session",
                min_value=50,
                max_value=220,
                step=1,
                value=130
            )
            session_duration = st.number_input(
                "Session duration(hours)",
                min_value=0.05,
                max_value=12.00,
                step=0.01,
                value=1.00
            )
            fat_percentage = st.slider(
                "Fat percentage",
                min_value=3.0,
                max_value=60.0,
                step=0.5,
                value=20.0
            )
            if height > 0 and weight > 0:
                bmi = round(weight / (height ** 2), 2)
                st.text_input(
                    "BMI",
                    value=f"{bmi:.2f} kg/m2",
                    disabled=True
                )
        button_left, button_container, button_right = st.columns([1, 2, 1])
        with button_container:
            if st.button("Predict Calories Burned", type="secondary", width="stretch", shortcut="Enter"):
                input_data = pd.DataFrame(
                    {
                        'Age': [age],
                        'Weight (kg)': [weight],
                        'Height (m)': [height],
                        'Max_BPM': [max_bpm],
                        'Avg_BPM': [avg_bpm],
                        'Resting_BPM': [rest_bpm],
                        'Session_Duration (hours)': [session_duration],
                        'Fat_Percentage': [fat_percentage],
                        'Water_Intake (liters)': [water_intake],
                        'BMI': [bmi],
                        'Gender': [gender],
                        'Workout_Type': [workout_type]

                    }
                )
                input_data['Weight (kg)']=np.sqrt(input_data['Weight (kg)'])
                input_data['Fat_Percentage']=np.square(input_data['Fat_Percentage'])
                input_data = pd.get_dummies(input_data, columns=['Gender', 'Workout_Type'])
                input_data = input_data.reindex(columns=model_columns, fill_value=0)
                input_scaled = scaler.transform(input_data)
                y_pred = model.predict(input_scaled)
                calories_burned=round(float(y_pred.squeeze()), 2)
                st.success(f"Estimated Calories Burned: {calories_burned} kcal")
    st.warning(
        "**Disclaimer** CalTrak is powered by machine learning and can make mistakes when predicting calories burned during a workout session.."
    )
