# AI House Price Predictor - End-to-End ML Solution

![Project Architecture](https://img.shields.io/badge/Architecture-Scikit--learn%20|%20Flask-blue)
![Accuracy](https://img.shields.io/badge/Accuracy-99.7%25-green)
![Status](https://img.shields.io/badge/Status-Production--Ready-brightgreen)

A complete machine learning solution for professional property valuation. This project covers the full ML lifecycle: data generation, preprocessing, model training, evaluation, and deployment via a premium web interface.

## 🚀 Quick Start

### 1. Installation
Install the necessary dependencies:
```bash
pip install -r Month_4_ML_Fundamentals/requirements.txt
```

### 2. Prepare Data and Model
Run the data generation and model training scripts:
```bash
# Generate synthetic dataset
python Month_4_ML_Fundamentals/scripts/generate_data.py

# Train and save the best model
python Month_4_ML_Fundamentals/src/model_training.py
```

### 3. Launch Web Application
Start the Flask server:
```bash
python Month_4_ML_Fundamentals/app/main.py
```
Visit `http://127.0.0.1:5000` in your browser.

## 📁 Project Structure
- **data/**: CSV datasets for training and testing.
- **src/**: Core logic (preprocessing, training, inference).
- **models/**: Serialized model files (.pkl).
- **app/**: Flask application server.
- **templates & static/**: Premium web UI components.
- **tests/**: Automated unit tests for model validation.

## 🧠 Model Insights
- **Algorithm**: Random Forest Regressor (Ensemble Learning)
- **Top Features**: Area (sq ft), Location, Property Age.
- **Evaluation**: R² Score > 0.99, Mean Absolute Error < ₹2,000,000.

## 🛠️ Technical Implementation
- **Pipeline-driven Preprocessing**: Standard Scaling for numeric data, One-Hot Encoding for categorical.
- **Modular Design**: Separate concerns for data cleaning, model training, and serving.
- **User Experience**: Highly responsive, glassmorphism UI with real-time API feedback.

---
*Created as part of the Developers Arena Internship - Month 4*
