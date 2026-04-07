import pandas as pd
import numpy as np
import os

def generate_house_data(n_samples=1000):
    np.random.seed(42)
    
    data = {
        'area': np.random.randint(800, 5000, n_samples),
        'bedrooms': np.random.randint(1, 6, n_samples),
        'bathrooms': np.random.randint(1, 5, n_samples),
        'age': np.random.randint(0, 50, n_samples),
        'location': np.random.choice(['City Center', 'Suburbs', 'Rural', 'Downtown', 'Coastal'], n_samples),
        'property_type': np.random.choice(['Apartment', 'Villa', 'Townhouse', 'Penthouse'], n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Simpler price calculation
    price = 500000.0 + \
            df['area'] * 5000.0 + \
            df['bedrooms'] * 200000.0 + \
            df['bathrooms'] * 150000.0 - \
            df['age'] * 10000.0
            
    # Add location multiplier
    loc_mult = {'City Center': 1.5, 'Downtown': 1.8, 'Coastal': 1.6, 'Suburbs': 1.1, 'Rural': 0.8}
    for loc, mult in loc_mult.items():
        price[df['location'] == loc] *= mult
    
    df['price'] = price.astype(float)
    
    save_dir = os.path.join('Month_4_ML_Fundamentals', 'data')
    os.makedirs(save_dir, exist_ok=True)
    save_path = os.path.join(save_dir, 'house_data.csv')
    df.to_csv(save_path, index=False)
    print(f"Generated {n_samples} samples and saved to {save_path}")

if __name__ == "__main__":
    generate_house_data()
