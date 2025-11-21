import json

def toon_to_json(toon_str):
    """Convert TOON format string back into JSON (dict)."""
    lines = toon_str.strip().split("\n")

    def parse_block(lines, indent=0):
        obj = {}
        arr = []
        is_array = False

        while lines:
            line = lines[0]
            current_indent = len(line) - len(line.lstrip(" "))
            if current_indent < indent:
                break
            lines.pop(0)
            line = line.strip()

            if line.startswith("-"):
                is_array = True
                item = line[1:].strip()
                if item:
                    arr.append(item)
                else:
                    arr.append(parse_block(lines, indent + 2))
            elif ":" in line:
                key, value = line.split(":", 1)
                obj[key.strip()] = value.strip()
            else:
                obj[line] = parse_block(lines, indent + 2)

        return arr if is_array else obj

    return parse_block(lines)

# Example TOON
toon_data = """
user
  name: Alice
  age: 30
  hobbies
    - reading
    - cycling
    - coding
"""

print(json.dumps(toon_to_json(toon_data), indent=2))