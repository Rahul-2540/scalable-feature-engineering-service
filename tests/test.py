import pytest
import requests
from app.cache import cache_data, get_cached_data

# Base URL for the API
BASE_URL = "http://127.0.0.1:5000"

# Helper functions to simulate API and Redis interactions
def test_api_endpoint_valid_input():
    """
    Test the API endpoint with valid input JSON data.
    """
    input_data = {"value1": 10, "value2": 20}
    response = requests.post(f"{BASE_URL}/features", json=input_data)
    
    # Assert the response status and structure
    assert response.status_code == 200
    response_data = response.json()
    assert "cached" in response_data
    assert "features" in response_data

    # Assert the computed feature values are correct
    features = response_data["features"]
    assert features["sum"] == 30
    assert features["count"] == 2


def test_api_endpoint_invalid_input():
    """
    Test the API endpoint with invalid input JSON data.
    """
    input_data = "Invalid data"  # Sending a string instead of a dictionary
    response = requests.post(f"{BASE_URL}/features", json=input_data)
    
    # Assert the response status and structure
    assert response.status_code == 400
    response_data = response.json()
    assert "error" in response_data
    assert response_data["error"] == "Invalid input format. JSON object required"


def test_cache_logic():
    """
    Test Redis caching logic for storing and retrieving data.
    """
    cache_key = '{"value1": 10, "value2": 20}'
    expected_value = {"sum": 30, "count": 2}
    
    # Store the value in the cache
    cache_data(cache_key, expected_value)
    
    # Retrieve the value from the cache
    cached_data = get_cached_data(cache_key)
    assert cached_data is not None
    
    # Assert that the retrieved data matches the expected value
    assert eval(cached_data) == expected_value


def test_cache_miss_logic():
    """
    Test the behavior when Redis cache does not contain the key.
    """
    cache_key = '{"non_existent": 10}'
    
    # Attempt to retrieve a value for a key that isn't cached
    cached_data = get_cached_data(cache_key)
    assert cached_data is None


if __name__ == "__main__":
    # Run tests manually as part of execution
    pytest.main(["-v", "test.py"])