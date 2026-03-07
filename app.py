import pickle
import streamlit as st
import numpy as np

# Load model
with open("model.pkl","rb") as file:
    model = pickle.load(file)

st.title("Customer Churn Prediction")

# Inputs

gender = st.selectbox("Gender",["Female","Male"])
SeniorCitizen = st.selectbox("Senior Citizen",[0,1])
Partner = st.selectbox("Partner",["Yes","No"])
Dependents = st.selectbox("Dependents",["Yes","No"])

tenure = st.number_input("Tenure (months)",0,72)

PhoneService = st.selectbox("Phone Service",["Yes","No"])
MultipleLines = st.selectbox("Multiple Lines",["Yes","No","No phone service"])

InternetService = st.selectbox("Internet Service",["DSL","Fiber optic","No"])

OnlineSecurity = st.selectbox("Online Security",["Yes","No","No internet service"])
OnlineBackup = st.selectbox("Online Backup",["Yes","No","No internet service"])

DeviceProtection = st.selectbox("Device Protection",["Yes","No","No internet service"])
TechSupport = st.selectbox("Tech Support",["Yes","No","No internet service"])

StreamingTV = st.selectbox("Streaming TV",["Yes","No","No internet service"])
StreamingMovies = st.selectbox("Streaming Movies",["Yes","No","No internet service"])

Contract = st.selectbox("Contract",["Month-to-month","One year","Two year"])

PaperlessBilling = st.selectbox("Paperless Billing",["Yes","No"])

PaymentMethod = st.selectbox("Payment Method",[
"Electronic check",
"Mailed check",
"Bank transfer (automatic)",
"Credit card (automatic)"
])

MonthlyCharges = st.number_input("Monthly Charges")
TotalCharges = st.number_input("Total Charges")

# Convert text to numbers (simple encoding)

def encode(val):
    if val=="Yes": return 1
    if val=="No": return 0
    else: return 2

gender = 1 if gender=="Male" else 0
Partner = encode(Partner)
Dependents = encode(Dependents)
PhoneService = encode(PhoneService)

# Prepare data
data = np.array([[gender,SeniorCitizen,Partner,Dependents,tenure,
PhoneService,0,0,0,0,0,0,0,0,0,0,0,MonthlyCharges,TotalCharges]])

# Prediction

if st.button("Predict"):

    pred = model.predict(data)[0]

    if pred==1:
        st.error("Customer is likely to CHURN")
    else:
        st.success("Customer will stay with the company")