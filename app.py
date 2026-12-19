import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load('car_price_model.pkl')

st.title("🚗 Car Price Prediction")
st.write("Predict the selling price of a used car")

# User inputs
car_age = st.number_input("Car Age", min_value=0, max_value=40, value=5)

km_driven = st.number_input("Kilometers Driven", min_value=0, value=30000)

fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "LPG", "Electric"])

seller_type = st.selectbox(
    "Seller Type",
    ["Individual", "Dealer", "Trustmark Dealer"]
)

transmission = st.selectbox(
    "Transmission",
    ["Manual", "Automatic"]
)

owner = st.selectbox(
    "Owner",
    ["First Owner", "Second Owner", "Third Owner",
     "Fourth & Above Owner", "Test Drive Car"]
)

mileage_value = st.number_input("Mileage", min_value=0.0, value=20.0)

engine_value = st.number_input("Engine (CC)", min_value=0.0, value=1200.0)

max_power_value = st.number_input("Maximum Power (BHP)", min_value=0.0, value=80.0)

seats = st.number_input("Number of Seats", min_value=2, max_value=10, value=5)

# Prediction
if st.button("Predict Car Price"):

    input_data = pd.DataFrame([{
        'car_age': car_age,
        'km_driven': km_driven,
        'fuel': fuel,
        'seller_type': seller_type,
        'transmission': transmission,
        'owner': owner,
        'mileage_value': mileage_value,
        'engine_value': engine_value,
        'max_power_value': max_power_value,
        'seats': seats
    }])

    prediction = model.predict(input_data)

    st.success(f"Estimated Car Price: ₹{prediction[0]:,.0f}")
    