from flask import Flask, render_template, request, jsonify
import os
import sys

# Ensure src is in sys.path to find model_inference
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(BASE_DIR, 'src'))

from model_inference import HousePricePredictor

app = Flask(__name__, 
            template_folder=os.path.join(BASE_DIR, 'templates'),
            static_folder=os.path.join(BASE_DIR, 'static'))

# Initialize predictor
# Use absolute path to model
model_path = os.path.join(BASE_DIR, 'models', 'house_price_model.pkl')
predictor = HousePricePredictor(model_path)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get data from request
        data = request.json
        
        # Validations (minimal for demo)
        required_fields = ['area', 'bedrooms', 'bathrooms', 'age', 'location', 'property_type']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400
        
        # Map types
        input_data = {
            'area': float(data['area']),
            'bedrooms': int(data['bedrooms']),
            'bathrooms': int(data['bathrooms']),
            'age': int(data['age']),
            'location': data['location'],
            'property_type': data['property_type']
        }
        
        # Make prediction
        prediction = predictor.predict(input_data)
        
        if prediction is None:
            return jsonify({'error': 'Prediction failed internally.'}), 500
            
        return jsonify({
            'prediction': float(prediction[0]),
            'currency': 'INR',
            'formatted': f"₹{prediction[0]:,.2f}"
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
