import streamlit as st
import numpy as np
import pickle

# Load trained model
model = pickle.load(open('sonar_model.pkl', 'rb'))

st.title("Sonar Rock vs Mine Prediction")

# Sample sonar data
sample_data = "0.0262,0.0582,0.1099,0.1083,0.0974,0.228,0.2431,0.3771,0.5598,0.6194,0.6333,0.706,0.5544,0.532,0.6479,0.6931,0.6759,0.7551,0.8929,0.8619,0.7974,0.6737,0.4293,0.3648,0.5331,0.2413,0.507,0.8533,0.6036,0.8514,0.8512,0.5045,0.1862,0.2709,0.4232,0.3043,0.6116,0.6756,0.5375,0.4719,0.4647,0.2587,0.2129,0.2222,0.2111,0.0176,0.1348,0.0744,0.013,0.0106,0.0033,0.0232,0.0166,0.0095,0.018,0.0244,0.0316,0.0164,0.0095,0.0078"

# Session state to store textbox value
if "input_data" not in st.session_state:
    st.session_state.input_data = ""

# Sample Data button
if st.button("Use Sample Data"):
    st.session_state.input_data = sample_data

# Text area
input_data = st.text_area(
    "Enter 60 sonar values separated by commas",
    value=st.session_state.input_data,
    height=150
)

# Predict button
if st.button("Predict"):

    try:
        values = [float(x.strip()) for x in input_data.split(',')]

        if len(values) != 60:
            st.error(f"Please enter exactly 60 values. You entered {len(values)}.")
        else:
            input_array = np.asarray(values).reshape(1, -1)

            prediction = model.predict(input_array)

            if prediction[0] == 'R':
                st.success("The object is a Rock")
            else:
                st.success("The object is a Mine")

    except ValueError:
        st.error("Please enter valid numeric values.")