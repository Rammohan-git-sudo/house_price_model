# ====================================
# HOUSE PRICE PREDICTION WEB APP
# ====================================

# Import libraries
import streamlit as st
import pandas as pd
import joblib


# ------------------------------------
# LOAD TRAINED MODEL
# ------------------------------------

model = joblib.load("house_price_model.pkl")


# ------------------------------------
# PAGE TITLE
# ------------------------------------

st.title("🏠 House Price Prediction AI App")

st.write("Enter house details below:")


# ------------------------------------
# USER INPUTS
# ------------------------------------

area = st.number_input("Area", min_value=500)

bedrooms = st.slider("Bedrooms", 1, 10)

bathrooms = st.slider("Bathrooms", 1, 10)

stories = st.slider("Stories", 1, 5)

mainroad = st.selectbox("Main Road", ["Yes", "No"])

guestroom = st.selectbox("Guest Room", ["Yes", "No"])

basement = st.selectbox("Basement", ["Yes", "No"])

hotwaterheating = st.selectbox("Hot Water Heating", ["Yes", "No"])

airconditioning = st.selectbox("Air Conditioning", ["Yes", "No"])

parking = st.slider("Parking", 0, 5)

prefarea = st.selectbox("Preferred Area", ["Yes", "No"])

furnishingstatus = st.selectbox(
    "Furnishing Status",
    ["Furnished", "Semi-Furnished", "Unfurnished"]
)


# ------------------------------------
# ENCODING USER INPUTS
# ------------------------------------

mainroad = 1 if mainroad == "Yes" else 0

guestroom = 1 if guestroom == "Yes" else 0

basement = 1 if basement == "Yes" else 0

hotwaterheating = 1 if hotwaterheating == "Yes" else 0

airconditioning = 1 if airconditioning == "Yes" else 0

prefarea = 1 if prefarea == "Yes" else 0


# Furnishing encoding
if furnishingstatus == "Furnished":
    furnishingstatus = 2

elif furnishingstatus == "Semi-Furnished":
    furnishingstatus = 1

else:
    furnishingstatus = 0


# ------------------------------------
# CREATE DATAFRAME
# ------------------------------------

new_house = pd.DataFrame([{
    "area": area,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "stories": stories,
    "mainroad": mainroad,
    "guestroom": guestroom,
    "basement": basement,
    "hotwaterheating": hotwaterheating,
    "airconditioning": airconditioning,
    "parking": parking,
    "prefarea": prefarea,
    "furnishingstatus": furnishingstatus
}])


# ------------------------------------
# PREDICT BUTTON
# ------------------------------------

if st.button("Predict House Price"):

    prediction = model.predict(new_house)

    st.success(f"Predicted House Price: ₹ {prediction[0]:,.2f}")