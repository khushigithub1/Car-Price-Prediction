import streamlit as st
import pandas as pd
import pickle

# Load model and columns
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

st.title("🚗 Car Price Prediction App")

st.write("Predict the selling price of a used car.")

# Inputs
year = st.number_input(
    "Manufacturing Year",
    min_value=1990,
    max_value=2026,
    value=2018
)

km_driven = st.number_input(
    "Kilometers Driven",
    value=50000
)

fuel = st.selectbox(
    "Fuel Type",
    ["Petrol", "Diesel", "CNG", "LPG"]
)

seller_type = st.selectbox(
    "Seller Type",
    ["Individual", "Dealer"]
)

transmission = st.selectbox(
    "Transmission",
    ["Manual", "Automatic"]
)

owner = st.selectbox(
    "Owner",
    [
        "First Owner",
        "Second Owner",
        "Third Owner",
        "Fourth & Above Owner"
    ]
)

car_name = st.text_input(
    "Car Name",
    "Maruti Swift Dzire"
)

if st.button("Predict Price"):

    car_age = 2026 - year

    input_data = pd.DataFrame(
        [[car_name, km_driven, fuel,
          seller_type, transmission,
          owner, car_age]],
        columns=[
            'name',
            'km_driven',
            'fuel',
            'seller_type',
            'transmission',
            'owner',
            'car_age'
        ]
    )

    input_data = pd.get_dummies(
        input_data,
        columns=[
            'name',
            'fuel',
            'seller_type',
            'transmission',
            'owner'
        ]
    )

    input_data = input_data.reindex(
        columns=columns,
        fill_value=0
    )

    prediction = model.predict(input_data)

    st.success(
        f"Estimated Car Price: ₹ {prediction[0]:,.0f}"
    )