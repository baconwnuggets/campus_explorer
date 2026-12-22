import json


def save_json(data, filepath):
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Could not save the file: {error}")
        return False