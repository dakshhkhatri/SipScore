import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("trained_model_final.sav", "rb"))

st.title("SipScore🍷")
st.write("Enter the wine features:")

fixed_acidity = st.number_input("Fixed Acidity")
volatile_acidity = st.number_input("Volatile Acidity")
citric_acid = st.number_input("Citric Acid")
residual_sugar = st.number_input("Residual Sugar")
chlorides = st.number_input("Chlorides")
free_sulfur_dioxide = st.number_input("Free Sulfur Dioxide")
total_sulfur_dioxide = st.number_input("Total Sulfur Dioxide")
density = st.number_input("Density")
pH = st.number_input("pH")
sulphates = st.number_input("Sulphates")
alcohol = st.number_input("Alcohol")

if st.button("Predict"):
    # Feature engineering used during training
    total_acidity = fixed_acidity + volatile_acidity + citric_acid
    sulfur_ratio = free_sulfur_dioxide / (total_sulfur_dioxide + 1e-5)
    sulfur_alcohol = free_sulfur_dioxide * alcohol
    alcohol_density_ratio = alcohol / (density + 1e-5)
    ph_alcohol = pH * alcohol

    features = np.array([[
        fixed_acidity,
        volatile_acidity,
        citric_acid,
        residual_sugar,
        chlorides,
        free_sulfur_dioxide,
        total_sulfur_dioxide,
        density,
        pH,
        sulphates,
        alcohol,
        total_acidity,
        sulfur_ratio,
        sulfur_alcohol,
        alcohol_density_ratio,
        ph_alcohol
    ]])

    prediction = model.predict(features)

    st.success(f"Predicted Wine Quality: {prediction[0]:.2f}")