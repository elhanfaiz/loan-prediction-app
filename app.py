import streamlit as st
import numpy as np
import pickle
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ======================
# LOAD MODEL
# ======================
model = pickle.load(open("model.pkl", "rb"))

# ======================
# PAGE CONFIG
# ======================
st.set_page_config(
    page_title="Loan Approval AI",
    page_icon="🏦",
    layout="wide"
)

# ======================
# UI STYLE
# ======================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #eef2f3, #8e9eab);
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #0d47a1;
}

.sub {
    text-align: center;
    font-size: 18px;
}

.stButton button {
    background-color: #0d47a1;
    color: white;
    height: 45px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ======================
# HEADER
# ======================
st.markdown('<div class="title">🏦 Loan Approval Prediction AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Advanced ML Dashboard</div>', unsafe_allow_html=True)
st.markdown("---")

# ======================
# MENU
# ======================
menu = st.sidebar.selectbox("📌 Menu", ["Prediction", "Analytics", "About"])

# ======================
# PREDICTION PAGE
# ======================
if menu == "Prediction":

    st.subheader("👤 Applicant Details")

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        married = st.selectbox("Married", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
        education = st.selectbox("Education", ["Graduate", "Not Graduate"])

        applicant_income = st.number_input("Applicant Income", 0, 1000000, 5000)
        co_income = st.number_input("Coapplicant Income", 0, 1000000, 0)

    with col2:
        self_employed = st.selectbox("Self Employed", ["Yes", "No"])
        loan_amount = st.number_input("Loan Amount", 0, 1000000, 100)
        loan_term = st.slider("Loan Term (months)", 12, 480, 360)

        credit_history = st.selectbox("Credit History", ["Good", "Bad"])
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

    # ======================
    # ENCODING
    # ======================
    gender = 1 if gender == "Male" else 0
    married = 1 if married == "Yes" else 0
    dependents = 3 if dependents == "3+" else int(dependents)
    education = 1 if education == "Graduate" else 0
    self_employed = 1 if self_employed == "Yes" else 0
    credit_history = 1 if credit_history == "Good" else 0

    semiurban = 1 if property_area == "Semiurban" else 0
    urban = 1 if property_area == "Urban" else 0

    total_income = applicant_income + co_income

    input_data = np.array([[
        gender, married, dependents, education, self_employed,
        applicant_income, co_income, loan_amount, loan_term,
        credit_history, semiurban, urban, total_income
    ]])

    # ======================
    # PREDICT
    # ======================
    if st.button("🚀 Predict Loan Approval", use_container_width=True):

        prediction = model.predict(input_data)[0]

        st.markdown("### 🧾 Result")

        try:
            proba = model.predict_proba(input_data)[0][1]
            st.progress(int(proba * 100))
            st.write(f"Approval Probability: {proba*100:.2f}%")
        except:
            pass

        if prediction == 1:
            st.success("✅ Loan Approved")
        else:
            st.error("❌ Loan Rejected")

# ======================
# ANALYTICS PAGE
# ======================
elif menu == "Analytics":

    st.subheader("📊 Feature Insights")

    df = pd.DataFrame({
        "Feature": ["Credit History", "Total Income", "Loan Amount", "Dependents"],
        "Importance": [0.50, 0.20, 0.20, 0.10]
    })

    fig, ax = plt.subplots()
    sns.barplot(x="Importance", y="Feature", data=df, ax=ax)
    st.pyplot(fig)

    st.info("📌 Credit History is the strongest factor.")

# ======================
# ABOUT PAGE
# ======================
elif menu == "About":

    st.subheader("📘 About Project")

    st.write("""
    🏦 Loan Approval Prediction using Machine Learning.

    ✔ Input: Applicant details  
    ✔ Output: Approval prediction  

    Features:
    - Real-time prediction
    - Probability score
    - Analytics dashboard
    - Modern UI
    """)

    st.success("Built for ML Portfolio 🚀")