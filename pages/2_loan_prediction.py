import streamlit as st
import requests

st.set_page_config(page_title="Loan Prediction", page_icon="💰")
st.title("💰 Loan Approval Prediction")

BACKEND_URL = "http://localhost:8000"

st.markdown("Enter applicant details below to predict loan approval status.")

with st.form("loan_form"):
    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        married = st.selectbox("Married", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
        education = st.selectbox("Education", ["Graduate", "Not Graduate"])
        self_employed = st.selectbox("Self Employed", ["Yes", "No"])
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

    with col2:
        applicant_income = st.number_input("Applicant Income", value=5000)
        coapplicant_income = st.number_input("Coapplicant Income", value=0)
        loan_amount = st.number_input("Loan Amount (in thousands)", value=150)
        loan_term = st.number_input("Loan Amount Term (in days)", value=360)
        credit_history = st.selectbox("Credit History", [1.0, 0.0])

    submitted = st.form_submit_button("Predict Loan Status")

if submitted:
    payload = {
        "Gender": gender,
        "Married": married,
        "Dependents": dependents,
        "Education": education,
        "Self_Employed": self_employed,
        "ApplicantIncome": applicant_income,
        "CoapplicantIncome": coapplicant_income,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_term,
        "Credit_History": credit_history,
        "Property_Area": property_area
    }

    try:
        with st.spinner("Calling backend API..."):
            response = requests.post(f"{BACKEND_URL}/predict/loan", json=payload, timeout=10)

        if response.status_code == 200:
            result = response.json()
            if result["approved"]:
                st.success(f"### ✅ Loan Approved (confidence: {result['probability_approved']*100:.1f}%)")
            else:
                st.error(f"### ❌ Loan Not Approved (confidence: {(1-result['probability_approved'])*100:.1f}%)")
        else:
            st.error(f"Backend error: {response.text}")

    except requests.exceptions.ConnectionError:
        st.error(
            "⚠️ Could not connect to the backend API. "
            "Make sure it's running: `uvicorn main:app --reload --port 8000`"
        )