import joblib
import numpy as np
import pandas as pd

# Load saved components
model = joblib.load("salary_predictor_poly_ridgecv.pkl")
scaler = joblib.load("scaler_poly.pkl")
poly = joblib.load("poly_features.pkl")

# Example input data (replace with your actual input)
new_data = {
    "Experience": [8],  # in years
    "Qualifications": [85000],  # encoded mean value from training
    "Work Type": [72000],
    "Company Size": [80000],
    "Job Title": [82000],
    "Role": [86000],
    "Company": [85000]
}

df = pd.DataFrame(new_data)

# Transform input data
X_poly = poly.transform(df)
X_scaled = scaler.transform(X_poly)

# Predict salary
predicted_salary = model.predict(X_scaled)
print(f"💰 Predicted Salary: ${predicted_salary[0]:,.2f}")
