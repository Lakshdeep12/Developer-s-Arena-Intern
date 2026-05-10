from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from typing import List
import uvicorn
import time
import os
import tensorflow as tf
import numpy as np
from src.data_processing.processor import TextPreprocessor
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import logging

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("sentipulse-api")

app = FastAPI(title="SentiPulse Pro API", version="1.0.0")

# Prometheus Metrics
REQUEST_COUNT = Counter("api_requests_total", "Total API Requests", ["endpoint", "sentiment"])
LATENCY = Histogram("api_request_latency_seconds", "Request Latency", ["endpoint"])

# Load Model and Preprocessor
MODEL_PATH = 'Month-5/models/sentiment_model.h5'
TOKENIZER_PATH = 'Month-5/models/tokenizer.pickle'

processor = TextPreprocessor()
model = None

@app.on_event("startup")
def load_artifacts():
    global model, processor
    if os.path.exists(MODEL_PATH) and os.path.exists(TOKENIZER_PATH):
        logger.info("Loading model and tokenizer...")
        model = tf.keras.models.load_model(MODEL_PATH)
        processor.load_tokenizer(TOKENIZER_PATH)
    else:
        logger.warning("Model or Tokenizer not found! Please run training first.")

class SentimentRequest(BaseModel):
    text: str

class SentimentResponse(BaseModel):
    sentiment: str
    confidence: float
    latency_ms: float

SENTIMENT_MAP = {0: "Negative", 1: "Neutral", 2: "Positive"}

@app.post("/predict", response_model=SentimentResponse)
async def predict(request: SentimentRequest):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    start_time = time.time()
    
    try:
        # Preprocess
        processed_text = processor.transform([request.text])
        
        # Predict
        prediction = model.predict(processed_text)
        sentiment_idx = np.argmax(prediction[0])
        confidence = float(np.max(prediction[0]))
        
        sentiment_label = SENTIMENT_MAP[sentiment_idx]
        
        latency = (time.time() - start_time) * 1000
        
        # Metrics
        REQUEST_COUNT.labels(endpoint="/predict", sentiment=sentiment_label).inc()
        LATENCY.labels(endpoint="/predict").observe(latency / 1000)
        
        return SentimentResponse(
            sentiment=sentiment_label,
            confidence=confidence,
            latency_ms=latency
        )
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during prediction")

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": model is not None}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
