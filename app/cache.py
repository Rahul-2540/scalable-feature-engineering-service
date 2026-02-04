from redis import Redis
import logging

# Initialize Redis connection
redis_client = Redis(host='localhost', port=6379, decode_responses=True)

def get_cached_data(key):
    """
    Retrieve cached data from Redis.
    :param key: Unique key for cached data.
    :return: Cached value or None if not found.
    """
    try:
        return redis_client.get(key)
    except Exception as e:
        logging.error(f"Error fetching from Redis: {e}")
        return None

def cache_data(key, value):
    """
    Store data in Redis with an expiration time of 1 hour.
    :param key: Cache key.
    :param value: Data to cache.
    """
    try:
        redis_client.set(key, str(value), ex=3600)
    except Exception as e:
        logging.error(f"Error caching data in Redis: {e}")