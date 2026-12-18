
import joblib
import streamlit as st
import pandas as pd
import numpy as np
from planning_ml.config import MODEL_DIR


st.title('Planning Permission Application: Approval Estimation and Decision-Time Analysis')
st.write('This app uses a machine learning model to estimate the likelihood of approval for a planning permission application based on the description provided.')

st.write('Here are some real-world examples of planning applications:')
st.write('Approved Application: "Construction of a new residential building with 10 apartments and associated parking."')
st.write('Rejected Application: "Dormer bungalow, septic tank and Bord na Mona Puraflo effluent system."')


description = st.text_input("Enter the description of your planning application below:")


model = joblib.load(MODEL_DIR / "planning_model.joblib")
model_reg = joblib.load(MODEL_DIR / "planning_model_reg.joblib")


result_classification = model.predict_proba([description])
result_regression = model_reg.predict([description])



# st.write(f"Prediction: {result1[0]}")
# st.write(f"Probability of approval: {result_classification[0][1] * 100:.2f}%")

st.metric(
    "Probability of approval",
    f"{result_classification[0][1] * 100:.2f}%"
)

st.metric(
    "Estimated waiting time",
    f"{result_regression[0]:.0f} days"
)
# st.write(f"Estimated decision time: {result_regression[0]:.2f} days")
