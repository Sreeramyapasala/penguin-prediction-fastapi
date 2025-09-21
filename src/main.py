from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
from src.predict import make_prediction

# --- API Metadata ---
# This information appears in the documentation
app = FastAPI(
    title="Penguin Species Prediction API",
    description="An API to predict the species of a Palmer Penguin based on its measurements.",
    version="1.0.0",
)

# --- Pydantic Models for Data Validation ---
# Defines the structure of the request body
class PenguinFeatures(BaseModel):
    bill_length_mm: float
    bill_depth_mm: float
    flipper_length_mm: float
    body_mass_g: float

# Defines the structure of the response
class PredictionResponse(BaseModel):
    prediction: str

# --- API Endpoints ---
# The 'tags' are used to group endpoints in the documentation
@app.get("/", tags=["Health Check"])
def health_check():
    """A simple endpoint to confirm the API is running."""
    return {"status": "ok"}

@app.post('/predict', tags=["Prediction"], response_model=PredictionResponse)
def predict(features: PenguinFeatures):
    """
    Accepts penguin features and returns a predicted species.
    """
    input_data = np.array([[
        features.bill_length_mm,
        features.bill_depth_mm,
        features.flipper_length_mm,
        features.body_mass_g
    ]])
    
    prediction_result = make_prediction(input_data)
    
    # Return the prediction in the format defined by PredictionResponse
    return {"prediction": prediction_result[0]}
