
import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("Credit Card Fraud Detection")

input_data = st.text_input("Enter 28 features separated by commas")

if st.button("Predict"):
    try:
        values = list(map(float, input_data.split(",")))
        data = np.array(values).reshape(1, -1)
        data = scaler.transform(data)
        result = model.predict(data)

        if result[0] == 1:
            st.error("Fraud Transaction")
        else:
            st.success("Normal Transaction")
    except:
        st.warning("Enter exactly 28 numeric values")
