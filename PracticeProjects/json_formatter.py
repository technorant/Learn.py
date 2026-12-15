# Validate, pretty-print, and query JSON documents by dotted key paths.
# Practice: json module, recursive traversal, and exception handling.
import json


def format_json(raw_text, indent=2):
    data = json.loads(raw_text)
    return json.dumps(data, indent=indent, sort_keys=True)


def query_path(data, path):
    current = data
    if not path:
        return current
    for part in path.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
        elif isinstance(current, list) and part.isdigit() and 0 <= int(part) < len(current):
            current = current[int(part)]
        else:
            raise KeyError(f"Path segment '{part}' not found.")
    return current


def main():
    print("JSON Formatter & Query - validate, pretty-print, and inspect JSON.")
    while True:
        print("\n1. Pretty-print JSON\n2. Minify JSON\n3. Query key path\n4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "4":
            break
        if choice not in {"1", "2", "3"}:
            print("Choose an option from 1 to 4.")
            continue
        raw = input("Enter JSON string: ").strip()
        try:
            if choice == "1":
                print(format_json(raw, indent=2))
            elif choice == "2":
                print(json.dumps(json.loads(raw), separators=(",", ":")))
            elif choice == "3":
                path = input("Dotted path (e.g. user.roles.0): ").strip()
                result = query_path(json.loads(raw), path)
                print(json.dumps(result, indent=2))
        except (json.JSONDecodeError, KeyError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
