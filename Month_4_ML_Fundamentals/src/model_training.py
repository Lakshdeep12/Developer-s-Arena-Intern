import pandas as pd
import numpy as np
import pickle
import os
import sys
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
from sklearn.pipeline import Pipeline

# Append the current directory to sys.path to ensure src modules are found
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from data_preprocessing import get_preprocessing_pipeline

def train_and_evaluate_models(data_path, model_dir):
    # Load data
    df = pd.read_csv(data_path)
    X = df.drop('price', axis=1)
    y = df['price']

    # Define features
    numeric_features = ['area', 'bedrooms', 'bathrooms', 'age']
    categorical_features = ['location', 'property_type']

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Define models to compare
    models = {
        'Linear Regression': LinearRegression(),
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
        'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42)
    }

    best_model = None
    best_score = -np.inf
    results = {}

    preprocessor = get_preprocessing_pipeline(numeric_features, categorical_features)

    print("\n--- Model Training & Evaluation Report ---\n")

    for name, model in models.items():
        # Create full pipeline
        pipeline = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('regressor', model)
        ])

        # Train model
        pipeline.fit(X_train, y_train)

        # Predict and evaluate
        y_pred = pipeline.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))

        results[name] = {'R2': r2, 'MAE': mae, 'RMSE': rmse}
        print(f"{name}:")
        print(f"  R2 Score: {r2:.4f}")
        print(f"  MAE: ₹{mae:,.2f}")
        print(f"  RMSE: ₹{rmse:,.2f}\n")

        if r2 > best_score:
            best_score = r2
            best_model = pipeline
            best_model_name = name

    print(f"Best Model: {best_model_name} (Score: {best_score:.4f})")

    # Save the best model
    os.makedirs(model_dir, exist_ok=True)
    model_path = os.path.join(model_dir, 'house_price_model.pkl')
    with open(model_path, 'wb') as f:
        pickle.dump(best_model, f)
    
    print(f"Model saved to {model_path}")

    # Feature Importance (for Random Forest or Gradient Boosting)
    if 'Random Forest' in models or 'Gradient Boosting' in models:
        regressor = best_model.named_steps['regressor']
        if hasattr(regressor, 'feature_importances_'):
            # Get feature names from preprocessor
            ohe = best_model.named_steps['preprocessor'].named_transformers_['cat'].named_steps['onehot']
            cat_feature_names = ohe.get_feature_names_out(categorical_features).tolist()
            feature_names = numeric_features + cat_feature_names
            
            importances = regressor.feature_importances_
            feat_imp = pd.Series(importances, index=feature_names).sort_values(ascending=False)
            
            print("\n--- Top Feature Importances ---")
            print(feat_imp.head(10))

    return best_model, results

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(BASE_DIR, 'data', 'house_data.csv')
    model_dir = os.path.join(BASE_DIR, 'models')
    train_and_evaluate_models(data_path, model_dir)
