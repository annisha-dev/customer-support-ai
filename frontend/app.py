import streamlit as st
import requests

st.title("Customer Support Ticket Classifier")

user_input = st.text_area("Enter customer complaint")

if st.button("Predict"):
    if user_input:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json={"text": user_input}
        )

        result = response.json()
        st.success(f"Predicted Category: {result['prediction']}")