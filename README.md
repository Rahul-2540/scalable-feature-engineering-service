# Scalable Feature Engineering Service

## Overview
A Flask microservice that computes predefined features, caches results with Redis, and retrieves cached values.

## Features
1. Compute features from input JSON (`POST /compute-features`)
2. Get cached features (`GET /get-cached/<key>`)
3. Swagger-based API documentation (`GET /docs`)

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start Redis (Docker or local install):
   ```bash
   docker run -d --name redis-server -p 6379:6379 redis
   ```
3. Run the Flask application:
   ```bash
   python -m flask --app app/api.py run
   ```

## Usage
- **Compute Features**:
  ```curl
  curl -X POST http://127.0.0.1:5000/compute-features -H "Content-Type: application/json" -d '{"id": "1", "numbers": [1, 2, 3]}'
  ```
- **Get Cached Features**:
  ```curl
  curl http://127.0.0.1:5000/get-cached/1
  ```