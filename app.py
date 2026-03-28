import streamlit as st
import numpy as np
import pickle

# load model
model = pickle.load(open("model.pkl", "rb"))

# page config
st.set_page_config(page_title="Loan Prediction", page_icon="🏦")

# title
st.markdown("<h1 style='text-align: center;'>🏦 Loan Prediction App</h1>", unsafe_allow_html=True)
st.write("### Enter your details below 👇")

# inputs
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    married = st.selectbox("Married", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
    education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self Employed", ["Yes", "No"])

with col2:
    property_area = st.selectbox("Property Area", ["Rural", "Semiurban", "Urban"])
    income = st.number_input("Applicant Income")
    co_income = st.number_input("Coapplicant Income")
    loan_amount = st.number_input("Loan Amount")
    loan_term = st.number_input("Loan Term")
    credit_history = st.selectbox("Credit History", [1, 0])

# encoding
gender = 1 if gender == "Female" else 0
married = 1 if married == "Yes" else 0
dependents = 3 if dependents == "3+" else int(dependents)
education = 1 if education == "Graduate" else 0
self_employed = 1 if self_employed == "Yes" else 0

# property encoding
if property_area == "Rural":
    semiurban = 0
    urban = 0
elif property_area == "Semiurban":
    semiurban = 1
    urban = 0
else:
    semiurban = 0
    urban = 1

total_income = income + co_income

st.write("---")

# button center
if st.button("🔍 Predict Loan Status"):

    data = np.array([[gender, married, dependents, education,
                      self_employed, income, co_income,
                      loan_amount, loan_term, credit_history,
                      semiurban, urban,
                      total_income]])

    prediction = model.predict(data)

    st.write("### Result 👇")

    if prediction[0] == 1:
        st.success("🎉 Loan Approved")
    else:
        st.error("❌ Loan Not Approved")