import logging

# Configure logging with additional flexibility for potential file-based logging and error levels
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    datefmt='%Y-%m-%d %H:%M:%S'
)


def log_request(request):
    """
    Log details of the incoming request.

    Parameters:
        request: Flask request object
    """
    try:
        payload = request.get_json() or {}  # Ensure graceful handling for empty payloads
        logging.info(f"Request: Method={request.method}, URL={request.url}, Payload={payload}")
    except Exception as e:
        logging.error(f"Error while logging request: {e}")


def log_response(response):
    """
    Log details of the outgoing response.

    Parameters:
        response (dict): Response sent by Flask endpoint
    """
    try:
        logging.info(f"Response: {response}")
    except Exception as e:
        logging.error(f"Error while logging response: {e}")


def log_error(error_message):
    """
    Log error messages for the application.

    Parameters:
        error_message (str): Details of the error encountered
    """
    logging.error(f"Error: {error_message}")