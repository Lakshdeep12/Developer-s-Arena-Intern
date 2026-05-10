import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import pickle
import os
import logging

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ml-pipeline")

def load_data(path):
    logger.info(f"Loading data from {path}")
    return pd.read_csv(path)

def build_pipeline():
    # Define features
    numeric_features = ['Area', 'Bedrooms', 'Bathrooms', 'Age']
    categorical_features = ['Location', 'Property_Type']

    # Preprocessing
    numeric_transformer = Pipeline(steps=[
        ('scaler', StandardScaler())
    ])

    categorical_transformer = Pipeline(steps=[
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ])

    # Full pipeline with XGBoost
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('model', XGBRegressor(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=5,
            random_state=42
        ))
    ])
    
    return pipeline

def train():
    # 1. Load Data
    data_path = 'data/house_prices.csv'
    if not os.path.exists(data_path):
        # Handle case where script is run from root or Month-6
        data_path = '../../data/house_prices.csv'
        
    df = load_data(data_path)
    
    # 2. Features and Target
    X = df[['Area', 'Bedrooms', 'Bathrooms', 'Age', 'Location', 'Property_Type']]
    y = df['Price']
    
    # 3. Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 4. Build and Train
    pipeline = build_pipeline()
    logger.info("Training model...")
    pipeline.fit(X_train, y_train)
    
    # 5. Evaluate
    predictions = pipeline.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    
    logger.info(f"Model Performance: MAE = {mae:.2f}, R2 = {r2:.4f}")
    
    # 6. Save Model
    os.makedirs('Month-6/backend/models', exist_ok=True)
    with open('Month-6/backend/models/house_price_model.pkl', 'wb') as f:
        pickle.dump(pipeline, f)
    logger.info("Model saved to Month-6/backend/models/house_price_model.pkl")

if __name__ == "__main__":
    train()
