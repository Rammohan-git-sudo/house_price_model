import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
import joblib

df= pd.read_csv("data/Housing.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
df["mainroad"] = df["mainroad"].map({"yes": 1, "no": 0})
df["guestroom"] = df["guestroom"].map({"yes": 1, "no": 0})
df["basement"] = df["basement"].map({"yes": 1, "no": 0})
df["hotwaterheating"] = df["hotwaterheating"].map({"yes": 1, "no": 0})
df["airconditioning"] = df["airconditioning"].map({"yes": 1, "no": 0})
df["prefarea"] = df["prefarea"].map({"yes": 1, "no": 0})
df["furnishingstatus"] = df["furnishingstatus"].map({"furnished": 2, "semi-furnished": 1, "unfurnished": 0})
print(df.head())

# Features (inputs)
X = df.drop("price", axis=1)
# Target (output)
y = df["price"]
print(X.head())
print(y.head())

features = ["area","bedrooms","bathrooms","stories","mainroad","guestroom","basement","hotwaterheating","airconditioning","parking","prefarea","furnishingstatus"]
X = df[features]
y = df["price"]

x_train, x_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state = 42)
model = LinearRegression()
model.fit(x_train, y_train)
y_pred = model.predict(x_test)
print(y_pred[:10])

r2 = r2_score(y_test, y_pred)
print("\nR2 Score:", r2)

import joblib
# Save trained model
joblib.dump(model, "house_price_model.pkl")
print("\nModel saved successfully!")

