
import streamlit as st
import pandas as pd
import joblib

pipeline = joblib.load(
    r"C:\Majorproject\fraud_detection_pipeline.pkl"
)

st.set_page_config(
    page_title="Fraud Detection",
)


st.title("Fraud Detection System")

st.write(
    "Enter transaction details to check:"
)


transaction_type = st.selectbox(
    "Transaction Type",
    ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"]
)

amount = st.number_input(
    "Transaction Amount",
    min_value=0.0,
    value=1000.0
)

oldbalanceOrg = st.number_input(
    "Sender Old Balance",
    min_value=0.0,
    value=10000.0
)

newbalanceOrig = st.number_input(
    "Sender New Balance",
    min_value=0.0,
    value=9000.0
)

oldbalanceDest = st.number_input(
    "Receiver Old Balance",
    min_value=0.0,
    value=5000.0
)

newbalanceDest = st.number_input(
    "Receiver New Balance",
    min_value=0.0,
    value=6000.0
)

balanceDiffOrig = (
    oldbalanceOrg - newbalanceOrig
)

balanceDiffDest = (
    newbalanceDest - oldbalanceDest
)

if st.button("Check Transaction"):

    input_data = pd.DataFrame({
        "type": [transaction_type],
        "amount": [amount],
        "oldbalanceOrg": [oldbalanceOrg],
        "newbalanceOrig": [newbalanceOrig],
        "oldbalanceDest": [oldbalanceDest],
        "newbalanceDest": [newbalanceDest],
        "balanceDiffOrig": [balanceDiffOrig],
        "balanceDiffDest": [balanceDiffDest]
    })

    prediction = pipeline.predict(input_data)[0]

    probability = pipeline.predict_proba(
        input_data
    )[0][1]
    st.subheader("Results")

    if prediction == 1:

        st.error("Might be Fraud Transaction")

    else:

        st.success("Non-Fraud Transaction")


    st.write(
        f"Fraud Probability:{probability:.2%}"
    )