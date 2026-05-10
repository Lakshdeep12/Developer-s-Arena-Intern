import numpy as np
import pandas as pd
import os
from src.data_processing.processor import TextPreprocessor
from src.models.lstm_model import build_model
from sklearn.model_selection import train_test_split
import tensorflow as tf

def generate_sample_data(num_samples=1000):
    """Generate sample sentiment data for demonstration."""
    texts = [
        "This product is amazing and I love it!",
        "Absolutely terrible, worst experience ever.",
        "It's okay, nothing special but does the job.",
        "Fantastic quality and fast shipping.",
        "Waste of money, do not buy.",
        "Average product, could be better.",
        "I am very happy with my purchase.",
        "The item arrived broken and late.",
        "Meh, it's fine I guess.",
        "Truly a masterpiece, highly recommended."
    ] * (num_samples // 10)
    
    # 0: Negative, 1: Neutral, 2: Positive
    labels = [2, 0, 1, 2, 0, 1, 2, 0, 1, 2] * (num_samples // 10)
    
    return texts, labels

def train():
    print("--- Starting SentiPulse Pro Training ---")
    
    # 1. Load Data
    print("Loading data...")
    texts, labels = generate_sample_data(2000)
    
    # 2. Preprocess
    print("Preprocessing text...")
    processor = TextPreprocessor(max_words=10000, max_len=200)
    processor.fit(texts)
    X = processor.transform(texts)
    y = np.array(labels)
    
    # 3. Split Data
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 4. Build Model
    print("Building model...")
    model = build_model(vocab_size=10000, max_len=200)
    
    # 5. Train
    print("Training...")
    early_stopping = tf.keras.callbacks.EarlyStopping(
        monitor='val_loss', patience=3, restore_best_weights=True
    )
    
    history = model.fit(
        X_train, y_train,
        validation_data=(X_val, y_val),
        epochs=10,
        batch_size=32,
        callbacks=[early_stopping]
    )
    
    # 6. Save Artifacts
    print("Saving artifacts...")
    os.makedirs('Month-5/models', exist_ok=True)
    model.save('Month-5/models/sentiment_model.h5')
    processor.save_tokenizer('Month-5/models/tokenizer.pickle')
    
    print("--- Training Complete! ---")

if __name__ == "__main__":
    train()
