import pandas as pd
import numpy as np
import pickle
import os
import sys

# Add src to path for data_preprocessing if needed
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

class HousePricePredictor:
    def __init__(self, model_path=None):
        if model_path is None:
            # Default path relative to this script
            BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            model_path = os.path.join(BASE_DIR, 'models', 'house_price_model.pkl')
        
        self.model_path = model_path
        self.model = self._load_model()

    def _load_model(self):
        try:
            with open(self.model_path, 'rb') as f:
                model = pickle.load(f)
            print(f"Model loaded successfully from {self.model_path}")
            return model
        except Exception as e:
            print(f"Error loading model: {e}")
            return None

    def predict(self, features):
        """
        Predicts house price for given features.
        features: dict or list of dicts with keys matching original dataset.
        """
        if self.model is None:
            return None
        
        try:
            if isinstance(features, dict):
                features = [features]
            
            df_features = pd.DataFrame(features)
            
            # Ensure columns are in correct order if needed (Pipeline handles this if named columns are used)
            prediction = self.model.predict(df_features)
            return prediction
        except Exception as e:
            print(f"Prediction error: {e}")
            return None

if __name__ == "__main__":
    predictor = HousePricePredictor()
    sample_input = {
        'area': 1200,
        'bedrooms': 3,
        'bathrooms': 2,
        'age': 5,
        'location': 'City Center',
        'property_type': 'Apartment'
    }
    pred = predictor.predict(sample_input)
    if pred is not None:
        print(f"Sample Prediction: ₹{pred[0]:,.2f}")
