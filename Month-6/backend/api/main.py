from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import pickle
import os
import time
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import logging

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("backend-api")

app = FastAPI(title="Real Estate Predictor API", version="1.0.0")

# Metrics
PREDICTION_COUNT = Counter("house_predictions_total", "Total house price predictions")
LATENCY = Histogram("house_prediction_latency_seconds", "Prediction latency")

# Load Model
MODEL_PATH = 'Month-6/backend/models/house_price_model.pkl'
model = None

@app.on_event("startup")
def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
        logger.info("Model loaded successfully")
    else:
        logger.warning("Model file not found! Run training script first.")

class PropertyRequest(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    age: int
    location: str
    property_type: str

@app.post("/api/v1/predict")
async def predict(request: PropertyRequest):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    start_time = time.time()
    
    try:
        # Prepare input data
        input_df = pd.DataFrame([{
            'Area': request.area,
            'Bedrooms': request.bedrooms,
            'Bathrooms': request.bathrooms,
            'Age': request.age,
            'Location': request.location,
            'Property_Type': request.property_type
        }])
        
        # Predict
        prediction = model.predict(input_df)[0]
        
        latency = time.time() - start_time
        
        # Metrics
        PREDICTION_COUNT.inc()
        LATENCY.observe(latency)
        
        return {
            "predicted_price": float(prediction),
            "currency": "INR",
            "latency_ms": latency * 1000,
            "status": "success"
        }
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal prediction error")

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": model is not None}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
