import streamlit as st
import numpy as np
import pandas as pd
import pickle

# Load model
model = pickle.load(open('sonar_model.pkl', 'rb'))

st.title("Sonar Rock vs Mine Prediction")

# Load dataset
df = pd.read_csv("sonar data.csv", header=None)

# Create sample data from dataset (random row)
sample_data = ",".join(map(str, df.sample(1).iloc[0, :-1]))

# Session state
if "input_data" not in st.session_state:
    st.session_state.input_data = ""

# Button
if st.button("Use Sample Data"):
    st.session_state.input_data = sample_data

# Input box
input_data = st.text_area(
    "Enter 60 sonar values separated by commas",
    value=st.session_state.input_data,
    height=150
)

# Predict
if st.button("Predict"):

    try:
        values = [float(x.strip()) for x in input_data.split(',')]

        if len(values) != 60:
            st.error(f"Please enter exactly 60 values. You entered {len(values)}.")
        else:
            input_array = np.asarray(values).reshape(1, -1)

            prediction = model.predict(input_array)

            if prediction[0] == 'R':
                st.success("The object is a Rock 🪨")
            else:
                st.success("The object is a Mine 💣")

    except ValueError:
        st.error("Please enter valid numeric values.")
