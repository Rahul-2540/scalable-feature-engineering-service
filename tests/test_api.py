import pytest
import requests

BASE_URL = "http://127.0.0.1:5000"

def test_features_valid_input():
    response = requests.post(f"{BASE_URL}/features", json={"value1": 10, "value2": 20})
    assert response.status_code == 200
    assert response.json()["cached"] in [True, False]
    assert "features" in response.json()

def test_features_invalid_input():
    response = requests.post(f"{BASE_URL}/features", json="Invalid")
    assert response.status_code == 400
    assert "error" in response.json()