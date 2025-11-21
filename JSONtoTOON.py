import json

def json_to_toon(data, indent=0):
    """Convert JSON object (dict/list) into TOON format string."""
    lines = []
    space = " " * indent

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                lines.append(f"{space}{key}")
                lines.append(json_to_toon(value, indent + 1))
            else:
                lines.append(f"{space}{key}: {value}")
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, (dict, list)):
                lines.append(f"{space}-")
                lines.append(json_to_toon(item, indent + 1))
            else:
                lines.append(f"{space}- {item}")
    return "\n".join(lines)

# Example JSON
json_data = {
    "user": {
        "name": "Alice",
        "age": 30,
        "hobbies": ["reading", "cycling", "coding"]
    }
}

print(json_to_toon(json_data))