from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json


def main():
    try:
        users = normalize_users(fetch_users())
    except RuntimeError as error:
        print(error)
        return

    keyword = input("Search by name or city: ").strip()
    if not keyword:
        print("Please type a keyword.")
        return

    matches = filter_users(users, keyword)
    print(f"Found {len(matches)} matching user(s):")
    for user in matches:
        print(f"- {user['name']} | {user['email']} | {user['city']} | {user['company']}")

    if matches and input("Export to JSON? (y/n): ").strip().lower() == "y":
        path = input("File name (e.g. results.json): ").strip()
        if save_json(matches, path):
            print(f"Saved to {path}")


if __name__ == "__main__":
    main()
