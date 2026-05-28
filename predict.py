import joblib

# Load saved model
model = joblib.load("house_price_model.pkl")

print("Model loaded successfully!")

# New house data
import pandas as pd

new_house = pd.DataFrame([{
    "area": 5000,
    "bedrooms": 3,
    "bathrooms": 2,
    "stories": 2,
    "mainroad": 1,
    "guestroom": 0,
    "basement": 1,
    "hotwaterheating": 0,
    "airconditioning": 1,
    "parking": 2,
    "prefarea": 1,
    "furnishingstatus": 2
}])
# Predict
predicted_price = model.predict(new_house)

print("\nPredicted House Price:")
print(predicted_price[0])