import joblib
import pandas as pd
import numpy as np

# Load the trained model
model = joblib.load('../model/penguins_model.pkl')

def make_prediction(input_data):
    """
    Uses the loaded model to make a prediction on the input data.
    """
    # The model expects a DataFrame, so we convert the input
    df = pd.DataFrame(input_data, columns=["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"])
    prediction = model.predict(df)
    return prediction
