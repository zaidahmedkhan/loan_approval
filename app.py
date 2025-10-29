import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load('loan_model.pkl')

st.set_page_config(page_title="Loan Approval Prediction", page_icon="💰")
st.title("💰 Loan Approval Prediction System")
st.write("Enter your details to check if your loan will be approved.")

# Currency exchange rates to INR (approximate as of Oct 2025)
exchange_rates = {
    "INR": 1.0,
    "USD": 83.0,
    "EUR": 90.0,
    "GBP": 105.0,
    "CAD": 62.0,
    "AUD": 55.0, 
    "PKR": 0.47,
}

# --- Input fields ---
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.selectbox("Self Employed", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])

# Currency selector for incomes
income_currency = st.selectbox("Income Currency", list(exchange_rates.keys()))
applicant_income_full = st.number_input("Applicant Income", min_value=0)
coapplicant_income_full = st.number_input("Coapplicant Income", min_value=0)

# Currency selector for loan amount
loan_currency = st.selectbox("Loan Amount Currency", list(exchange_rates.keys()))
loan_amount_full = st.number_input("Loan Amount", min_value=0)

loan_term = st.number_input("Loan Term (in days)", min_value=0)
credit_history = st.selectbox("Credit History", [1.0, 0.0])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

# --- Convert categorical data ---
gender = 0 if gender == "Male" else 1  # Male=0, Female=1
married = 1 if married == "Yes" else 0
education = 1 if education == "Graduate" else 0
self_employed = 1 if self_employed == "Yes" else 0
# Property Area dummies
property_rural = 1 if property_area == "Rural" else 0
property_semiurban = 1 if property_area == "Semiurban" else 0
property_urban = 1 if property_area == "Urban" else 0
# Dependents dummies
dependents_0 = 1 if dependents == "0" else 0
dependents_1 = 1 if dependents == "1" else 0
dependents_2 = 1 if dependents == "2" else 0
dependents_3 = 1 if dependents == "3+" else 0

# --- Convert incomes to INR ---
applicant_income = applicant_income_full * exchange_rates[income_currency]
coapplicant_income = coapplicant_income_full * exchange_rates[income_currency]

# --- Convert loan amount to INR thousands ---
loan_amount_inr = loan_amount_full * exchange_rates[loan_currency]
loan_amount_thousands = loan_amount_inr / 1000.0

# --- Prepare input data ---
input_data = np.array([[gender, married, education, self_employed,
                        applicant_income, coapplicant_income,
                        loan_amount_thousands, loan_term, credit_history,
                        property_rural, property_semiurban, property_urban,
                        dependents_0, dependents_1, dependents_2, dependents_3]])

# --- Predict button ---
if st.button("Check Loan Approval"):
    prediction = model.predict(input_data)
    if prediction[0] == 1:
        st.success("✅ Congratulations! Your loan is likely to be approved.")
    else:
        st.error("❌ Sorry, your loan is likely to be rejected.")