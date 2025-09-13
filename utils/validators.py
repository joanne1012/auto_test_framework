import jsonschema
from typing import Dict, Any

def validate_json_schema(data: Dict[str, Any], schema: Dict[str, Any]):
    """Validate JSON data against a JSON Schema"""
    try:
        jsonschema.validate(instance=data, schema=schema)
        return True
    except jsonschema.ValidationError as e:
        raise AssertionError(f"JSON Schema validation failed: {e}")

def validate_response_time(response, max_time: float):
    response_time = response.elapsed.total_seconds()
    assert response_time <= max_time, \
        f"Response time {response_time}s exceeds maximum {max_time}s"

def validate_status_code(response, expected_code: int):
    """Validate HTTP status code"""
    assert response.status_code == expected_code, \
        f"Expected status code {expected_code}, got {response.status_code}"