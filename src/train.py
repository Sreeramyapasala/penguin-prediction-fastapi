import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
from palmerpenguins import load_penguins
import os

# Create the model directory if it doesn't exist
if not os.path.exists('../model'):
    os.makedirs('../model')

# Load and preprocess data
penguins = load_penguins()
penguins = penguins.dropna()

# Define features and target
features = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
target = "species"

X = penguins[features]
y = penguins[target]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save the model with the correct name
joblib.dump(model, '../model/penguins_model.pkl')

print("Penguins model trained and saved as penguins_model.pkl")
