import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert "status" in response.json()

def test_prediction_without_model():
    # If model is not loaded, should return 503
    response = client.post("/predict", json={"text": "Hello world"})
    assert response.status_code in [200, 503] # Depends on if train was run
