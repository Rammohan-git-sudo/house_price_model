# 🏠 House Price Prediction AI App

## 📌 Project Overview

This project is an end-to-end Machine Learning Regression application that predicts house prices based on various house features such as area, bedrooms, bathrooms, parking, furnishing status, and more.

The project demonstrates the complete AI engineering workflow:

* Data preprocessing
* Feature encoding
* Regression model training
* Model evaluation
* Model persistence
* Streamlit web application
* GitHub integration
* Cloud deployment

---

# 🎯 Problem Statement

Predict house prices using house-related features.

This is a:

# Regression Problem

because the target variable (`price`) is a continuous numerical value.

---

# 📊 Dataset Features

The dataset contains features such as:

* Area
* Bedrooms
* Bathrooms
* Stories
* Main Road Access
* Guest Room
* Basement
* Hot Water Heating
* Air Conditioning
* Parking
* Preferred Area
* Furnishing Status

---

# 🛠️ Technologies Used

| Technology      | Purpose                |
| --------------- | ---------------------- |
| Python          | Programming Language   |
| Pandas          | Data Processing        |
| NumPy           | Numerical Operations   |
| Scikit-learn    | Machine Learning       |
| Streamlit       | Web Application        |
| Joblib          | Model Saving & Loading |
| Git & GitHub    | Version Control        |
| Streamlit Cloud | Deployment             |

---

# 📂 Project Structure

```text id="projectlayout"
House_rent/
│
├── data/
│   └── Housing.csv
│
├── main.py
├── predict.py
├── app.py
├── house_price_model.pkl
├── requirements.txt
└── README.md
```

---

# ⚙️ Machine Learning Workflow

## 1. Data Loading

Loaded housing dataset using Pandas.

## 2. Data Preprocessing

Performed:

* categorical encoding
* feature selection
* data cleaning

---

# 🔄 Encoding Performed

### Binary Encoding

| Feature | Encoding |
| ------- | -------- |
| yes     | 1        |
| no      | 0        |

Applied on:

* mainroad
* guestroom
* basement
* hotwaterheating
* airconditioning
* prefarea

---

### Furnishing Status Encoding

| Category       | Value |
| -------------- | ----- |
| furnished      | 2     |
| semi-furnished | 1     |
| unfurnished    | 0     |

---

# 🎯 Target Variable

```python id="targetprice"
price
```

The model predicts house price based on remaining input features.

---

# ✂️ Train-Test Split

Used:

```python id="splitdetails"
test_size=0.2
random_state=42
```

Purpose:
Evaluate model performance on unseen data.

---

# 🤖 Machine Learning Model

Used:

# Linear Regression

---

# 📈 Model Evaluation

Evaluated using:

* R² Score
* RMSE (Root Mean Squared Error)

### Achieved R² Score

```text id="r2scorevalue"
0.649
```

This indicates the model explains approximately 65% of the variance in house prices.

---

# 💾 Model Persistence

Saved trained model using Joblib.

```python id="jobsave"
joblib.dump(model, "house_price_model.pkl")
```

---

# 🔮 Prediction System

Created a separate prediction pipeline using:

# `predict.py`

This loads the saved model and predicts prices for new house data without retraining.

---

# 🌐 Streamlit Web Application

Built an interactive AI web application using Streamlit.

### Features

* User-friendly UI
* Sliders & dropdowns
* Real-time price prediction
* Interactive web interface

---

# ▶️ Run Project Locally

## Install Dependencies

```bash id="installreq"
pip install -r requirements.txt
```

---

## Run Streamlit App

```bash id="runapp"
streamlit run app.py
```

---

# 🚀 Deployment

The application is deployed using Streamlit Community Cloud.

Deployment Workflow:

```text id="deploymentflow"
GitHub Repository
        ↓
Streamlit Cloud
        ↓
Dependency Installation
        ↓
Load Trained Model
        ↓
Run Streamlit App
        ↓
Public AI Web Application
```

---

# 📚 Key Concepts Learned

* Regression
* Feature Engineering
* Encoding Techniques
* Train-Test Split
* Linear Regression
* Model Evaluation
* R² Score
* RMSE
* Model Persistence
* Streamlit Deployment
* GitHub Workflow

---

# 🔮 Future Improvements

Possible enhancements:

* Random Forest Regressor
* XGBoost Regressor
* Better Feature Engineering
* Improved UI Design
* Docker Deployment
* FastAPI Integration
* AWS/GCP Deployment
* MLOps Pipeline

---

# 👨‍💻 Author

## Rammohan Ijjada

Aspiring AI Engineer passionate about:

* Machine Learning
* AI Engineering
* Model Deployment
* Real-world AI Applications

---
