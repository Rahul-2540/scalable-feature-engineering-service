import pytest
from app.cache import cache_data, get_cached_data
import redis

def test_cache_data():
    """
    Test caching data into Redis.
    Verifies that data can be stored and retrieved successfully.
    """
    # Define test key-value pair
    test_key = "test_key"
    test_value = {"sum": 30, "count": 2}

    # Cache the test value
    cache_data(test_key, test_value)

    # Retrieve the cached value
    cached_value = get_cached_data(test_key)

    # Assert that the cached value matches the original value
    assert cached_value is not None
    assert eval(cached_value) == test_value


def test_cache_miss():
    """
    Test behavior when data is not present in the cache.
    Verifies that a miss returns None.
    """
    # Define a key that does not exist in the cache
    test_key = "non_existent_key"

    # Attempt to retrieve the non-existent key
    cached_value = get_cached_data(test_key)

    # Assert that the cached value is None
    assert cached_value is None


def test_redis_connection():
    """
    Test Redis connection for validity.
    Ensures the Redis server is running and accessible.
    """
    try:
        redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)
        response = redis_client.ping()
    except Exception as e:
        pytest.fail(f"Redis connection failed: {e}")

    # Assert that Redis responds with 'True' on ping
    assert response is True
