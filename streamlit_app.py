import streamlit as st
import requests
import pandas as pd

st.set_page_config(layout="wide")

st.title('Penguin Species Prediction App')
st.write("This app uses a machine learning model to predict the species of a Palmer Penguin based on its measurements.")

# Sidebar for user input
st.sidebar.header('Penguin Features')

def user_input_features():
    bill_length_mm = st.sidebar.slider('Bill Length (mm)', 32.1, 59.6, 43.9)
    bill_depth_mm = st.sidebar.slider('Bill Depth (mm)', 13.1, 21.5, 17.1)
    flipper_length_mm = st.sidebar.slider('Flipper Length (mm)', 172.0, 231.0, 200.0)
    body_mass_g = st.sidebar.slider('Body Mass (g)', 2700.0, 6300.0, 4200.0)
    
    data = {
        'bill_length_mm': bill_length_mm,
        'bill_depth_mm': bill_depth_mm,
        'flipper_length_mm': flipper_length_mm,
        'body_mass_g': body_mass_g
    }
    return data

input_data = user_input_features()

# Display user input
st.subheader('User Input Features')
input_df = pd.DataFrame([input_data])
st.write(input_df)

# Prediction button
if st.button('Predict Penguin Species'):
    # Send data to the FastAPI backend for prediction
    response = requests.post("http://127.0.0.1:8000/predict", json=input_data)
    
    if response.status_code == 200:
        prediction = response.json()['prediction']
        st.subheader('Prediction')
        st.success(f"The predicted penguin species is: **{prediction}**")
    else:
        st.error("Error: Could not get a prediction from the API.")
        st.write(response.text)