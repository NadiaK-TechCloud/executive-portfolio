"""Local mock only: validates a response schema without credentials or network."""
import json

def parse_response(status: int, body: str) -> list:
    if status != 200:
        raise ValueError(f"HTTP error {status}")
    data = json.loads(body)
    if not isinstance(data, dict) or not isinstance(data.get("records"), list):
        raise ValueError("Invalid response schema")
    return data["records"]

assert parse_response(200, '{"records": []}') == []
print("Mock integration validation passed")
