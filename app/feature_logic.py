def compute_features(data):
    """
    Logic to compute features.
    :param data: Input JSON object.
    :return: Computed features (example: sum of numeric values).
    """
    if not all(isinstance(value, (int, float)) for value in data.values()):
        return {"error": "All input values must be numeric"}
    return {"sum": sum(data.values()), "count": len(data)}