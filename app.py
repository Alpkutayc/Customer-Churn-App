import streamlit as st, joblib, numpy as np
bundle = joblib.load("model.pkl")
model = bundle['model']
features = bundle['features']  # ['Age','Gender','Tenure','MonthlyCharges']

st.title("Churn Prediction App")
age = st.number_input("Age", 0, 100, 30)
tenure = st.number_input("Tenure (months)", 0, 120, 12)
monthly = st.number_input("Monthly Charges", 0.0, 1000.0, 70.0)
gender = st.selectbox("Gender", ["Male", "Female"])
g = 1 if gender == "Female" else 0

x = np.array([[age, g, tenure, monthly]], dtype=float)
if st.button("Predict"):
    proba = model.predict_proba(x)[0,1]
    thresh = 0.5
    pred = "Churn" if proba >= thresh else "No Churn"
    
    st.write(f"Prob(Churn) = {proba:.3f}  →  **{pred}**")
    
    
