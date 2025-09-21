import pandas as pd
from palmerpenguins import load_penguins
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

def load_data():
    """
    Load the penguins dataset, clean it, and encode categorical features.
    
    Returns:
        tuple: A tuple containing features (X) and the target variable (y).
    """
    # Load the dataset
    penguins = load_penguins()

    # Drop rows with missing values for simplicity
    penguins = penguins.dropna()

    # Define features (X) and target (y)
    features = [
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g",
    ]
    target = "species"

    X = penguins[features]
    y = penguins[target]

    # Encode the target variable (e.g., 'Adelie' -> 0)
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    return X, y_encoded

def split_data(X, y):
    """
    Split data into training and testing sets.
    
    Args:
        X (pd.DataFrame): Features.
        y (pd.Series): Target variable.
        
    Returns:
        tuple: A tuple containing X_train, X_test, y_train, y_test.
    """
    return train_test_split(X, y, test_size=0.2, random_state=42)