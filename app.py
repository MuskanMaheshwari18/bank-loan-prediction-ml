

import streamlit as st
import pickle
from PIL import Image

# LOAD MODEL
model = pickle.load(open('model1.pkl', 'rb'))

st.set_page_config(page_title="Loan Prediction", layout="centered")

# IMAGE
img = Image.open("bank.png")
st.image(img, width=150)

st.markdown("<h2 style='color:orange;'>Bank Loan Prediction System</h2>", unsafe_allow_html=True)

# USER INPUT
name = st.text_input("Full Name")

gender = st.selectbox("Gender", ["Female", "Male"])
married = st.selectbox("Marital Status", ["No", "Yes"])
dependents = st.selectbox("Dependents", [0,1,2,3])
education = st.selectbox("Education", ["Not Graduate", "Graduate"])
employment = st.selectbox("Employment", ["No", "Yes"])
property_area = st.selectbox("Property Area", ["Rural", "Semiurban", "Urban"])
credit = st.selectbox("Credit History", ["Bad", "Good"])

income = st.number_input("Applicant Income", min_value=0)
co_income = st.number_input("Co-Applicant Income", min_value=0)
loan_amt = st.number_input("Loan Amount", min_value=0)
loan_term = st.selectbox("Loan Term (months)", [180,240,300,360,480])


# ENCODING INPUT
gender = 1 if gender == "Male" else 0
married = 1 if married == "Yes" else 0
education = 1 if education == "Graduate" else 0
employment = 1 if employment == "Yes" else 0
property_area = {"Rural":0,"Semiurban":1,"Urban":2}[property_area]
credit = 1 if credit == "Good" else 0

features = [[gender, married, dependents, education,
             employment, income, co_income,
             loan_amt, loan_term, credit, property_area]]

# PREDICTION

if st.button("Predict Loan"):
    result = model.predict(features)[0]
    if result == 1:
        st.success(f"Congratulations {name}! Loan Approved ")
    else:
        st.error(f"Sorry {name}, Loan Rejected ")
