import sys
import os
import unittest
import pandas as pd
import numpy as np

# Add src to sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(BASE_DIR, 'src'))

from model_inference import HousePricePredictor

class TestModel(unittest.TestCase):
    def setUp(self):
        self.model_path = os.path.join(BASE_DIR, 'models', 'house_price_model.pkl')
        self.predictor = HousePricePredictor(self.model_path)

    def test_model_loaded(self):
        """Test if the model is loaded correctly."""
        self.assertIsNotNone(self.predictor.model)

    def test_single_prediction(self):
        """Test if a single prediction returns a float value."""
        sample_input = {
            'area': 1500,
            'bedrooms': 2,
            'bathrooms': 2,
            'age': 10,
            'location': 'Suburbs',
            'property_type': 'Villa'
        }
        pred = self.predictor.predict(sample_input)
        self.assertIsNotNone(pred)
        self.assertEqual(len(pred), 1)
        self.assertIsInstance(pred[0], (float, np.float32, np.float64, int))

    def test_prediction_logic(self):
        """Test if larger area generally leads to higher price."""
        input_small = {'area': 1000, 'bedrooms': 2, 'bathrooms': 1, 'age': 5, 'location': 'Rural', 'property_type': 'Apartment'}
        input_large = {'area': 4000, 'bedrooms': 2, 'bathrooms': 1, 'age': 5, 'location': 'Rural', 'property_type': 'Apartment'}
        
        pred_small = self.predictor.predict(input_small)[0]
        pred_large = self.predictor.predict(input_large)[0]
        
        self.assertGreater(pred_large, pred_small)

if __name__ == '__main__':
    unittest.main()
