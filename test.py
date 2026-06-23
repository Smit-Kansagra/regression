import pickle
import pandas as pd
import streamlit as st

st.title("House Price Prediction")

st.subheader("Enter the details of the house:")


with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

bhk =st.number_input("BHK (Number of Bedrooms):",
    min_value=1,
    max_value=10,
    step=1)

size =st.number_input("Size (in sq. ft.):")

bathroom = st.number_input(
    "Bathroom",
    min_value=1,
    max_value=10,
    step=1
)

area = st.selectbox(
    "Area Type",
    ["Super Area", "Carpet Area", "Built Area"]
)

furnishing = st.selectbox(
    "Furnishing Status",
    ["Furnished", "Semi-Furnished", "Unfurnished"]
)

city = st.selectbox(
    "City",
    ["Bangalore", "Chennai", "Delhi", "Hyderabad", "Kolkata", "Mumbai"]
)


if st.button("Predict Rent"):

    data = {
        'BHK': [bhk],
        'Size': [size],
        'Bathroom': [bathroom],

        'Built Area': [1 if area == 'Built Area' else 0],
        'Carpet Area': [1 if area == 'Carpet Area' else 0],
        'Super Area': [1 if area == 'Super Area' else 0],

        'Furnished': [1 if furnishing == 'Furnished' else 0],
        'Semi-Furnished': [1 if furnishing == 'Semi-Furnished' else 0],
        'Unfurnished': [1 if furnishing == 'Unfurnished' else 0],

        'Bangalore': [1 if city == 'Bangalore' else 0],
        'Chennai': [1 if city == 'Chennai' else 0],
        'Delhi': [1 if city == 'Delhi' else 0],
        'Hyderabad': [1 if city == 'Hyderabad' else 0],
        'Kolkata': [1 if city == 'Kolkata' else 0],
        'Mumbai': [1 if city == 'Mumbai' else 0]
    }

    df = pd.DataFrame(data)

    prediction = model.predict(df)

    st.success(
        f"Predicted Monthly Rent: ₹ {prediction[0]:,.0f}"
    )