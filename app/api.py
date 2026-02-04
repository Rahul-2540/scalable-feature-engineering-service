from flask import Flask, request, jsonify
from redis import Redis
import hashlib
import logging

# Setup logging configuration
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")

# Initialize Redis connection
try:
    redis_client = Redis(host='redis-server', port=6379, decode_responses=True)  # Use 'redis-server' as hostname
    redis_client.ping()  # Confirm Redis connectivity
    logging.info("Successfully connected to Redis!")
except Exception as e:
    logging.error(f"Failed to connect to Redis: {e}")
    raise e  # Terminate application if Redis isn't reachable

# Initialize Flask app
app = Flask(__name__)

def compute_features(data):
    """
    Logic for feature computation.
    - Example: Compute the sum of numeric fields and count of keys in the JSON object.
    """
    if not all(isinstance(value, (int, float)) for value in data.values()):
        return {"error": "All input values must be numeric"}
    return {"sum": sum(data.values()), "count": len(data)}

@app.route('/features', methods=['POST'])
def get_features():
    """
    REST API Endpoint to compute features.
    - Input: JSON object.
    - Process:
        - Validate input.
        - Check Redis cache for precomputed features.
        - Compute features if not cached.
        - Cache computed features in Redis.
    - Output:
        - Cached or computed features.
    """
    try:
        # Validate input JSON
        input_data = request.json
        if not isinstance(input_data, dict):
            return jsonify({"error": "Invalid input format. JSON object required."}), 400

        # Generate a unique Redis key from the input hash
        input_hash = hashlib.sha256(str(input_data).encode()).hexdigest()

        # Check Redis cache for precomputed features
        cached_response = redis_client.get(input_hash)
        if cached_response:
            logging.info("Cache hit!")
            return jsonify({"cached": True, "features": eval(cached_response)})

        # Cache miss: Compute features
        features = compute_features(input_data)

        # Store computed features in Redis with an expiration of 1 hour
        redis_client.set(input_hash, str(features), ex=3600)
        logging.info("Cache miss. Computed and cached.")

        return jsonify({"cached": False, "features": features})
    except Exception as e:
        logging.error(f"Error processing request: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    # Run the Flask app on all available network interfaces
    app.run(debug=True, host="0.0.0.0", port=5000)