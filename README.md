
# Customer Churn Prediction App

This project is a simple Streamlit web application that predicts customer churn using a machine learning model trained on customer data.

## Features
- Collects age, gender, tenure, and monthly charges from the user.
- Loads model and scaler files to make predictions.
- Displays the prediction result visually to the user.

## Usage
1. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the Streamlit application:
   ```bash
   streamlit run app.py
   ```
3. Make sure the model files (`model.pkl`, `scaler.pkl`) and the data file (`customer_churn_data.csv`) are present in the project folder.

## File Descriptions
- `app.py`: Streamlit interface and prediction application
- `notebook.ipynb`: Data analysis and model training
- `model.pkl`: Trained machine learning model
- `scaler.pkl`: Feature scaler
- `customer_churn_data.csv`: Customer data

## Screenshot
Example application interface:

![screenshot](screenshot.png)

## Contribution
To contribute, please submit a pull request.

---

**Note:** This project is for educational purposes. Please review the model and data carefully before using it with real customer data.
