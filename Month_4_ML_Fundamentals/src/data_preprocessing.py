import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

def get_preprocessing_pipeline(numeric_features, categorical_features):
    """
    Creates a preprocessing pipeline for numeric and categorical features.
    """
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ])

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
        ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ])
    
    return preprocessor

def load_and_preprocess_data(filepath):
    """
    Loads data and performs initial cleaning.
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Dataset loaded successfully with {df.shape[0]} rows and {df.shape[1]} columns.")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

if __name__ == "__main__":
    # Test the preprocessing module
    df = load_and_preprocess_data('Month_4_ML_Fundamentals/data/house_data.csv')
    if df is not None:
        num_cols = ['area', 'bedrooms', 'bathrooms', 'age']
        cat_cols = ['location', 'property_type']
        pipeline = get_preprocessing_pipeline(num_cols, cat_cols)
        print("Preprocessing pipeline created successfully.")
