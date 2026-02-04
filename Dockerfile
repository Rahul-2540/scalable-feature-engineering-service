# Use official Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy application files
COPY app /app

# Expose port
EXPOSE 5000

# Start the service
CMD ["python", "api.py"]