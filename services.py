def normalize_users(raw_users: list) -> list[dict]:
    """Safely extract name, email, city, and company name from raw API user records."""
    if not isinstance(raw_users, list):
        return []

    normalized = []
    for user in raw_users:
        if not isinstance(user, dict):
            continue

        address = user.get("address") if isinstance(user.get("address"), dict) else {}
        company = user.get("company") if isinstance(user.get("company"), dict) else {}

        normalized.append({
            "name": user.get("name", "N/A"),
            "email": user.get("email", "N/A"),
            "city": address.get("city", "N/A"),
            "company": company.get("name", "N/A"),
        })

    return normalized


def filter_users(users: list[dict], keyword: str = "", city: str = "") -> list[dict]:
    """Filter normalized users by a search keyword (name/email/company) and/or city."""
    results = users

    if city and city.strip():
        target_city = city.strip().lower()
        results = [
            u for u in results
            if u.get("city", "").strip().lower() == target_city
        ]

    if keyword and keyword.strip():
        query = keyword.strip().lower()
        results = [
            u for u in results
            if query in u.get("name", "").lower()
            or query in u.get("email", "").lower()
            or query in u.get("company", "").lower()
        ]

    return results