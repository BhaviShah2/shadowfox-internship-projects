import streamlit as st
import requests

st.set_page_config(page_title="Boston House Prediction", page_icon="🏠")
st.title("🏠 Boston House Price Prediction")

BACKEND_URL = "http://localhost:8000"

st.markdown("Enter the property details below to predict the house price.")

with st.form("boston_form"):
    col1, col2 = st.columns(2)

    with col1:
        crim = st.number_input("CRIM (crime rate)", value=0.1, format="%.4f")
        zn = st.number_input("ZN (residential land %)", value=0.0)
        indus = st.number_input("INDUS (non-retail business acres %)", value=7.0)
        chas = st.selectbox("CHAS (bounds Charles river?)", [0, 1])
        nox = st.number_input("NOX (nitric oxide concentration)", value=0.5, format="%.3f")
        rm = st.number_input("RM (avg rooms per dwelling)", value=6.0)
        age = st.number_input("AGE (% built before 1940)", value=65.0)

    with col2:
        dis = st.number_input("DIS (distance to employment centers)", value=4.0)
        rad = st.number_input("RAD (accessibility to highways)", value=4.0)
        tax = st.number_input("TAX (property tax rate)", value=300.0)
        ptratio = st.number_input("PTRATIO (pupil-teacher ratio)", value=18.0)
        b = st.number_input("B (proportion of Black residents metric)", value=390.0)
        lstat = st.number_input("LSTAT (% lower status population)", value=12.0)

    submitted = st.form_submit_button("Predict Price")

if submitted:
    payload = {
        "CRIM": crim, "ZN": zn, "INDUS": indus, "CHAS": chas,
        "NOX": nox, "RM": rm, "AGE": age, "DIS": dis,
        "RAD": rad, "TAX": tax, "PTRATIO": ptratio, "B": b, "LSTAT": lstat
    }

    try:
        with st.spinner("Calling backend API..."):
            response = requests.post(f"{BACKEND_URL}/predict/boston", json=payload, timeout=10)

        if response.status_code == 200:
            result = response.json()
            st.success(f"### Predicted House Price: ${result['predicted_price_usd']:.2f}")
        else:
            st.error(f"Backend error: {response.text}")

    except requests.exceptions.ConnectionError:
        st.error(
            "⚠️ Could not connect to the backend API. "
            "Make sure it's running: `uvicorn main:app --reload --port 8000`"
        )